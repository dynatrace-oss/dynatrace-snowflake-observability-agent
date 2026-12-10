# Runbook: Signal delivery SLO

> **Last updated:** 2026-12-01

| Field         | Value                                                                                                     |
|---------------|-----------------------------------------------------------------------------------------------------------|
| Owner (team)  | team-data-observability                                                                                   |
| Last reviewed | 2026-12-07                                                                                                |
| Scenario      | The signal delivery success rate SLO (records delivered to Dynatrace / records attempted) is below target |

- [Detection](#detection)
- [Impact](#impact)
- [Who can see what](#who-can-see-what)
- [Diagnosis](#diagnosis)
  - [Level 1: SFM tenant access only](#level-1-sfm-tenant-access-only)
  - [Level 2: SFM tenant and the failing tenant](#level-2-sfm-tenant-and-the-failing-tenant)
- [Mitigation](#mitigation)
- [Verification](#verification)
- [Escalation and evidence](#escalation-and-evidence)

## Detection

- SLO definition: `Signal delivery Success Rate`
- Dashboard: [DSOA Adoption](https://dre63214.apps.dynatrace.com/ui/apps/dynatrace.dashboards/document/monaco-8b9748ac-ebac-3a99-9fc4-ab4144b3996f)
- Typical symptoms (user-visible and technical):
  - telemetry (logs, metrics, spans, events, business events) is missing or late in the customer's dashboards
  - `delivered` is lower than `attempted` for a signal in the heartbeat export statistics
  - agent tasks are reported as failed, or the agent logs `Too many failed attempts to send data to Dynatrace`

## Impact

- Users do not see their data flowing in from Snowflake to Dynatrace, completely or for some signals.
- How to classify severity: check how many tenants are affected, how many signals fail together and since which agent
  version.
  - All signals on many tenants at the same time: likely a Dynatrace platform incident (ingest, OpenPipeline). High
    severity.
  - One signal on many tenants, starting with a new version install: likely a regression in how the agent exports that
    signal. High severity.
  - One or a few tenants: likely a tenant-side cause (token, tenant URL, network, quotas) or a customer-specific
    plugin problem. Lower severity, handled per customer.

## Who can see what

The agent reports delivery in two independent ways. Which one you can use depends on the access you have.

| Source                                     | Where it lands                     | Granularity                                                                                                       |
|--------------------------------------------|------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| `User-Agent` of the `heartbeat` plugin     | SFM (DSOA self-monitoring) tenant  | Per environment, agent version and signal (`hb=l\|s\|m\|e\|d\|b`); runs per task (`tk=`). **No plugin, no error** |
| Metrics `dsoa.heartbeat.export.*` and logs | The customer's own (target) tenant | Per plugin and signal, with the error messages of the agent                                                       |

The `User-Agent` reports are empty requests to the metrics endpoint (answered with `400`; only the header matters). They
are routed to the SFM tenant and are **not stored on the target tenant**. They are only sent when
`plugins.heartbeat.report_via_user_agent` is not `false`. The format and limits are described in
[Heartbeat summary in the User-Agent](../src/dtagent/plugins/heartbeat.config/readme.md#heartbeat-summary-in-the-user-agent).

## Diagnosis

### Level 1: SFM tenant access only

Use this when the SLO fires and you do not (yet) have access to the failing tenant. It answers *where* and *since when*
delivery degrades, not *why*.

How to read the reports (all reports are complete on their own):

- `hb=l|s|m|e|d|b`: records of a signal (logs, spans, metrics, events, davis events, bizevents). `exp` is attempted and
  `dlv` is delivered **since the previous report**, so sum them.
- `hb=t`: task runs in the configured window (`exp`, `ok`, `fail`). These are window totals, so use the **latest**
  report, do not sum.
- `tk=<task>`: one report per task, `exp` expected and `ok` succeeded runs in the window; latest report only. `exp` is
  left out when the schedule cannot be evaluated.
- The environment is cut to 16 characters, there is no `plugin` segment, and the time of a report is the time the
  request arrived (the heartbeat runs once a day, 06:00 UTC by default).

1. Find the signals and environments with a low success rate:

   ```dql
    fetch logs, from: now()-48h
        , bucket: {"custom_sen_low_logs_haproxy"}
        , scanLimitGBytes: -1
    | filter log.source == "/var/log/haproxy/haproxy.log"
    | filter contains(content, "dsoa")
    | filter contains(content, "/api/v2/metrics/ingest" )
    | parse content, """LD ']: ' IP:client.address ':' LONG:client.port ' '"""
    | parse content, """LD 'HTTP_STATUS ' LONG:http.response.status_code ' ' LONG:http.response.body.size ' '"""
    | parse content, """LD '{' LD{0,}:user_agent.original '|' LD{0,}:http.request.header.cl '|' LD{0,}:haproxy.tab_id  '|' LD{0,}:http.request.header.xff '|' LD{0,}:haproxy.grail_routing_key,  '|' LD{0,}:server.address '}' SPACE* '{' LD{0,}:http.response.headers '}'"""
    | parse server.address, """LD:dt.entity.tenant '.'"""
    | parse user_agent.original, "'dsoa/' LD:version ';env=' LD:env ';hb=' LD:signal ';exp=' LONG:attempted ';dlv=' LONG:delivered"
    | filter isNotNull(signal) and in(signal, array("l", "s", "m", "e", "d", "b"))
    | summarize attempted = sum(attempted), delivered = sum(delivered), by: {version, env, signal, server.address}
    | fieldsAdd failed = attempted - delivered, success_rate_pct = round(100.0 * delivered / attempted, decimals: 2)
    | filter attempted > 0
    | sort success_rate_pct asc
   ```

2. Find when it started (compare with the agent version and with a deployment):

   ```dql
   fetch logs, from: now()-48h
        , bucket: {"custom_sen_low_logs_haproxy"}
        , scanLimitGBytes: -1
    | filter log.source == "/var/log/haproxy/haproxy.log"
    | filter contains(content, "dsoa")
    | filter contains(content, "/api/v2/metrics/ingest" )
    | parse content, """LD ']: ' IP:client.address ':' LONG:client.port ' '"""
    | parse content, """LD 'HTTP_STATUS ' LONG:http.response.status_code ' ' LONG:http.response.body.size ' '"""
    | parse content, """LD '{' LD{0,}:user_agent.original '|' LD{0,}:http.request.header.cl '|' LD{0,}:haproxy.tab_id  '|' LD{0,}:http.request.header.xff '|' LD{0,}:haproxy.grail_routing_key,  '|' LD{0,}:server.address '}' SPACE* '{' LD{0,}:http.response.headers '}'"""
    | parse server.address, """LD:dt.entity.tenant '.'"""
    | parse user_agent.original, "'dsoa/' LD:version ';env=' LD:env ';hb=' LD:signal ';exp=' LONG:attempted ';dlv=' LONG:delivered"
    | filter isNotNull(signal) and in(signal, array("l", "s", "m", "e", "d", "b"))
    | summarize attempted = sum(attempted), delivered = sum(delivered),
       by: {day = bin(timestamp, 1d), version, env, signal}
    | fieldsAdd success_rate_pct = round(100.0 * delivered / attempted, decimals: 2)
    | sort day asc
   ```

3. Check that tasks run as expected (latest report per task):

   ```dql
   fetch logs, from: now()-48h
     , bucket: {"custom_sen_low_logs_haproxy"}
     , scanLimitGBytes: -1
   | filter log.source == "/var/log/haproxy/haproxy.log"
   | filter contains(content, "dsoa")
   | filter contains(content, "/api/v2/metrics/ingest" )
   | parse content, """LD ']: ' IP:client.address ':' LONG:client.port ' '"""
   | parse content, """LD 'HTTP_STATUS ' LONG:http.response.status_code ' ' LONG:http.response.body.size ' '"""
   | parse content, """LD '{' LD{0,}:user_agent.original '|' LD{0,}:http.request.header.cl '|' LD{0,}:haproxy.tab_id  '|' LD{0,}:http.request.header.xff '|' LD{0,}:haproxy.grail_routing_key,  '|' LD{0,}:server.address '}' SPACE* '{' LD{0,}:http.response.headers '}'"""
   | parse server.address, """LD:dt.entity.tenant '.'"""
   | parse user_agent.original, "'dsoa/' LD:version ';env=' LD:env ';tk=' LD:task (';exp=' LONG:expected)? ';ok=' LONG:succeeded"
   | filter isNotNull(task)
   | sort timestamp asc
   | summarize expected = takeLast(expected), succeeded = takeLast(succeeded), by: {version, env, task}
   | filter expected > succeeded
   ```

4. Check for environments that stopped reporting (the agent or its heartbeat is down, or the reports were switched off):

   ```dql
   fetch logs, from: now()-7d
     , bucket: {"custom_sen_low_logs_haproxy"}
     , scanLimitGBytes: -1
   | filter log.source == "/var/log/haproxy/haproxy.log"
   | filter contains(content, "dsoa")
   | filter contains(content, "/api/v2/metrics/ingest" )
   | parse content, """LD ']: ' IP:client.address ':' LONG:client.port ' '"""
   | parse content, """LD 'HTTP_STATUS ' LONG:http.response.status_code ' ' LONG:http.response.body.size ' '"""
   | parse content, """LD '{' LD{0,}:user_agent.original '|' LD{0,}:http.request.header.cl '|' LD{0,}:haproxy.tab_id  '|' LD{0,}:http.request.header.xff '|' LD{0,}:haproxy.grail_routing_key,  '|' LD{0,}:server.address '}' SPACE* '{' LD{0,}:http.response.headers '}'"""
   | parse server.address, """LD:dt.entity.tenant '.'"""
   | parse user_agent.original, "'dsoa/' LD:version ';env=' LD:env ';hb=' LD:report"
   | filter isNotNull(report)
   | summarize last_report = max(timestamp), by: {env, version}
   | filter last_report < now() - 26h
   ```

Classify with the severity guidance in [Impact](#impact):

| What the reports show                                         | Likely cause                                                                         |
|---------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Many environments, all signals, same time                     | Dynatrace platform incident. Check the platform status.                              |
| Many environments, one signal, starting with one `version`    | A regression in that release's export of the signal.                                 |
| One environment, all signals                                  | A tenant-side cause: token, tenant URL, network, ingest limits.                      |
| One environment, one signal                                   | A tenant-side limit or a customer-specific plugin that produces that signal.         |
| Tasks with `expected > succeeded`, signals still `dlv == exp` | Not a delivery problem: tasks fail or are suspended before they send. Go to level 2. |
| An environment without recent reports                         | The agent is down, the heartbeat is disabled, or the reports are switched off.       |

What you cannot get from the SFM tenant: the plugin, the error message and the reason. For these you need the failing
tenant (or the customer), see level 2. Hand over the evidence from [Escalation and evidence](#escalation-and-evidence)
to whoever has that access.

### Level 2: SFM tenant and the failing tenant

Use the results of level 1 to pick the environment and the time frame. Run the queries below **on the failing
(target) tenant**; replace `<env>` with the `deployment.environment.name` of the agent.

1. Success rate per plugin and signal (the heartbeat reports daily, so use daily buckets):

   ```dql
   timeseries {
       attempted = sum(dsoa.heartbeat.export.attempted),
       delivered = sum(dsoa.heartbeat.export.delivered)
     },
     by: { dsoa.export.plugin, dsoa.export.signal, deployment.environment.name },
     interval: 1d,
     from: now()-14d
   | filter deployment.environment.name == "<env>"
   | fieldsAdd attempted_total = arraySum(attempted), delivered_total = arraySum(delivered)
   | fieldsAdd failed_total = attempted_total - delivered_total,
               success_rate_pct = round(100.0 * delivered_total / attempted_total, decimals: 2)
   | sort success_rate_pct asc
   ```

   A reported interval can be counted twice when the heartbeat delivered its telemetry but could not mark it as reported;
   the ratio stays correct. See [Export success rate](../src/dtagent/plugins/heartbeat.config/readme.md#export-success-rate).

2. Tasks that are missing, suspended, unexpected or drifted (the heartbeat flags):

   ```dql
   fetch logs, from: now()-48h
   | filter db.system == "snowflake" and dsoa.run.plugin == "heartbeat"
   | filter dsoa.heartbeat.is_missing == true or dsoa.heartbeat.is_unexpected == true
       or dsoa.heartbeat.is_suspended == true or dsoa.heartbeat.has_schedule_drift == true
   | fields timestamp, dsoa.heartbeat.task, dsoa.heartbeat.actual_state, dsoa.heartbeat.configured_schedule, dsoa.heartbeat.actual_schedule
   | sort timestamp desc
   ```

3. Task executions that failed:

   ```dql
   fetch bizevents, from: now()-48h
   | filter db.system == "snowflake" and deployment.environment.name == "<env>"
   | filter dsoa.run.context == "self_monitoring" and dsoa.task.exec.status == "FAILED"
   | summarize failures = count(), last = max(timestamp), by: {dsoa.task.name}
   | sort failures desc
   ```

4. Errors and warnings the agent logged, with the Dynatrace response (`error code`, `reason`, `response`). The exporters
   report HTTP failures at `WARN` as well as `ERROR`, and the messages written through the agent's Python logger do not
   carry the affected plugin: they reach Dynatrace through the `event_log` plugin, so `dsoa.run.plugin` is `event_log`
   for them. Run both queries:

   Logs of the plugin runs:

   ```dql
   fetch logs, from: now()-48h
   | filter db.system == "snowflake" and deployment.environment.name == "<env>"
   | filter in(loglevel, array("ERROR", "WARN"))
   | summarize count = count(), first = min(timestamp), last = max(timestamp), by: {loglevel, dsoa.run.plugin, content}
   | sort count desc
   ```

   Records forwarded by the `event_log` plugin (the agent's own logger; the plugin name is only in the message text, and
   they arrive after the next `event_log` run):

   ```dql
   fetch logs, from: now()-48h
   | filter db.system == "snowflake" and deployment.environment.name == "<env>"
   | filter dsoa.run.plugin == "event_log" and in(loglevel, array("ERROR", "WARN"))
   | summarize count = count(), first = min(timestamp), last = max(timestamp), by: {loglevel, content}
   | sort count desc
   ```

5. Dynatrace ingest warnings, and problems while the agent read data from Snowflake. The first one points to records that
   Dynatrace rejected; the second one is not a delivery problem, but it makes `attempted` drop:

   ```dql
   fetch bizevents, from: now()-48h
   | filter db.system == "snowflake" and deployment.environment.name == "<env>"
   | filter in(event.type, array("dsoa.ingest.warning", "dsoa.acquisition.problem"))
   | summarize count = count(), by: {event.type, dsoa.run.plugin}
   | sort count desc
   ```

6. If the target tenant receives nothing at all, the agent cannot report to it. Check the agent from the Snowflake side,
   as described in [Troubleshooting: No Data in Dynatrace](debug/no-data-in-dt/readme.md) (event log in
   `DTAGENT_DB.STATUS.EVENT_LOG`, connection errors, tenant URL, manual run of a plugin).

Classify the cause from the error in step 4 and the numbers in step 1:

| Dynatrace response or symptom                                    | Likely cause                                                                                                       |
|------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| `401` or `403`                                                   | The API token is wrong, expired or lacks the scopes for the failing signal.                                        |
| `404`, or only events/bizevents fail                             | Wrong tenant URL (`core.dynatrace_tenant_address`), or a tenant without a DPS subscription (events and bizevents). |
| `400` on one signal, after an upgrade                            | A payload regression of that release for the signal (field, unit or format rejected).                              |
| `429`, `502`, `503`                                              | Throttling or a Dynatrace-side problem. Events are retried and resent, so delivery catches up when it recovers.    |
| Connection error or timeout                                      | The network rule or egress from Snowflake to the tenant, or the tenant is unreachable.                             |
| No errors, `delivered < attempted`, `dsoa.ingest.warning` events | Dynatrace rejected part of the records (for example, a limit or an invalid attribute). Check the warning details.  |
| `attempted` drops, `dsoa.acquisition.problem` events             | Snowflake-side errors (missing view, permissions), not delivery.                                                   |
| `Too many failed attempts to send data to Dynatrace`             | The run was aborted after repeated failures; the response of the last attempt is in the same message.              |

## Mitigation

- **Dynatrace platform incident**: nothing to change in the agent. Follow the platform incident and, once it is
  resolved, confirm that delivery recovers. Events that could not be sent are resent, and statistics of runs during an
  outage are reported by the next successful heartbeat. Record the incident when reviewing the SLO's error budget.
- **Regression in a release**: fix the export and publish a fix release, or redeploy the previous release
  (`./scripts/deploy/deploy.sh --env=<env> --scope=setup,plugins,config,agents --options=skip_confirm` from the previous
  version) on the affected Snowflake tenants. Do not use `--scope=all` for the rollback: it also reruns the `init` and
  `admin` scripts, which change account-level settings. For example, with the `query_history` plugin enabled, `init`
  sets `ENABLE_UNREDACTED_QUERY_SYNTAX_ERROR=TRUE` and would silently reverse a customer's decision to disable it for
  privacy, allowing failed SQL text with credentials or other sensitive values to appear in error messages. If the
  release changed the schema or account-level objects, review those changes separately and apply them deliberately
  with `--scope=init` or `--scope=admin`.
- **Invalid or expired token, missing scopes**: create a token with the scopes the agent needs (see
  [INSTALL.md](INSTALL.md)), provide it in `DTAGENT_TOKEN` and redeploy with `--scope=apikey`, which stores it in the
  Snowflake secret. Changing the configuration alone does not replace the token the agent uses. No release is needed.
- **Wrong tenant URL or a non-DPS tenant**: correct `core.dynatrace_tenant_address` in the configuration, or configure
  the agent for non-DPS tenants (see
  [Dynatrace Subscription Compatibility](ARCHITECTURE.md#dynatrace-subscription-compatibility)), then redeploy with
  `--scope=config,apikey`, with the valid `DTAGENT_TOKEN` provided. The `apikey` scope is needed because it updates
  the Snowflake egress network rule for the new address; `config` alone leaves the rule pointing to the old one.
- **Network or egress problems**: the customer has to allow the Snowflake network rule to reach the tenant.
- **One plugin is the problem**: disable it on the affected tenant (`plugins.<name>.is_disabled: true`) and redeploy with
  `--scope=config`; the task is suspended. If the plugin sends too much, lower its volume instead (for example,
  `plugins.query_history.max_entries`).

## Verification

Check recovery in two steps. The absence of new errors alone is not enough, because it is also what you see when the
agent does not run.

1. **Fresh runs deliver**: a new execution of the affected plugin finishes without errors. Without access to Snowflake,
   wait for the next scheduled run of the plugin (see its schedule in the plugin's documentation) and check the result
   on the target tenant only. With access to Snowflake, trigger the plugin once, one plugin per call:

   ```sql
   CALL APP.DTAGENT(ARRAY_CONSTRUCT('<plugin>'));
   ```

   Then, on the target tenant, the `dsoa.task.exec.status == "FINISHED"` bizevent for the plugin appears and the WARN
   and ERROR queries from [level 2](#level-2-sfm-tenant-and-the-failing-tenant), step 4, return nothing new since the
   run (including the forwarded `event_log` records, which arrive after the next `event_log` run).

   To check on the target tenant alone, use the delivery statistics of the affected plugin and signal, not the logs of the
   plugin: errors of the exporters are logged by the agent's own logger and arrive as `event_log` records, so the plugin
   can look clean in its own logs while it still fails. Replace `<env>` and `<plugin>`, and set `<fix_time>` to the time
   of the fix as a timestamp (for example, `2026-12-09T06:00:00Z`):

   ```dql
   timeseries {
       attempted = sum(dsoa.heartbeat.export.attempted),
       delivered = sum(dsoa.heartbeat.export.delivered)
     },
     by: { dsoa.export.plugin, dsoa.export.signal, deployment.environment.name },
     interval: 1h,
     from: <fix_time>
   | filter deployment.environment.name == "<env>" and dsoa.export.plugin == "<plugin>"
   | fieldsAdd attempted_total = arraySum(attempted), delivered_total = arraySum(delivered)
   | fieldsAdd success_rate_pct = round(100.0 * delivered_total / attempted_total, decimals: 2)
   ```

   Recovered means `attempted_total > 0` and `delivered_total == attempted_total` for the signal. The statistics come
   with the heartbeat (see step 2), and the first report after the fix can still count failures from before it; judge
   by a report that covers only the time after the fix. Also check the forwarded WARN and ERROR messages
   (the second query of level 2, step 4) restricted to the time after the fix, with the time range set to start at
   `<fix_time>`. No statistics after the next scheduled run of the plugin means it did not run, which is not a
   recovery; see step 6 of level 2.
2. **SLO is back within target**: the next heartbeat reports the interval since the previous *successful* report
   (06:00 UTC by default, or trigger it with `CALL APP.DTAGENT(ARRAY_CONSTRUCT('heartbeat'));`). Then, on the SFM tenant,
   the new `hb=l|s|m|e|d|b` reports have `dlv` equal to `exp`, and on the target tenant `delivered / attempted` of the
   plugin is back to 100%. Until the evaluation window has passed the failures, the SLO can stay below the target even
   though new deliveries succeed.

## Escalation and evidence

Report to the team on the `#help-data-observability` Slack channel. Include:

- the environment (`env`), agent `version` and the first time the success rate dropped
- the affected signals (level 1) and, if you had access to the failing tenant, the plugins (level 2)
- the number of affected environments, so that the severity can be classified
- the error message of the agent with the Dynatrace response, when known
- what was already tried and when
