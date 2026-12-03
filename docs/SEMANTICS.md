# Semantic Dictionary

- [Shared semantics](#core_semantics_sec)
- [Active Queries](#active_queries_semantics_sec)
- [Budgets](#budgets_semantics_sec)
- [Cold Tables](#cold_tables_semantics_sec)
- [Data Schemas](#data_schemas_semantics_sec)
- [Data Volume](#data_volume_semantics_sec)
- [Dynamic Tables](#dynamic_tables_semantics_sec)
- [Event Log](#event_log_semantics_sec)
- [Event Usage](#event_usage_semantics_sec)
- [Heartbeat](#heartbeat_semantics_sec)
- [Login History](#login_history_semantics_sec)
- [Metering](#metering_semantics_sec)
- [Org Costs](#org_costs_semantics_sec)
- [Query History](#query_history_semantics_sec)
- [Resource Monitors](#resource_monitors_semantics_sec)
- [Shares](#shares_semantics_sec)
- [Snowpipes](#snowpipes_semantics_sec)
- [Table Health](#table_health_semantics_sec)
- [Tasks](#tasks_semantics_sec)
- [Trust Center](#trust_center_semantics_sec)
- [Users](#users_semantics_sec)
- [Warehouse Usage](#warehouse_usage_semantics_sec)<a name="core_semantics_sec"></a>

## Dynatrace Snowflake Observability Agent `core` semantics

### Dimensions at the `core` plugin

| Identifier                                | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Example                                | Stability  |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- | ---------- |
| db.&#8203;system                          | The database management system (DBMS) product being used. It is always 'snowflake'                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | snowflake                              | stable     |
| deployment.&#8203;environment             | Deprecated alias for deployment.environment.name. The deployment environment, for example, production, staging, or development. Will be removed in release 1.3.0.                                                                                                                                                                                                                                                                                                                                                                                                                                     | PROD                                   | deprecated |
| deployment.&#8203;environment.&#8203;name | The deployment environment name (OTel semconv canonical field), for example, production, staging, or development. Emitted alongside deployment.environment during the deprecation window.                                                                                                                                                                                                                                                                                                                                                                                                             | PROD                                   | stable     |
| deployment.&#8203;environment.&#8203;tag  | Optional tag for the deployment environment in multitenancy mode                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | SA080                                  | stable     |
| dsoa.&#8203;run.&#8203;context            | The name of the Dynatrace Snowflake Observability Agent context (part of plugin) used to produce the telemetry (logs, traces, metrics, or events). In case of multiple contexts within the same plugin, this helps differentiate between them. If plugin delivers only one context, this field will have the same value as the plugin name.                                                                                                                                                                                                                                                           | users_all_roles                        | stable     |
| dsoa.&#8203;run.&#8203;plugin             | The name of the Dynatrace Snowflake Observability Agent plugin that produced this telemetry. Use to filter all telemetry from a specific plugin (for example, 'query_history', 'warehouse_usage'). Distinct from dsoa.run.context, which may represent a sub<br>-context within a plugin.                                                                                                                                                                                                                                                                                                             | users                                  | stable     |
| host.&#8203;name                          | Name of the host. On Unix systems, it may contain what the hostname command returns, or the fully qualified hostname, or another name specified by the user. In Dynatrace Snowflake Observability Agent, this is always the fully qualified Snowflake account hostname ending in '.snowflakecomputing.com'. Resolved in order: explicit 'core.snowflake.host_name' config → derived from account_name → auto<br>-detected via CURRENT_ORGANIZATION_NAME()\|\|'<br>-'\|\|CURRENT_ACCOUNT_NAME(). Also used as event.provider in Dynatrace Snowflake Observability Agent self<br>-monitoring bizevents. | myorg-myaccount.snowflakecomputing.com |            |
| service.&#8203;name                       | Logical name of the service. MUST be the same for all instances of horizontally scaled services. In Dynatrace Snowflake Observability Agent, this is always the Snowflake account identifier without the '.snowflakecomputing.com' suffix — either 'orgname<br>-accountname' (new<br>-style) or 'accountlocator.region' (legacy). Derived from the same resolution chain as host.name; functionally equivalent to host.name minus the domain suffix. Operators cannot set an arbitrary service name — this is always the Snowflake account identity.                                                  | myorg-myaccount                        |            |
| telemetry.&#8203;exporter.&#8203;name     | The name of the telemetry exporter. In Dynatrace Snowflake Observability Agent, this is a hard<br>-coded compile<br>-time constant; operators cannot change this value. Always 'dynatrace.snowagent'. Used by Dynatrace ingestion for routing and attribution. Distinct from the HTTP User<br>-Agent header (dsoa/<version>) sent by Dynatrace Snowflake Observability Agent in OTLP requests.                                                                                                                                                                                                        | dynatrace.snowagent                    |            |
| telemetry.&#8203;exporter.&#8203;version  | The version of the telemetry exporter. In Dynatrace Snowflake Observability Agent, this is always the build version of Dynatrace Snowflake Observability Agent in four<br>-part format: '<major>.<minor>.<patch>.<ci<br>-build<br>-number>'. The build number is a CI pipeline run number baked in at compile time; it is '0' in unbuilt/development deployments. Compile<br>-time immutable — operators cannot configure this value.                                                                                                                                                                 | 1.0.0.1234567890                       |            |

### Attributes at the `core` plugin

| Identifier                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Example                              | Stability |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | --------- |
| anomaly.&#8203;detector            | Identifies the workflow or plugin that detected the anomaly. Values follow the `dsoa.<workflow_name>` convention (for example, `dsoa.data_volume_anomaly`) except for the failed<br>-login detector which uses `dsoa.failed_login_detection`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | dsoa.data_volume_anomaly             |           |
| anomaly.&#8203;direction           | Direction of the anomaly relative to the Davis AI baseline: `above` when the metric exceeded the upper bound, `below` when it dropped under the lower bound. <br> Possible values: <ul><li> `above` — Metric value exceeded the expected upper threshold, <li> `below` — Metric value dropped below the expected lower threshold</ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | above                                |           |
| anomaly.&#8203;subject             | High<br>-level category classifying the anomaly subject within its detector. <br> Possible values: <ul><li> `login` — Anomaly in login attempt counts (security anomaly detection workflow), <li> `session` — Anomaly in active session counts (security anomaly detection workflow), <li> `query_count` — Anomaly in query execution counts (security anomaly detection workflow), <li> `data_scan` — Anomaly in data volume scanned (security anomaly detection workflow), <li> `volume_drop` — Detected drop in data rows for a share (broken shares detection workflow), <li> `unavailable` — Share object no longer accessible (broken shares detection workflow), <li> `disappeared` — Share object no longer present in the account (broken shares detection workflow)</ul> Additional values may be present. | login                                |           |
| dsoa.&#8203;run.&#8203;id          | Unique ID of each execution of the Dynatrace Snowflake Observability Agent plugin. It can be used to differentiate between telemetry produced between two executions, for example, to calculate the change in the system.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 4aa7c76c-e98c-4b8b-a5b3-a8a721bbde2d | stable    |
| metric.&#8203;key                  | The Dynatrace metric selector key for the metric that triggered the anomaly event. References an existing metric in the Dynatrace Semantic Dictionary.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | snowflake.credits.quota.used_pct     |           |
| observed_timestamp                 | The timestamp (in epoch nanoseconds) when the event was observed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 1741768500000000000                  | stable    |
| snowflake.&#8203;event.&#8203;type | Type of (timestamp based) event                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | snowflake.table.update               |           |

### Metrics at the `core` plugin

| Identifier                                      | Name                    | Unit | Description                                                                                            | Example | Stability |
| ----------------------------------------------- | ----------------------- | ---- | ------------------------------------------------------------------------------------------------------ | ------- | --------- |
| dsoa.&#8203;agent.&#8203;memory.&#8203;peak_rss | Agent peak memory (RSS) | MiBy | Peak resident set size (RSS) of the agent process in megabytes, sampled after each plugin context run. | 42.5    |           |

<a name="active_queries_semantics_sec"></a>

## The `Active Queries` plugin semantics

[Show plugin description](PLUGINS.md#active_queries_info_sec)

All telemetry delivered by this plugin is reported as `dsoa.run.context == "active_queries"`.

### Dimensions at the `Active Queries` plugin

| Identifier                                     | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Example           | Stability    |
| ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | ------------ |
| db.&#8203;namespace                            | The name of the database in which the query was executed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | analytics_db      | stable       |
| db.&#8203;user                                 | The name of the user who executed the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | john_doe          | experimental |
| snowflake.&#8203;query.&#8203;execution_status | The execution status of the query. <br> Possible values: <ul><li> `SUCCESS` — Query completed without errors; result is available in the result cache. Only reported by the query_history plugin, <li> `FAILED_WITH_ERROR` — Query failed due to a user-actionable error (for example, syntax error, insufficient privileges). Only reported by the active_queries plugin, <li> `FAILED_WITH_INCIDENT` — Query was aborted or interrupted by a Snowflake platform incident; not caused by user error or warehouse load. Only reported by the active_queries plugin, <li> `QUEUED` — Query is waiting in the warehouse queue due to concurrency limits or cluster provisioning. Only reported by the active_queries plugin, <li> `RESUMING_WAREHOUSE` — Query is waiting for the warehouse to resume from a suspended state before execution can begin. Only reported by the active_queries plugin, <li> `RUNNING` — Query is actively executing on the warehouse compute resources. Only reported by the active_queries plugin</ul> Additional values may be present. | FAILED_WITH_ERROR | stable       |
| snowflake.&#8203;role.&#8203;name              | The name of the Snowflake role associated with the operation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | analyst_role      | stable       |
| snowflake.&#8203;warehouse.&#8203;name         | The name of the Snowflake warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | compute_wh        | stable       |

### Attributes at the `Active Queries` plugin

| Identifier                                              | Description                                                                                      | Example                              | Stability    |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------ | ------------ |
| db.&#8203;operation.&#8203;name                         | The type of operation performed by the query, such as: <br>- SELECT, <br>- INSERT, <br>- UPDATE. | SELECT                               |              |
| db.&#8203;query.&#8203;text                             | The text of the SQL query.                                                                       | SELECT * FROM sales_data             |              |
| snowflake.&#8203;error.&#8203;code                      | The error code returned by the operation, if any.                                                | 1001                                 | stable       |
| snowflake.&#8203;error.&#8203;message                   | The error message returned by the operation, if any.                                             | Syntax error in SQL statement        | stable       |
| snowflake.&#8203;query.&#8203;hash                      | The hash of the query text.                                                                      | hash_abcdef                          | stable       |
| snowflake.&#8203;query.&#8203;hash_version              | The version of the query hash logic.                                                             | 1                                    |              |
| snowflake.&#8203;query.&#8203;id                        | The unique identifier for the SQL query.                                                         | b1bbaa7f-8144-4e50-947a-b7e9bf7d62d5 | stable       |
| snowflake.&#8203;query.&#8203;parametrized_hash         | The hash value of the parameterized query text.                                                  | param_hash_abcdef                    | stable       |
| snowflake.&#8203;query.&#8203;parametrized_hash_version | The version of the parameterized query hash logic.                                               | 1                                    |              |
| snowflake.&#8203;query.&#8203;tag                       | The query tag associated with the operation, if any.                                             | daily_report                         | stable       |
| snowflake.&#8203;schema.&#8203;name                     | The name of the schema.                                                                          | public                               | stable       |
| snowflake.&#8203;session.&#8203;id                      | The unique identifier for the session in which the query was executed.                           | 123456789                            | experimental |
| snowflake.&#8203;warehouse.&#8203;type                  | The type of warehouse used to execute the query.                                                 | STANDARD                             | stable       |

### Metrics at the `Active Queries` plugin

| Identifier                                     | Name                               | Unit | Description                                                                                                             | Example | Stability |
| ---------------------------------------------- | ---------------------------------- | ---- | ----------------------------------------------------------------------------------------------------------------------- | ------- | --------- |
| snowflake.&#8203;data.&#8203;written_to_result | Snowflake bytes written to result  | By   | Number of bytes written to a result object.                                                                             | 1048576 |           |
| snowflake.&#8203;rows.&#8203;written_to_result | Snowflake rows written to result   | row  | Number of rows written to a result object. For CREATE TABLE AS SELECT (CTAS) and all DML operations, this result is 1;. | 1       |           |
| snowflake.&#8203;time.&#8203;compilation       | Snowflake query compilation time   | ms   | The total compilation time of the currently running query.                                                              | 5000    |           |
| snowflake.&#8203;time.&#8203;execution         | Snowflake query execution time     | ms   | Execution time (in milliseconds)                                                                                        | 100000  |           |
| snowflake.&#8203;time.&#8203;running           | Snowflake query running time       | ms   | The total running time of the currently running query.                                                                  | 120000  |           |
| snowflake.&#8203;time.&#8203;total_elapsed     | Snowflake query total elapsed time | ms   | Elapsed time (in milliseconds).                                                                                         | 120000  |           |

### DQL query examples for the `active_queries` plugin

Plot average execution time of currently running Snowflake queries per warehouse over time.

```dql
timeseries val = avg(snowflake.time.execution), by: { snowflake.warehouse.name, deployment.environment.name }
```

Compare average compilation, execution and total running time of active Snowflake queries per warehouse.

```dql
timeseries {
  execution = avg(snowflake.time.execution),
  running = avg(snowflake.time.running),
  compilation = avg(snowflake.time.compilation)
},
  by: { snowflake.warehouse.name, deployment.environment.name }
```

Plot the 90th percentile total elapsed time of active Snowflake queries broken down by warehouse and role.

```dql
timeseries p90 = percentile(snowflake.time.total_elapsed, 90),
  by: { snowflake.warehouse.name, snowflake.role.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent active_queries plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "active_queries"
| sort timestamp desc
| limit 100
```

Fetch the 50 most recent active queries that failed with an error.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "active_queries"
| filter snowflake.query.execution_status == "FAILED_WITH_ERROR"
| sort timestamp desc
| limit 50
```

Rank warehouses by the average running time of their currently active Snowflake queries.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "active_queries"
| filter isNotNull(snowflake.warehouse.name)
| summarize { count = count(), avg_running_ms = avg(toLong(snowflake.time.running)) }, by: { snowflake.warehouse.name }
| sort avg_running_ms desc
| limit 20
```

<a name="budgets_semantics_sec"></a>

## The `Budgets` plugin semantics

[Show plugin description](PLUGINS.md#budgets_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Budgets` plugin

| Identifier                               | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Example                             | Stability | Context Name       |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- | --------- | ------------------ |
| db.&#8203;namespace                      | The name of the database that was specified in the context of the query at compilation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | analytics_db                        |           | budgets, spendings |
| snowflake.&#8203;budget.&#8203;full_name | Fully<br>-qualified name of the budget (DATABASE.SCHEMA.NAME).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | ANALYTICS_DB.BUDGETS.MONTHLY_BUDGET |           | budgets, spendings |
| snowflake.&#8203;budget.&#8203;name      | Name of the budget.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | monthly_budget                      | stable    | budgets, spendings |
| snowflake.&#8203;schema.&#8203;name      | The name of the schema.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | public                              | stable    | budgets, spendings |
| snowflake.&#8203;service.&#8203;type     | Type of Snowflake service consuming credits. <br> Possible values: <ul><li> `AUTO_CLUSTERING` — Credits consumed by the background service that continuously re-clusters micro-partitions of tables with an active clustering key, <li> `CLOUD_SERVICES` — Cloud services layer credits for metadata operations, query parsing, and transaction management, <li> `HYBRID_TABLE_REQUESTS` — Credits consumed by Unistore hybrid-table (row-store + columnar) request processing, <li> `MATERIALIZED_VIEW` — Credits consumed by the background service that keeps materialized view results up to date as underlying table data changes, <li> `PIPE` — Credits consumed by Snowpipe for continuous micro-batch ingestion of staged files into Snowflake tables via serverless compute, <li> `QUERY_ACCELERATION` — Credits consumed when the Query Acceleration Service offloads eligible query portions to auto-provisioned serverless compute to reduce per-query latency, <li> `REPLICATION` — Credits consumed to replicate databases, schemas, or failover groups across regions or cloud providers for disaster recovery or data proximity, <li> `SEARCH_OPTIMIZATION` — Credits consumed to build and maintain the search access path that accelerates selective point-lookup and substring-search queries, <li> `SERVERLESS_ALERTS` — Credits consumed by Snowflake Alerts running on serverless compute to evaluate alert conditions and send notifications, <li> `SERVERLESS_TASK` — Credits consumed by tasks that run on Snowflake-managed serverless compute rather than a user-provisioned warehouse, <li> `SNOWPIPE_STREAMING` — Credits consumed by the Snowpipe Streaming SDK for low-latency row-level data ingestion without staging files, <li> `STORAGE` — Credits billed for bytes stored in Snowflake databases, internal stages, Time Travel history, and Fail-safe retention, <li> `TELEMETRY_DATA_INGEST` — Credits consumed for ingesting OpenTelemetry-compatible logs, traces, and metrics into a Snowflake event table, <li> `WAREHOUSE_METERING` — Virtual warehouse compute credits, <li> `WAREHOUSE_METERING_READER` — Virtual warehouse compute credits consumed by reader accounts accessing shared data</ul> Additional values may be present. | WAREHOUSE_METERING                  | stable    | spendings          |

### Attributes at the `Budgets` plugin

| Identifier                                            | Description                                                                                                             | Example                       | Stability | Context Name |
| ----------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ----------------------------- | --------- | ------------ |
| snowflake.&#8203;budget.&#8203;owner.&#8203;name      | The owner of the budget, typically the user or role responsible for managing the budget.                                | budget_admin                  | stable    | budgets      |
| snowflake.&#8203;budget.&#8203;owner.&#8203;role_type | The principal type of the budget owner: ROLE or APPLICATION.                                                            | ROLE                          |           | budgets      |
| snowflake.&#8203;budget.&#8203;resource               | The resources linked to the budget, such as databases, warehouses, or other Snowflake objects that the budget monitors. | [['DATABASE1', 'WAREHOUSE1']] | stable    | budgets      |

### Metrics at the `Budgets` plugin

| Identifier                            | Name                            | Unit   | Description                                                     | Example | Stability | Context Name |
| ------------------------------------- | ------------------------------- | ------ | --------------------------------------------------------------- | ------- | --------- | ------------ |
| snowflake.&#8203;credits.&#8203;limit | Snowflake budget spending limit | credit | The number of credits set as the spending limit for the budget. | 100     |           | budgets      |
| snowflake.&#8203;credits.&#8203;spent | Snowflake credits spent         | credit | Number of credits used.                                         | 75      |           | spendings    |

### Event timestamps at the `Budgets` plugin

| Identifier                                | Description                                                                                                                                                                                           | Example                     | Stability | Context Name |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------- | --------- | ------------ |
| snowflake.&#8203;budget.&#8203;created_on | The timestamp when the budget was created.                                                                                                                                                            | 1732981199999000000         | stable    | budgets      |
| snowflake.&#8203;event.&#8203;trigger     | Additionally to sending logs, each entry in `EVENT_TIMESTAMPS` is sent as event with key set to `snowflake.event.trigger`, value to key from `EVENT_TIMESTAMPS` and `timestamp` set to the key value. | snowflake.budget.created_on |           | budgets      |

### DQL query examples for the `budgets` plugin

Plot credits spent per Snowflake budget over time.

```dql
timeseries spent = sum(snowflake.credits.spent), by: { snowflake.budget.name, deployment.environment.name }
```

Plot the credit spending limit per Snowflake budget over time.

```dql
timeseries budget_limit = avg(snowflake.credits.limit), by: { snowflake.budget.name, deployment.environment.name }
```

Compare credits spent against the configured limit per Snowflake budget over time.

```dql
timeseries { spent = sum(snowflake.credits.spent), budget_limit = avg(snowflake.credits.limit) },
  by: { snowflake.budget.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent budgets plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "budgets"
| sort timestamp desc
| limit 100
```

Inspect the latest spend and limit readings for each Snowflake budget.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "budgets"
| filter isNotNull(snowflake.budget.name)
| fields timestamp, snowflake.budget.name, snowflake.credits.spent, snowflake.credits.limit
| sort timestamp desc
| limit 50
```

Rank Snowflake budgets by their most recent credits-spent reading.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "budgets"
| filter isNotNull(snowflake.budget.name)
| summarize { latest_spent = takeMax(toDouble(snowflake.credits.spent)) }, by: { snowflake.budget.name }
| sort latest_spent desc
```

Fetch the most recent Dynatrace Snowflake Observability Agent budgets lifecycle events from Grail.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "budgets"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent budgets lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "budgets"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

Fetch budget-creation lifecycle events reported by the budgets plugin.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "budgets"
| filter snowflake.event.type == "snowflake.budget.created_on"
| sort timestamp desc
| limit 25
```

<a name="cold_tables_semantics_sec"></a>

## The `Cold Tables` plugin semantics

[Show plugin description](PLUGINS.md#cold_tables_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Cold Tables` plugin

| Identifier                                | Description                                                                                                                                                                                                                                                                                          | Example                    | Stability | Context Name |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | --------- | ------------ |
| db.&#8203;collection.&#8203;name          | The table name.                                                                                                                                                                                                                                                                                      | orders                     | stable    | cold_tables  |
| db.&#8203;namespace                       | The name of the database containing the table.                                                                                                                                                                                                                                                       | analytics_db               | stable    | cold_tables  |
| snowflake.&#8203;schema.&#8203;name       | The name of the schema.                                                                                                                                                                                                                                                                              | public                     | stable    | cold_tables  |
| snowflake.&#8203;table.&#8203;cold_status | Table temperature classification based on access recency. <br> Possible values: <ul><li> `cold` — Table data has not been recently accessed (beyond the cold threshold), <li> `warm` — Table data has been recently accessed within the cold threshold period</ul> Additional values may be present. | cold                       | stable    | cold_tables  |
| snowflake.&#8203;table.&#8203;full_name   | Fully qualified name of the Snowflake table (database.schema.table).                                                                                                                                                                                                                                 | ANALYTICS_DB.PUBLIC.ORDERS | stable    | cold_tables  |

### Attributes at the `Cold Tables` plugin

| Identifier                                     | Description                                                           | Example              | Stability | Context Name |
| ---------------------------------------------- | --------------------------------------------------------------------- | -------------------- | --------- | ------------ |
| snowflake.&#8203;table.&#8203;last_accessed_at | ISO 8601 timestamp of the most recent query that accessed this table. | 2026-01-15T10:30:00Z |           | cold_tables  |

### Metrics at the `Cold Tables` plugin

| Identifier                                           | Name                                   | Unit  | Description                                                              | Example | Stability | Context Name |
| ---------------------------------------------------- | -------------------------------------- | ----- | ------------------------------------------------------------------------ | ------- | --------- | ------------ |
| snowflake.&#8203;table.&#8203;access.&#8203;count    | Snowflake table access count           | count | Total number of query accesses to this table within the lookback window. | 42      |           | cold_tables  |
| snowflake.&#8203;table.&#8203;days_since_last_access | Snowflake days since last table access | d     | Number of days since the table was last accessed by any query.           | 95      |           | cold_tables  |

### DQL query examples for the `cold_tables` plugin

Plot the average number of days since last access per Snowflake table over time.

```dql
timeseries val = avg(snowflake.table.days_since_last_access), by: { snowflake.table.full_name, deployment.environment.name }
```

Plot access counts per Snowflake table over time to spot rarely-used tables.

```dql
timeseries accesses = sum(snowflake.table.access.count), by: { snowflake.table.full_name, deployment.environment.name }
```

Compare idle days against access counts per Snowflake table to identify cold storage candidates.

```dql
timeseries { days_idle = avg(snowflake.table.days_since_last_access), accesses = sum(snowflake.table.access.count) },
  by: { snowflake.table.full_name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent cold_tables plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "cold_tables"
| sort timestamp desc
| limit 100
```

Fetch the 50 most recent tables classified as COLD by the cold_tables plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "cold_tables"
| filter snowflake.table.cold_status == "COLD"
| sort timestamp desc
| limit 50
```

Rank Snowflake tables by how long they have been idle.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "cold_tables"
| filter isNotNull(snowflake.table.full_name)
| summarize { idle_days = takeMax(toLong(snowflake.table.days_since_last_access)) }, by: { snowflake.table.full_name }
| sort idle_days desc
| limit 25
```

<a name="data_schemas_semantics_sec"></a>

## The `Data Schemas` plugin semantics

[Show plugin description](PLUGINS.md#data_schemas_info_sec)

All telemetry delivered by this plugin is reported as `dsoa.run.context == "data_schemas"`.

### Attributes at the `Data Schemas` plugin

| Identifier                                           | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Example                                                                                                                                                                                                                             | Stability    |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| db.&#8203;user                                       | The name of the database user associated with the operation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | SYSTEM                                                                                                                                                                                                                              | experimental |
| snowflake.&#8203;object.&#8203;ddl.&#8203;modified   | A JSON array that specifies the objects that were associated with a write operation in the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | { "DTAGENT_DB.APP.TMP_RECENT_QUERIES": { "objectColumns": "HISTOGRAM_METRICS, COUNTER_METRICS, START_TIME, STATUS_CODE, SESSION_ID, QUERY_ID, DIMENSIONS, END_TIME, NAME, ATTRIBUTES, PARENT_QUERY_ID", "objectDomain": "Table" } } |              |
| snowflake.&#8203;object.&#8203;ddl.&#8203;operation  | The SQL keyword that specifies the operation on the table, view, or column. <br> Possible values: <ul><li> `CREATE` — Creates a new database object; when used as CREATE OR REPLACE, atomically drops and recreates, <li> `ALTER` — Modifies the properties or definition of an existing database object without recreating it, <li> `DROP` — Removes a database object; for tables, data enters Fail-safe and can be recovered via UNDROP within the retention period, <li> `UNDROP` — Restores a previously dropped table, schema, or database from Fail-safe within the Time Travel retention window, <li> `REPLACE` — Equivalent to CREATE OR REPLACE; atomically drops and recreates the object, resetting its definition</ul> Additional values may be present. | REPLACE                                                                                                                                                                                                                             | stable       |
| snowflake.&#8203;object.&#8203;ddl.&#8203;properties | A JSON array that specifies the object or column properties when you create, modify, drop, or undrop the object or column. There are two types of properties: atomic and compound.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | {"creationMode": "CREATE", "columns": {"ADD": ["ATTRIBUTE","JOB_ID"]}}                                                                                                                                                              | stable       |
| snowflake.&#8203;object.&#8203;id                    | An identifier for the object, which is unique within a given account and domain.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 747545                                                                                                                                                                                                                              | stable       |
| snowflake.&#8203;object.&#8203;name                  | The fully qualified name of the object defined or modified by the DDL operation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | DTAGENT_DB.APP.TMP_RECENT_QUERIES                                                                                                                                                                                                   | stable       |
| snowflake.&#8203;object.&#8203;type                  | The domain of the object defined or modified by the DDL operation. <br> Possible values: <ul><li> `MASKING POLICY` — Column-level data masking policy that transforms sensitive column values at query time for unauthorized roles, <li> `ROW ACCESS POLICY` — Row-level security policy that filters rows returned by a query based on the querying role or user, <li> `TAG` — Schema-level metadata label that can be attached to Snowflake objects or columns for governance and classification</ul> Additional values may be present.                                                                                                                                                                                                                             | Table                                                                                                                                                                                                                               | stable       |
| snowflake.&#8203;query.&#8203;id                     | An internal, system<br>-generated identifier for the SQL statement.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 01b30d58-0604-6e1c-0040-e003029c1322                                                                                                                                                                                                | stable       |
| snowflake.&#8203;query.&#8203;parent_id              | The query ID of the parent job or NULL if the job does not have a parent.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 01b2fd01-0604-6864-0040-e003029abda2                                                                                                                                                                                                | stable       |
| snowflake.&#8203;query.&#8203;root_id                | The query ID of the top most job in the chain or NULL if the job does not have a parent.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 01b2fd00-0604-6864-0040-e003029abd82                                                                                                                                                                                                |              |

### DQL query examples for the `data_schemas` plugin

Fetch the 100 most recent Dynatrace Snowflake Observability Agent data_schemas plugin log entries (DDL change inventory) from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "data_schemas"
| sort timestamp desc
| limit 100
```

Fetch the 50 most recent DROP DDL operations reported by the data_schemas plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "data_schemas"
| filter snowflake.object.ddl.operation == "DROP"
| sort timestamp desc
| limit 50
```

Fetch the 50 most recent DDL changes affecting Snowflake tables.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "data_schemas"
| filter snowflake.object.type == "Table"
| sort timestamp desc
| limit 50
```

<a name="data_volume_semantics_sec"></a>

## The `Data Volume` plugin semantics

[Show plugin description](PLUGINS.md#data_volume_info_sec)

All telemetry delivered by this plugin is reported as `dsoa.run.context == "data_volume"`.

### Dimensions at the `Data Volume` plugin

| Identifier                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Example                        | Stability |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | --------- |
| db.&#8203;collection.&#8203;name   | The full name of the table, including the catalog, schema, and table name.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | analytics_db.public.sales_data |           |
| db.&#8203;namespace                | The name of the database that contains the table.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | analytics_db                   |           |
| snowflake.&#8203;table.&#8203;type | The type of the table. <br> Possible values: <ul><li> `BASE TABLE` — Full permanent table stored in Snowflake micro-partitions; supports all DML, Time Travel, and Fail-safe, <li> `TEMPORARY TABLE` — Temporary table (session-scoped), <li> `EXTERNAL TABLE` — Schema overlay over data files in an external cloud storage stage; data is never loaded into Snowflake and is read-only, <li> `VIEW` — Non-materialized virtual table defined by a stored query; the underlying SQL is re-executed on every access with no physical storage, <li> `MATERIALIZED VIEW` — Pre-computed query result stored as a physical table and transparently refreshed by Snowflake's background maintenance service; consumes MATERIALIZED_VIEW credits</ul> Additional values may be present. | BASE TABLE                     | stable    |

### Metrics at the `Data Volume` plugin

| Identifier                                                  | Name                             | Unit | Description                                                             | Example    | Stability |
| ----------------------------------------------------------- | -------------------------------- | ---- | ----------------------------------------------------------------------- | ---------- | --------- |
| snowflake.&#8203;data.&#8203;rows                           | Snowflake data row count         | row  | Number of rows in the Snowflake object.                                 | 1000000    |           |
| snowflake.&#8203;data.&#8203;size                           | Snowflake table size             | By   | Size in bytes of the Snowflake object.                                  | 1073741824 |           |
| snowflake.&#8203;table.&#8203;time_since.&#8203;last_ddl    | Snowflake time since last DDL    | min  | Time (in minutes) since last time given objects structure was altered.  | 2880       |           |
| snowflake.&#8203;table.&#8203;time_since.&#8203;last_update | Snowflake time since last update | min  | Time (in minutes) since last time content of given objects was updated. | 1440       |           |

### Event timestamps at the `Data Volume` plugin

| Identifier                            | Description                                                                                                                                                                                           | Example                | Stability |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- | --------- |
| snowflake.&#8203;event.&#8203;trigger | Additionally to sending logs, each entry in `EVENT_TIMESTAMPS` is sent as event with key set to `snowflake.event.trigger`, value to key from `EVENT_TIMESTAMPS` and `timestamp` set to the key value. | snowflake.table.update |           |
| snowflake.&#8203;table.&#8203;ddl     | The timestamp of the last DDL operation performed on the table or view, including CREATE, ALTER, DROP, or UNDROP.                                                                                     | 1730458800000000000    |           |
| snowflake.&#8203;table.&#8203;update  | The timestamp of the last time the object was altered by a DML, DDL, or background metadata operation.                                                                                                | 1731256700000000000    | stable    |

### DQL query examples for the `data_volume` plugin

Plot total storage size in bytes per table over time.

```dql
timeseries val = sum(snowflake.data.size), by: { db.collection.name, deployment.environment.name }
```

Plot total row count per Snowflake table over time.

```dql
timeseries rows = sum(snowflake.data.rows), by: { db.collection.name, deployment.environment.name }
```

Compare storage size and row count per Snowflake table over time.

```dql
timeseries { bytes = sum(snowflake.data.size), rows = sum(snowflake.data.rows) },
  by: { db.collection.name, deployment.environment.name }
```

Fetch recent Dynatrace Snowflake Observability Agent data_volume lifecycle events.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "data_volume"
| sort timestamp desc
| limit 20
```

Fetch the most recent Dynatrace Snowflake Observability Agent data_volume lifecycle events (table DDL and data-update anchors).

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "data_volume"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent data_volume lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "data_volume"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

<a name="dynamic_tables_semantics_sec"></a>

## The `Dynamic Tables` plugin semantics

[Show plugin description](PLUGINS.md#dynamic_tables_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Dynamic Tables` plugin

| Identifier                              | Description                                                          | Example                                         | Stability | Context Name                                                               |
| --------------------------------------- | -------------------------------------------------------------------- | ----------------------------------------------- | --------- | -------------------------------------------------------------------------- |
| db.&#8203;collection.&#8203;name        | Name of the dynamic table.                                           | EMPLOYEE_DET                                    |           | dynamic_tables, dynamic_table_refresh_history, dynamic_table_graph_history |
| db.&#8203;namespace                     | The name of the database in which the query was executed.            | DYNAMIC_TABLE_DB                                |           | dynamic_tables, dynamic_table_refresh_history, dynamic_table_graph_history |
| snowflake.&#8203;schema.&#8203;name     | The name of the schema.                                              | DYNAMIC_TABLE_SCH                               | stable    | dynamic_tables, dynamic_table_refresh_history, dynamic_table_graph_history |
| snowflake.&#8203;table.&#8203;full_name | Fully qualified name of the Snowflake table (database.schema.table). | DYNAMIC_TABLE_DB.DYNAMIC_TABLE_SCH.EMPLOYEE_DET | stable    | dynamic_tables, dynamic_table_refresh_history, dynamic_table_graph_history |

### Attributes at the `Dynamic Tables` plugin

| Identifier                                                                                  | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Example                                                                                                                                                          | Stability | Context Name                                               |
| ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- | ---------------------------------------------------------- |
| db.&#8203;query.&#8203;text                                                                 | The text of the query.                                                                                                                                                                                                                                                                                                                                                                                                                                          | SELECT A.EMP_ID,A.EMP_NAME,A.EMP_ADDRESS, B.SKILL_ID,B.SKILL_NAME,B.SKILL_LEVEL FROM EMPLOYEE A, EMPLOYEE_SKILL B WHERE A.EMP_ID=B.EMP_ID ORDER BY B.SKILL_ID ;  |           | dynamic_table_graph_history                                |
| snowflake.&#8203;query.&#8203;id                                                            | If present, this represents the query ID of the refresh job that produced the results for the dynamic table.                                                                                                                                                                                                                                                                                                                                                    | 01b899f1-0712-45a6-0040-e00303977b8e                                                                                                                             | stable    | dynamic_tables, dynamic_table_refresh_history              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;graph.&#8203;alter_trigger                     | Describes why a new entry is created in the DYNAMIC_TABLE_GRAPH_HISTORY function.                                                                                                                                                                                                                                                                                                                                                                               | [['NONE'], ['CREATE_DYNAMIC_TABLE'], ['ALTER_TARGET_LAG'], ['SUSPEND'], ['RESUME'], ['REPLICATION_REFRESH'], ['ALTER_WAREHOUSE']]                                |           | dynamic_table_graph_history                                |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;graph.&#8203;inputs                            | Each OBJECT represents a table, view, or dynamic table that serves as the input to this dynamic table.                                                                                                                                                                                                                                                                                                                                                          | [['{"kind": "TABLE", "name": "DYNAMIC_TABLE_DB.DYNAMIC_TABLE_SCH.EMPLOYEE"}', '{"kind": "TABLE", "name": "DYNAMIC_TABLE_DB.DYNAMIC_TABLE_SCH.EMPLOYEE_SKILL"}']] |           | dynamic_table_graph_history                                |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;graph.&#8203;valid_from                        | Encodes the VALID_FROM timestamp of the DYNAMIC_TABLE_GRAPH_HISTORY table function when the refresh occurred.                                                                                                                                                                                                                                                                                                                                                   | 1732135627448000000                                                                                                                                              |           | dynamic_table_refresh_history, dynamic_table_graph_history |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;graph.&#8203;valid_to                          | If present, the description of the dynamic table is valid up to this time. If null, the description is still accurate.                                                                                                                                                                                                                                                                                                                                          | 1733011200000000000                                                                                                                                              |           | dynamic_table_graph_history                                |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;lag.&#8203;target.&#8203;type                  | The type of target lag.                                                                                                                                                                                                                                                                                                                                                                                                                                         | USER_DEFINED                                                                                                                                                     |           | dynamic_tables, dynamic_table_graph_history                |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;latest.&#8203;code                             | Code representing the current state of the refresh. If the LAST_COMPLETED_REFRESH_STATE is FAILED, this column shows the error code associated with the failure.                                                                                                                                                                                                                                                                                                | SUCCESS                                                                                                                                                          |           | dynamic_tables                                             |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;latest.&#8203;data_timestamp                   | Data timestamp of the last successful refresh.                                                                                                                                                                                                                                                                                                                                                                                                                  | 2024-11-22 12:55:29.695 Z                                                                                                                                        |           | dynamic_tables                                             |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;latest.&#8203;dependency.&#8203;data_timestamp | Data timestamp of the latest dependency to become available.                                                                                                                                                                                                                                                                                                                                                                                                    | 2024-11-25 06:09:53.695 Z                                                                                                                                        |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;latest.&#8203;dependency.&#8203;name           | Qualified name of the latest dependency to become available.                                                                                                                                                                                                                                                                                                                                                                                                    | DYNAMIC_TABLE_DB.DYNAMIC_TABLE_SCH.EMPLOYEE                                                                                                                      |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;latest.&#8203;message                          | Description of the current state of the refresh. If the LAST_COMPLETED_REFRESH_STATE is FAILED, this column shows the error message associated with the failure.                                                                                                                                                                                                                                                                                                | Refresh completed successfully                                                                                                                                   |           | dynamic_tables                                             |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;latest.&#8203;state                            | Status of the last terminated refresh for the dynamic table. <br> Possible values: <ul><li> `SUCCEEDED` — Refresh completed successfully, <li> `FAILED` — Refresh failed during execution, <li> `UPSTREAM_FAILED` — Refresh not performed due to an upstream failed refresh, <li> `CANCELLED` — Refresh was canceled before execution, <li> `SUSPENDED` — Dynamic table scheduling is suspended</ul> Additional values may be present.                          | SUCCEEDED                                                                                                                                                        |           | dynamic_tables                                             |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;action                          | Describes the type of refresh action performed. <br> Possible values: <ul><li> `NO_DATA` — No new data in base tables, <li> `REINITIALIZE` — Base table changed or source table of cloned dynamic table was refreshed, <li> `FULL` — Full refresh performed, <li> `INCREMENTAL` — Normal incremental refresh</ul> Additional values may be present.                                                                                                             | NO_DATA                                                                                                                                                          | stable    | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;code                            | Code representing the current state of the refresh.                                                                                                                                                                                                                                                                                                                                                                                                             | SUCCESS                                                                                                                                                          | stable    | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;completion_target               | Time by which this refresh should complete to keep lag under the TARGET_LAG parameter for the dynamic table.                                                                                                                                                                                                                                                                                                                                                    | 1732515005695000000                                                                                                                                              |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;data_timestamp                  | Transactional timestamp when the refresh was evaluated.                                                                                                                                                                                                                                                                                                                                                                                                         | 1732514993695000000                                                                                                                                              |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;end                             | Time when the refresh completed.                                                                                                                                                                                                                                                                                                                                                                                                                                | 1732514995308000000                                                                                                                                              |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;message                         | Description of the current state of the refresh.                                                                                                                                                                                                                                                                                                                                                                                                                | Refresh completed successfully                                                                                                                                   | stable    | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;start                           | Time when the refresh job started.                                                                                                                                                                                                                                                                                                                                                                                                                              | 1732514994978000000                                                                                                                                              |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;state                           | Status of the refresh for the dynamic table. <br> Possible values: <ul><li> `SCHEDULED` — Refresh scheduled but not yet executed, <li> `EXECUTING` — Refresh in progress, <li> `SUCCEEDED` — Refresh completed successfully, <li> `FAILED` — Refresh failed during execution, <li> `CANCELLED` — Refresh was canceled before execution, <li> `UPSTREAM_FAILED` — Refresh not performed due to an upstream failed refresh</ul> Additional values may be present. | SUCCEEDED                                                                                                                                                        | stable    | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;refresh.&#8203;trigger                         | Describes the trigger for the refresh. <br> Possible values: <ul><li> `SCHEDULED` — Normal background refresh to meet target lag or downstream target lag, <li> `MANUAL` — User or task triggered refresh via ALTER DYNAMIC TABLE REFRESH, <li> `CREATION` — Refresh performed during creation DDL statement</ul> Additional values may be present.                                                                                                             | SCHEDULED                                                                                                                                                        | stable    | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;scheduling.&#8203;reason.&#8203;code           | Optional reason code if the state is not ACTIVE.                                                                                                                                                                                                                                                                                                                                                                                                                | MAINTENANCE                                                                                                                                                      |           | dynamic_tables, dynamic_table_graph_history                |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;scheduling.&#8203;reason.&#8203;message        | Text description of the reason the dynamic table is not active. Only applies if the state is not active.                                                                                                                                                                                                                                                                                                                                                        | Scheduled maintenance                                                                                                                                            |           | dynamic_tables, dynamic_table_graph_history                |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;scheduling.&#8203;state                        | Scheduling state of the dynamic table.                                                                                                                                                                                                                                                                                                                                                                                                                          | ACTIVE                                                                                                                                                           | stable    | dynamic_tables, dynamic_table_graph_history                |

### Metrics at the `Dynamic Tables` plugin

| Identifier                                                                         | Name                                            | Unit      | Description                                                                                                                                   | Example | Stability | Context Name                                               |
| ---------------------------------------------------------------------------------- | ----------------------------------------------- | --------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --------- | ---------------------------------------------------------- |
| snowflake.&#8203;partitions.&#8203;added                                           | Snowflake partitions added                      | partition | The number of partitions added during the refresh.                                                                                            | 5       |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;partitions.&#8203;removed                                         | Snowflake partitions removed                    | partition | The number of partitions removed during the refresh.                                                                                          | 3       |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;rows.&#8203;copied                                                | Snowflake rows copied                           | row       | The number of rows copied during the refresh.                                                                                                 | 75      |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;rows.&#8203;deleted                                               | Snowflake rows deleted                          | row       | The number of rows deleted during the refresh.                                                                                                | 50      |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;rows.&#8203;inserted                                              | Snowflake rows inserted                         | row       | The number of rows inserted during the refresh.                                                                                               | 100     |           | dynamic_table_refresh_history                              |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;lag.&#8203;max                        | Snowflake dynamic table maximum lag             | s         | The maximum lag time in seconds of refreshes for this dynamic table.                                                                          | 83      |           | dynamic_tables                                             |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;lag.&#8203;mean                       | Snowflake dynamic table mean lag                | s         | The mean lag time (in seconds) of refreshes for this dynamic table.                                                                           | 26      |           | dynamic_tables                                             |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;lag.&#8203;target.&#8203;time_above   | Snowflake dynamic table time above target lag   | s         | The time in seconds when the actual lag was more than the defined target lag.                                                                 | 151     |           | dynamic_tables                                             |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;lag.&#8203;target.&#8203;value        | Snowflake dynamic table target lag              | s         | The time in seconds in the retention period or since the last configuration change, when the actual lag was more than the defined target lag. | 60      |           | dynamic_table_refresh_history, dynamic_table_graph_history |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;lag.&#8203;target.&#8203;within_ratio | Snowflake dynamic table within-target lag ratio | ratio     | The ratio of time in the retention period or since the last configuration change, when actual lag is within the target lag.                   | 0.999   |           | dynamic_tables                                             |

### Event timestamps at the `Dynamic Tables` plugin

| Identifier                                                                  | Description                                                                                                                                                                                           | Example                                       | Stability | Context Name                                               |
| --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | --------- | ---------------------------------------------------------- |
| snowflake.&#8203;event.&#8203;trigger                                       | Additionally to sending logs, each entry in `EVENT_TIMESTAMPS` is sent as event with key set to `snowflake.event.trigger`, value to key from `EVENT_TIMESTAMPS` and `timestamp` set to the key value. | snowflake.table.dynamic.scheduling.resumed_on |           | dynamic_table_refresh_history, dynamic_table_graph_history |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;graph.&#8203;valid_from        | The timestamp after which the description of the dynamic table is valid.                                                                                                                              | 1732135627448000000                           |           | dynamic_table_refresh_history, dynamic_table_graph_history |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;scheduling.&#8203;resumed_on   | The timestamp when the dynamic table was last resumed, if ACTIVE.                                                                                                                                     | 2024-11-25 08:09:53.695 Z                     | stable    | dynamic_table_graph_history                                |
| snowflake.&#8203;table.&#8203;dynamic.&#8203;scheduling.&#8203;suspended_on | The timestamp when the dynamic table was suspended.                                                                                                                                                   | 2024-11-25 06:09:53.695 Z                     |           | dynamic_table_graph_history                                |

### DQL query examples for the `dynamic_tables` plugin

Plot the mean refresh lag per dynamic table over time.

```dql
timeseries val = avg(snowflake.table.dynamic.lag.mean), by: { db.collection.name, deployment.environment.name }
```

Compare mean and maximum refresh lag per dynamic table over time.

```dql
timeseries { lag_mean = avg(snowflake.table.dynamic.lag.mean), lag_max = max(snowflake.table.dynamic.lag.max) },
  by: { db.collection.name, deployment.environment.name }
```

Plot rows inserted, deleted and copied per dynamic table refresh over time.

```dql
timeseries {
  inserted = sum(snowflake.rows.inserted),
  deleted = sum(snowflake.rows.deleted),
  copied = sum(snowflake.rows.copied)
},
  by: { db.collection.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent dynamic_tables plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "dynamic_tables"
| sort timestamp desc
| limit 100
```

Fetch dynamic table refreshes that missed their target lag (within-ratio below 1.0).

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "dynamic_tables"
| filter toDouble(snowflake.table.dynamic.lag.target.within_ratio) < 1.0
| sort timestamp desc
| limit 50
```

Rank dynamic tables by their maximum observed refresh lag.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "dynamic_tables"
| filter isNotNull(snowflake.table.full_name)
| summarize { max_lag = takeMax(toLong(snowflake.table.dynamic.lag.max)) }, by: { snowflake.table.full_name }
| sort max_lag desc
| limit 25
```

Fetch the most recent Dynatrace Snowflake Observability Agent dynamic_tables lifecycle events (scheduling suspend/resume, graph version).

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "dynamic_tables"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent dynamic_tables lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "dynamic_tables"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

Fetch scheduling-suspended lifecycle events for Snowflake dynamic tables.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "dynamic_tables"
| filter snowflake.event.type == "snowflake.table.dynamic.scheduling.suspended_on"
| sort timestamp desc
| limit 25
```

<a name="event_log_semantics_sec"></a>

## The `Event Log` plugin semantics

[Show plugin description](PLUGINS.md#event_log_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Event Log` plugin

| Identifier                             | Description                                                                             | Example                              | Stability | Context Name                       |
| -------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------------------ | --------- | ---------------------------------- |
| db.&#8203;namespace                    | The name of the database that was specified in the context of the query at compilation. | PROD_DB                              |           | event_log_metrics, event_log_spans |
| snowflake.&#8203;query.&#8203;id       | The unique identifier for the SQL query.                                                | b1bbaa7f-8144-4e50-947a-b7e9bf7d62d5 | stable    | event_log_metrics, event_log_spans |
| snowflake.&#8203;role.&#8203;name      | The name of the Snowflake role associated with the operation.                           | SYSADMIN                             | stable    | event_log_metrics, event_log_spans |
| snowflake.&#8203;schema.&#8203;name    | The name of the schema.                                                                 | public                               | stable    | event_log_metrics, event_log_spans |
| snowflake.&#8203;warehouse.&#8203;name | The name of the Snowflake warehouse.                                                    | COMPUTE_WH                           | stable    | event_log_metrics, event_log_spans |

### Metrics at the `Event Log` plugin

| Identifier                            | Name                    | Unit | Description                                       | Example  | Stability | Context Name      |
| ------------------------------------- | ----------------------- | ---- | ------------------------------------------------- | -------- | --------- | ----------------- |
| process.&#8203;cpu.&#8203;utilization | Process CPU utilization | %    | The percentage of CPU utilization by the process. | 0.015    |           | event_log_metrics |
| process.&#8203;memory.&#8203;usage    | Process memory usage    | By   | The total memory usage by the process in bytes.   | 34844672 |           | event_log_metrics |

### DQL query examples for the `event_log` plugin

Plot average process memory usage captured from the Snowflake event table over time.

```dql
timeseries mem = avg(process.memory.usage), by: { snowflake.warehouse.name, deployment.environment.name }
```

Plot average process CPU utilization captured from the Snowflake event table over time.

```dql
timeseries cpu = avg(process.cpu.utilization), by: { snowflake.warehouse.name, deployment.environment.name }
```

Compare process memory usage and CPU utilization per warehouse from the Snowflake event table.

```dql
timeseries { mem = avg(process.memory.usage), cpu = avg(process.cpu.utilization) },
  by: { snowflake.warehouse.name, deployment.environment.name }
```

Fetch the 50 most recent Dynatrace Snowflake Observability Agent event_log spans (traced records from the Snowflake event table).

```dql
fetch spans
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "event_log"
| sort timestamp desc
| limit 50
```

Inspect event_log spans correlated to a Snowflake query, including warehouse and role context.

```dql
fetch spans
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "event_log"
| filter isNotNull(snowflake.query.id)
| fields timestamp, snowflake.query.id, snowflake.warehouse.name, snowflake.role.name
| sort timestamp desc
| limit 50
```

Count event_log spans grouped by warehouse.

```dql
fetch spans
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "event_log"
| filter isNotNull(snowflake.warehouse.name)
| summarize { spans = count() }, by: { snowflake.warehouse.name }
| sort spans desc
```

<a name="event_usage_semantics_sec"></a>

## The `Event Usage` plugin semantics

[Show plugin description](PLUGINS.md#event_usage_info_sec)

All telemetry delivered by this plugin is reported as `dsoa.run.context == "event_usage"`.

### Metrics at the `Event Usage` plugin

| Identifier                            | Name                    | Unit   | Description                                                                                               | Example  | Stability |
| ------------------------------------- | ----------------------- | ------ | --------------------------------------------------------------------------------------------------------- | -------- | --------- |
| snowflake.&#8203;credits.&#8203;used  | Snowflake credits used  | credit | Number of credits billed for loading data into the event table during the START_TIME and END_TIME window. | 15       |           |
| snowflake.&#8203;data.&#8203;ingested | Snowflake data ingested | By     | Number of bytes of data loaded during the START_TIME and END_TIME window.                                 | 10485760 |           |

### DQL query examples for the `event_usage` plugin

Plot credits billed for loading data into the event table over time.

```dql
timeseries val = sum(snowflake.credits.used), by: { deployment.environment.name }
```

Plot bytes of data loaded into the event table over time.

```dql
timeseries val = sum(snowflake.data.ingested), by: { deployment.environment.name }
```

Report total daily bytes ingested into the event table per Snowflake account.

```dql
timeseries ingested = sum(snowflake.data.ingested), interval: 1d, by: { deployment.environment.name }
| fieldsAdd total_ingested = arraySum(ingested)
```

<a name="heartbeat_semantics_sec"></a>

## The `Heartbeat` plugin semantics

[Show plugin description](PLUGINS.md#heartbeat_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Heartbeat` plugin

| Identifier                          | Description                                                                                                     | Example              | Stability | Context Name                 |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------- | -------------------- | --------- | ---------------------------- |
| db.&#8203;namespace                 | The database of the Dynatrace Snowflake Observability Agent instance the task belongs to.                       | DTAGENT_DB           |           | heartbeat, heartbeat_exports |
| dsoa.&#8203;export.&#8203;plugin    | The Dynatrace Snowflake Observability Agent plugin whose exported records are counted.                          | query_history        | stable    | heartbeat_exports            |
| dsoa.&#8203;export.&#8203;signal    | The kind of telemetry the exported records belong to: logs, spans, metrics, events, davis_events or biz_events. | logs                 | stable    | heartbeat_exports            |
| dsoa.&#8203;heartbeat.&#8203;plugin | The Dynatrace Snowflake Observability Agent plugin the task belongs to.                                         | budgets              | stable    | heartbeat                    |
| dsoa.&#8203;heartbeat.&#8203;task   | The name of the Dynatrace Snowflake Observability Agent task.                                                   | TASK_DTAGENT_BUDGETS | stable    | heartbeat                    |

### Attributes at the `Heartbeat` plugin

| Identifier                                                | Description                                                                                                                                                                  | Example                              | Stability | Context Name      |
| --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | --------- | ----------------- |
| dsoa.&#8203;heartbeat.&#8203;actual_schedule              | The schedule of the task as deployed in Snowflake.                                                                                                                           | `USING CRON 0 6 * * * UTC`           | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;actual_state                 | The state of the task in Snowflake: started, suspended, or missing when the task is not deployed.                                                                            | started                              | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;configured_enabled           | Whether the plugin owning the task is enabled in the configuration.                                                                                                          | True                                 | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;configured_schedule          | The task schedule set in the configuration.                                                                                                                                  | `USING CRON 0 6 * * * UTC`           | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;export.&#8203;reported_from  | The time of the oldest export statistics included in the report. It is older than the previous heartbeat when that heartbeat did not run or could not deliver its telemetry. | 2026-11-23T06:00:00.123456789+00:00  | stable    | heartbeat_exports |
| dsoa.&#8203;heartbeat.&#8203;export.&#8203;reported_until | The time up to which export statistics are included in the report.                                                                                                           | 2026-11-24T05:59:00.000000000+00:00  | stable    | heartbeat_exports |
| dsoa.&#8203;heartbeat.&#8203;export.&#8203;run_ids        | Ids of the agent runs whose export statistics are included in the report; exactly these rows are marked as reported.                                                         | ['3f1c9a0e5b7d4c2e8a6f1d0b9c8e7a65'] | stable    | heartbeat_exports |
| dsoa.&#8203;heartbeat.&#8203;has_schedule_drift           | Whether the deployed task schedule differs from the configured one.                                                                                                          | False                                | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;is_missing                   | Whether the task is enabled in the configuration but not deployed in Snowflake.                                                                                              | False                                | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;is_suspended                 | Whether the task is enabled in the configuration but suspended in Snowflake.                                                                                                 | False                                | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;is_unexpected                | Whether the task is started in Snowflake although it is disabled in the configuration.                                                                                       | False                                | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;schedule_supported           | Whether the expected number of runs could be calculated; false for schedules depending on other tasks or unparsable schedules.                                               | True                                 | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;window_hours                 | The length of the window, in hours, over which expected and actual runs are compared.                                                                                        | 24                                   | stable    | heartbeat         |

### Metrics at the `Heartbeat` plugin

| Identifier                                           | Name                               | Unit  | Description                                                                                                                                                                                                                                  | Example | Stability | Context Name      |
| ---------------------------------------------------- | ---------------------------------- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --------- | ----------------- |
| dsoa.&#8203;heartbeat.&#8203;expected_runs           | Heartbeat expected runs            | count | The number of task runs implied by the schedule within the window.                                                                                                                                                                           | 1       | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;export.&#8203;attempted | Heartbeat export attempted records | count | The number of records of the signal that the plugin handed over for sending to Dynatrace in the reported interval. Each record is counted once, no matter how many times its sending was retried.                                            | 1200    | stable    | heartbeat_exports |
| dsoa.&#8203;heartbeat.&#8203;export.&#8203;delivered | Heartbeat export delivered records | count | The number of records of the signal that Dynatrace accepted in the reported interval. Records rejected by Dynatrace, also in partially successful requests, are not counted. Divide by dsoa.heartbeat.export.attempted for the success rate. | 1198    | stable    | heartbeat_exports |
| dsoa.&#8203;heartbeat.&#8203;runs.&#8203;cancelled   | Heartbeat cancelled runs           | count | The number of task runs that were cancelled within the window.                                                                                                                                                                               | 0       | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;runs.&#8203;executing   | Heartbeat in-flight runs           | count | The number of task runs scheduled or still executing when the heartbeat was taken. Their outcome is not known yet, so they are not counted as succeeded.                                                                                     | 1       | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;runs.&#8203;failed      | Heartbeat failed runs              | count | The number of task runs that failed within the window.                                                                                                                                                                                       | 0       | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;runs.&#8203;skipped     | Heartbeat skipped runs             | count | The number of task runs that were skipped within the window.                                                                                                                                                                                 | 0       | stable    | heartbeat         |
| dsoa.&#8203;heartbeat.&#8203;runs.&#8203;succeeded   | Heartbeat succeeded runs           | count | The number of task runs that succeeded within the window.                                                                                                                                                                                    | 1       | stable    | heartbeat         |

### DQL query examples for the `heartbeat` plugin

Fetch the 100 most recent Dynatrace Snowflake Observability Agent heartbeat log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "heartbeat"
| sort timestamp desc
| limit 100
```

Fetch agent tasks that are missing, unexpected, suspended or have a schedule differing from the configuration.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "heartbeat"
| filter dsoa.heartbeat.is_missing == true
    or dsoa.heartbeat.is_unexpected == true
    or dsoa.heartbeat.is_suspended == true
    or dsoa.heartbeat.has_schedule_drift == true
| fields timestamp, dsoa.heartbeat.task, dsoa.heartbeat.actual_state,
    dsoa.heartbeat.configured_schedule, dsoa.heartbeat.actual_schedule
| sort timestamp desc
| limit 50
```

Compare expected and succeeded agent task runs per task over time.

```dql
timeseries {
  expected = sum(dsoa.heartbeat.expected_runs),
  succeeded = sum(dsoa.heartbeat.runs.succeeded)
},
  by: { dsoa.heartbeat.task, deployment.environment.name }
```

Plot failed agent task runs per task over time.

```dql
timeseries failed = sum(dsoa.heartbeat.runs.failed), by: { dsoa.heartbeat.task, deployment.environment.name }
```

Summarize succeeded versus expected runs of enabled agent tasks per task.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "heartbeat"
| filter dsoa.heartbeat.configured_enabled == true
| summarize runs = sum(dsoa.heartbeat.runs.succeeded),
    expected = sum(dsoa.heartbeat.expected_runs),
    by: { dsoa.heartbeat.task, deployment.environment.name }
```

Plot skipped and cancelled agent task runs per task over time.

```dql
timeseries {
  skipped = sum(dsoa.heartbeat.runs.skipped),
  cancelled = sum(dsoa.heartbeat.runs.cancelled)
},
  by: { dsoa.heartbeat.task, deployment.environment.name }
```

Export success rate (delivered / attempted records) per plugin and signal as reported by the Dynatrace Snowflake Observability Agent
heartbeat.

```dql
timeseries {
    attempted = sum(dsoa.heartbeat.export.attempted),
    delivered = sum(dsoa.heartbeat.export.delivered)
  },
  by: { dsoa.export.plugin, dsoa.export.signal, deployment.environment.name }
| fieldsAdd success_rate_pct = 100 * delivered[] / attempted[]
```

<a name="login_history_semantics_sec"></a>

## The `Login History` plugin semantics

[Show plugin description](PLUGINS.md#login_history_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Login History` plugin

| Identifier         | Description                                                                                                                                                                                                                                                                                                                                         | Example     | Stability    | Context Name            |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- | ------------ | ----------------------- |
| client.&#8203;ip   | The IP address of the client that initiated the event.                                                                                                                                                                                                                                                                                              | 192.168.1.1 |              | login_history           |
| client.&#8203;type | The type of client used to connect to Snowflake, such as JDBC_DRIVER or ODBC_DRIVER.                                                                                                                                                                                                                                                                | JDBC_DRIVER | stable       | login_history           |
| db.&#8203;user     | The name of the database user associated with the operation.                                                                                                                                                                                                                                                                                        | john_doe    | experimental | login_history, sessions |
| event.&#8203;name  | The type of event that occurred. <br> Possible values: <ul><li> `LOGIN` — User authentication event; recorded when a session is established after a successful or failed login attempt, <li> `LOGOUT` — Session termination event; recorded when a user or service explicitly closes their Snowflake session</ul> Additional values may be present. | LOGIN       |              | login_history           |

### Attributes at the `Login History` plugin

| Identifier                                    | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Example                                                    | Stability    | Context Name            |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------ | ----------------------- |
| authentication.&#8203;factor.&#8203;first     | The first factor used for authentication, typically a password. <br> Possible values: <ul><li> `ID_TOKEN` — Authenticated using a Snowflake ID token, <li> `OAUTH_ACCESS_TOKEN` — Authenticated using an OAuth access token, <li> `PASSWORD` — Authenticated using a username/password combination, <li> `PROGRAMMATIC_ACCESS_TOKEN` — Authenticated using a programmatic access token (PAT), <li> `SAML2_ASSERTION` — Authenticated using a SAML2 assertion (federated SSO)</ul> Additional values may be present. | PASSWORD                                                   | stable       | login_history           |
| authentication.&#8203;factor.&#8203;second    | The second factor used for authentication, such as an MFA token. Omitted when only a single factor was used. <br> Possible values: <ul><li> `TOTP` — Time-based one-time password (MFA token)</ul> Additional values may be present.                                                                                                                                                                                                                                                                                | TOTP                                                       | stable       | login_history           |
| authentication.&#8203;type                    | The type of authentication used for the session.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | PASSWORD                                                   |              | sessions                |
| client.&#8203;application.&#8203;id           | The ID of the client application used for the session.                                                                                                                                                                                                                                                                                                                                                                                                                                                              | SnowflakeJDBCDriver                                        | stable       | sessions                |
| client.&#8203;application.&#8203;version      | The version of the client application used for the session.                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 1.0.0                                                      |              | sessions                |
| client.&#8203;build_id                        | The build ID of the client application.                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | build123                                                   |              | sessions                |
| client.&#8203;environment                     | The environment of the client application.                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | PRODUCTION                                                 | stable       | sessions                |
| client.&#8203;version                         | The version of the client software used to connect to Snowflake.                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 1.0.0                                                      |              | login_history, sessions |
| db.&#8203;snowflake.&#8203;connection         | The name of the connection used by the client, or NULL if the client is not using a connection URL.                                                                                                                                                                                                                                                                                                                                                                                                                 | connection_1                                               |              | login_history           |
| event.&#8203;description                      | Human<br>-readable description of the login event, providing additional context about the outcome.                                                                                                                                                                                                                                                                                                                                                                                                                  | Failed login attempt for user JOHN.DOE from 192.168.1.100. |              | login_history           |
| event.&#8203;id                               | A unique identifier for the login attempt or the login event associated with the session.                                                                                                                                                                                                                                                                                                                                                                                                                           | 13825839647097210                                          |              | login_history, sessions |
| event.&#8203;related_id                       | An identifier for a related event, if applicable.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 987654321                                                  | experimental | login_history           |
| snowflake.&#8203;error.&#8203;code            | The error code returned by the operation, if any.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 390100                                                     |              | login_history           |
| snowflake.&#8203;session.&#8203;closed_reason | The reason the session was closed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | USER_LOGOUT                                                |              | sessions                |
| snowflake.&#8203;session.&#8203;id            | The unique identifier for the session.                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1234567890                                                 | experimental | sessions                |
| snowflake.&#8203;session.&#8203;start         | The start time of the session.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1633046400000000000                                        |              | sessions                |
| snowflake.&#8203;status.&#8203;code           | The status of the login attempt, indicating success (OK) or failure (ERROR). <br> Possible values: <ul><li> `OK` — The operation completed successfully, <li> `ERROR` — The operation failed</ul>                                                                                                                                                                                                                                                                                                                   | OK                                                         |              | login_history           |
| snowflake.&#8203;status.&#8203;message        | A human<br>-readable message providing additional detail about the operation status.                                                                                                                                                                                                                                                                                                                                                                                                                                | Login successful                                           |              | login_history           |

### Metrics at the `Login History` plugin

| Identifier                                               | Name                                   | Unit  | Description                                                                                  | Example | Stability | Context Name |
| -------------------------------------------------------- | -------------------------------------- | ----- | -------------------------------------------------------------------------------------------- | ------- | --------- | ------------ |
| snowflake.&#8203;login.&#8203;attempts.&#8203;failed     | Failed login attempts to Snowflake     | count | Number of failed Snowflake login attempts within the collection window.                      | 42      |           | openpipeline |
| snowflake.&#8203;login.&#8203;attempts.&#8203;successful | Successful login attempts to Snowflake | count | Number of successful Snowflake login attempts within the collection window.                  | 1234    |           | openpipeline |
| snowflake.&#8203;login.&#8203;attempts.&#8203;total      | All login attempts to Snowflake        | count | Total number of Snowflake login attempts (failed + successful) within the collection window. | 1276    |           | openpipeline |

### DQL query examples for the `login_history` plugin

Plot failed Snowflake login attempts per user over time.

```dql
timeseries failed = sum(snowflake.login.attempts.failed), by: { db.user, deployment.environment.name }
```

Plot total Snowflake login attempts broken down by client type over time.

```dql
timeseries total = sum(snowflake.login.attempts.total), by: { client.type, deployment.environment.name }
```

Compare failed and successful Snowflake login attempts per user over time.

```dql
timeseries { failed = sum(snowflake.login.attempts.failed), successful = sum(snowflake.login.attempts.successful) },
  by: { db.user, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent login_history plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "login_history"
| sort timestamp desc
| limit 100
```

Fetch failed Snowflake logins with their authentication type and error details.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "login_history"
| filter isNotNull(snowflake.error.code)
| fields timestamp, db.user, authentication.type, snowflake.error.code, snowflake.status.message
| sort timestamp desc
| limit 50
```

Rank source IP and user combinations by Snowflake login attempt volume.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "login_history"
| filter isNotNull(client.ip)
| summarize { attempts = count() }, by: { client.ip, db.user }
| sort attempts desc
| limit 25
```

<a name="metering_semantics_sec"></a>

## The `Metering` plugin semantics

[Show plugin description](PLUGINS.md#metering_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Metering` plugin

| Identifier                           | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Example         | Stability | Context Name |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | --------- | ------------ |
| snowflake.&#8203;service.&#8203;name | Name of the Snowflake service entity that consumed credits.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | MY_PIPE         | stable    | metering     |
| snowflake.&#8203;service.&#8203;type | Type of Snowflake service consuming credits. <br> Possible values: <ul><li> `AUTO_CLUSTERING` — Credits consumed by the background service that continuously re-clusters micro-partitions of tables with an active clustering key, <li> `CLOUD_SERVICES` — Cloud services layer credits for metadata operations, query parsing, and transaction management, <li> `HYBRID_TABLE_REQUESTS` — Credits consumed by Unistore hybrid-table (row-store + columnar) request processing, <li> `MATERIALIZED_VIEW` — Credits consumed by the background service that keeps materialized view results up to date as underlying table data changes, <li> `PIPE` — Credits consumed by Snowpipe for continuous micro-batch ingestion of staged files into Snowflake tables via serverless compute, <li> `QUERY_ACCELERATION` — Credits consumed when the Query Acceleration Service offloads eligible query portions to auto-provisioned serverless compute to reduce per-query latency, <li> `REPLICATION` — Credits consumed to replicate databases, schemas, or failover groups across regions or cloud providers for disaster recovery or data proximity, <li> `SEARCH_OPTIMIZATION` — Credits consumed to build and maintain the search access path that accelerates selective point-lookup and substring-search queries, <li> `SERVERLESS_ALERTS` — Credits consumed by Snowflake Alerts running on serverless compute to evaluate alert conditions and send notifications, <li> `SERVERLESS_TASK` — Credits consumed by tasks that run on Snowflake-managed serverless compute rather than a user-provisioned warehouse, <li> `SNOWPIPE_STREAMING` — Credits consumed by the Snowpipe Streaming SDK for low-latency row-level data ingestion without staging files, <li> `STORAGE` — Credits billed for bytes stored in Snowflake databases, internal stages, Time Travel history, and Fail-safe retention, <li> `TELEMETRY_DATA_INGEST` — Credits consumed for ingesting OpenTelemetry-compatible logs, traces, and metrics into a Snowflake event table, <li> `WAREHOUSE_METERING` — Virtual warehouse compute credits, <li> `WAREHOUSE_METERING_READER` — Virtual warehouse compute credits consumed by reader accounts accessing shared data</ul> Additional values may be present. | AUTO_CLUSTERING | stable    | metering     |

### Attributes at the `Metering` plugin

| Identifier                                | Description                                        | Example | Stability | Context Name |
| ----------------------------------------- | -------------------------------------------------- | ------- | --------- | ------------ |
| snowflake.&#8203;service.&#8203;entity_id | Unique Snowflake identifier of the service entity. | 12345   |           | metering     |

### Metrics at the `Metering` plugin

| Identifier                                                 | Name                                  | Unit   | Description                                                            | Example  | Stability | Context Name |
| ---------------------------------------------------------- | ------------------------------------- | ------ | ---------------------------------------------------------------------- | -------- | --------- | ------------ |
| snowflake.&#8203;credits.&#8203;used                       | Snowflake credits used                | credit | Total credits consumed by the service in the metering window.          | 15.5     |           | metering     |
| snowflake.&#8203;credits.&#8203;used.&#8203;cloud_services | Snowflake cloud services credits used | credit | Cloud services credits consumed by the service in the metering window. | 3.2      |           | metering     |
| snowflake.&#8203;credits.&#8203;used.&#8203;compute        | Snowflake compute credits used        | credit | Compute credits consumed by the service in the metering window.        | 12.3     |           | metering     |
| snowflake.&#8203;data.&#8203;files                         | Snowflake data files processed        | file   | Number of files processed by the service in the metering window.       | 120      |           | metering     |
| snowflake.&#8203;metering.&#8203;data.&#8203;rows          | Snowflake metered rows                | row    | Number of rows processed by the service in the metering window.        | 50000    |           | metering     |
| snowflake.&#8203;metering.&#8203;data.&#8203;size          | Snowflake metered data                | By     | Number of bytes processed by the service in the metering window.       | 10485760 |           | metering     |

### DQL query examples for the `metering` plugin

Plot total credits consumed per Snowflake service over time.

```dql
timeseries credits = sum(snowflake.credits.used), by: { snowflake.service.name, deployment.environment.name }
```

Plot compute credits consumed per Snowflake service type over time.

```dql
timeseries compute = sum(snowflake.credits.used.compute), by: { snowflake.service.type, deployment.environment.name }
```

Compare compute and cloud-services credits per Snowflake service over time.

```dql
timeseries { compute = sum(snowflake.credits.used.compute), cloud_services = sum(snowflake.credits.used.cloud_services) },
  by: { snowflake.service.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent metering plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "metering"
| sort timestamp desc
| limit 100
```

Inspect per-service credit consumption readings from the metering plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "metering"
| filter isNotNull(snowflake.service.name)
| fields timestamp, snowflake.service.name, snowflake.service.type, snowflake.credits.used
| sort timestamp desc
| limit 50
```

Rank Snowflake services by total metered credit consumption.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "metering"
| filter isNotNull(snowflake.service.name)
| summarize { total_credits = sum(toDouble(snowflake.credits.used)) }, by: { snowflake.service.name }
| sort total_credits desc
| limit 25
```

<a name="org_costs_semantics_sec"></a>

## The `Org Costs` plugin semantics

[Show plugin description](PLUGINS.md#org_costs_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Org Costs` plugin

| Identifier                                          | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Example            | Stability | Context Name                                                                                                                 |
| --------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | --------- | ---------------------------------------------------------------------------------------------------------------------------- |
| snowflake.&#8203;account.&#8203;locator             | The account locator identifier for the Snowflake account.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | ABC12345           |           | org_costs_storage, org_costs_data_transfer, org_billing_usage_in_currency, org_billing_remaining_balance                     |
| snowflake.&#8203;account.&#8203;name                | The name of the Snowflake account within the organization.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | MYORG-ACCOUNT1     | stable    | org_costs_metering, org_costs_storage, org_costs_data_transfer, org_billing_usage_in_currency, org_billing_remaining_balance |
| snowflake.&#8203;account.&#8203;region              | The cloud region of the Snowflake account performing the data transfer.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | US_EAST_1          | stable    | org_costs_data_transfer                                                                                                      |
| snowflake.&#8203;org.&#8203;billing.&#8203;currency | The currency in which billing usage amounts are denominated.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | USD                |           | org_billing_usage_in_currency                                                                                                |
| snowflake.&#8203;org.&#8203;name                    | The name of the Snowflake organization.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | MYORG              | stable    | org_costs_metering, org_costs_storage, org_costs_data_transfer, org_billing_usage_in_currency, org_billing_remaining_balance |
| snowflake.&#8203;service.&#8203;type                | Type of Snowflake service consuming credits. <br> Possible values: <ul><li> `AUTO_CLUSTERING` — Credits consumed by the background service that continuously re-clusters micro-partitions of tables with an active clustering key, <li> `CLOUD_SERVICES` — Cloud services layer credits for metadata operations, query parsing, and transaction management, <li> `HYBRID_TABLE_REQUESTS` — Credits consumed by Unistore hybrid-table (row-store + columnar) request processing, <li> `MATERIALIZED_VIEW` — Credits consumed by the background service that keeps materialized view results up to date as underlying table data changes, <li> `PIPE` — Credits consumed by Snowpipe for continuous micro-batch ingestion of staged files into Snowflake tables via serverless compute, <li> `QUERY_ACCELERATION` — Credits consumed when the Query Acceleration Service offloads eligible query portions to auto-provisioned serverless compute to reduce per-query latency, <li> `REPLICATION` — Credits consumed to replicate databases, schemas, or failover groups across regions or cloud providers for disaster recovery or data proximity, <li> `SEARCH_OPTIMIZATION` — Credits consumed to build and maintain the search access path that accelerates selective point-lookup and substring-search queries, <li> `SERVERLESS_ALERTS` — Credits consumed by Snowflake Alerts running on serverless compute to evaluate alert conditions and send notifications, <li> `SERVERLESS_TASK` — Credits consumed by tasks that run on Snowflake-managed serverless compute rather than a user-provisioned warehouse, <li> `SNOWPIPE_STREAMING` — Credits consumed by the Snowpipe Streaming SDK for low-latency row-level data ingestion without staging files, <li> `STORAGE` — Credits billed for bytes stored in Snowflake databases, internal stages, Time Travel history, and Fail-safe retention, <li> `TELEMETRY_DATA_INGEST` — Credits consumed for ingesting OpenTelemetry-compatible logs, traces, and metrics into a Snowflake event table, <li> `WAREHOUSE_METERING` — Virtual warehouse compute credits, <li> `WAREHOUSE_METERING_READER` — Virtual warehouse compute credits consumed by reader accounts accessing shared data</ul> Additional values may be present. | WAREHOUSE_METERING | stable    | org_costs_metering, org_costs_storage, org_costs_data_transfer, org_billing_usage_in_currency                                |

### Attributes at the `Org Costs` plugin

| Identifier                                                 | Description                                                        | Example      | Stability | Context Name                  |
| ---------------------------------------------------------- | ------------------------------------------------------------------ | ------------ | --------- | ----------------------------- |
| snowflake.&#8203;account.&#8203;locator                    | The account locator identifier for the Snowflake account.          | ABC12345     |           | org_costs_metering            |
| snowflake.&#8203;org.&#8203;billing.&#8203;contract_number | The contract number associated with the Snowflake billing balance. | CONTRACT-001 |           | org_billing_remaining_balance |

### Metrics at the `Org Costs` plugin

| Identifier                                                                       | Name                                                         | Unit     | Description                                                                        | Example       | Stability | Context Name                  |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------ | -------- | ---------------------------------------------------------------------------------- | ------------- | --------- | ----------------------------- |
| snowflake.&#8203;org.&#8203;billing.&#8203;amount                                | Snowflake organization billing amount                        | currency | The billing amount in currency for the account on the given day.                   | 150.5         |           | org_billing_usage_in_currency |
| snowflake.&#8203;org.&#8203;billing.&#8203;capacity_balance                      | Snowflake organization billing capacity balance              | currency | Remaining capacity balance for the organization contract.                          | 10000.0       |           | org_billing_remaining_balance |
| snowflake.&#8203;org.&#8203;billing.&#8203;free_usage_balance                    | Snowflake organization billing free usage balance            | currency | Remaining free usage balance for the organization contract.                        | 200.0         |           | org_billing_remaining_balance |
| snowflake.&#8203;org.&#8203;billing.&#8203;marketplace_capacity_drawdown_balance | Snowflake organization marketplace capacity drawdown balance | currency | Marketplace capacity drawdown balance charged against the organization contract.   | 0.0           |           | org_billing_remaining_balance |
| snowflake.&#8203;org.&#8203;billing.&#8203;on_demand_consumption                 | Snowflake organization billing on-demand consumption         | currency | On<br>-demand consumption amount charged against the organization contract.        | 100.0         |           | org_billing_remaining_balance |
| snowflake.&#8203;org.&#8203;billing.&#8203;rollover_balance                      | Snowflake organization billing rollover balance              | currency | Remaining rollover balance for the organization contract.                          | 500.0         |           | org_billing_remaining_balance |
| snowflake.&#8203;org.&#8203;credits.&#8203;adjustment_cloud_services             | Snowflake organization cloud services credit adjustment      | credit   | Credit adjustment for cloud services (10% rule offset).                            | -0.5          |           | org_costs_metering            |
| snowflake.&#8203;org.&#8203;credits.&#8203;cloud_services                        | Snowflake organization cloud services credits used           | credit   | Credits used for cloud services by the account on the given day.                   | 1.2           |           | org_costs_metering            |
| snowflake.&#8203;org.&#8203;credits.&#8203;compute                               | Snowflake organization compute credits used                  | credit   | Credits used for compute by the account on the given day.                          | 8.0           |           | org_costs_metering            |
| snowflake.&#8203;org.&#8203;credits.&#8203;used                                  | Snowflake organization total credits used                    | credit   | Total credits used by the account on the given day across all service types.       | 9.2           |           | org_costs_metering            |
| snowflake.&#8203;org.&#8203;data.&#8203;stored                                   | Snowflake organization data stored                           | By       | Total storage bytes used by the account on the given day across all storage types. | 1099511627776 |           | org_costs_storage             |
| snowflake.&#8203;org.&#8203;data.&#8203;transferred                              | Snowflake organization data transferred                      | By       | Bytes transferred between clouds or regions on the given day.                      | 2147483648    |           | org_costs_data_transfer       |

### DQL query examples for the `org_costs` plugin

Plot total organization credits used per Snowflake account over time.

```dql
timeseries val = sum(snowflake.org.credits.used), by: { snowflake.account.name, deployment.environment.name }
```

Plot organization credits used per Snowflake service type over time.

```dql
timeseries val = sum(snowflake.org.credits.used), by: { snowflake.service.type, deployment.environment.name }
```

Compare total billed amount against on-demand consumption per Snowflake account over time.

```dql
timeseries { billed = sum(snowflake.org.billing.amount), on_demand = sum(snowflake.org.billing.on_demand_consumption) },
  by: { snowflake.account.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent org_costs plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "org_costs"
| sort timestamp desc
| limit 100
```

Inspect per-account organization credit and billing readings from the org_costs plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "org_costs"
| filter isNotNull(snowflake.account.name)
| fields timestamp, snowflake.account.name, snowflake.org.credits.used, snowflake.org.billing.amount
| sort timestamp desc
| limit 50
```

Rank Snowflake accounts by total organization billing amount.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "org_costs"
| filter isNotNull(snowflake.account.name)
| summarize { total_billed = sum(toDouble(snowflake.org.billing.amount)) }, by: { snowflake.account.name }
| sort total_billed desc
| limit 25
```

<a name="query_history_semantics_sec"></a>

## The `Query History` plugin semantics

[Show plugin description](PLUGINS.md#query_history_info_sec)

All telemetry delivered by this plugin is reported as `dsoa.run.context == "query_history"`.

### Dimensions at the `Query History` plugin

| Identifier                                      | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Example                | Stability    |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- | ------------ |
| db.&#8203;collection.&#8203;name                | The name of the table involved in the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | users                  |              |
| db.&#8203;namespace                             | The name of the database that was specified in the context of the query at compilation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | PROD_DB                |              |
| db.&#8203;operation.&#8203;name                 | The type of operation performed by the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | SELECT                 |              |
| db.&#8203;snowflake.&#8203;dbs                  | The databases involved in the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | ['PROD_DB', 'TEST_DB'] | stable       |
| db.&#8203;user                                  | The name of the database user associated with the operation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | admin                  | experimental |
| snowflake.&#8203;query.&#8203;execution_status  | The execution status of the query. <br> Possible values: <ul><li> `SUCCESS` — Query completed without errors; result is available in the result cache, <li> `FAIL` — Query failed due to a user-actionable error (for example, syntax error, insufficient privileges), <li> `INCIDENT` — Query was aborted or interrupted by a Snowflake platform incident; not caused by user error or warehouse load</ul> Additional values may be present.                                                                                                                                                                                                                                                                                       | SUCCESS                | stable       |
| snowflake.&#8203;query.&#8203;hash              | The hash of the query text.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | abc123                 |              |
| snowflake.&#8203;query.&#8203;parametrized_hash | The hash of the parameterized query text.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | def456                 |              |
| snowflake.&#8203;query.&#8203;tag               | The query tag associated with the operation, if any.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | etl_pipeline           | stable       |
| snowflake.&#8203;role.&#8203;name               | The name of the Snowflake role associated with the operation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | SYSADMIN               | stable       |
| snowflake.&#8203;table.&#8203;full_name         | Fully qualified name of the Snowflake table (database.schema.table).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | PROD_DB.PUBLIC.USERS   | stable       |
| snowflake.&#8203;user.&#8203;type               | The type of user who executed the query. Useful for splitting workloads by human vs. automated traffic. <br> Possible values: <ul><li> `PERSON` — Human interactive user, <li> `SERVICE` — Non-interactive integration user; cannot authenticate via password or SAML, cannot enroll in MFA. Recommended for all automated service accounts, <li> `LEGACY_SERVICE` — Non-interactive integration user that, unlike SERVICE, still permits password and SAML authentication. Deprecated — migrate to SERVICE type, <li> `SNOWFLAKE_SERVICE` — System-managed user automatically created for each Snowpark Container Services (SPCS) service; cannot be created or converted by administrators</ul> Additional values may be present. | PERSON                 | stable       |
| snowflake.&#8203;warehouse.&#8203;name          | The name of the Snowflake warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | COMPUTE_WH             | stable       |

### Attributes at the `Query History` plugin

| Identifier                                                                | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Example                                                                                                                                                               | Stability    |
| ------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| authentication.&#8203;type                                                | The authentication method used for the session.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | PASSWORD                                                                                                                                                              |              |
| client.&#8203;application.&#8203;id                                       | The ID of the client application used to execute the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | SnowflakeJDBCDriver                                                                                                                                                   | stable       |
| client.&#8203;application.&#8203;version                                  | The version of the client application used to execute the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 1.0.0                                                                                                                                                                 |              |
| client.&#8203;build_id                                                    | The build ID of the client application.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | build123                                                                                                                                                              |              |
| client.&#8203;environment                                                 | The environment of the client application.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | production                                                                                                                                                            | stable       |
| client.&#8203;version                                                     | The version of the client.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1.0.0                                                                                                                                                                 |              |
| db.&#8203;query.&#8203;text                                               | The text of the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | SELECT * FROM users;                                                                                                                                                  |              |
| db.&#8203;snowflake.&#8203;tables                                         | The tables involved in the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | ['users', 'orders']                                                                                                                                                   | stable       |
| db.&#8203;snowflake.&#8203;views                                          | The views involved in the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | ['user_view']                                                                                                                                                         | stable       |
| dsoa.&#8203;debug.&#8203;span.&#8203;events.&#8203;added                  | Internal debug field indicating the number of span events successfully added to the given span.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 5                                                                                                                                                                     | stable       |
| dsoa.&#8203;debug.&#8203;span.&#8203;events.&#8203;failed                 | Internal debug field indicating the number of span events that failed to be added to the given span.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1                                                                                                                                                                     | stable       |
| dsoa.&#8203;plugins.&#8203;query_history.&#8203;obfuscation_mode          | Configuration key controlling query text obfuscation mode applied to `db.query.text` and `snowflake.error.message`. <br> Possible values: <ul><li> `none` — No obfuscation applied, <li> `literals` — String and numeric literals are replaced with `?`, <li> `full` — Entire query text is replaced with `[OBFUSCATED]`</ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | none                                                                                                                                                                  | experimental |
| dsoa.&#8203;plugins.&#8203;query_history.&#8203;track_ddl_changes         | EXPERIMENTAL. When `true`, the plugin surfaces DDL change attribution attributes (`snowflake.object.type`, `.id`, `.name`, `snowflake.object.ddl.operation`, `snowflake.object.ddl.properties`) on `query_history` events whose `ACCESS_HISTORY` row carries an `OBJECT_MODIFIED_BY_DDL` payload. Covers database<br>-object DDL only (tables, views, schemas, procedures). Warehouse and resource<br>-monitor DDL does not populate `OBJECT_MODIFIED_BY_DDL` and is not affected by this setting — use `db.operation.name` for warehouse change detection. Default `false` preserves backward<br>-compatible behavior. May be refactored into a dedicated plugin in a future release.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | False                                                                                                                                                                 | experimental |
| event.&#8203;id                                                           | The login event ID associated with the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 13825839647097210                                                                                                                                                     |              |
| snowflake.&#8203;cluster_number                                           | The warehouse cluster number associated with the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 1                                                                                                                                                                     |              |
| snowflake.&#8203;cost_attribution.&#8203;period_end                       | End of the cost attribution summary window.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 1730844667000000000                                                                                                                                                   |              |
| snowflake.&#8203;cost_attribution.&#8203;period_start                     | Start of the cost attribution summary window.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1730841067000000000                                                                                                                                                   |              |
| snowflake.&#8203;database.&#8203;id                                       | The unique identifier of the database involved in the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 123456                                                                                                                                                                | stable       |
| snowflake.&#8203;error.&#8203;code                                        | The error code returned by the operation, if any.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | ERR123                                                                                                                                                                | stable       |
| snowflake.&#8203;error.&#8203;message                                     | The error message returned by the operation, if any.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Syntax error                                                                                                                                                          | stable       |
| snowflake.&#8203;object.&#8203;ddl.&#8203;operation                       | DDL operation type. Populated only when `plugins.query_history.track_ddl_changes=true` — see `snowflake.object.type`. Does not apply to warehouse or resource<br>-monitor DDL — use `db.operation.name` for warehouse change detection. <br> Possible values: <ul><li> `CREATE` — Creates a new database object; when used as CREATE OR REPLACE, atomically drops and recreates, <li> `ALTER` — Modifies the properties or definition of an existing database object without recreating it, <li> `DROP` — Removes a database object; for tables, data enters Fail-safe and can be recovered via UNDROP within the retention period, <li> `UNDROP` — Restores a previously dropped table, schema, or database from Fail-safe within the Time Travel retention window, <li> `REPLACE` — Equivalent to CREATE OR REPLACE; atomically drops and recreates the object, resetting its definition</ul> Additional values may be present.                                                                                                                                                                                                                          | ALTER                                                                                                                                                                 | stable       |
| snowflake.&#8203;object.&#8203;ddl.&#8203;properties                      | JSON object describing the property delta recorded by Snowflake for the DDL operation. Keys are sensitive property identifiers (for example, `WAREHOUSE_SIZE`, `MIN_CLUSTER_COUNT`, `MAX_CLUSTER_COUNT`, `SCALING_POLICY`, `RESOURCE_MONITOR`, `AUTO_SUSPEND`). Populated only when `plugins.query_history.track_ddl_changes=true` — see `snowflake.object.type`. Does not apply to warehouse or resource<br>-monitor DDL — use `db.operation.name` for warehouse change detection.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | {"WAREHOUSE_SIZE": {"value": "LARGE"}, "AUTO_SUSPEND": {"value": 600}}                                                                                                | stable       |
| snowflake.&#8203;object.&#8203;id                                         | Internal Snowflake identifier of the object modified by the DDL operation. Populated only when `plugins.query_history.track_ddl_changes=true` — see `snowflake.object.type`. Does not apply to warehouse or resource<br>-monitor DDL — use `db.operation.name` for warehouse change detection.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 1234567890                                                                                                                                                            | stable       |
| snowflake.&#8203;object.&#8203;name                                       | Fully<br>-qualified name of the object modified by the DDL operation. Populated only when `plugins.query_history.track_ddl_changes=true` — see `snowflake.object.type`. Does not apply to warehouse or resource<br>-monitor DDL — use `db.operation.name` for warehouse change detection.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | DTAGENT_WH                                                                                                                                                            | stable       |
| snowflake.&#8203;object.&#8203;type                                       | Type of object modified by the DDL operation captured for this query, as recorded by Snowflake in `ACCESS_HISTORY.OBJECT_MODIFIED_BY_DDL.objectDomain` (for example, `Table`, `View`, `Schema`, `Database`). Populated only when `plugins.query_history.track_ddl_changes=true` and Snowflake recorded a structured DDL payload for the query. Does not apply to warehouse or resource<br>-monitor DDL — use `db.operation.name` for warehouse change detection. <br> Possible values: <ul><li> `Table` — A base, temporary, or external table object that stores or references tabular data, as reported in ACCESS_HISTORY.OBJECT_MODIFIED_BY_DDL, <li> `View` — A standard or secure view object whose definition is stored as a query and evaluated at access time, <li> `Schema` — A namespace container within a database used to group tables, views, and other objects, <li> `Database` — The top-level namespace container in Snowflake; groups schemas and all their child objects, <li> `Procedure` — A callable stored procedure object encapsulating SQL or Snowpark logic that can be invoked via CALL</ul> Additional values may be present. | Table                                                                                                                                                                 | stable       |
| snowflake.&#8203;query.&#8203;accel_est.&#8203;estimated_query_times      | Object that contains the estimated query execution time in seconds for different query acceleration scale factors. If the status for the query is not eligible for query acceleration, this object is empty.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | { "scaleFactor1": 10, "scaleFactor2": 5 }                                                                                                                             | stable       |
| snowflake.&#8203;query.&#8203;accel_est.&#8203;status                     | Indicates whether the query is eligible to benefit from the query acceleration service. <br> Possible values: <ul><li> `eligible` — Query is eligible for query acceleration, <li> `ineligible` — Query is not eligible for query acceleration, <li> `accelerated` — Query was accelerated by the service, <li> `invalid` — Query acceleration status could not be determined</ul> Additional values may be present.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | eligible                                                                                                                                                              | stable       |
| snowflake.&#8203;query.&#8203;accel_est.&#8203;upper_limit_scale_factor   | Number of the highest query acceleration scale factor in the estimatedQueryTimes object. If the status for the query is not eligible for query acceleration, this field is set to 0.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 2                                                                                                                                                                     | stable       |
| snowflake.&#8203;query.&#8203;data_transfer.&#8203;inbound.&#8203;cloud   | The cloud provider from which data was transferred inbound.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | AWS                                                                                                                                                                   | stable       |
| snowflake.&#8203;query.&#8203;data_transfer.&#8203;inbound.&#8203;region  | The region from which data was transferred inbound.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | us-west-2                                                                                                                                                             | stable       |
| snowflake.&#8203;query.&#8203;data_transfer.&#8203;outbound.&#8203;cloud  | The cloud provider to which data was transferred outbound.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | AWS                                                                                                                                                                   | stable       |
| snowflake.&#8203;query.&#8203;data_transfer.&#8203;outbound.&#8203;region | The region to which data was transferred outbound.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | us-west-2                                                                                                                                                             | stable       |
| snowflake.&#8203;query.&#8203;hash                                        | The hash of the query text.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | hash123                                                                                                                                                               | stable       |
| snowflake.&#8203;query.&#8203;hash_version                                | The version of the query hash.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 1                                                                                                                                                                     |              |
| snowflake.&#8203;query.&#8203;id                                          | The unique identifier for the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | b1bbaa7f-8144-4e50-947a-b7e9bf7d62d5                                                                                                                                  | stable       |
| snowflake.&#8203;query.&#8203;is_client_generated                         | Indicates if the statement was generated by the client.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | True                                                                                                                                                                  | stable       |
| snowflake.&#8203;query.&#8203;parametrized_hash                           | The hash of the parameterized query text.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | param_hash123                                                                                                                                                         | stable       |
| snowflake.&#8203;query.&#8203;parametrized_hash_version                   | The version of the parameterized query hash.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 1                                                                                                                                                                     |              |
| snowflake.&#8203;query.&#8203;parent_id                                   | The unique identifier for the parent query, if applicable.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | parent123                                                                                                                                                             | stable       |
| snowflake.&#8203;query.&#8203;retry_cause                                 | The cause for retrying the query, if applicable.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Network issue                                                                                                                                                         | stable       |
| snowflake.&#8203;query.&#8203;step.&#8203;id                              | Identifier of the step in the query execution plan. operator_id values are unique within a step, not across the full query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 1                                                                                                                                                                     |              |
| snowflake.&#8203;query.&#8203;step.&#8203;operator.&#8203;attributes      | Information about the operator, depending on the operator type.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | { "equality_join_condition": "(T4.C = T1.C)", "join_type": "INNER" }                                                                                                  |              |
| snowflake.&#8203;query.&#8203;step.&#8203;operator.&#8203;id              | The operator's identifier, unique within a step. Values start at 0.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 0                                                                                                                                                                     |              |
| snowflake.&#8203;query.&#8203;step.&#8203;operator.&#8203;parent_ids      | Identifiers of the parent operators for this operator, or NULL if this is the final operator in the query plan.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | [['0', '1']]                                                                                                                                                          |              |
| snowflake.&#8203;query.&#8203;step.&#8203;operator.&#8203;stats           | Statistics about the operator (for example, the number of output rows from the operator).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | { "input_rows": 64, "output_rows": 64 }                                                                                                                               |              |
| snowflake.&#8203;query.&#8203;step.&#8203;operator.&#8203;time_breakdown  | The breakdown of the execution time of the operator: <br>- **overall_percentage**: The percentage of the total query time spent by this operator, <br>- **initialization**: Time spent setting up query processing, <br>- **processing**: Time spent processing the data by the CPU, <br>- **synchronization**: Time spent synchronizing activities between participating processes, <br>- **local_disk_io**: Time during which processing was blocked while waiting for local disk access, <br>- **remote_disk_io**: Time during which processing was blocked while waiting for remote disk access, <br>- **network_communication**: Time during which processing was waiting for network data transfer.                                                                                                                                                                                                                                                                                                                                                                                                                                                  | { "overall_percentage": 50.0,"initialization": 0.5,"processing": 4.0,"synchronization": 0.5,"local_disk_io": 0.2,"remote_disk_io": 0.1,"network_communication": 0.2 } |              |
| snowflake.&#8203;query.&#8203;step.&#8203;operator.&#8203;type            | The type of query operator (for example, TableScan or Filter).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | TableScan                                                                                                                                                             |              |
| snowflake.&#8203;query.&#8203;transaction_id                              | The transaction ID associated with the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 7890123456                                                                                                                                                            | stable       |
| snowflake.&#8203;query.&#8203;with_operator_stats                         | Indicates if the query was executed with operator<br>-level statistics enabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | True                                                                                                                                                                  |              |
| snowflake.&#8203;release_version                                          | The release version of Snowflake at the time of query execution.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 5.0                                                                                                                                                                   |              |
| snowflake.&#8203;role.&#8203;type                                         | The type of role used to execute the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | PRIMARY                                                                                                                                                               | stable       |
| snowflake.&#8203;schema.&#8203;id                                         | The unique identifier of the schema involved in the query.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 78901                                                                                                                                                                 |              |
| snowflake.&#8203;schema.&#8203;name                                       | The name of the schema.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | public                                                                                                                                                                | stable       |
| snowflake.&#8203;secondary_role_stats                                     | Statistics related to secondary roles used during the query execution.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | role_stat1                                                                                                                                                            |              |
| snowflake.&#8203;session.&#8203;closed_reason                             | The reason the session was closed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | User logout                                                                                                                                                           |              |
| snowflake.&#8203;session.&#8203;id                                        | The session ID during which the query was executed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 1234567890                                                                                                                                                            | experimental |
| snowflake.&#8203;session.&#8203;start                                     | The start time of the session.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 1633046400000000000                                                                                                                                                   |              |
| snowflake.&#8203;warehouse.&#8203;cluster.&#8203;number                   | The cluster number of the warehouse used.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                                                                                                                                                                     | stable       |
| snowflake.&#8203;warehouse.&#8203;id                                      | The unique identifier of the warehouse used.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 12345                                                                                                                                                                 |              |
| snowflake.&#8203;warehouse.&#8203;size                                    | The size of the warehouse used. <br> Possible values: <ul><li> `X-SMALL` — Smallest warehouse size; 1 credit/hour. Default size when creating a warehouse via SQL or Snowsight, <li> `SMALL` — 2 credits/hour; double the compute resources of X-Small, <li> `MEDIUM` — 4 credits/hour; suited for moderate-complexity queries and concurrent workloads, <li> `LARGE` — 8 credits/hour; provides substantially more compute resources per cluster for complex queries, <li> `X-LARGE` — 16 credits/hour; suitable for large-scale ETL and analytics, <li> `2X-LARGE` — 32 credits/hour; credit consumption doubles at each step from X-Large, <li> `3X-LARGE` — 64 credits/hour, <li> `4X-LARGE` — 128 credits/hour, <li> `5X-LARGE` — 256 credits/hour; generally available on AWS and Azure, <li> `6X-LARGE` — 512 credits/hour; largest available size, generally available on AWS and Azure</ul> Additional values may be present.                                                                                                                                                                                                                     | X-SMALL                                                                                                                                                               | stable       |
| snowflake.&#8203;warehouse.&#8203;type                                    | The type of warehouse used. <br> Possible values: <ul><li> `STANDARD` — Standard multi-cluster warehouse, <li> `SNOWPARK_OPTIMIZED` — Single-node warehouse with configurable high-memory nodes (16x–64x vs standard) and CPU architecture options; recommended for ML training and memory-intensive UDFs and stored procedures</ul> Additional values may be present.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | STANDARD                                                                                                                                                              | stable       |

### Metrics at the `Query History` plugin

| Identifier                                                      | Name                                                  | Unit      | Description                                                                                                                                                                                                            | Example  | Stability |
| --------------------------------------------------------------- | ----------------------------------------------------- | --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | --------- |
| snowflake.&#8203;acceleration.&#8203;data.&#8203;scanned        | Snowflake query acceleration bytes scanned            | By        | Number of bytes scanned by the query acceleration service.                                                                                                                                                             | 2097152  |           |
| snowflake.&#8203;acceleration.&#8203;partitions.&#8203;scanned  | Snowflake query acceleration partitions scanned       | partition | Number of partitions scanned by the query acceleration service.                                                                                                                                                        | 50       |           |
| snowflake.&#8203;acceleration.&#8203;scale_factor.&#8203;max    | Snowflake query acceleration upper limit scale factor | 1         | Upper limit scale factor that a query would have benefited from.                                                                                                                                                       | 4        |           |
| snowflake.&#8203;cost_attribution.&#8203;query_count            | Snowflake cost attribution query count                | count     | Number of queries in this cost attribution group during the summary window.                                                                                                                                            | 42       | stable    |
| snowflake.&#8203;credits.&#8203;attributed_compute              | Snowflake query attributed compute credits            | credit    | Compute credits attributed to this query based on weighted resource consumption. Excludes warehouse idle time. NULL for queries within the ~8h QAH latency window.                                                     | 0.0042   |           |
| snowflake.&#8203;credits.&#8203;cloud_services                  | Snowflake cloud services credits used                 | credit    | Number of credits used for cloud services.                                                                                                                                                                             | 10       |           |
| snowflake.&#8203;credits.&#8203;query_acceleration              | Snowflake query acceleration credits                  | credit    | Credits consumed by Query Acceleration Service for this query. NULL for queries within the ~8h QAH latency window.                                                                                                     | 0.0001   |           |
| snowflake.&#8203;data.&#8203;deleted                            | Snowflake bytes deleted                               | By        | Number of bytes deleted by the query.                                                                                                                                                                                  | 1048576  |           |
| snowflake.&#8203;data.&#8203;read.&#8203;from_result            | Snowflake bytes read from result                      | By        | Number of bytes read from a result object.                                                                                                                                                                             | 1048576  |           |
| snowflake.&#8203;data.&#8203;scanned                            | Snowflake bytes scanned                               | By        | Number of bytes scanned by this statement.                                                                                                                                                                             | 10485760 |           |
| snowflake.&#8203;data.&#8203;scanned_from_cache                 | Snowflake data scanned from cache                     | ratio     | Ratio of data scanned from the local disk cache. Value ranges from 0.0 (no cache) to 1.0 (fully cached). Sourced from Snowflake PERCENTAGE_SCANNED_FROM_CACHE column (despite its name, the raw value is 0.0<br>-1.0). | 0.75     |           |
| snowflake.&#8203;data.&#8203;sent_over_the_network              | Snowflake data sent over the network                  | By        | Volume of data sent over the network.                                                                                                                                                                                  | 524288   |           |
| snowflake.&#8203;data.&#8203;spilled.&#8203;local               | Snowflake data spilled to local storage               | By        | Volume of data spilled to local disk.                                                                                                                                                                                  | 1048576  |           |
| snowflake.&#8203;data.&#8203;spilled.&#8203;remote              | Snowflake data spilled to remote storage              | By        | Volume of data spilled to remote disk.                                                                                                                                                                                 | 2097152  |           |
| snowflake.&#8203;data.&#8203;transferred.&#8203;inbound         | Snowflake inbound data transferred                    | By        | Number of bytes transferred in statements that load data from another region and/or cloud.                                                                                                                             | 10485760 |           |
| snowflake.&#8203;data.&#8203;transferred.&#8203;outbound        | Snowflake outbound data transferred                   | By        | Number of bytes transferred in statements that unload data to another region and/or cloud.                                                                                                                             | 5242880  |           |
| snowflake.&#8203;data.&#8203;written                            | Snowflake bytes written                               | By        | Number of bytes written (for example, when loading into a table).                                                                                                                                                      | 2097152  |           |
| snowflake.&#8203;data.&#8203;written_to_result                  | Snowflake bytes written to result                     | By        | Number of bytes written to a result object.                                                                                                                                                                            | 1048576  |           |
| snowflake.&#8203;external_functions.&#8203;data.&#8203;received | Snowflake external function data received             | By        | The total number of bytes that this query received from all calls to all remote services.                                                                                                                              | 1048576  |           |
| snowflake.&#8203;external_functions.&#8203;data.&#8203;sent     | Snowflake external function data sent                 | By        | The total number of bytes that this query sent in all calls to all remote services.                                                                                                                                    | 524288   |           |
| snowflake.&#8203;external_functions.&#8203;invocations          | Snowflake external function invocations               | count     | The aggregate number of times that this query called remote services. For important details, see the Usage Notes.                                                                                                      | 5        |           |
| snowflake.&#8203;external_functions.&#8203;rows.&#8203;received | Snowflake external function rows received             | row       | The total number of rows that this query received from all calls to all remote services.                                                                                                                               | 1000     |           |
| snowflake.&#8203;external_functions.&#8203;rows.&#8203;sent     | Snowflake external function rows sent                 | row       | The total number of rows that this query sent in all calls to all remote services.                                                                                                                                     | 500      |           |
| snowflake.&#8203;load.&#8203;used                               | Snowflake compute load                                | %         | The approximate percentage of active compute resources in the warehouse for this query execution.                                                                                                                      | 85       |           |
| snowflake.&#8203;partitions.&#8203;scanned                      | Snowflake partitions scanned                          | partition | Number of micro<br>-partitions scanned.                                                                                                                                                                                | 100      |           |
| snowflake.&#8203;partitions.&#8203;total                        | Snowflake total partitions                            | partition | Total micro<br>-partitions of all tables included in this query.                                                                                                                                                       | 500      |           |
| snowflake.&#8203;rows.&#8203;deleted                            | Snowflake rows deleted                                | row       | Number of rows deleted by the query.                                                                                                                                                                                   | 500      |           |
| snowflake.&#8203;rows.&#8203;inserted                           | Snowflake rows inserted                               | row       | Number of rows inserted by the query.                                                                                                                                                                                  | 1000     |           |
| snowflake.&#8203;rows.&#8203;unloaded                           | Snowflake rows unloaded                               | row       | Number of rows unloaded during data export.                                                                                                                                                                            | 1000     |           |
| snowflake.&#8203;rows.&#8203;updated                            | Snowflake rows updated                                | row       | Number of rows updated by the query.                                                                                                                                                                                   | 300      |           |
| snowflake.&#8203;rows.&#8203;written_to_result                  | Snowflake rows written to result                      | row       | Number of rows written to a result object. For CREATE TABLE AS SELECT (CTAS) and all DML operations, this result is 1;.                                                                                                | 1        |           |
| snowflake.&#8203;time.&#8203;child_queries_wait                 | Snowflake child queries wait time                     | ms        | Time (in milliseconds) to complete the cached lookup when calling a memoizable function.                                                                                                                               | 200      |           |
| snowflake.&#8203;time.&#8203;compilation                        | Snowflake query compilation time                      | ms        | Compilation time (in milliseconds)                                                                                                                                                                                     | 5000     |           |
| snowflake.&#8203;time.&#8203;execution                          | Snowflake query execution time                        | ms        | Execution time (in milliseconds)                                                                                                                                                                                       | 100000   |           |
| snowflake.&#8203;time.&#8203;fault_handling                     | Snowflake fault handling time                         | ms        | Total execution time (in milliseconds) for query retries caused by errors that are not actionable.                                                                                                                     | 1500     |           |
| snowflake.&#8203;time.&#8203;list_external_files                | Snowflake list external files time                    | ms        | Time (in milliseconds) spent listing external files.                                                                                                                                                                   | 300      |           |
| snowflake.&#8203;time.&#8203;queued.&#8203;overload             | Snowflake queued overload time                        | ms        | Time (in milliseconds) spent in the warehouse queue, due to the warehouse being overloaded by the current query workload.                                                                                              | 1500     |           |
| snowflake.&#8203;time.&#8203;queued.&#8203;provisioning         | Snowflake queued provisioning time                    | ms        | Time (in milliseconds) spent in the warehouse queue, waiting for the warehouse compute resources to provision, due to warehouse creation, resume, or resize.                                                           | 3000     |           |
| snowflake.&#8203;time.&#8203;repair                             | Snowflake queued repair time                          | ms        | Time (in milliseconds) spent in the warehouse queue, waiting for compute resources in the warehouse to be repaired.                                                                                                    | 500      |           |
| snowflake.&#8203;time.&#8203;retry                              | Snowflake query retry time                            | ms        | Total execution time (in milliseconds) for query retries caused by actionable errors.                                                                                                                                  | 2000     |           |
| snowflake.&#8203;time.&#8203;total_elapsed                      | Snowflake query total elapsed time                    | ms        | Elapsed time (in milliseconds).                                                                                                                                                                                        | 120000   |           |
| snowflake.&#8203;time.&#8203;transaction_blocked                | Snowflake transaction blocked time                    | ms        | Time (in milliseconds) spent blocked by a concurrent DML.                                                                                                                                                              | 1000     |           |

### DQL query examples for the `query_history` plugin

Plot total Snowflake query execution time per warehouse over time.

```dql
timeseries val = sum(snowflake.time.execution), by: { snowflake.warehouse.name, deployment.environment.name }
```

Plot attributed compute credits consumed per user over time.

```dql
timeseries credits = sum(snowflake.credits.attributed_compute), by: { db.user, deployment.environment.name }
```

Compare attributed compute credits against bytes scanned per warehouse over time.

```dql
timeseries { compute = sum(snowflake.credits.attributed_compute), scanned = sum(snowflake.data.scanned) },
  by: { snowflake.warehouse.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent query_history plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "query_history"
| sort timestamp desc
| limit 100
```

Find Snowflake queries that ran longer than five minutes, with their user and warehouse.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "query_history"
| filter isNotNull(snowflake.query.id)
| fieldsAdd running_min = toLong(snowflake.time.total_elapsed) / 1000 / 60
| filter running_min > 5
| fields timestamp, snowflake.query.id, db.user, snowflake.warehouse.name, running_min
| sort running_min desc
| limit 50
```

Rank warehouses by the p90 execution time of their Snowflake queries.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "query_history"
| filter isNotNull(snowflake.warehouse.name)
| summarize {
    queries = count(),
    avg_exec_ms = avg(toLong(snowflake.time.execution)),
    p90_exec_ms = percentile(toLong(snowflake.time.execution), 90)
  }, by: { snowflake.warehouse.name }
| sort p90_exec_ms desc
| limit 25
```

Fetch the 50 most recent Dynatrace Snowflake Observability Agent query_history spans (individual Snowflake query executions).

```dql
fetch spans
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "query_history"
| sort timestamp desc
| limit 50
```

Correlate Dynatrace Snowflake Observability Agent query_history spans by trace.id/span.id to inspect the root span and timing for a
Snowflake query execution.

```dql
fetch spans
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "query_history"
| filter isNotNull(trace.id) and isNotNull(span.id)
| fields trace.id, span.id, request.is_root_span, snowflake.query.id, start_time, end_time
| sort start_time desc
| limit 50
```

Inspect Snowflake query-plan step/operator span events (snowflake.query.step.*) recorded on query_history spans.

```dql
fetch spans
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "query_history"
| expand span.events
| filter contains(span.events.name, "snowflake.query.step")
| fields snowflake.query.step.id, snowflake.query.step.operator.type, snowflake.query.step.operator.stats, span.events.timestamp
| sort span.events.timestamp desc
| limit 100
```

<a name="resource_monitors_semantics_sec"></a>

## The `Resource Monitors` plugin semantics

[Show plugin description](PLUGINS.md#resource_monitors_info_sec)

All telemetry delivered by this plugin is reported as `dsoa.run.context == "resource_monitors"`.

### Dimensions at the `Resource Monitors` plugin

| Identifier                                    | Description                          | Example    | Stability |
| --------------------------------------------- | ------------------------------------ | ---------- | --------- |
| snowflake.&#8203;resource_monitor.&#8203;name | The name of the resource monitor.    | RM_MONITOR | stable    |
| snowflake.&#8203;warehouse.&#8203;name        | The name of the Snowflake warehouse. | COMPUTE_WH | stable    |

### Attributes at the `Resource Monitors` plugin

| Identifier                                                       | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Example                        | Stability |
| ---------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | --------- |
| snowflake.&#8203;budget.&#8203;name                              | The name of the budget associated with the warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | BUDGET_2024                    | stable    |
| snowflake.&#8203;credits.&#8203;quota.&#8203;remaining           | The remaining credits of the resource monitor.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 500.0                          |           |
| snowflake.&#8203;credits.&#8203;quota.&#8203;used                | The credits used by the resource monitor.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 500.0                          |           |
| snowflake.&#8203;credits.&#8203;quota.&#8203;value               | The credit quota of the resource monitor.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 1000                           |           |
| snowflake.&#8203;resource_monitor.&#8203;frequency               | The frequency of the resource monitor. <br> Possible values: <ul><li> `DAILY` — Credit usage counter resets to zero at 12:00 AM UTC each day from the configured start date, <li> `WEEKLY` — Credit usage counter resets to zero at 12:00 AM UTC each week on the same weekday as the configured start date, <li> `MONTHLY` — Credit usage counter resets to zero at 12:00 AM UTC on the same day of each month as the configured start date; default frequency, <li> `YEARLY` — Credit usage counter resets to zero once per year on the anniversary of the configured start date, <li> `NEVER` — Resource monitor does not reset automatically</ul> Additional values may be present.                                                                                                                                                                                                                                           | DAILY                          | stable    |
| snowflake.&#8203;resource_monitor.&#8203;is_active               | Indicates if the resource monitor is active.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | True                           | stable    |
| snowflake.&#8203;resource_monitor.&#8203;level                   | The level of the resource monitor. <br> Possible values: <ul><li> `ACCOUNT` — Monitors aggregate credit consumption across all warehouses in the account; only one account-level monitor may exist per account, <li> `WAREHOUSE` — Resource monitor applies at the warehouse level</ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | ACCOUNT                        |           |
| snowflake.&#8203;resource_monitor.&#8203;warehouses              | The names of the warehouses monitored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | ['COMPUTE_WH']                 |           |
| snowflake.&#8203;warehouse.&#8203;event.&#8203;trigger           | The event that triggered the "warehouse is not monitored" notification.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | snowflake.warehouse.created_on |           |
| snowflake.&#8203;warehouse.&#8203;execution_state                | The execution state of the warehouse. <br> Possible values: <ul><li> `STARTED` — Compute resources provisioned and warehouse is initialising after a CREATE or RESUME operation, <li> `SUSPENDED` — All compute resources deallocated; no credits consumed. Auto-resumes on next query submission if AUTO_RESUME is enabled, <li> `RESUMING` — Compute resources being provisioned; submitted queries are queued until provisioning completes, <li> `SUSPENDING` — Completing in-flight queries before deallocating compute resources; credits continue to accrue until suspension is complete, <li> `RESIZING` — Warehouse is scaling to a new per-cluster size; running queries continue on the current size until resizing completes</ul> Additional values may be present.                                                                                                                                                    | RUNNING                        | stable    |
| snowflake.&#8203;warehouse.&#8203;has_query_acceleration_enabled | Indicates if query acceleration is enabled for the warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | True                           |           |
| snowflake.&#8203;warehouse.&#8203;is_auto_resume                 | Indicates if the warehouse is set to auto<br>-resume.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | True                           | stable    |
| snowflake.&#8203;warehouse.&#8203;is_current                     | Indicates if the warehouse is the current warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | True                           |           |
| snowflake.&#8203;warehouse.&#8203;is_default                     | Indicates if the warehouse is the default warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | True                           |           |
| snowflake.&#8203;warehouse.&#8203;is_unmonitored                 | Indicates if the warehouse is NOT monitored by a resource monitor.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | True                           | stable    |
| snowflake.&#8203;warehouse.&#8203;owner.&#8203;name              | The owner of the warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | ADMIN                          |           |
| snowflake.&#8203;warehouse.&#8203;owner.&#8203;role_type         | The principal type of the warehouse owner: ROLE or APPLICATION.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | ROLE                           |           |
| snowflake.&#8203;warehouse.&#8203;scaling_policy                 | The scaling policy of the warehouse. <br> Possible values: <ul><li> `STANDARD` — "Prioritises query throughput: adds a new cluster immediately when any query is queued, ensuring minimal queue time at the cost of higher credit consumption. Default policy.", <li> `ECONOMY` — Economy scaling policy (slower to scale up, saves credits)</ul> Additional values may be present.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | STANDARD                       | stable    |
| snowflake.&#8203;warehouse.&#8203;size                           | The size of the warehouse. <br> Possible values: <ul><li> `X-SMALL` — Smallest warehouse size; 1 credit/hour. Default size when creating a warehouse via SQL or Snowsight, <li> `SMALL` — 2 credits/hour; double the compute resources of X-Small, <li> `MEDIUM` — 4 credits/hour; suited for moderate-complexity queries and concurrent workloads, <li> `LARGE` — 8 credits/hour; provides substantially more compute resources per cluster for complex queries, <li> `X-LARGE` — 16 credits/hour; suitable for large-scale ETL and analytics, <li> `2X-LARGE` — 32 credits/hour; credit consumption doubles at each step from X-Large, <li> `3X-LARGE` — 64 credits/hour, <li> `4X-LARGE` — 128 credits/hour, <li> `5X-LARGE` — 256 credits/hour; generally available on AWS and Azure, <li> `6X-LARGE` — 512 credits/hour; largest available size, generally available on AWS and Azure</ul> Additional values may be present. | X-SMALL                        | stable    |
| snowflake.&#8203;warehouse.&#8203;type                           | The type of the warehouse. <br> Possible values: <ul><li> `STANDARD` — Standard multi-cluster warehouse, <li> `SNOWPARK_OPTIMIZED` — Single-node warehouse with configurable high-memory nodes (16x–64x vs standard) and CPU architecture options; recommended for ML training and memory-intensive UDFs and stored procedures</ul> Additional values may be present.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | STANDARD                       | stable    |

### Metrics at the `Resource Monitors` plugin

| Identifier                                                       | Name                                                  | Unit      | Description                                                                                                                                  | Example | Stability |
| ---------------------------------------------------------------- | ----------------------------------------------------- | --------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --------- |
| snowflake.&#8203;acceleration.&#8203;scale_factor.&#8203;max     | Snowflake query acceleration upper limit scale factor | 1         | Maximal scale factor for query acceleration in the given warehouse                                                                           | 2       |           |
| snowflake.&#8203;compute.&#8203;available                        | Snowflake available compute resources percentage      | %         | Percentage of available resources in given warehouse.                                                                                        | 60      |           |
| snowflake.&#8203;compute.&#8203;other                            | Snowflake other compute resources percentage          | %         | Percentage of other resources in given warehouse                                                                                             | 10      |           |
| snowflake.&#8203;compute.&#8203;provisioning                     | Snowflake provisioning compute resources percentage   | %         | Percentage of provisioning resources in given warehouse.                                                                                     | 20      |           |
| snowflake.&#8203;compute.&#8203;quiescing                        | Snowflake quiescing compute resources percentage      | %         | Percentage of quiescing resources in given warehouse.                                                                                        | 10      |           |
| snowflake.&#8203;credits.&#8203;quota.&#8203;remaining           | Snowflake credits quota remaining                     | credit    | Number of credits remaining for the given resource monitor                                                                                   | 250     |           |
| snowflake.&#8203;credits.&#8203;quota.&#8203;used                | Snowflake credits quota used                          | credit    | Number of credits used by the given resource monitor                                                                                         | 750     |           |
| snowflake.&#8203;credits.&#8203;quota.&#8203;used_pct            | Snowflake quota used percentage                       | %         | Percentage of quota used by given resource monitor                                                                                           | 75      |           |
| snowflake.&#8203;credits.&#8203;quota.&#8203;value               | Snowflake credits quota                               | credit    | Total number of credits allowed for the given resource monitor                                                                               | 1000    |           |
| snowflake.&#8203;queries.&#8203;queued                           | Snowflake queued queries                              | query     | Current number of queued queries in the given warehouse                                                                                      | 5       |           |
| snowflake.&#8203;queries.&#8203;running                          | Snowflake running queries                             | query     | Current number of running queries in the given warehouse                                                                                     | 15      |           |
| snowflake.&#8203;resource_monitor.&#8203;warehouses.&#8203;count | Snowflake resource monitor warehouse count            | warehouse | Number of warehouses monitored by the given resource monitor                                                                                 | 5       |           |
| snowflake.&#8203;warehouse.&#8203;auto_suspend                   | Snowflake warehouse auto-suspend timeout              | s         | The number of seconds after which an idle warehouse is automatically suspended. A value of null or 0 indicates auto<br>-suspend is disabled. | 600     |           |
| snowflake.&#8203;warehouse.&#8203;clusters.&#8203;max            | Snowflake warehouse maximum cluster count             | cluster   | Maximal number of clusters in the given warehouse                                                                                            | 10      |           |
| snowflake.&#8203;warehouse.&#8203;clusters.&#8203;min            | Snowflake warehouse minimum cluster count             | cluster   | Minimal number of clusters in the given warehouse                                                                                            | 1       |           |
| snowflake.&#8203;warehouse.&#8203;clusters.&#8203;started        | Snowflake warehouse started clusters                  | cluster   | Current number of started clusters in the given warehouse                                                                                    | 3       |           |

### Event timestamps at the `Resource Monitors` plugin

| Identifier                                          | Description                                                                                                                                                                                           | Example                        | Stability |
| --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | --------- |
| snowflake.&#8203;event.&#8203;trigger               | Additionally to sending logs, each entry in `EVENT_TIMESTAMPS` is sent as event with key set to `snowflake.event.trigger`, value to key from `EVENT_TIMESTAMPS` and `timestamp` set to the key value. | snowflake.warehouse.resumed_on |           |
| snowflake.&#8203;resource_monitor.&#8203;created_on | The timestamp when the resource monitor was created.                                                                                                                                                  | 1728991696789000000            |           |
| snowflake.&#8203;resource_monitor.&#8203;end_time   | The timestamp when the resource monitor ended.                                                                                                                                                        | 1732981199999000000            |           |
| snowflake.&#8203;resource_monitor.&#8203;start_time | The timestamp when the resource monitor started.                                                                                                                                                      | 1730419200000000000            |           |
| snowflake.&#8203;warehouse.&#8203;created_on        | The timestamp when the warehouse was created.                                                                                                                                                         | 2024-09-01 08:00:00.000        |           |
| snowflake.&#8203;warehouse.&#8203;resumed_on        | The timestamp when the warehouse was last resumed.                                                                                                                                                    | 2024-11-15 09:00:00.000        | stable    |
| snowflake.&#8203;warehouse.&#8203;updated_on        | The timestamp when the warehouse was last updated.                                                                                                                                                    | 2024-11-10 14:30:00.000        |           |

### DQL query examples for the `resource_monitors` plugin

Plot the percentage of the credit quota consumed per Snowflake resource monitor over time.

```dql
timeseries pct = avg(snowflake.credits.quota.used_pct), by: { snowflake.resource_monitor.name, deployment.environment.name }
```

Plot the remaining credit quota per Snowflake resource monitor over time.

```dql
timeseries remaining = avg(snowflake.credits.quota.remaining),
  by: { snowflake.resource_monitor.name, deployment.environment.name }
```

Compare consumed credits against the configured quota per Snowflake resource monitor over time.

```dql
timeseries { used = max(snowflake.credits.quota.used), quota = max(snowflake.credits.quota.value) },
  by: { snowflake.resource_monitor.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent resource_monitors plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "resource_monitors"
| sort timestamp desc
| limit 100
```

Inspect per-monitor credit quota consumption readings from the resource_monitors plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "resource_monitors"
| filter isNotNull(snowflake.resource_monitor.name)
| fields timestamp, snowflake.resource_monitor.name, snowflake.credits.quota.used, snowflake.credits.quota.used_pct
| sort timestamp desc
| limit 50
```

Fetch resource monitors that have consumed more than 90% of their credit quota.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "resource_monitors"
| filter toDouble(snowflake.credits.quota.used_pct) > 90
| sort timestamp desc
| limit 50
```

Fetch the most recent Dynatrace Snowflake Observability Agent resource_monitors lifecycle events (monitor and warehouse state changes).

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "resource_monitors"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent resource_monitors lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "resource_monitors"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

Inspect resource monitor lifecycle events with their monitor name and event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "resource_monitors"
| filter isNotNull(snowflake.resource_monitor.name)
| fields timestamp, snowflake.event.type, snowflake.resource_monitor.name
| sort timestamp desc
| limit 25
```

<a name="shares_semantics_sec"></a>

## The `Shares` plugin semantics

[Show plugin description](PLUGINS.md#shares_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Shares` plugin

| Identifier                              | Description                                                          | Example                    | Stability | Context Name                    |
| --------------------------------------- | -------------------------------------------------------------------- | -------------------------- | --------- | ------------------------------- |
| db.&#8203;collection.&#8203;name        | Name of the shared Snowflake table.                                  | SALES_DATA                 |           | inbound_shares                  |
| db.&#8203;namespace                     | Name of the database used to store shared data.                      | DEV_DB                     |           | outbound_shares, inbound_shares |
| snowflake.&#8203;grant.&#8203;name      | Name of the grant to a share.                                        | READ_ACCESS                | stable    | outbound_shares                 |
| snowflake.&#8203;schema.&#8203;name     | The name of the schema.                                              | PUBLIC                     | stable    | inbound_shares                  |
| snowflake.&#8203;share.&#8203;name      | Name of the share.                                                   | SAMPLE_DATA                | stable    | outbound_shares, inbound_shares |
| snowflake.&#8203;table.&#8203;full_name | Fully qualified name of the Snowflake table (database.schema.table). | SHARE_DB.PUBLIC.SALES_DATA | stable    | inbound_shares                  |

### Attributes at the `Shares` plugin

| Identifier                                           | Description                                                                                                          | Example                                                                             | Stability | Context Name                    |
| ---------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | --------- | ------------------------------- |
| snowflake.&#8203;data.&#8203;rows                    | Number of rows in the Snowflake object.                                                                              | 20000                                                                               |           | inbound_shares                  |
| snowflake.&#8203;data.&#8203;size                    | Size in bytes of the Snowflake object.                                                                               | 800000                                                                              |           | inbound_shares                  |
| snowflake.&#8203;error.&#8203;message                | The error message returned by the operation, if any.                                                                 | Shared database is no longer available                                              | stable    | inbound_shares                  |
| snowflake.&#8203;grant.&#8203;by                     | Shows the name of the account which made the grant.                                                                  | ACCOUNTADMIN                                                                        | stable    | outbound_shares                 |
| snowflake.&#8203;grant.&#8203;grantee                | Shows the grantee account name.                                                                                      | PARTNER_ACCOUNT                                                                     | stable    | outbound_shares                 |
| snowflake.&#8203;grant.&#8203;on                     | Shows on what type of object the grant was made.                                                                     | DATABASE                                                                            | stable    | outbound_shares                 |
| snowflake.&#8203;grant.&#8203;option                 | Indicates if grant option is available.                                                                              | False                                                                               |           | outbound_shares                 |
| snowflake.&#8203;grant.&#8203;privilege              | Shows the type of privilege granted.                                                                                 | USAGE                                                                               | stable    | outbound_shares                 |
| snowflake.&#8203;grant.&#8203;to                     | Shows to what the grant was made.                                                                                    | SHARE                                                                               |           | outbound_shares                 |
| snowflake.&#8203;share.&#8203;has_details_reported   | Indicates whether or not details on this share should be reported.                                                   | False                                                                               |           | inbound_shares                  |
| snowflake.&#8203;share.&#8203;is_secure_objects_only | Indicates if the share is only for secure objects.                                                                   | True                                                                                | stable    | outbound_shares, inbound_shares |
| snowflake.&#8203;share.&#8203;kind                   | Indicates the type of share.                                                                                         | OUTBOUND                                                                            | stable    | outbound_shares, inbound_shares |
| snowflake.&#8203;share.&#8203;listing_global_name    | Global name of the share listing.                                                                                    | GLOBAL_SHARE_NAME                                                                   |           | outbound_shares, inbound_shares |
| snowflake.&#8203;share.&#8203;owner                  | Shows the account owning the share.                                                                                  | ACCOUNTADMIN                                                                        | stable    | outbound_shares, inbound_shares |
| snowflake.&#8203;share.&#8203;shared_from            | Shows the owner account of the share.                                                                                | SNOWFLAKE                                                                           |           | outbound_shares, inbound_shares |
| snowflake.&#8203;share.&#8203;shared_to              | Shows the account the share was made to.                                                                             | PARTNER_ACCOUNT                                                                     |           | outbound_shares, inbound_shares |
| snowflake.&#8203;share.&#8203;status                 | Indicates the availability status of the share. Set to UNAVAILABLE when the shared database is no longer accessible. | UNAVAILABLE                                                                         | stable    | inbound_shares                  |
| snowflake.&#8203;table.&#8203;clustering_key         | Clustering key for the table.                                                                                        | DATE                                                                                |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;comment                | Comment for this table.                                                                                              | The tables defined in this database that are accessible to the current user's role. |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;is_auto_clustering_on  | Indicates whether automatic clustering is enabled for the table.                                                     | True                                                                                |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;is_dynamic             | Indicates whether the table is a dynamic table.                                                                      | False                                                                               |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;is_hybrid              | Indicates whether this is a hybrid table.                                                                            | False                                                                               |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;is_iceberg             | Indicates whether the table is an Iceberg table.                                                                     | False                                                                               |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;is_temporary           | Indicates whether this is a temporary table.                                                                         | False                                                                               |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;is_transient           | Indicates whether this is a transient table.                                                                         | False                                                                               |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;last_ddl_by            | The current username for the user who executed the last DDL operation.                                               | DBA_USER                                                                            |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;owner                  | Name of the role that owns the table.                                                                                | ACCOUNTADMIN                                                                        |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;retention_time         | Number of days that historical data is retained for Time Travel.                                                     | 5                                                                                   |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;type                   | Indicates the table type.                                                                                            | BASE TABLE                                                                          | stable    | inbound_shares                  |

### Event timestamps at the `Shares` plugin

| Identifier                               | Description                                                                                                                                                                                           | Example                    | Stability | Context Name                    |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | --------- | ------------------------------- |
| snowflake.&#8203;event.&#8203;trigger    | Additionally to sending logs, each entry in `EVENT_TIMESTAMPS` is sent as event with key set to `snowflake.event.trigger`, value to key from `EVENT_TIMESTAMPS` and `timestamp` set to the key value. | snowflake.grant.created_on |           | outbound_shares, inbound_shares |
| snowflake.&#8203;grant.&#8203;created_on | The timestamp when the grant was created. Epoch nanoseconds timestamp.                                                                                                                                | 1639051180946000000        | stable    | outbound_shares                 |
| snowflake.&#8203;share.&#8203;created_on | The timestamp when the share was created. Epoch nanoseconds timestamp.                                                                                                                                | 1639051180714000000        | stable    | shares                          |
| snowflake.&#8203;table.&#8203;created_on | The timestamp when the table was created. Epoch nanoseconds timestamp.                                                                                                                                | 1649940827875000000        |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;ddl        | The timestamp of the last DDL operation performed on the table or view.                                                                                                                               | 1639940327875000000        |           | inbound_shares                  |
| snowflake.&#8203;table.&#8203;update     | The timestamp when the object was last altered by a DML, DDL, or background metadata operation.                                                                                                       | 1649962827875000000        | stable    | inbound_shares                  |

### DQL query examples for the `shares` plugin

Fetch the 100 most recent Dynatrace Snowflake Observability Agent shares plugin log entries (inbound and outbound shares) from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter in(dsoa.run.context, {"inbound_shares", "outbound_shares"})
| sort timestamp desc
| limit 100
```

Inspect outbound Snowflake shares and the objects they expose.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.context == "outbound_shares"
| filter isNotNull(snowflake.share.name)
| fields timestamp, snowflake.share.name, snowflake.table.full_name
| sort timestamp desc
| limit 50
```

Rank Snowflake shares by the number of shared objects they contain.

```dql
fetch logs
| filter db.system == "snowflake"
| filter in(dsoa.run.context, {"inbound_shares", "outbound_shares"})
| filter isNotNull(snowflake.share.name)
| summarize { objects = count() }, by: { snowflake.share.name }
| sort objects desc
| limit 25
```

Fetch recent Dynatrace Snowflake Observability Agent shares lifecycle events.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "shares"
| sort timestamp desc
| limit 20
```

Fetch the most recent Dynatrace Snowflake Observability Agent shares lifecycle events (share, grant and table creation anchors).

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "shares"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent shares lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "shares"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

<a name="snowpipes_semantics_sec"></a>

## The `Snowpipes` plugin semantics

[Show plugin description](PLUGINS.md#snowpipes_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Snowpipes` plugin

| Identifier                              | Description                                                                                                                                                                                                                                                                                                                                                                                   | Example                              | Stability | Context Name                                               |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | --------- | ---------------------------------------------------------- |
| db.&#8203;collection.&#8203;name        | Target table for ingested data.                                                                                                                                                                                                                                                                                                                                                               | TARGET_TABLE                         |           | snowpipes, snowpipes_copy_history                          |
| db.&#8203;namespace                     | Database containing the target table or pipe.                                                                                                                                                                                                                                                                                                                                                 | MY_DB                                |           | snowpipes, snowpipes_copy_history, snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;catalog    | Database containing the pipe.                                                                                                                                                                                                                                                                                                                                                                 | MY_DB                                |           | snowpipes, snowpipes_copy_history, snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;full_name  | Fully qualified pipe name (database.schema.pipe).                                                                                                                                                                                                                                                                                                                                             | MY_DB.MY_SCHEMA.MY_PIPE              |           | snowpipes                                                  |
| snowflake.&#8203;pipe.&#8203;id         | Unique pipe UUID (from PIPE_USAGE_HISTORY).                                                                                                                                                                                                                                                                                                                                                   | a1b2c3d4-e5f6-7890-abcd-ef1234567890 |           | snowpipes_usage_history                                    |
| snowflake.&#8203;pipe.&#8203;name       | Short pipe name.                                                                                                                                                                                                                                                                                                                                                                              | MY_PIPE                              | stable    | snowpipes, snowpipes_copy_history, snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;owner      | Role owning the pipe.                                                                                                                                                                                                                                                                                                                                                                         | LOADER_ROLE                          |           | snowpipes                                                  |
| snowflake.&#8203;pipe.&#8203;schema     | Schema containing the pipe.                                                                                                                                                                                                                                                                                                                                                                   | MY_SCHEMA                            |           | snowpipes, snowpipes_copy_history, snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;status     | Raw execution state from `SYSTEM$PIPE_STATUS`; stable values include RUNNING and PAUSED, dynamic variants follow `STOPPED_*` and `STALLED_*` patterns. <br> Possible values: <ul><li> `RUNNING` — Pipe is active and processing staged files for ingestion, <li> `PAUSED` — Pipe has been administratively paused; no files are ingested until resumed</ul> Additional values may be present. | RUNNING                              | stable    | snowpipes                                                  |
| snowflake.&#8203;schema.&#8203;name     | The name of the schema.                                                                                                                                                                                                                                                                                                                                                                       | MY_SCHEMA                            | stable    | snowpipes, snowpipes_copy_history, snowpipes_usage_history |
| snowflake.&#8203;table.&#8203;full_name | Fully qualified name of the Snowflake table (database.schema.table).                                                                                                                                                                                                                                                                                                                          | ANALYTICS_DB.PUBLIC.TARGET_TABLE     | stable    | snowpipes, snowpipes_copy_history                          |

### Attributes at the `Snowpipes` plugin

| Identifier                                                         | Description                                                                                                                                                                                                                                                             | Example                                                                          | Stability | Context Name            |
| ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | --------- | ----------------------- |
| snowflake.&#8203;copy.&#8203;errors.&#8203;limit                   | Error limit for the COPY.                                                                                                                                                                                                                                               | 1                                                                                |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;file_name                             | Source file name.                                                                                                                                                                                                                                                       | data/file_20250312.csv.gz                                                        |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;first_commit_time                     | When the first chunk of the file was committed.                                                                                                                                                                                                                         | 1741772160000000000                                                              |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;first_error.&#8203;character_position | Character position of first error.                                                                                                                                                                                                                                      | 128                                                                              |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;first_error.&#8203;column_name        | Column name causing the first error.                                                                                                                                                                                                                                    | AMOUNT                                                                           |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;first_error.&#8203;line_number        | Line number of first error.                                                                                                                                                                                                                                             | 42                                                                               |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;first_error.&#8203;message            | First error message for failed loads.                                                                                                                                                                                                                                   | Number of columns in file (3) does not match that of the corresponding table (4) |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;pipe.&#8203;received_time             | When file was received by Snowpipe (view<br>-only).                                                                                                                                                                                                                     | 1741772100000000000                                                              |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;stage_location                        | Stage location (ACCOUNT_USAGE view<br>-only).                                                                                                                                                                                                                           | s3://my-bucket/data/                                                             |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;status                                | Load status of the COPY INTO operation. <br> Possible values: <ul><li> `LOADED` — File loaded successfully, <li> `LOAD_FAILED` — File load failed with errors, <li> `PARTIALLY_LOADED` — File partially loaded; some rows failed</ul> Additional values may be present. | LOADED                                                                           |           | snowpipes_copy_history  |
| snowflake.&#8203;pipe.&#8203;created_on                            | Pipe creation timestamp.                                                                                                                                                                                                                                                | 2025-01-15 10:30:00.000 Z                                                        | stable    | snowpipes               |
| snowflake.&#8203;pipe.&#8203;definition                            | The pipe's COPY statement.                                                                                                                                                                                                                                              | `COPY INTO MY_DB.MY_SCHEMA.TARGET_TABLE FROM @MY_DB.MY_SCHEMA.MY_STAGE`          |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;execution_state                       | Raw execution state from `SYSTEM$PIPE_STATUS`.                                                                                                                                                                                                                          | RUNNING                                                                          | stable    | snowpipes               |
| snowflake.&#8203;pipe.&#8203;invalid_reason                        | Reason the pipe is in an invalid state.                                                                                                                                                                                                                                 | Pipe paused by user                                                              |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;last_ingested_timestamp               | Most recent file ingestion timestamp.                                                                                                                                                                                                                                   | 2025-03-12 08:58:41.695 Z                                                        |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;last_received_message_timestamp       | Most recent event notification timestamp.                                                                                                                                                                                                                               | 2025-03-12 08:57:30.000 Z                                                        |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;notification_channel                  | Cloud notification channel URL.                                                                                                                                                                                                                                         | arn:aws:sqs:us-east-1:123456789012:sf-snowpipe-AIDAEXAMPLE-pipeId                |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;oldest_file_timestamp                 | Timestamp of oldest pending file.                                                                                                                                                                                                                                       | 2025-03-12 08:50:00.000 Z                                                        |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;usage.&#8203;start_time               | Start of the usage aggregation window.                                                                                                                                                                                                                                  | 2025-03-12 08:00:00.000 Z                                                        |           | snowpipes_usage_history |

### Metrics at the `Snowpipes` plugin

| Identifier                                              | Name                               | Unit  | Description                                                                                     | Example | Stability | Context Name            |
| ------------------------------------------------------- | ---------------------------------- | ----- | ----------------------------------------------------------------------------------------------- | ------- | --------- | ----------------------- |
| snowflake.&#8203;copy.&#8203;bytes_billed               | Snowflake copy bytes billed        | By    | Bytes billed for this copy operation.                                                           | 51200   |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;errors                     | Snowflake copy errors              | count | Error count in this load.                                                                       | 2       |           | snowpipes_copy_history  |
| snowflake.&#8203;copy.&#8203;file_size                  | Snowflake copy file size           | By    | Observed size of the source file before loading.                                                | 102400  |           | snowpipes_copy_history  |
| snowflake.&#8203;pipe.&#8203;cost.&#8203;bytes_billed   | Snowflake pipe bytes billed        | By    | Bytes billed for Snowpipe usage.                                                                | 524288  |           | snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;cost.&#8203;credits_used   | Snowflake pipe credits used        | count | Serverless credits consumed.                                                                    | 0.5     |           | snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;data.&#8203;ingested       | Snowflake pipe data ingested       | By    | Bytes inserted.                                                                                 | 1048576 |           | snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;errors                     | Snowflake pipe load errors         | count | Files with load errors.                                                                         | 0       |           | snowpipes_copy_history  |
| snowflake.&#8203;pipe.&#8203;files.&#8203;ingested      | Snowflake pipe files ingested      | count | Files successfully loaded in this interval.                                                     | 1       |           | snowpipes_copy_history  |
| snowflake.&#8203;pipe.&#8203;files.&#8203;inserted      | Snowflake pipe files inserted      | count | Files inserted (from PIPE_USAGE_HISTORY).                                                       | 10      |           | snowpipes_usage_history |
| snowflake.&#8203;pipe.&#8203;files.&#8203;pending       | Snowflake pipe pending files       | count | Files queued awaiting ingestion.                                                                | 5       |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;ingest.&#8203;latency      | Snowflake pipe ingest latency      | ms    | Per<br>-file latency from PIPE_RECEIVED_TIME to LAST_LOAD_TIME (enabled by ACCOUNT_USAGE view). | 5000    |           | snowpipes_copy_history  |
| snowflake.&#8203;pipe.&#8203;latency.&#8203;oldest_file | Snowflake pipe oldest file latency | ms    | Milliseconds since oldest pending file timestamp.                                               | 12345   |           | snowpipes               |
| snowflake.&#8203;pipe.&#8203;rows.&#8203;loaded         | Snowflake pipe rows loaded         | count | Rows inserted.                                                                                  | 1000    |           | snowpipes_copy_history  |
| snowflake.&#8203;pipe.&#8203;rows.&#8203;parsed         | Snowflake pipe rows parsed         | count | Rows parsed.                                                                                    | 1050    |           | snowpipes_copy_history  |

### Event timestamps at the `Snowpipes` plugin

| Identifier                              | Description                 | Example                   | Stability | Context Name |
| --------------------------------------- | --------------------------- | ------------------------- | --------- | ------------ |
| snowflake.&#8203;event.&#8203;trigger   | Standard event trigger key. | snowflake.pipe.created_on |           | snowpipes    |
| snowflake.&#8203;pipe.&#8203;created_on | Pipe creation event.        | 1736936200000000000       | stable    | snowpipes    |

### DQL query examples for the `snowpipes` plugin

Plot rows loaded per Snowpipe over time.

```dql
timeseries val = sum(snowflake.pipe.rows.loaded), by: { snowflake.pipe.name, deployment.environment.name }
```

Compare bytes ingested against credits used per Snowpipe over time.

```dql
timeseries { ingested = sum(snowflake.pipe.data.ingested), credits = sum(snowflake.pipe.cost.credits_used) },
  by: { snowflake.pipe.name, deployment.environment.name }
```

Plot pending files and ingestion errors per Snowpipe over time.

```dql
timeseries { pending = max(snowflake.pipe.files.pending), errors = sum(snowflake.pipe.errors) },
  by: { snowflake.pipe.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent snowpipes plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "snowpipes"
| sort timestamp desc
| limit 100
```

Fetch Snowpipe readings that reported ingestion errors.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "snowpipes"
| filter toLong(snowflake.pipe.errors) > 0
| fields timestamp, snowflake.pipe.name, snowflake.pipe.errors, snowflake.pipe.files.pending
| sort timestamp desc
| limit 50
```

Rank Snowpipes by total rows loaded.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "snowpipes"
| filter isNotNull(snowflake.pipe.name)
| summarize { total_rows = sum(toLong(snowflake.pipe.rows.loaded)) }, by: { snowflake.pipe.name }
| sort total_rows desc
| limit 25
```

Fetch recent Dynatrace Snowflake Observability Agent snowpipes lifecycle events.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "snowpipes"
| sort timestamp desc
| limit 20
```

Fetch the most recent Dynatrace Snowflake Observability Agent snowpipes lifecycle events (pipe creation anchors).

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "snowpipes"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent snowpipes lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "snowpipes"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

<a name="table_health_semantics_sec"></a>

## The `Table Health` plugin semantics

[Show plugin description](PLUGINS.md#table_health_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Table Health` plugin

| Identifier                                   | Description                                                                       | Example                        | Stability | Context Name                                          |
| -------------------------------------------- | --------------------------------------------------------------------------------- | ------------------------------ | --------- | ----------------------------------------------------- |
| db.&#8203;collection.&#8203;name             | The name of the table.                                                            | sales_data                     |           | table_storage, table_clustering, table_health_derived |
| db.&#8203;namespace                          | The name of the database that contains the table.                                 | analytics_db                   |           | table_storage, table_clustering, table_health_derived |
| snowflake.&#8203;schema.&#8203;name          | The name of the schema.                                                           | public                         | stable    | table_storage, table_clustering, table_health_derived |
| snowflake.&#8203;table.&#8203;clustering_key | The clustering key defined on the table, or NONE if no clustering key is defined. | REGION, YEAR                   |           | table_clustering                                      |
| snowflake.&#8203;table.&#8203;full_name      | Fully qualified name of the Snowflake table (database.schema.table).              | analytics_db.public.sales_data | stable    | table_storage, table_clustering, table_health_derived |

### Metrics at the `Table Health` plugin

| Identifier                                                               | Name                                          | Unit  | Description                                                                                                                                                                                         | Example    | Stability | Context Name         |
| ------------------------------------------------------------------------ | --------------------------------------------- | ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | --------- | -------------------- |
| snowflake.&#8203;data.&#8203;rows                                        | Snowflake data row count                      | row   | Number of rows in the Snowflake object.                                                                                                                                                             | 1000000    |           | table_storage        |
| snowflake.&#8203;table.&#8203;active_bytes                               | Snowflake table active bytes                  | By    | Number of bytes of active data in the table.                                                                                                                                                        | 1073741824 |           | table_storage        |
| snowflake.&#8203;table.&#8203;clustering.&#8203;constant_partition_ratio | Snowflake table constant partition ratio      | ratio | Fraction of micro<br>-partitions that are constant (fully within a single clustering key range). Higher values indicate better clustering quality.                                                  | 0.85       |           | table_clustering     |
| snowflake.&#8203;table.&#8203;clustering.&#8203;degraded                 | Snowflake table clustering degraded indicator | count | Flag indicating whether clustering has degraded beyond the configured threshold (plugins.table_health.clustering_degradation_threshold). 1 = degraded, 0 = healthy or no clustering data available. | 1          |           | table_health_derived |
| snowflake.&#8203;table.&#8203;clustering.&#8203;depth                    | Snowflake table clustering depth              | count | Average clustering depth of the table. Lower values indicate better clustering. A value of 1.0 means all micro<br>-partitions are perfectly clustered.                                              | 2.5        |           | table_clustering     |
| snowflake.&#8203;table.&#8203;clustering.&#8203;depth_change             | Snowflake table clustering depth change       | count | Change in average clustering depth between the two most recent snapshots. Positive values indicate degradation; negative values indicate improvement.                                               | 0.3        |           | table_health_derived |
| snowflake.&#8203;table.&#8203;clustering.&#8203;overlap                  | Snowflake table clustering overlap            | count | Average overlap depth of the table. Lower values indicate less overlap between micro<br>-partitions and better clustering efficiency.                                                               | 1.2        |           | table_clustering     |
| snowflake.&#8203;table.&#8203;clustering.&#8203;total_partitions         | Snowflake table total partitions              | count | Total number of micro<br>-partitions in the table.                                                                                                                                                  | 1200       |           | table_clustering     |
| snowflake.&#8203;table.&#8203;failsafe_bytes                             | Snowflake table failsafe bytes                | By    | Number of bytes of data in the table that is maintained for Failsafe.                                                                                                                               | 268435456  |           | table_storage        |
| snowflake.&#8203;table.&#8203;growth_bytes                               | Snowflake table growth in bytes               | By    | Change in active bytes between the two most recent snapshots. Positive values indicate growth; negative values indicate shrinkage.                                                                  | 104857600  |           | table_health_derived |
| snowflake.&#8203;table.&#8203;growth_pct                                 | Snowflake table growth percentage             | %     | Percentage change in active bytes between the two most recent snapshots. Null when the previous snapshot had zero bytes.                                                                            | 9.77       |           | table_health_derived |
| snowflake.&#8203;table.&#8203;retained_for_clone_bytes                   | Snowflake table retained-for-clone bytes      | By    | Number of bytes of data in the table that is retained for cloning.                                                                                                                                  | 134217728  |           | table_storage        |
| snowflake.&#8203;table.&#8203;time_travel_bytes                          | Snowflake table time travel bytes             | By    | Number of bytes of data in the table that is maintained for Time Travel.                                                                                                                            | 536870912  |           | table_storage        |

### DQL query examples for the `table_health` plugin

Plot active storage bytes per table over time.

```dql
timeseries val = avg(snowflake.table.active_bytes), by: { db.collection.name, deployment.environment.name }
```

Plot average clustering depth per table over time.

```dql
timeseries val = avg(snowflake.table.clustering.depth), by: { db.collection.name, deployment.environment.name }
```

Plot table size growth percentage between snapshots over time.

```dql
timeseries val = avg(snowflake.table.growth_pct), by: { db.collection.name, deployment.environment.name }
```

<a name="tasks_semantics_sec"></a>

## The `Tasks` plugin semantics

[Show plugin description](PLUGINS.md#tasks_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Tasks` plugin

| Identifier                               | Description                                                                                                        | Example           | Stability | Context Name                                  |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | ----------------- | --------- | --------------------------------------------- |
| db.&#8203;namespace                      | The name of the database.                                                                                          | PROD_DB           |           | serverless_tasks, task_versions, task_history |
| snowflake.&#8203;schema.&#8203;name      | The name of the schema.                                                                                            | public            | stable    | serverless_tasks, task_versions, task_history |
| snowflake.&#8203;task.&#8203;is_internal | Whether the task is an internal Dynatrace Snowflake Observability Agent scheduler task (measurement or finalizer). | False             | stable    | serverless_tasks                              |
| snowflake.&#8203;task.&#8203;name        | The name of the task.                                                                                              | daily_backup_task | stable    | serverless_tasks, task_versions, task_history |
| snowflake.&#8203;warehouse.&#8203;name   | The name of the Snowflake warehouse.                                                                               | COMPUTE_WH        | stable    | task_versions                                 |

### Attributes at the `Tasks` plugin

| Identifier                                               | Description                                                                                                                                                                            | Example              | Stability | Context Name                    |
| -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- | --------- | ------------------------------- |
| db.&#8203;query.&#8203;text                              | The text of the query.                                                                                                                                                                 | SELECT * FROM users; |           | task_versions                   |
| snowflake.&#8203;database.&#8203;id                      | The unique identifier for the database.                                                                                                                                                | 123456               | stable    | serverless_tasks, task_versions |
| snowflake.&#8203;error.&#8203;code                       | The error code returned by the operation, if any.                                                                                                                                      | ERR123               | stable    | task_history                    |
| snowflake.&#8203;error.&#8203;message                    | The error message returned by the operation, if any.                                                                                                                                   | Syntax error         | stable    | task_history                    |
| snowflake.&#8203;query.&#8203;hash                       | The hash of the query text.                                                                                                                                                            | hash123              | stable    | task_history                    |
| snowflake.&#8203;query.&#8203;hash_version               | The version of the query hash.                                                                                                                                                         | 1                    |           | task_history                    |
| snowflake.&#8203;query.&#8203;id                         | The unique identifier for the SQL query.                                                                                                                                               | query123             | stable    | task_history                    |
| snowflake.&#8203;query.&#8203;parametrized_hash          | The parameterized hash of the query.                                                                                                                                                   | param_hash123        | stable    | task_history                    |
| snowflake.&#8203;query.&#8203;parametrized_hash_version  | The version of the parameterized query hash.                                                                                                                                           | 1                    |           | task_history                    |
| snowflake.&#8203;schema.&#8203;id                        | The unique identifier for the schema.                                                                                                                                                  | 78901                |           | serverless_tasks, task_versions |
| snowflake.&#8203;task.&#8203;condition                   | The condition text of the task.                                                                                                                                                        | status = 'SUCCESS'   |           | task_versions, task_history     |
| snowflake.&#8203;task.&#8203;config.&#8203;allow_overlap | Indicates if overlapping execution is allowed.                                                                                                                                         | True                 |           | task_versions                   |
| snowflake.&#8203;task.&#8203;config.&#8203;id            | The configuration of the task.                                                                                                                                                         | config123            |           | task_history                    |
| snowflake.&#8203;task.&#8203;end_time                    | The end time of the task.                                                                                                                                                              | 1633046700000000000  |           | serverless_tasks                |
| snowflake.&#8203;task.&#8203;error_integration           | Name of the notification integration used to access Amazon Simple Notification Service (SNS), Google Pub/Sub, or Microsoft Azure Event Grid to relay error notifications for the task. | error_integration123 |           | task_versions                   |
| snowflake.&#8203;task.&#8203;graph.&#8203;root_id        | The root ID of the task graph.                                                                                                                                                         | root123              |           | task_versions, task_history     |
| snowflake.&#8203;task.&#8203;graph.&#8203;version        | The version of the task graph.                                                                                                                                                         | 1                    |           | task_versions, task_history     |
| snowflake.&#8203;task.&#8203;id                          | The unique identifier for the task.                                                                                                                                                    | 123456789            |           | serverless_tasks, task_versions |
| snowflake.&#8203;task.&#8203;instance_id                 | Internal/system<br>-generated identifier for the instance which the object belongs to.                                                                                                 | 987654321            | stable    | serverless_tasks                |
| snowflake.&#8203;task.&#8203;last_committed_on           | The last committed time of the task.                                                                                                                                                   | 1633046400000000000  |           | task_versions                   |
| snowflake.&#8203;task.&#8203;last_suspended_on           | The last suspended time of the task.                                                                                                                                                   | 1633046700000000000  |           | task_versions                   |
| snowflake.&#8203;task.&#8203;owner                       | The owner of the task.                                                                                                                                                                 | admin                |           | task_versions                   |
| snowflake.&#8203;task.&#8203;predecessors                | The predecessors of the task.                                                                                                                                                          | ['taskA', 'taskB']   |           | task_versions                   |
| snowflake.&#8203;task.&#8203;run.&#8203;attempt          | The attempt number of the task run.                                                                                                                                                    | 1                    | stable    | task_history                    |
| snowflake.&#8203;task.&#8203;run.&#8203;completed_time   | The completed time of the task run.                                                                                                                                                    | 1742824007586000000  | stable    | task_history                    |
| snowflake.&#8203;task.&#8203;run.&#8203;group_id         | The group ID of the task run.                                                                                                                                                          | group123             |           | task_history                    |
| snowflake.&#8203;task.&#8203;run.&#8203;id               | The unique identifier for the task run.                                                                                                                                                | 123456               |           | task_history                    |
| snowflake.&#8203;task.&#8203;run.&#8203;return_value     | Value set for the predecessor task in a task graph. The return value is explicitly set by calling the SYSTEM$SET_RETURN_VALUE function by the predecessor task.                        | 0                    |           | task_history                    |
| snowflake.&#8203;task.&#8203;run.&#8203;scheduled_from   | The source from which the task was scheduled.                                                                                                                                          | CRON                 | stable    | task_history                    |
| snowflake.&#8203;task.&#8203;run.&#8203;scheduled_time   | The scheduled time of the task run.                                                                                                                                                    | 1742821828016000000  | stable    | task_history                    |
| snowflake.&#8203;task.&#8203;run.&#8203;state            | The state of the task run.                                                                                                                                                             | RUNNING              | stable    | task_history                    |
| snowflake.&#8203;task.&#8203;schedule                    | The schedule of the task.                                                                                                                                                              | `0 0 * * *`          |           | task_versions                   |
| snowflake.&#8203;task.&#8203;start_time                  | The start time of the task.                                                                                                                                                            | 1633046400000000000  |           | serverless_tasks                |

### Metrics at the `Tasks` plugin

| Identifier                                         | Name                           | Unit   | Description                                                                               | Example | Stability | Context Name     |
| -------------------------------------------------- | ------------------------------ | ------ | ----------------------------------------------------------------------------------------- | ------- | --------- | ---------------- |
| snowflake.&#8203;credits.&#8203;used               | Snowflake credits used         | credit | The number of credits consumed during the START_TIME and END_TIME window.                 | 10      |           | serverless_tasks |
| snowflake.&#8203;task.&#8203;run.&#8203;cancelled  | Snowflake task runs cancelled  | count  | Number of Snowflake task runs that ended in CANCELLED state within the collection window. | 1       |           | openpipeline     |
| snowflake.&#8203;task.&#8203;run.&#8203;failed     | Snowflake task runs failed     | count  | Number of Snowflake task runs that ended in FAILED state within the collection window.    | 3       |           | openpipeline     |
| snowflake.&#8203;task.&#8203;run.&#8203;successful | Snowflake task runs successful | count  | Number of Snowflake task runs that ended in SUCCEEDED state within the collection window. | 142     |           | openpipeline     |

### Event timestamps at the `Tasks` plugin

| Identifier                                                          | Description                                                                                                                                                                                           | Example                                 | Stability | Context Name  |
| ------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | --------- | ------------- |
| snowflake.&#8203;event.&#8203;trigger                               | Additionally to sending logs, each entry in `EVENT_TIMESTAMPS` is sent as event with key set to `snowflake.event.trigger`, value to key from `EVENT_TIMESTAMPS` and `timestamp` set to the key value. | snowflake.task.graph.version.created_on |           | task_versions |
| snowflake.&#8203;task.&#8203;graph.&#8203;version.&#8203;created_on | The timestamp when the task graph version was created.                                                                                                                                                | 1633046400000000000                     | stable    | task_versions |

### DQL query examples for the `tasks` plugin

Plot the number of failed Snowflake task runs per task over time.

```dql
timeseries failed = sum(snowflake.task.run.failed), by: { snowflake.task.name, deployment.environment.name }
```

Compare successful, failed and cancelled Snowflake task runs per task over time.

```dql
timeseries {
  successful = sum(snowflake.task.run.successful),
  failed = sum(snowflake.task.run.failed),
  cancelled = sum(snowflake.task.run.cancelled)
},
  by: { snowflake.task.name, deployment.environment.name }
```

Plot credits consumed by Snowflake task runs per task over time.

```dql
timeseries credits = sum(snowflake.credits.used), by: { snowflake.task.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent tasks plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "tasks"
| sort timestamp desc
| limit 100
```

Fetch log entries for failed Snowflake task runs.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "tasks"
| filter snowflake.task.run.state == "FAILED"
| fields timestamp, snowflake.task.name, snowflake.warehouse.name, snowflake.task.run.state
| sort timestamp desc
| limit 50
```

Rank Snowflake tasks by number of recorded runs.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "tasks"
| filter isNotNull(snowflake.task.name)
| summarize { runs = count() }, by: { snowflake.task.name }
| sort runs desc
| limit 25
```

Fetch the most recent Dynatrace Snowflake Observability Agent tasks lifecycle events (task graph version anchors).

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "tasks"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent tasks lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "tasks"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

Inspect task lifecycle events with their task name and event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "tasks"
| filter isNotNull(snowflake.task.name)
| fields timestamp, snowflake.event.type, snowflake.task.name
| sort timestamp desc
| limit 25
```

<a name="trust_center_semantics_sec"></a>

## The `Trust Center` plugin semantics

[Show plugin description](PLUGINS.md#trust_center_info_sec)

All telemetry delivered by this plugin is reported as `dsoa.run.context == "trust_center"`.

### Dimensions at the `Trust Center` plugin

| Identifier                                                            | Description                                                                                        | Example        | Stability |
| --------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | -------------- | --------- |
| event.&#8203;category                                                 | The category of the event, such as 'Warning' or 'Vulnerability management', based on the severity. | Warning        |           |
| snowflake.&#8203;trust_center.&#8203;scanner.&#8203;id                | The unique identifier for the scanner used in the Trust Center.                                    | scanner123     | stable    |
| snowflake.&#8203;trust_center.&#8203;scanner.&#8203;package.&#8203;id | The unique identifier for the scanner package used in the Trust Center.                            | package123     |           |
| snowflake.&#8203;trust_center.&#8203;scanner.&#8203;type              | The type of scanner used in the Trust Center, such as 'CIS Benchmarks' or 'Threat Intelligence'.   | CIS Benchmarks | stable    |
| vulnerability.&#8203;risk.&#8203;level                                | The risk level of the vulnerability as reported by Snowflake Trust Center.                         | HIGH           |           |

### Attributes at the `Trust Center` plugin

| Identifier                                                              | Description                                                                             | Example                                                                   | Stability |
| ----------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- | --------- |
| event.&#8203;id                                                         | A unique identifier for the security event.                                             | 13825839647097210                                                         |           |
| event.&#8203;kind                                                       | The kind of event, in this case, 'SECURITY_EVENT'.                                      | SECURITY_EVENT                                                            | stable    |
| snowflake.&#8203;entity.&#8203;details                                  | Additional details about the entity involved in the event.                              | Contains user data                                                        | stable    |
| snowflake.&#8203;entity.&#8203;id                                       | The unique identifier for the entity involved in the event.                             | entity123                                                                 |           |
| snowflake.&#8203;entity.&#8203;name                                     | The name of the entity involved in the event.                                           | User Table                                                                | stable    |
| snowflake.&#8203;entity.&#8203;type                                     | The type of entity involved in the event, such as a table, view, or user.               | table                                                                     |           |
| snowflake.&#8203;error.&#8203;code                                      | The error code returned by the operation, if any.                                       | TRUST_CENTER_ERR001                                                       |           |
| snowflake.&#8203;status.&#8203;message                                  | The name and description of the scanner, providing additional details about the status. | 2.4 Ensure monitoring and alerting exist for password sign-in without MFA |           |
| snowflake.&#8203;trust_center.&#8203;scanner.&#8203;description         | A short description of the scanner used in the Trust Center.                            | Ensure monitoring and alerting exist for password sign-in without MFA     |           |
| snowflake.&#8203;trust_center.&#8203;scanner.&#8203;name                | The name of the scanner used in the Trust Center.                                       | 2.4                                                                       |           |
| snowflake.&#8203;trust_center.&#8203;scanner.&#8203;package.&#8203;name | The name of the scanner package used in the Trust Center.                               | CIS Package                                                               |           |

### Metrics at the `Trust Center` plugin

| Identifier                                    | Name                                  | Unit  | Description                                                     | Example | Stability |
| --------------------------------------------- | ------------------------------------- | ----- | --------------------------------------------------------------- | ------- | --------- |
| snowflake.&#8203;trust_center.&#8203;findings | Snowflake Trust Center findings count | count | The total number of findings at risk identified by the scanner. | 10      |           |

### DQL query examples for the `trust_center` plugin

Plot the number of Trust Center findings by risk level over time.

```dql
timeseries val = sum(snowflake.trust_center.findings), by: { vulnerability.risk.level, deployment.environment.name }
```

Plot the number of Trust Center findings by scanner type over time.

```dql
timeseries val = sum(snowflake.trust_center.findings),
  by: { snowflake.trust_center.scanner.type, deployment.environment.name }
```

Plot Trust Center findings by security category over time.

```dql
timeseries findings = sum(snowflake.trust_center.findings), by: { event.category, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent trust_center plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "trust_center"
| sort timestamp desc
| limit 100
```

Fetch critical-severity Trust Center findings reported by the trust_center plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "trust_center"
| filter vulnerability.risk.level == "CRITICAL"
| sort timestamp desc
| limit 50
```

Break down Trust Center findings by scanner type and risk level.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "trust_center"
| summarize { findings = count() }, by: { snowflake.trust_center.scanner.type, vulnerability.risk.level }
| sort findings desc
| limit 25
```

<a name="users_semantics_sec"></a>

## The `Users` plugin semantics

[Show plugin description](PLUGINS.md#users_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Users` plugin

| Identifier     | Description                                                  | Example | Stability    | Context Name |
| -------------- | ------------------------------------------------------------ | ------- | ------------ | ------------ |
| db.&#8203;user | The name of the database user associated with the operation. | admin   | experimental | users        |

### Attributes at the `Users` plugin

| Identifier                                                      | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Example                                        | Stability | Context Name                        |
| --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------- | --------- | ----------------------------------- |
| snowflake.&#8203;user.&#8203;bypass_mfa_until                   | The time until which the user can bypass MFA. Epoch nanoseconds timestamp.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 1620213179885000000                            |           | users                               |
| snowflake.&#8203;user.&#8203;comment                            | Any comments associated with the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | New user account                               |           | users                               |
| snowflake.&#8203;user.&#8203;default.&#8203;namespace           | The default namespace for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | PUBLIC                                         | stable    | users                               |
| snowflake.&#8203;user.&#8203;default.&#8203;role                | The default role for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | SYSADMIN                                       | stable    | users                               |
| snowflake.&#8203;user.&#8203;default.&#8203;secondary_role      | The default secondary role for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | SECURITYADMIN                                  | stable    | users                               |
| snowflake.&#8203;user.&#8203;default.&#8203;warehouse           | The default warehouse for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | COMPUTE_WH                                     | stable    | users                               |
| snowflake.&#8203;user.&#8203;display_name                       | The display name of the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | John Doe                                       |           | users                               |
| snowflake.&#8203;user.&#8203;email                              | The email address of the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | `jdoe@example.com`                             |           | users                               |
| snowflake.&#8203;user.&#8203;expires_at                         | The expiration date of the user account.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 1620213179885000000                            |           | users                               |
| snowflake.&#8203;user.&#8203;ext_authn.&#8203;duo               | Indicates if Duo authentication is enabled for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | True                                           | stable    | users                               |
| snowflake.&#8203;user.&#8203;ext_authn.&#8203;uid               | The external authentication UID for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | ext123                                         | stable    | users                               |
| snowflake.&#8203;user.&#8203;has_mfa                            | Indicates if the user is enrolled for multi<br>-factor authentication.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | True                                           | stable    | users                               |
| snowflake.&#8203;user.&#8203;has_password                       | Indicates if the user has a password set.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | True                                           | stable    | users                               |
| snowflake.&#8203;user.&#8203;has_pat                            | Indicates if a programmatic access token has been generated for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | True                                           | stable    | users                               |
| snowflake.&#8203;user.&#8203;has_rsa                            | Indicates if RSA public key authentication is configured for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | True                                           | stable    | users                               |
| snowflake.&#8203;user.&#8203;has_workload_identity              | Indicates if workload identity federation is configured for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | True                                           |           | users                               |
| snowflake.&#8203;user.&#8203;id                                 | The unique identifier for the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 12345                                          |           | users                               |
| snowflake.&#8203;user.&#8203;is_disabled                        | Indicates if the user account is disabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | False                                          | stable    | users                               |
| snowflake.&#8203;user.&#8203;is_from_organization               | Indicates if the user was imported from a global organization.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | True                                           |           | users                               |
| snowflake.&#8203;user.&#8203;is_locked                          | Indicates if the user account is locked by Snowflake.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | False                                          | stable    | users                               |
| snowflake.&#8203;user.&#8203;locked_until_time                  | The time until which the user account is locked.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1615479617866000000                            |           | users                               |
| snowflake.&#8203;user.&#8203;must_change_password               | Indicates if the user must change their password.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | True                                           |           | users                               |
| snowflake.&#8203;user.&#8203;name.&#8203;first                  | The first name of the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | John                                           | stable    | users                               |
| snowflake.&#8203;user.&#8203;name.&#8203;last                   | The last name of the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Doe                                            | stable    | users                               |
| snowflake.&#8203;user.&#8203;name.&#8203;login                  | The login name of the user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | jdoe                                           |           | users                               |
| snowflake.&#8203;user.&#8203;owner                              | The role that owns the user account.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | ACCOUNTADMIN                                   | stable    | users                               |
| snowflake.&#8203;user.&#8203;privilege.&#8203;granted_by        | Array of all roles which granted grants to a user for a privilege.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | [['ACCOUNTADMIN']]                             |           | users_all_privileges                |
| snowflake.&#8203;user.&#8203;privilege.&#8203;grants_on         | List of all objects of given type on which given privilege was given; both object type and privilege are reported as `snowflake.user.privilege.name`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | [['TRUST_CENTER_ADMIN', 'COMPUTE_WH']]         |           | users_all_privileges                |
| snowflake.&#8203;user.&#8203;privilege.&#8203;name              | Name of the privilege and type of object this privilege granted on to the user or role. Composed as `privilege:granted_on_object`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | CREATE SERVICE:SCHEMA                          | stable    | users_all_privileges                |
| snowflake.&#8203;user.&#8203;roles.&#8203;all                   | Comma separated list of all roles granted to a user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | SNOWFLAKE_FINANCE,MONITORING                   |           | users_all_roles                     |
| snowflake.&#8203;user.&#8203;roles.&#8203;direct.&#8203;list    | List of all direct roles granted to user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | [['DEVOPS_ROLE', 'SYSADMIN', 'ACCOUNTADMIN']]  | stable    | users_direct_roles                  |
| snowflake.&#8203;user.&#8203;roles.&#8203;direct.&#8203;removed | Name of the role that was revoked from user.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | ACCOUNTADMIN                                   | stable    | users_removed_direct_roles          |
| snowflake.&#8203;user.&#8203;roles.&#8203;granted_by            | Array of admin roles that were used to grant current list of user roles.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | [['DEMIGOD', 'SECURITYADMIN', 'ACCOUNTADMIN']] |           | users_all_roles, users_direct_roles |
| snowflake.&#8203;user.&#8203;type                               | Specifies the type of user <br> Possible values: <ul><li> `PERSON` — Human interactive user, <li> `SERVICE` — Non-interactive integration user; cannot authenticate via password or SAML, cannot enroll in MFA. Recommended for all automated service accounts, <li> `LEGACY_SERVICE` — Non-interactive integration user that, unlike SERVICE, still permits password and SAML authentication. Deprecated — migrate to SERVICE type, <li> `SNOWFLAKE_SERVICE` — System-managed user automatically created for each Snowpark Container Services (SPCS) service; cannot be created or converted by administrators</ul> Additional values may be present. | LEGACY_SERVICE                                 | stable    | users                               |

### Event timestamps at the `Users` plugin

| Identifier                                                         | Description                                                                                                                                                                                           | Example                           | Stability | Context Name                                                                                 |
| ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------- | --------- | -------------------------------------------------------------------------------------------- |
| snowflake.&#8203;event.&#8203;trigger                              | Additionally to sending logs, each entry in `EVENT_TIMESTAMPS` is sent as event with key set to `snowflake.event.trigger`, value to key from `EVENT_TIMESTAMPS` and `timestamp` set to the key value. | snowflake.user.last_success_login |           | users, users_all_privileges, users_all_roles, users_direct_roles, users_removed_direct_roles |
| snowflake.&#8203;user.&#8203;created_on                            | The timestamp of the user account creation.                                                                                                                                                           | 1651830381846000000               |           | users                                                                                        |
| snowflake.&#8203;user.&#8203;deleted_on                            | The timestamp of the user account deletion.                                                                                                                                                           | 1615219846384000000               |           | users                                                                                        |
| snowflake.&#8203;user.&#8203;last_success_login                    | The timestamp of the last successful login by the user.                                                                                                                                               | 1732181350954000000               | stable    | users                                                                                        |
| snowflake.&#8203;user.&#8203;password_last_set_time                | The timestamp of the last password change for the user.                                                                                                                                               | 1615219848053000000               |           | users                                                                                        |
| snowflake.&#8203;user.&#8203;privilege.&#8203;last_altered         | The timestamp of the last alteration to the user's privileges.                                                                                                                                        | 1732181350954000000               |           | users_all_privileges                                                                         |
| snowflake.&#8203;user.&#8203;roles.&#8203;direct.&#8203;removed_on | The timestamp of the last removal of a direct role from the user.                                                                                                                                     | 1718260900411000000               |           | users_removed_direct_roles                                                                   |
| snowflake.&#8203;user.&#8203;roles.&#8203;last_altered             | The timestamp of the last alteration to the roles granted to the user.                                                                                                                                | 1718260900411000000               |           | users_all_roles, users_direct_roles                                                          |

### DQL query examples for the `users` plugin

Fetch the 100 most recent Dynatrace Snowflake Observability Agent users plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "users"
| sort timestamp desc
| limit 100
```

Fetch log entries for disabled Snowflake users from the users plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "users"
| filter snowflake.user.is_disabled == "true"
| sort timestamp desc
| limit 50
```

Fetch log entries for Snowflake users without MFA enabled.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "users"
| filter snowflake.user.has_mfa == "false"
| sort timestamp desc
| limit 50
```

Fetch recent Dynatrace Snowflake Observability Agent users lifecycle events.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "users"
| sort timestamp desc
| limit 20
```

Fetch the most recent Dynatrace Snowflake Observability Agent users lifecycle events (creation, deletion and role-change anchors).

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "users"
| sort timestamp desc
| limit 50
```

Count Dynatrace Snowflake Observability Agent users lifecycle events grouped by event type.

```dql
fetch events
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "users"
| summarize { events = count() }, by: { snowflake.event.type }
| sort events desc
```

<a name="warehouse_usage_semantics_sec"></a>

## The `Warehouse Usage` plugin semantics

[Show plugin description](PLUGINS.md#warehouse_usage_info_sec)

This plugin delivers telemetry in multiple contexts. To filter by one of plugin's context names (reported as `dsoa.run.context`), please
check the `Context Name` column below.

### Dimensions at the `Warehouse Usage` plugin

| Identifier                                           | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Example         | Stability | Context Name                                                    |
| ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | --------- | --------------------------------------------------------------- |
| snowflake.&#8203;warehouse.&#8203;event.&#8203;name  | The name of the event. <br> Possible values: <ul><li> `ALTER_WAREHOUSE` — A warehouse property was modified via ALTER WAREHOUSE (for example, size, auto-suspend timeout, comment), <li> `CREATE_WAREHOUSE` — A new virtual warehouse was created, <li> `DROP_WAREHOUSE` — A virtual warehouse was dropped and its compute resources released, <li> `RESUME_CLUSTER` — An individual cluster within a multi-cluster warehouse was resumed to meet increased demand, <li> `RESUME_WAREHOUSE` — The warehouse transitioned from SUSPENDED to STARTED, reprovisioning compute resources, <li> `SUSPEND_CLUSTER` — An individual cluster within a multi-cluster warehouse was suspended due to reduced demand, <li> `SUSPEND_WAREHOUSE` — The warehouse transitioned from STARTED to SUSPENDED, deallocating all compute resources, <li> `WAREHOUSE_CONSISTENT` — All pending state changes for the warehouse have settled; emitted as the final event in a multi-step operation sequence</ul> Additional values may be present. | WAREHOUSE_START | stable    | warehouse_usage                                                 |
| snowflake.&#8203;warehouse.&#8203;event.&#8203;state | The state of the event, such as STARTED or COMPLETED. <br> Possible values: <ul><li> `STARTED` — The warehouse operation has been initiated and is in progress; a COMPLETED or further STARTED event will follow, <li> `COMPLETED` — The warehouse operation completed atomically with no further pending state changes</ul> Additional values may be present.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | STARTED         | stable    | warehouse_usage                                                 |
| snowflake.&#8203;warehouse.&#8203;name               | The name of the Snowflake warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | COMPUTE_WH      | stable    | warehouse_usage, warehouse_usage_load, warehouse_usage_metering |

### Attributes at the `Warehouse Usage` plugin

| Identifier                                              | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Example      | Stability    | Context Name                                                    |
| ------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | ------------ | --------------------------------------------------------------- |
| db.&#8203;user                                          | The name of the database user associated with the operation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | admin        | experimental | warehouse_usage                                                 |
| snowflake.&#8203;query.&#8203;id                        | The unique identifier for the query associated with the event.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | query123     | stable       | warehouse_usage                                                 |
| snowflake.&#8203;role.&#8203;name                       | The name of the Snowflake role associated with the operation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | SYSADMIN     | stable       | warehouse_usage                                                 |
| snowflake.&#8203;warehouse.&#8203;cluster.&#8203;number | The number of the cluster within the warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1            | stable       | warehouse_usage                                                 |
| snowflake.&#8203;warehouse.&#8203;clusters.&#8203;count | The number of clusters in the warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 2            | stable       | warehouse_usage                                                 |
| snowflake.&#8203;warehouse.&#8203;event.&#8203;reason   | The reason for the event. <br> Possible values: <ul><li> `RESOURCE_MONITOR_SUSPEND` — Warehouse was suspended because a resource monitor reached its SUSPEND or SUSPEND_IMMEDIATE threshold, <li> `WAREHOUSE_AUTORESUME` — Warehouse resumed automatically because AUTO_RESUME is enabled and a SQL statement was submitted while suspended, <li> `WAREHOUSE_AUTOSUSPEND` — Warehouse suspended automatically after the configured AUTO_SUSPEND inactivity period elapsed, <li> `WAREHOUSE_RESUME` — Warehouse was resumed explicitly via ALTER WAREHOUSE RESUME or a user-initiated action, <li> `WAREHOUSE_SUSPEND` — Warehouse was suspended explicitly via ALTER WAREHOUSE SUSPEND or a user-initiated action</ul> Additional values may be present.                                                                                                                                                                          | USER_REQUEST |              | warehouse_usage                                                 |
| snowflake.&#8203;warehouse.&#8203;id                    | The unique identifier for the warehouse.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 12345        |              | warehouse_usage, warehouse_usage_load, warehouse_usage_metering |
| snowflake.&#8203;warehouse.&#8203;size                  | The size of the warehouse. <br> Possible values: <ul><li> `X-SMALL` — Smallest warehouse size; 1 credit/hour. Default size when creating a warehouse via SQL or Snowsight, <li> `SMALL` — 2 credits/hour; double the compute resources of X-Small, <li> `MEDIUM` — 4 credits/hour; suited for moderate-complexity queries and concurrent workloads, <li> `LARGE` — 8 credits/hour; provides substantially more compute resources per cluster for complex queries, <li> `X-LARGE` — 16 credits/hour; suitable for large-scale ETL and analytics, <li> `2X-LARGE` — 32 credits/hour; credit consumption doubles at each step from X-Large, <li> `3X-LARGE` — 64 credits/hour, <li> `4X-LARGE` — 128 credits/hour, <li> `5X-LARGE` — 256 credits/hour; generally available on AWS and Azure, <li> `6X-LARGE` — 512 credits/hour; largest available size, generally available on AWS and Azure</ul> Additional values may be present. | X-SMALL      | stable       | warehouse_usage                                                 |

### Metrics at the `Warehouse Usage` plugin

| Identifier                                              | Name                                         | Unit   | Description                                                  | Example | Stability | Context Name             |
| ------------------------------------------------------- | -------------------------------------------- | ------ | ------------------------------------------------------------ | ------- | --------- | ------------------------ |
| snowflake.&#8203;credits.&#8203;cloud_services          | Snowflake cloud services credits used        | credit | The number of credits used for cloud services.               | 2       |           | warehouse_usage_metering |
| snowflake.&#8203;credits.&#8203;compute                 | Snowflake compute credits used               | credit | The number of credits used for compute.                      | 8       |           | warehouse_usage_metering |
| snowflake.&#8203;credits.&#8203;used                    | Snowflake credits used                       | credit | The number of credits consumed.                              | 10      |           | warehouse_usage_metering |
| snowflake.&#8203;load.&#8203;blocked                    | Snowflake average blocked queries            | count  | The average number of queries blocked by a transaction lock. | 0       |           | warehouse_usage_load     |
| snowflake.&#8203;load.&#8203;queued.&#8203;overloaded   | Snowflake queries queued due to overload     | count  | The average number of queries queued due to load.            | 2       |           | warehouse_usage_load     |
| snowflake.&#8203;load.&#8203;queued.&#8203;provisioning | Snowflake queries queued during provisioning | count  | The average number of queries queued due to provisioning.    | 1       |           | warehouse_usage_load     |
| snowflake.&#8203;load.&#8203;running                    | Snowflake queries running                    | count  | The average number of running queries.                       | 5       |           | warehouse_usage_load     |

### DQL query examples for the `warehouse_usage` plugin

Plot Snowflake compute credit consumption per warehouse over time.

```dql
timeseries credits = sum(snowflake.credits.compute), by: { snowflake.warehouse.name, deployment.environment.name }
```

Plot average number of running queries per warehouse over time.

```dql
timeseries load = avg(snowflake.load.running), by: { snowflake.warehouse.name, deployment.environment.name }
```

Compare running, overload-queued and blocked query load per Snowflake warehouse over time.

```dql
timeseries {
  running = avg(snowflake.load.running),
  queued_overloaded = avg(snowflake.load.queued.overloaded),
  blocked = avg(snowflake.load.blocked)
},
  by: { snowflake.warehouse.name, deployment.environment.name }
```

Fetch the 100 most recent Dynatrace Snowflake Observability Agent warehouse_usage plugin log entries from Grail.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "warehouse_usage"
| sort timestamp desc
| limit 100
```

Inspect Snowflake warehouse state-change events (start, resume, suspend) from the warehouse_usage plugin.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "warehouse_usage"
| filter isNotNull(snowflake.warehouse.name)
| fields timestamp, snowflake.warehouse.name, snowflake.warehouse.event.name, snowflake.warehouse.event.state
| sort timestamp desc
| limit 50
```

Count Snowflake warehouse state-change events grouped by warehouse and event type.

```dql
fetch logs
| filter db.system == "snowflake"
| filter dsoa.run.plugin == "warehouse_usage"
| filter isNotNull(snowflake.warehouse.name)
| summarize { events = count() }, by: { snowflake.warehouse.name, snowflake.warehouse.event.name }
| sort events desc
| limit 25
```
