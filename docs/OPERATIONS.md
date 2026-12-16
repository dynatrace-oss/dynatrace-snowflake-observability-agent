# Operations Guide

This guide covers routine operational tasks for managing the Dynatrace Snowflake Observability Agent after installation, including viewing configuration, managing individual plugins, and controlling credit quota.

- [Viewing Configuration](#viewing-configuration)
- [Managing Individual Plugins](#managing-individual-plugins)
  - [Disable a Plugin](#disable-a-plugin)
  - [Enable a Plugin](#enable-a-plugin)
  - [Check Plugin Status](#check-plugin-status)
- [Managing Credit Quota](#managing-credit-quota)

## Viewing Configuration

### View All Configuration Entries

```sql
SELECT 
    PATH,
    VALUE
FROM DTAGENT_DB.CONFIG.CONFIGURATIONS
ORDER BY PATH;
```

### View Plugin-Specific Configuration

```sql
SELECT 
    PATH,
    VALUE
FROM DTAGENT_DB.CONFIG.CONFIGURATIONS
WHERE PATH LIKE 'plugins.<plugin_name>.%'
ORDER BY PATH;
```

#### Example: View all query_history configuration

```sql
SELECT 
    PATH,
    VALUE
FROM DTAGENT_DB.CONFIG.CONFIGURATIONS
WHERE PATH LIKE 'plugins.query_history.%'
ORDER BY PATH;
```

### View Core Configuration

```sql
SELECT 
    PATH,
    VALUE
FROM DTAGENT_DB.CONFIG.CONFIGURATIONS
WHERE PATH LIKE 'core.%'
ORDER BY PATH;
```

## Managing Individual Plugins

### How Plugin Activation Is Determined

Whether a plugin runs is controlled by three configuration options:

| Option                         | Scope  | Default                                                        | Meaning                                                                                                    |
|--------------------------------|--------|----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| `plugins.disabled_by_default`  | Global | `false`                                                        | When `true`, every plugin is treated as disabled unless it is explicitly enabled with `is_enabled`.        |
| `plugins.<name>.is_disabled`   | Plugin | `false` (`true` for `budgets`, `event_usage` and `org_costs`)  | When `true`, the plugin is disabled.                                                                       |
| `plugins.<name>.is_enabled`    | Plugin | not set (treated as `false`)                                   | When `true`, the plugin is enabled, **overriding both** `is_disabled` and `plugins.disabled_by_default`.   |

A plugin is **disabled** when `(is_disabled OR disabled_by_default) AND NOT is_enabled`. In all other cases it is **enabled**:

| `disabled_by_default` | `is_disabled` | `is_enabled` | Result   |
|-----------------------|---------------|--------------|----------|
| `false`               | `false`       | any          | enabled  |
| `false`               | `true`        | `false`      | disabled |
| `false`               | `true`        | `true`       | enabled  |
| `true`                | any           | `false`      | disabled |
| `true`                | any           | `true`       | enabled  |

### Disable a Plugin

To stop a specific plugin:

```sql
-- Step 1: Remove the enabled flag (is_enabled overrides is_disabled) and mark the plugin as disabled in configuration
DELETE FROM DTAGENT_DB.CONFIG.CONFIGURATIONS 
WHERE PATH = 'plugins.<plugin_name>.is_enabled';

UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = 'true' 
WHERE PATH = 'plugins.<plugin_name>.is_disabled';

-- Step 2: Update task schedules to match configuration
call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Step 3: Verify the task is suspended
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_<PLUGIN_NAME_UPPERCASE>;
```

#### Example: Disable the query_history plugin

```sql
DELETE FROM DTAGENT_DB.CONFIG.CONFIGURATIONS 
WHERE PATH = 'plugins.query_history.is_enabled';

UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = 'true' 
WHERE PATH = 'plugins.query_history.is_disabled';

call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Verify (look for "state": "suspended")
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_QUERY_HISTORY;
```

**Note on plugins with auxiliary tasks:** Some plugins have multiple tasks (e.g., `snowpipes` has `TASK_DTAGENT_SNOWPIPES` and `TASK_DTAGENT_SNOWPIPES_HISTORY`). The `UPDATE_ALL_PLUGINS_SCHEDULE` procedure handles all of them automatically.

### Enable a Plugin

How to enable a plugin depends on the value of `plugins.disabled_by_default`. Check it first:

```sql
SELECT VALUE
FROM DTAGENT_DB.CONFIG.CONFIGURATIONS
WHERE PATH = 'plugins.disabled_by_default';
```

No row means the default, `false`.

#### Case 1: `plugins.disabled_by_default` is `false` (default)

Plugins are enabled unless they are explicitly disabled, so it is enough to set the `is_disabled` flag to `false`:

```sql
-- Step 1: Clear the disabled flag
UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = 'false' 
WHERE PATH = 'plugins.<plugin_name>.is_disabled';

-- Step 2: Update task schedules to match configuration
call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Step 3: Verify the task is resumed
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_<PLUGIN_NAME_UPPERCASE>;
```

#### Case 2: `plugins.disabled_by_default` is `true`

All plugins are disabled unless explicitly enabled, so `is_disabled` has no effect on its own. Set the `is_enabled` flag, which overrides both `is_disabled` and `plugins.disabled_by_default`:

```sql
-- Step 1: Mark the plugin as explicitly enabled (updates the row, or inserts it if it does not exist yet)
MERGE INTO DTAGENT_DB.CONFIG.CONFIGURATIONS AS t
USING (SELECT 'plugins.<plugin_name>.is_enabled' AS PATH) AS s
ON t.PATH = s.PATH
WHEN MATCHED THEN UPDATE SET t.VALUE = PARSE_JSON('true')
WHEN NOT MATCHED THEN INSERT (PATH, VALUE, TYPE) VALUES (s.PATH, PARSE_JSON('true'), 'bool');

-- Step 2: Update task schedules to match configuration
call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Step 3: Verify the task is resumed
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_<PLUGIN_NAME_UPPERCASE>;
```

> **Note:** `is_enabled` is not part of the default configuration of most plugins, so the row usually does not exist yet. That is why the statement above is a `MERGE` and not a plain `UPDATE`.

#### Example: Enable the query_history plugin

With `plugins.disabled_by_default` set to `false`:

```sql
UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = 'false' 
WHERE PATH = 'plugins.query_history.is_disabled';

call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Verify (look for "state": "started")
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_QUERY_HISTORY;
```

With `plugins.disabled_by_default` set to `true`:

```sql
MERGE INTO DTAGENT_DB.CONFIG.CONFIGURATIONS AS t
USING (SELECT 'plugins.query_history.is_enabled' AS PATH) AS s
ON t.PATH = s.PATH
WHEN MATCHED THEN UPDATE SET t.VALUE = PARSE_JSON('true')
WHEN NOT MATCHED THEN INSERT (PATH, VALUE, TYPE) VALUES (s.PATH, PARSE_JSON('true'), 'bool');

call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Verify (look for "state": "started")
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_QUERY_HISTORY;
```

### Check Plugin Status

View the enabled/disabled state of all plugins:

```sql
SELECT 
    PATH,
    VALUE,
    CASE 
        WHEN PATH LIKE 'plugins.%.is_disabled' THEN 'DISABLED'
        WHEN PATH LIKE 'plugins.%.is_enabled' THEN 'ENABLED'
    END as setting_type
FROM DTAGENT_DB.CONFIG.CONFIGURATIONS
WHERE PATH LIKE 'plugins.%.is_disabled' 
   OR PATH LIKE 'plugins.%.is_enabled'
ORDER BY PATH;
```

View the actual runtime state of all plugin tasks:

```sql
SELECT 
    TASK_NAME,
    STATE,
    SCHEDULE,
    LAST_SUSPENDED_ON,
    LAST_RESUMED_ON,
    COMMENT
FROM INFORMATION_SCHEMA.TASKS
WHERE TASK_OWNER = 'DTAGENT_OWNER' 
  AND TASK_NAME LIKE 'TASK_DTAGENT_%'
ORDER BY TASK_NAME;
```

## Managing Credit Quota

The agent runs in a dedicated warehouse (`DTAGENT_WH`) with an optional resource monitor (`DTAGENT_RS`) to control credit consumption.

### Update Credit Quota

To adjust the credit quota for the agent's resource monitor:

```sql
-- Step 1: Update the configuration with the new quota (in credits)
UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = <new_quota> 
WHERE PATH = 'core.snowflake.resource_monitor.credit_quota';

-- Step 2: Apply all configuration changes (including the credit quota)
CALL DTAGENT_DB.CONFIG.UPDATE_FROM_CONFIGURATIONS();
```

#### Example: Set credit quota to 100 credits

```sql
UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = 100 
WHERE PATH = 'core.snowflake.resource_monitor.credit_quota';

CALL DTAGENT_DB.CONFIG.UPDATE_FROM_CONFIGURATIONS();
```

### Querying cost per plugin

To estimate the costs of a plugin execute the following DQL query in Notebooks

```dql
fetch logs
  | filter db.system == "snowflake"
  | filter dsoa.run.context == "query_history"
  | filter isNotNull(snowflake.query.tag)
  | parse snowflake.query.tag, "JSON:tag"
  | fieldsAdd plugin = tag[`dsoa.run.plugin`]
  | filter isNotNull(plugin)
  | fieldsAdd account = coalesce(deployment.environment.name, deployment.environment)
  | fieldsAdd credits = coalesce(toDouble(snowflake.credits.attributed_compute), 0)
                      + coalesce(toDouble(snowflake.credits.cloud_services), 0)
  | makeTimeseries credits = sum(credits, default: 0),
      by: { account, plugin },
      interval: 24h
```

**Note:** The query does not count credits consumed while warehouse is idle.
