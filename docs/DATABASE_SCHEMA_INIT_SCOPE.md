# Database Objects Created by Init Scope

This document describes all database objects created when the Dynatrace Snowflake Observability Agent is initialized using the **init scope**.

## Overview

The init scope is the foundational setup that creates the minimum necessary infrastructure for the Dynatrace Snowflake Observability Agent to operate. It establishes roles, storage infrastructure, networking, and core configuration objects.

---

## Roles and Access Control

### DTAGENT_OWNER Role

- **Type:** Role
- **Purpose:** Owner and administrator of the agent infrastructure
- **Grants:**
  - Owned by ACCOUNTADMIN
  - Owns DTAGENT_VIEWER role
  - Owns DTAGENT_WH warehouse
  - Owns DTAGENT_DB database

### DTAGENT_VIEWER Role

- **Type:** Role
- **Purpose:** Read-only monitoring and execution role for the agent's core functions
- **Privileges:**
  - `MONITOR` on ACCOUNT
  - `MONITOR USAGE` on ACCOUNT
  - `MONITOR EXECUTION` on ACCOUNT
  - `MODIFY SESSION LOG LEVEL` on ACCOUNT
  - `IMPORTED PRIVILEGES` on SNOWFLAKE database
  - `EXECUTE TASK` on ACCOUNT
  - `SNOWFLAKE.EVENTS_VIEWER` application role (if available)
  - `SNOWFLAKE.BUDGET_VIEWER` application role
  - `SNOWFLAKE.USAGE_VIEWER` database role
  - `SNOWFLAKE.ORGANIZATION_USAGE_VIEWER` database role (or ORGADMIN if not available)
  - `SNOWFLAKE.TRUST_CENTER_VIEWER` application role
  - `IMPORT SHARE` on ACCOUNT

---

## Warehouse

### DTAGENT_WH

- **Type:** Standard Warehouse
- **Configuration:**
  - Size: XSMALL
  - Scaling Policy: ECONOMY
  - Initially Suspended: TRUE
  - Auto Resume: TRUE
  - Auto Suspend: 60 seconds
- **Resource Monitor:** Attached to DTAGENT_RS
- **Ownership:** DTAGENT_OWNER
- **Permissions:**
  - DTAGENT_OWNER: MODIFY
  - DTAGENT_VIEWER: USAGE, OPERATE

---

## Database and Schemas

### DTAGENT_DB

- **Type:** Database
- **Configuration:**
  - LOG_LEVEL: INFO
  - DATA_RETENTION_TIME_IN_DAYS: 1 (minimum)
- **Ownership:** DTAGENT_OWNER
- **Permissions:**
  - DTAGENT_VIEWER: USAGE
  - All future tasks in database: OPERATE

### PUBLIC Schema

- **Type:** Schema within DTAGENT_DB
- **Ownership:** DTAGENT_OWNER
- **Permissions:** DTAGENT_VIEWER: USAGE

### APP Schema

- **Type:** Schema within DTAGENT_DB
- **Ownership:** DTAGENT_OWNER
- **Permissions:** DTAGENT_VIEWER: USAGE
- **Contains:** Setup and core procedures

### CONFIG Schema

- **Type:** Schema within DTAGENT_DB
- **Ownership:** DTAGENT_OWNER
- **Permissions:** DTAGENT_VIEWER: USAGE
- **Contains:** Configuration objects and secrets

### STATUS Schema

- **Type:** Schema within DTAGENT_DB
- **Ownership:** DTAGENT_OWNER
- **Permissions:** DTAGENT_VIEWER: USAGE
- **Contains:** Event logs and processing state tables

---

## Tables

### PROCESSED_MEASUREMENTS_LOG

- **Schema:** STATUS
- **Purpose:** Tracks processing state for measurements from various plugins
- **Columns:**
  - `PROCESS_TIME` (TIMESTAMP_LTZ, NOT NULL, DEFAULT CURRENT_TIMESTAMP)
  - `MEASUREMENTS_SOURCE` (TEXT, NOT NULL)
  - `LAST_TIMESTAMP` (TIMESTAMP_LTZ)
  - `LAST_ID` (TEXT)
  - `ENTRIES_COUNT` (VARIANT)
- **Permissions:** DTAGENT_VIEWER: SELECT, INSERT, UPDATE, DELETE

### EXPORT_STATS

- **Schema:** STATUS
- **Purpose:** Records statistics about exported measurements to Dynatrace
- **Columns:**
  - `RUN_TS` (TIMESTAMP_LTZ, NOT NULL, DEFAULT CURRENT_TIMESTAMP)
  - `RUN_ID` (TEXT)
  - `PLUGIN` (TEXT, NOT NULL)
  - `SIGNAL` (TEXT, NOT NULL)
  - `ATTEMPTED` (NUMBER, NOT NULL, DEFAULT 0)
  - `DELIVERED` (NUMBER, NOT NULL, DEFAULT 0)
  - `REPORTED_TS` (TIMESTAMP_LTZ)
- **Permissions:** DTAGENT_VIEWER: SELECT, INSERT, UPDATE, DELETE

### EVENT_LOG

- **Schema:** STATUS
- **Purpose:** Stores Snowflake event logs for observability.
- **Notes:** The init script discovers the existing configuration. If the user has the event table already defined, it is enough to have a view referencing the event table. The view needs to be called EVENT_LOG, be in the STATUS schema and have columns enumerated below.
- **Type:** Dynamically created - can be:
  - Event table (if account supports it and no DB-level overrides exist)
  - Regular table (if DB-level event table overrides are found)
  - View (if account-level event table is defined)
- **Columns:**
  - `TIMESTAMP` (TIMESTAMP_LTZ)
  - `START_TIMESTAMP` (TIMESTAMP_LTZ)
  - `OBSERVED_TIMESTAMP` (TIMESTAMP_LTZ)
  - `TRACE` (VARIANT)
  - `RESOURCE` (VARIANT)
  - `RESOURCE_ATTRIBUTES` (VARIANT)
  - `SCOPE` (VARIANT)
  - `SCOPE_ATTRIBUTES` (VARIANT)
  - `RECORD_TYPE` (VARCHAR)
  - `RECORD` (VARIANT)
  - `RECORD_ATTRIBUTES` (VARIANT)
  - `VALUE` (VARIANT)
- **Permissions:** DTAGENT_VIEWER: SELECT, DELETE

---

## Resource Monitor

### DTAGENT_RS

- **Type:** Resource Monitor
- **Purpose:** Controls credit consumption of DTAGENT_WH to prevent runaway costs
- **Configuration:**
  - Credit Quota: 5 credit per day
  - Frequency: DAILY
  - Start Timestamp: IMMEDIATELY
  - Triggers:
    - 50% usage: NOTIFY
    - 100% usage: SUSPEND (warehouse stops accepting new queries)
    - 110% usage: SUSPEND_IMMEDIATE (stops running queries)
- **Notifications:** Sent to the user executing the init script
- **Ownership:** DTAGENT_OWNER
- **Permissions:**
  - DTAGENT_OWNER: MODIFY
- **Attached to:** DTAGENT_WH

---

## Networking and Secrets

### DTAGENT_API_KEY

- **Type:** Generic String Secret
- **Schema:** CONFIG
- **Purpose:** Stores the API key for Dynatrace API access
- **Initial Value:** '-' (placeholder, must be updated during setup)
- **Ownership:** DTAGENT_OWNER
- **Permissions:** DTAGENT_VIEWER: USAGE

### DTAGENT_NETWORK_RULE

- **Type:** Network Rule
- **Schema:** CONFIG
- **Purpose:** Controls egress network access for external integrations
- **Configuration:**
  - Mode: EGRESS
  - Type: HOST_PORT
  - Allowed Hosts: `dynatrace.com`
- **Ownership:** DTAGENT_OWNER
- **Permissions:** DTAGENT_VIEWER: USAGE

### DTAGENT_API_INTEGRATION

- **Type:** External Access Integration
- **Purpose:** Enables secure external API communication
- **Configuration:**
  - Allowed Network Rules: DTAGENT_NETWORK_RULE
  - Allowed Authentication Secrets: DTAGENT_API_KEY
  - Enabled: TRUE
- **Ownership:** DTAGENT_OWNER
- **Permissions:** DTAGENT_VIEWER: USAGE

---

## Procedures

### SETUP_EVENT_TABLE()

- **Schema:** APP
- **Purpose:** Dynamically configures event logging based on account setup
- **Execution Context:** CALLER
- **Returns:** TEXT (status message)
- **Logic:**
  - Detects if account has an event table configured
  - Checks for database-level event table overrides
  - Creates appropriate event table/view based on account capabilities
  - If using DB-level overrides and `discover_db_event_tables=true`, creates UNION ALL view
  - If using account-level event table, creates view reference
  - If no event table exists, attempts to create event table
  - Falls back to regular table if event table creation fails
- **Executed:** Automatically during initialization

---

## Account-Level Settings

### Account Parameters Modified

- `ENABLE_UNREDACTED_QUERY_SYNTAX_ERROR`: TRUE (improves error diagnostics)

### Account Event Table Configuration

- Conditionally set to `DTAGENT_DB.STATUS.EVENT_LOG` (if created as event table)

---

## Summary

The init scope creates a lightweight, self-contained infrastructure consisting of:

| Category | Count | Key Objects |
| ---------- | ------- | ------------ |
| Roles | 2 | DTAGENT_OWNER, DTAGENT_VIEWER |
| Warehouse | 1 | DTAGENT_WH (XSMALL) |
| Databases | 1 | DTAGENT_DB |
| Schemas | 4 | PUBLIC, APP, CONFIG, STATUS |
| Tables | 3 | PROCESSED_MEASUREMENTS_LOG, EXPORT_STATS, EVENT_LOG |
| Resource Monitors | 1 | DTAGENT_RS (5 credit/day) |
| Secrets | 1 | DTAGENT_API_KEY |
| Network Rules | 1 | DTAGENT_NETWORK_RULE |
| Integrations | 1 | DTAGENT_API_INTEGRATION |
| Procedures | 1 | SETUP_EVENT_TABLE |

This setup provides the foundation for all plugin operations and observability data collection without requiring administrative grant privileges on monitored resources.
