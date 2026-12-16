# Database Objects Added by Admin Scope

This document describes the additional database objects created when the **admin scope** is included during initialization of the Dynatrace Snowflake Observability Agent.

## Overview

The admin scope extends the base init scope by adding a new privileged role (DTAGENT_ADMIN) and specialized procedures that automatically grant monitoring privileges on customer-managed resources. This enables the agent to continuously maintain access to warehouses, dynamic tables, snowpipes, and budgets without manual intervention.

**Note:** The admin scope is optional and provides enhanced capabilities but is not required for basic agent operation.

---

## Roles and Access Control

### DTAGENT_ADMIN Role (NEW)

- **Type:** Role
- **Purpose:** Administrative role for managing grant privileges across the account
- **Hierarchy:**
  - Inherits all privileges from DTAGENT_VIEWER
  - Owned by DTAGENT_OWNER
  - Granted to DTAGENT_OWNER
- **Account-Level Privileges:**
  - `MANAGE GRANTS` on ACCOUNT - Allows granting privileges on other objects
  - `EXECUTE TASK` on ACCOUNT - Allows executing scheduled tasks
- **Purpose in Agent:** Enables automated privilege grants on discovered resources via scheduled tasks

---

## Procedures for Automated Privilege Management

The admin scope introduces specialized procedures that run on a schedule to discover and grant necessary monitoring privileges to DTAGENT_VIEWER on customer resources.

### P_GRANT_BUDGET_MONITORING()

- **Schema:** APP
- **Purpose:** Grants monitoring privileges on Snowflake budgets from plugin configuration
- **Execution Context:** CALLER
- **Returns:** TEXT (status message with grant count)
- **Logic:**
  1. Reads monitored budgets list from `CONFIG.CONFIGURATIONS` where `PATH = 'plugins.budgets.monitored_budgets'`
  2. Validates each budget FQN (Fully Qualified Name) format using regex for safe identifiers
  3. Grants privileges:
     - `USAGE` on the budget's database (or `IMPORTED PRIVILEGES` if imported)
     - `USAGE` on the budget's schema (if accessible)
     - `snowflake.core.budget` role on the specific budget
  4. Logs warnings for validation failures or inaccessible budgets
  5. Returns count of successfully granted budgets
- **Permissions:** DTAGENT_ADMIN: USAGE
- **Task Schedule:** Every 12 hours at :30 (0:30, 12:30 UTC)
- **Task Ownership:** DTAGENT_ADMIN

### P_GRANT_MONITOR_DYNAMIC_TABLES()

- **Schema:** APP
- **Purpose:** Grants monitoring privileges on dynamic tables matching inclusion/exclusion patterns
- **Execution Context:** CALLER
- **Returns:** TEXT (status message)
- **Logic:**
  1. Discovers dynamic tables at multiple levels using `SHOW DATABASES` with result filtering:
     - Database-level: Applies `plugins.dynamic_tables.include` and `plugins.dynamic_tables.exclude` patterns
     - Schema-level: Matches databases and applies schema-level filters
     - Table-level: Applies inclusion/exclusion on specific table FQNs
  2. For each discovered level, grants:
     - `MONITOR` on all existing objects
     - `MONITOR` on future objects
  3. Uses parameterized queries to prevent SQL injection
  4. Handles cursor-based iteration for large discovery result sets
- **Permissions:** DTAGENT_ADMIN: USAGE
- **Task Schedule:** Every 12 hours at :30 (0:30, 12:30 UTC)
- **Task Ownership:** DTAGENT_ADMIN

### P_CLEANUP_EVENT_LOG()

- **Schema:** APP
- **Purpose:** Removes old event log entries to manage storage and costs
- **Execution Context:** CALLER
- **Returns:** TEXT (status message)
- **Logic:**
  1. Checks if EVENT_LOG is a table (vs. view or event table)
  2. If table exists, deletes entries older than retention period:
     - Retention hours: Read from `CONFIG.CONFIGURATIONS` where `PATH = 'plugins.event_log.retention_hours'`
     - Default: 24 hours
  3. Returns appropriate status message
  4. Handles errors gracefully with logging
- **Permissions:** DTAGENT_ADMIN: USAGE
- **Task Schedule:** Every hour at minute 0 (hourly)
- **Task Ownership:** DTAGENT_ADMIN

### P_CHECK_ORGANIZATION_USAGE_ACCESS()

- **Schema:** APP
- **Purpose:** Verifies access to Snowflake organization-level usage views
- **Execution Context:** CALLER
- **Returns:** TEXT (OK status or WARNING with diagnostic message)
- **Logic:**
  1. Attempts to query `SNOWFLAKE.ORGANIZATION_USAGE.METERING_DAILY_HISTORY`
  2. If successful, returns: "OK: SNOWFLAKE.ORGANIZATION_USAGE is accessible — org_costs plugin is ready."
  3. If access denied, returns: "WARNING: [error message] — SNOWFLAKE.ORGANIZATION_USAGE is not accessible. Ensure this account belongs to a Snowflake organization and that DTAGENT_VIEWER has IMPORTED PRIVILEGES on the SNOWFLAKE database."
- **Permissions:** DTAGENT_VIEWER: USAGE (for diagnostic purposes)
- **Called by:** Agent to verify org_costs plugin capability

### P_MONITOR_WAREHOUSES()

- **Schema:** APP
- **Purpose:** Discovers all warehouses and grants monitoring privilege to DTAGENT_VIEWER
- **Execution Context:** CALLER
- **Returns:** TEXT (status message)
- **Logic:**
  1. Uses `SHOW WAREHOUSES` with result filtering
  2. Excludes warehouses that DTAGENT_VIEWER already has MONITOR privilege on
  3. Queries `snowflake.account_usage.grants_to_roles` to identify already-granted warehouses
  4. For each new warehouse, grants `MONITOR` privilege to DTAGENT_VIEWER
  5. Uses parameterized query execution to prevent injection
- **Permissions:** DTAGENT_ADMIN: Owned by DTAGENT_ADMIN
- **Task Schedule:** Every 30 minutes
- **Task Ownership:** DTAGENT_ADMIN

### P_GRANT_IMPORTED_PRIVILEGES(db_name VARCHAR)

- **Schema:** APP
- **Purpose:** Grants IMPORTED PRIVILEGES to DTAGENT_VIEWER on a specific shared database
- **Execution Context:** OWNER (executes with DTAGENT_ADMIN's privileges)
- **Parameters:**
  - `db_name` (VARCHAR): Database name (automatically converted to UPPER case)
- **Returns:** TEXT (status message)
- **Logic:**
  1. Accepts database name as parameter
  2. Grants `IMPORTED PRIVILEGES` on the specified database to DTAGENT_VIEWER
  3. Returns confirmation message or error details
- **Permissions:** DTAGENT_VIEWER: USAGE; DTAGENT_ADMIN: Ownership with current grants copied
- **Called by:** Share integration flows or manual administration

### P_GRANT_MONITOR_SNOWPIPES()

- **Schema:** APP
- **Purpose:** Grants monitoring privileges on snowpipes matching inclusion/exclusion patterns
- **Execution Context:** CALLER
- **Returns:** TEXT (status message)
- **Logic:**
  1. Discovers snowpipes at multiple levels using `SHOW DATABASES` with result filtering:
     - Database-level: Applies `plugins.snowpipes.include` and `plugins.snowpipes.exclude` patterns
     - Schema-level: Matches databases and applies schema-level filters
     - Pipe-level: Applies inclusion/exclusion on specific pipe FQNs
  2. For each discovered level, grants:
     - `MONITOR` on all existing pipes
     - `MONITOR` on future pipes
  3. Uses parameterized queries to prevent SQL injection
  4. Handles cursor-based iteration for large discovery result sets
- **Permissions:** DTAGENT_ADMIN: USAGE
- **Task Schedule:** Every 12 hours at :30 (0:30, 12:30 UTC)
- **Task Ownership:** DTAGENT_ADMIN

---

## Scheduled Tasks for Automated Grant Management

Scheduled tasks execute procedures on regular intervals to automatically discover and grant privileges to DTAGENT_VIEWER.

### TASK_DTAGENT_BUDGETS_GRANTS

- **Schema:** APP
- **Schedule:** `USING CRON 30 */12 * * * UTC` (every 12 hours at :30)
- **Procedure Called:** P_GRANT_BUDGET_MONITORING()
- **Warehouse:** DTAGENT_WH
- **Allow Overlapping Execution:** FALSE
- **Ownership:** DTAGENT_ADMIN
- **Permissions:** DTAGENT_VIEWER: MONITOR

### TASK_DTAGENT_DYNAMIC_TABLES_GRANTS

- **Schema:** APP
- **Schedule:** `USING CRON 30 */12 * * * UTC` (every 12 hours at :30)
- **Procedure Called:** P_GRANT_MONITOR_DYNAMIC_TABLES()
- **Warehouse:** DTAGENT_WH
- **Allow Overlapping Execution:** FALSE
- **Ownership:** DTAGENT_ADMIN
- **Permissions:** DTAGENT_VIEWER: MONITOR

### TASK_DTAGENT_EVENT_LOG_CLEANUP

- **Schema:** APP
- **Schedule:** `USING CRON 0 * * * * UTC` (every hour at minute 0)
- **Procedure Called:** P_CLEANUP_EVENT_LOG()
- **Warehouse:** DTAGENT_WH
- **Allow Overlapping Execution:** FALSE
- **Ownership:** DTAGENT_ADMIN
- **Permissions:** DTAGENT_VIEWER: MONITOR

### TASK_DTAGENT_QUERY_HISTORY_GRANTS

- **Schema:** APP
- **Schedule:** `USING CRON */30 * * * * UTC` (every 30 minutes)
- **Procedure Called:** P_MONITOR_WAREHOUSES()
- **Warehouse:** DTAGENT_WH
- **Allow Overlapping Execution:** FALSE
- **Ownership:** DTAGENT_ADMIN
- **Permissions:** DTAGENT_VIEWER: MONITOR

### TASK_DTAGENT_SNOWPIPES_GRANTS

- **Schema:** APP
- **Schedule:** `USING CRON 30 */12 * * * UTC` (every 12 hours at :30)
- **Procedure Called:** P_GRANT_MONITOR_SNOWPIPES()
- **Warehouse:** DTAGENT_WH
- **Allow Overlapping Execution:** FALSE
- **Ownership:** DTAGENT_ADMIN
- **Permissions:** DTAGENT_VIEWER: MONITOR

---

## Configuration Dependencies

The admin scope procedures depend on configuration entries in `CONFIG.CONFIGURATIONS` table:

### Configuration Paths Used

| Path | Purpose | Procedure |
| ------ | --------- | ----------- |
| `plugins.budgets.monitored_budgets` | List of budget FQNs to monitor | P_GRANT_BUDGET_MONITORING |
| `plugins.dynamic_tables.include` | Patterns for included dynamic tables | P_GRANT_MONITOR_DYNAMIC_TABLES |
| `plugins.dynamic_tables.exclude` | Patterns for excluded dynamic tables | P_GRANT_MONITOR_DYNAMIC_TABLES |
| `plugins.snowpipes.include` | Patterns for included snowpipes | P_GRANT_MONITOR_SNOWPIPES |
| `plugins.snowpipes.exclude` | Patterns for excluded snowpipes | P_GRANT_MONITOR_SNOWPIPES |
| `plugins.event_log.retention_hours` | Event log retention period (default: 24) | P_CLEANUP_EVENT_LOG |
| `plugins.event_log.discover_db_event_tables` | Enable DB-level event table discovery | (init scope, used by SETUP_EVENT_TABLE) |
| `plugins.event_log.databases` | Databases for event table discovery | (init scope, used by SETUP_EVENT_TABLE) |

---

## Comparison: With and Without Admin Scope

| Aspect | Init Scope Only | Admin Scope Included |
| -------- | --- | --- |
| **Roles** | 2 (OWNER, VIEWER) | 3 (OWNER, VIEWER, ADMIN) |
| **Automated Privilege Management** | Manual only | Automatic via scheduled tasks |
| **Warehouse Monitoring** | Manual grant required | Automatic discovery every 30 min |
| **Dynamic Tables Monitoring** | Manual grant required | Automatic discovery every 12 hours |
| **Snowpipes Monitoring** | Manual grant required | Automatic discovery every 12 hours |
| **Budget Monitoring** | Manual grant required | Automatic discovery every 12 hours |
| **Event Log Cleanup** | Manual only | Automatic hourly cleanup |
| **Account Privileges Required** | MONITOR, IMPORTED PRIVILEGES | + MANAGE GRANTS, EXECUTE TASK |
| **Scheduled Tasks** | 0 | 5 grant tasks + 1 cleanup task |
| **Complexity** | Low | Medium |
| **Maintenance Overhead** | High (manual grants) | Low (auto-discovery) |

---

## Security Considerations

### MANAGE GRANTS Privilege

- The `MANAGE GRANTS` privilege is granted to DTAGENT_ADMIN role
- DTAGENT_ADMIN can grant privileges on any object in the account
- Configuration patterns (`include`/`exclude`) control which objects procedures attempt to grant on
- Cannot grant ACCOUNTADMIN or other system-level roles

### Scheduled Task Execution

- All tasks run with DTAGENT_WH warehouse (XSMALL, 1 credit/day limit)
- Task execution is controlled by resource monitor quota
- Overlapping execution is disabled to prevent concurrent conflicts
- All tasks are owned by DTAGENT_ADMIN and monitored by DTAGENT_VIEWER

### Configuration-Driven Discovery

- Discovery scope is controlled via configuration entries
- Inclusion/exclusion patterns in CONFIG.CONFIGURATIONS guide which objects procedures target
- **Important:** Database-level include patterns grant privileges on all objects in the database, even if narrower schema-level exclusions are configured — exclusions only filter at schema and table levels, not at the database level
- Procedures validate FQN formats before attempting grants
- Errors are logged but don't stop task execution

---

## Workflow: Automatic Privilege Management

The admin scope enables this automated workflow:

```text
1. Agent initializes with admin scope
   ↓
2. Scheduled tasks register and start
   ↓
3. Every discovery interval (30 min to 12 hours depending on task):
   - Task runs P_GRANT_* procedure using DTAGENT_ADMIN
   - Procedure discovers matching resources via SHOW commands
   - Procedure queries CONFIG.CONFIGURATIONS for patterns
   - Procedure grants MONITOR privilege to DTAGENT_VIEWER
   ↓
4. DTAGENT_VIEWER can now monitor those resources
   ↓
5. Plugins use monitoring data for observability
```

---

## Summary

The admin scope adds:

| Category | Count | Key Objects |
| ---------- | ------- | ------------ |
| New Roles | 1 | DTAGENT_ADMIN |
| Procedures | 6 | P_GRANT_\* and P_CLEANUP_\* procedures |
| Scheduled Tasks | 5 | Grant management tasks |
| Account Privileges | 2 | MANAGE GRANTS, EXECUTE TASK |

**Total Additional Objects:** 14 database objects

This optional admin scope transforms the agent from manual privilege management to fully automated, configuration-driven grant lifecycle management, significantly reducing operational overhead for multi-schema and multi-warehouse environments.
