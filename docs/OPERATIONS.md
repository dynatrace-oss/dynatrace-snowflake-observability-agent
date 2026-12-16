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

### Disable a Plugin

To temporarily stop a specific plugin without removing it:

```sql
-- Step 1: Mark the plugin as disabled in configuration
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
UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = 'true' 
WHERE PATH = 'plugins.query_history.is_disabled';

call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Verify (look for "state": "suspended")
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_QUERY_HISTORY;
```

**Note on plugins with auxiliary tasks:** Some plugins have multiple tasks (e.g., `snowpipes` has `TASK_DTAGENT_SNOWPIPES` and `TASK_DTAGENT_SNOWPIPES_HISTORY`). The `UPDATE_ALL_PLUGINS_SCHEDULE` procedure handles all of them automatically.

### Enable a Plugin

To re-enable a previously disabled plugin:

```sql
-- Step 1: Mark the plugin as enabled (remove the disabled flag)
DELETE FROM DTAGENT_DB.CONFIG.CONFIGURATIONS 
WHERE PATH = 'plugins.<plugin_name>.is_disabled';

-- Or explicitly set it to false
UPDATE DTAGENT_DB.CONFIG.CONFIGURATIONS 
SET VALUE = 'false' 
WHERE PATH = 'plugins.<plugin_name>.is_disabled';

-- Step 2: Update task schedules to match configuration
call DTAGENT_DB.CONFIG.UPDATE_ALL_PLUGINS_SCHEDULE();

-- Step 3: Verify the task is resumed
DESCRIBE TASK DTAGENT_DB.APP.TASK_DTAGENT_<PLUGIN_NAME_UPPERCASE>;
```

#### Example: Enable the query_history plugin

```sql
DELETE FROM DTAGENT_DB.CONFIG.CONFIGURATIONS 
WHERE PATH = 'plugins.query_history.is_disabled';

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

**Note:** Direct Snowflake modifications may be overwritten on the next agent deployment. For persistent changes, update the configuration as shown above.

### Querying cost per plugin

To estimate the costs of a plugin execute the following DQL query in Notebooks

```dql
fetch logs
  | filter db.system == "snowflake"
  | filter dsoa.run.context == "query_history"
  | filter matchesPattern(db.query.text,
      """'call DTAGENT' ('_' LD:tag)?  '_DB.APP.DTAGENT(ARRAY_CONSTRUCT(' ARRAY{SQS:plugin_name ', '?}{1,}:plugin_names '))'""")
  | parse `db.query.text`, """'call DTAGENT' ('_' LD:env_tag)?  '_DB.APP.DTAGENT(ARRAY_CONSTRUCT(' ARRAY{SQS:plugin_name ', '?}{1,}:plugin_names '))'"""
  | fieldsAdd account = coalesce(deployment.environment.name, deployment.environment)
  | fieldsAdd credits = coalesce(toDouble(snowflake.credits.attributed_compute), 0)
                      + coalesce(toDouble(snowflake.credits.cloud_services), 0)
  // a single call can run several plugins, so split its credits evenly between them
  | fieldsAdd credits_per_plugin = credits / arraySize(plugin_names)
  | expand plugin_name_and_context = plugin_names
  | fieldsAdd plugin = splitString(plugin_name_and_context, ":")[0]
  | makeTimeseries credits = sum(credits_per_plugin, default: 0),
      by: { account, plugin },
      interval: 1d
```

**Note:** The query does not count credits consumed while warehouse is idle.
