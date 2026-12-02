---
title: "Enterprise SQL, Database Internals & High-Availability Administration Master Guide"
tags:
  - devops
  - sql
  - postgresql
  - mysql
  - dba
  - database-tuning
  - replication
  - performance
  - sre
date_created: 2026-11-02
status: complete
---

# Enterprise SQL, Database Internals & High-Availability Administration Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Cloud & Storage**: [[AWS]] | [[Docker]] | [[Linux]] | [[Python]] | [[Ports]] | [[Bash]]

---

## 1. Visual Architecture & Relational Database Internals Mind Map

```mermaid
mindmap
  root((Relational DB Internals))
    Query Execution Engine
      Parser & Lexer Syntax validation
      Query Planner & Cost-Based Optimizer CBO
      Execution Plan Iterators Volcano Model
      Buffer Pool & Shared Buffers RAM Cache
    Storage Engine & ACID Guarantees
      Write-Ahead Log WAL Redo Log fsync
      MVCC Multi-Version Concurrency Control
      Tuple Versions xmin xmax Dead Tuples
      Autovacuum Worker Table Bloat Prevention
      Checkpoints Dirty Page Flush to Disk
    Indexing Architectures
      B-Tree Default Range and Equality
      Hash Exact Matches
      GIN Generalized Inverted JSONB Arrays
      BRIN Block Range Time-Series
      Covering Indexes INCLUDE Clause
      Partial Indexes WHERE Clauses
    Advanced SQL Primitives
      Complex Multi-Table Joins
      Window Functions ROW_NUMBER RANK LEAD LAG
      Common Table Expressions Recursive CTEs
      Materialized Views REFRESH CONCURRENTLY
      JSONB Operators and Indexing
    High Availability & Scaling
      Connection Pooling PgBouncer ProxySQL
      Physical Streaming Replication Primary-Standby
      Logical Replication Pub-Sub Architecture
      Point-in-Time Recovery PITR WAL Archiving
      Deadlock Detection and Advisory Locks
```

---

## 2. PostgreSQL Storage Engine & Query Processing Architecture

```mermaid
graph TD
    Client[Microservice / Client App] --> Pooler[Connection Pooler: PgBouncer]
    Pooler --> Postmaster[PostgreSQL Postmaster Process]
    Postmaster --> Worker[Backend Worker Process]

    subgraph Memory_Buffers ["Shared Memory (RAM: shared_buffers)"]
        Worker --> Cache[Shared Buffers: 8KB Page Cache]
        Cache --> WALBuffer[WAL Buffers]
    end

    subgraph Disk_Persistence ["Durable Physical Disk Storage"]
        WALBuffer -->|1. Synchronous fsync at COMMIT| WALDisk[(Write-Ahead Log: pg_wal)]
        Cache -.->|2. Asynchronous Checkpointer / BgWriter| DataFiles[(Table Heap & Index Files: 8KB Blocks)]
    end
```

### The Life of a Database Write (`INSERT` / `UPDATE`)
1. **Shared Buffers Hit**: The engine locates the target 8KB page in RAM (`shared_buffers`). If not cached, it reads the page from disk.
2. **Page Modification (Dirty Page)**: The record is modified in memory. The page is now marked as "dirty".
3. **WAL Logging**: A sequential log record describing the delta is written to `WAL Buffers`.
4. **COMMIT & fsync**: When the client issues `COMMIT`, PostgreSQL executes an `fsync()` system call flushing the WAL record to disk. Once WAL is durable on disk, the database returns success to the client!
5. **Asynchronous Checkpointing**: In the background, the **Checkpointer** process lazily flushes dirty pages from `shared_buffers` to the actual data files on disk, avoiding expensive random disk writes during user transactions.

---

## 3. ACID Guarantees & Transaction Isolation Levels

### The 4 ACID Properties
- **Atomicity**: All operations in a transaction either complete successfully or roll back completely ("all or nothing").
- **Consistency**: The database transitions from one valid state to another, enforcing all schema constraints, foreign keys, and unique checks.
- **Isolation**: Concurrent transactions execute without interfering with one another.
- **Durability**: Once a transaction commits, its data survives any system crash, power outage, or OS failure via WAL persistence.

---

### The 4 ANSI SQL Isolation Levels & Concurrency Phenomena

| Isolation Level | Dirty Read | Non-Repeatable Read | Phantom Read | Serialization Anomaly |
|:---|:---:|:---:|:---:|:---:|
| **Read Uncommitted** | **Possible** | **Possible** | **Possible** | Possible |
| **Read Committed** *(Default)* | **Prevented** | **Possible** | **Possible** | Possible |
| **Repeatable Read** | **Prevented** | **Prevented** | **Prevented** *(in Postgres)* | Possible (Write Skew) |
| **Serializable** | **Prevented** | **Prevented** | **Prevented** | **Prevented** |

### Concurrency Anomalies Explained
1. **Dirty Read**: Transaction A reads data modified by Transaction B that has **not yet been committed**. If Transaction B rolls back, Transaction A worked with data that technically never existed!
2. **Non-Repeatable Read (Fuzzy Read)**: Transaction A reads a row. Transaction B updates that row and commits. Transaction A re-reads the row and gets **different data**.
3. **Phantom Read**: Transaction A queries a range of rows (`WHERE status = 'pending'`). Transaction B inserts new rows matching that filter and commits. Transaction A re-queries and finds "phantom" rows.
4. **Write Skew**: Two concurrent transactions read overlapping datasets, satisfy integrity constraints independently, but their combined writes violate a business constraint (resolved only by `SERIALIZABLE`).

---

## 4. MVCC Mechanics: Why PostgreSQL Needs `VACUUM`

In PostgreSQL, an `UPDATE` does not overwrite the old data in-place!
1. PostgreSQL writes a completely **new row version (tuple)** to disk, stamping it with the current transaction ID (`xmin`).
2. It marks the old row version with the deleting transaction ID (`xmax`).
3. Running transactions continue reading the old tuple based on their transaction snapshot.
4. Once older transactions finish, the old tuple becomes a **Dead Tuple**.
5. **Autovacuum**: The background autovacuum daemon traverses pages, reclaims dead tuple space for future inserts, and updates query planner statistics (`ANALYZE`).

```sql
-- Inspect dead tuples and table bloat in production
SELECT 
    relname AS table_name, 
    n_live_tup AS live_records, 
    n_dead_tup AS dead_records,
    round((n_dead_tup::float / nullif(n_live_tup + n_dead_tup, 0)::float * 100)::numeric, 2) AS dead_tuple_percent,
    last_vacuum, 
    last_autovacuum
FROM pg_stat_user_tables
ORDER BY n_dead_tup DESC;
```

---

## 5. Advanced SQL Arsenal: 25+ Production Query Recipes

### 1. Advanced Window Functions
Window functions calculate values across a set of table rows related to the current row without collapsing rows into a single summary output:

```sql
-- 1. Deduplication using ROW_NUMBER()
WITH ranked_records AS (
    SELECT 
        id, 
        user_id, 
        email, 
        created_at,
        ROW_NUMBER() OVER (PARTITION BY email ORDER BY created_at DESC) AS rank_order
    FROM users
)
DELETE FROM users
WHERE id IN (
    SELECT id FROM ranked_records WHERE rank_order > 1
);

-- 2. Financial Running Total & Moving Average
SELECT 
    transaction_date,
    amount,
    SUM(amount) OVER (ORDER BY transaction_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_balance,
    AVG(amount) OVER (ORDER BY transaction_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS moving_7day_avg
FROM transactions;

-- 3. Lead & Lag: Calculating Time Elapsed Between Events
SELECT 
    session_id,
    page_url,
    event_timestamp,
    LAG(page_url) OVER (PARTITION BY session_id ORDER BY event_timestamp) AS previous_page,
    event_timestamp - LAG(event_timestamp) OVER (PARTITION BY session_id ORDER BY event_timestamp) AS time_spent_on_previous_page
FROM user_clickstream;

-- 4. Ranking Customers by Revenue with DENSE_RANK()
SELECT 
    customer_id,
    total_spend,
    DENSE_RANK() OVER (ORDER BY total_spend DESC) AS revenue_rank
FROM customer_totals;
```

---

### 2. Common Table Expressions (CTEs) & Recursive Hierarchies

```sql
-- Recursive CTE: Traverse an Organizational Management Tree
WITH RECURSIVE employee_hierarchy AS (
    -- Anchor member: The CEO (reports_to IS NULL)
    SELECT employee_id, first_name, last_name, reports_to, 1 AS depth_level
    FROM employees
    WHERE reports_to IS NULL

    UNION ALL

    -- Recursive member: Find all direct reports
    SELECT e.employee_id, e.first_name, e.last_name, e.reports_to, eh.depth_level + 1
    FROM employees e
    INNER JOIN employee_hierarchy eh ON e.reports_to = eh.employee_id
)
SELECT 
    REPEAT('  ', depth_level - 1) || first_name || ' ' || last_name AS organizational_chart,
    depth_level
FROM employee_hierarchy
ORDER BY depth_level;
```

---

### 3. Date, Time & Aggregation Functions

```sql
-- PostgreSQL Date Truncation & Interval Aggregation
SELECT 
    DATE_TRUNC('month', order_date) AS sales_month,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(total_amount)::numeric, 2) AS gross_revenue
FROM orders
WHERE order_date >= NOW() - INTERVAL '12 months'
GROUP BY sales_month
ORDER BY sales_month DESC;

-- SQLite / MySQL strftime Date Formatting
SELECT 
    strftime('%Y-%m-%d', created_at) AS order_day,
    ROUND(AVG(total), 2) AS daily_average
FROM invoice
GROUP BY order_day;
```

---

### 4. Creating Views & Materialized Views

```sql
-- 1. Standard View (Dynamic Query Expansion)
CREATE OR REPLACE VIEW v_customer_order_summary AS
SELECT 
    c.id AS customer_id,
    c.email,
    COUNT(o.id) AS total_orders,
    COALESCE(SUM(o.total_amount), 0.00) AS lifetime_value
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
GROUP BY c.id, c.email;

-- 2. Materialized View (Caches results physically on disk for instant analytics)
CREATE MATERIALIZED VIEW mv_daily_sales_rollup AS
SELECT 
    DATE_TRUNC('day', order_date) AS report_date,
    product_category,
    COUNT(*) AS units_sold,
    SUM(total_amount) AS revenue
FROM orders
GROUP BY report_date, product_category;

-- Create Unique Index on Materialized View to enable Concurrent Refresh!
CREATE UNIQUE INDEX idx_mv_daily_sales ON mv_daily_sales_rollup (report_date, product_category);

-- Refresh Materialized View without locking read queries
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_daily_sales_rollup;
```

---

### 5. PostgreSQL JSONB Querying & Indexing

```sql
-- Query JSONB attributes directly
SELECT 
    id, 
    metadata->>'device_os' AS os_version,
    (metadata->'battery_level')::int AS battery
FROM device_logs
WHERE metadata @> '{"status": "online"}';

-- Create Generalized Inverted Index (GIN) for lightning-fast JSON path lookups
CREATE INDEX idx_device_logs_metadata ON device_logs USING GIN (metadata);
```

---

## 6. Indexing Strategies & Query Optimization (`EXPLAIN ANALYZE`)

### Index Types Breakdown

| Index Type | Underlying Data Structure | Supported Operators | Best Use Case |
|:---|:---|:---|:---|
| **B-Tree** *(Default)* | Balanced Tree ($O(\log N)$) | `=`, `<`, `<=`, `>`, `>=`, `BETWEEN`, `ORDER BY` | Primary keys, foreign keys, numeric IDs, dates |
| **Hash** | Hash Table ($O(1)$) | `=` only | Exact string matches (cannot do ranges) |
| **GIN** | Inverted Index | `@>`, `?`, `?&`, `@@` | JSONB documents, PostgreSQL Arrays, Full-text search |
| **BRIN** | Block Range Index | `=`, `<`, `>`, `BETWEEN` | Massive multi-terabyte append-only tables (time-series, logs) |

### Covering Indexes (Index-Only Scans)
Eliminates table heap page reads entirely by appending non-search columns into the index leaf pages using `INCLUDE`:

```sql
-- Creates covering index on user lookup
CREATE INDEX idx_users_email_covering ON users (email) INCLUDE (first_name, last_name, is_active);

-- The query below reads data 100% from RAM index pages without touching table disk blocks!
SELECT first_name, last_name, is_active FROM users WHERE email = 'alice@enterprise.com';
```

---

### Deciphering `EXPLAIN (ANALYZE, BUFFERS)`

```sql
EXPLAIN (ANALYZE, BUFFERS, TIMING)
SELECT o.id, c.name, o.total_amount 
FROM orders o 
JOIN customers c ON o.customer_id = c.id 
WHERE o.order_date > '2026-01-01';
```

#### What to Look for in the Query Plan:
1. **`Seq Scan` on Large Table**: The database is reading every single 8KB disk block sequentially. Indicates a missing index on the filter column!
2. **`Index Scan` vs `Index Only Scan`**:
   - `Index Scan`: Traverses B-tree to find matching tuple pointers, then fetches table heap pages from disk.
   - `Index Only Scan`: All requested columns exist directly in the index leaf pages (fastest possible execution).
3. **`Buffers: shared hit=42 read=120`**:
   - `shared hit`: Pages found directly in RAM memory buffer pool.
   - `shared read`: Pages physically fetched from slow disk/NVMe storage.
4. **Row Estimate Discrepancy (`rows=10` vs `actual rows=50000`)**: Indicates table statistics are stale. Fix by running `ANALYZE <table>;`.

---

## 7. High-Availability, Connection Pooling & Disaster Recovery

### Connection Pooling Architecture (Why PgBouncer is Mandatory)
In PostgreSQL, every client connection spawns a **heavyweight operating system process** (`postgres: user db [local]`), consuming 5-10 MB of RAM per socket. At 500 connections, CPU cache misses and lock contention degrade performance.
**PgBouncer** sits in front of PostgreSQL, multiplexing 10,000 application client connections into 50 persistent database server processes:

```ini
# /etc/pgbouncer/pgbouncer.ini
[databases]
enterprise_db = host=127.0.0.1 port=5432 dbname=production_db

[pgbouncer]
listen_port = 6432
listen_addr = 0.0.0.0
auth_type = scram-sha-256
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction       # Connection returned to pool immediately after transaction commits!
max_client_conn = 10000       # Supports 10,000 app connections
default_pool_size = 50        # Strictly caps active Postgres server connections to 50
```

---

### Physical Streaming Replication Architecture

```mermaid
graph LR
    Primary[(PostgreSQL Primary: Writer)] -->|1. Transmits WAL Stream via Port 5432| Standby[(PostgreSQL Standby: Read Replica)]
    Standby -->|2. Replays WAL changes continuously| LocalData[(Standby Tables)]
```

#### Standby Setup Commands:
```bash
# Take physical base backup from Primary to bootstrap Standby
pg_basebackup -h primary.db.internal -p 5432 -U replicator -D /var/lib/postgresql/16/main -Fp -Xs -R -P
```
The `-R` flag automatically generates `standby.signal` and configures primary connection settings.

---

## 8. Production Database User & Security Management (MySQL & Postgres)

### PostgreSQL Role & Permission Provisioning
```sql
-- 1. Create secure application user
CREATE ROLE app_microservice WITH LOGIN PASSWORD 'SecureAppPass2026';

-- 2. Grant least-privilege permissions
GRANT CONNECT ON DATABASE production_db TO app_microservice;
GRANT USAGE ON SCHEMA public TO app_microservice;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO app_microservice;

-- Ensure future created tables automatically inherit permissions
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO app_microservice;
```

### MySQL User Creation & Privilege Delegation
```sql
-- 1. Create MySQL user restricted to application subnet
CREATE USER 'app_user'@'10.0.%.%' IDENTIFIED BY 'StrongMySQLPass2026';

-- 2. Grant permissions on specific database only
GRANT SELECT, INSERT, UPDATE, DELETE ON production_db.* TO 'app_user'@'10.0.%.%';
FLUSH PRIVILEGES;
```

---

## 9. 15 Senior DevOps / SRE / DBA SQL Interview Questions

#### Q1: What is the exact difference between `TRUNCATE`, `DELETE`, and `DROP`?
- **`DELETE` (DML)**: Deletes rows matching a `WHERE` condition one by one. In PostgreSQL/MySQL, it writes every row deletion to the WAL/Redo log, fires triggers, and preserves space for rollback. Slower on large tables.
- **`TRUNCATE` (DDL)**: Rapidly empties an entire table by deallocating the table's underlying storage extents/pages. Acquires an exclusive table lock (`ACCESS EXCLUSIVE`), does not fire row-level triggers, resets auto-increment sequences (optional), and is significantly faster with minimal WAL logging.
- **`DROP` (DDL)**: Permanently deletes the table schema, constraints, indexes, triggers, and data from the database catalog.

#### Q2: What is the difference between Clustered and Non-Clustered Indexes?
- **Clustered Index**: Determines the **physical storage order** of the table rows on disk. A table can have **only one** clustered index (in MySQL InnoDB, the Primary Key is always the Clustered Index; leaf nodes contain the actual row data).
- **Non-Clustered Index (Secondary Index)**: A separate B-tree structure where leaf nodes contain index keys and pointers (row ID or clustered key) back to the actual data row.

#### Q3: What is the difference between `UNION` and `UNION ALL`?
- **`UNION`**: Combines result sets of two queries and performs an implicit sort and deduplication pass to eliminate duplicate rows ($O(N \log N)$ cost).
- **`UNION ALL`**: Combines result sets by simply appending rows together without checking for duplicates ($O(1)$ fast). Always use `UNION ALL` unless deduplication is explicitly required.

#### Q4: How does PostgreSQL handle Deadlocks and how do you resolve them?
A deadlock occurs when Transaction A holds Lock 1 and waits for Lock 2, while Transaction B holds Lock 2 and waits for Lock 1.
- **Detection**: PostgreSQL runs an internal deadlock detector daemon (`deadlock_timeout`, default 1s). If a cycle is detected, PostgreSQL automatically terminates one of the transactions with `ERROR: deadlock detected` and rolls it back.
- **Prevention**:
  1. Enforce a strict, uniform table/row update order across all microservices (e.g., always update accounts table before ledger table).
  2. Use `SELECT ... FOR UPDATE NOWAIT` or `SKIP LOCKED`.

#### Q5: What is the difference between `shared_buffers` and `work_mem` in PostgreSQL?
- **`shared_buffers`**: Global RAM allocated to PostgreSQL for caching table data pages and indexes (typically set to 25% of total system RAM).
- **`work_mem`**: RAM allocated **per operation per query** for complex sorts (`ORDER BY`), hash tables (`JOIN`), and aggregations. If a query has 4 sort operations and 50 concurrent queries run, memory consumption can be $200 \times \text{work\_mem}$. Setting it too high can trigger the Linux OOM Killer!

#### Q6: What is the purpose of Point-in-Time Recovery (PITR)?
PITR allows restoring a database to the exact millisecond before a disaster occurred (e.g. an engineer ran `DROP TABLE production_users;` at 14:02:15).
- **How it Works**:
  1. Restore the most recent physical base backup taken prior to the event.
  2. Replay continuous archived WAL log segments sequentially until the exact timestamp target (`recovery_target_time = '2026-11-03 14:02:14'`), stopping right before the destructive query.

#### Q7: What is the difference between a Correlated Subquery and a Non-Correlated Subquery?
- **Non-Correlated Subquery**: Evaluates independently of the outer query. It runs **once** and its output is used by the outer query.
- **Correlated Subquery**: References columns from the outer query table (`WHERE o.customer_id = c.id`). It must re-evaluate **once for every single candidate row** processed by the outer query, causing catastrophic $O(N^2)$ slowdowns unless rewritten as a `JOIN` or CTE.

#### Q8: What does `EXPLAIN (ANALYZE, BUFFERS)` do and why is it dangerous to run in production?
- **`EXPLAIN`**: Shows the planner's estimated cost without running the query.
- **`EXPLAIN ANALYZE`**: **Actually executes the query** on the database to record real-world execution times and buffer hits.
- **Danger**: If you run `EXPLAIN ANALYZE DELETE FROM orders;`, the database will **actually delete the records**! (Wrap inside a transaction with `ROLLBACK;` if testing modifications).

#### Q9: What is Table Bloat in PostgreSQL and how do you resolve it?
Bloat is the accumulation of disk space occupied by dead tuples that are no longer accessible to transactions.
- **Resolution**:
  - `VACUUM`: Marks dead space as reusable for future inserts, but does NOT return disk space to the OS.
  - `VACUUM FULL`: Rewrites the entire table into a new disk file, reclaiming disk space, but locks the table exclusively (blocks all reads and writes).
  - **`pg_repack`**: Rebuilds tables and indexes online without acquiring exclusive table locks (Zero-downtime production standard).

#### Q10: How do you implement Zero-Downtime database schema migrations for large tables?
1. **Adding a Column**: In PostgreSQL 11+, adding a column with a default value (`ADD COLUMN status VARCHAR DEFAULT 'active'`) updates catalog metadata instantly without table rewrites.
2. **Adding an Index**: Never run `CREATE INDEX` on a live production table (locks writes). Always run:
   ```sql
   CREATE INDEX CONCURRENTLY idx_orders_user ON orders (user_id);
   ```
3. **Renaming / Modifying Columns**: Use the Expand-and-Contract (Blue/Green) pattern: add new column, dual-write via application/triggers, backfill historical data in batches, switch reads, and drop old column.

#### Q11: What is Connection Thrashing and how do connection pools eliminate it?
When an application creates and destroys database connections for every HTTP request, the database server constantly spends CPU cycles on TCP 3-way handshakes, TLS handshakes, allocating memory structures, and authenticating users. Connection pools maintain an active pool of warmed connections, eliminating handshake latency and CPU churn.

#### Q12: What is the difference between Synchronous and Asynchronous Replication?
- **Synchronous Replication**: The Primary waits for at least one Standby node to confirm that WAL records have been written to disk before confirming `COMMIT` to the client. Zero data loss guarantee ($RPO = 0$), but introduces network latency on every write.
- **Asynchronous Replication**: The Primary commits locally and ships WAL logs to Standbys asynchronously. Fast write throughput, but if the Primary crashes before logs reach the Standby, data loss can occur ($RPO > 0$).

#### Q13: What is the Leftmost Prefix Rule in Composite Indexes?
If an index is created on columns `(A, B, C)`:
- Queries filtering on `(A)`, `(A, B)`, or `(A, B, C)` can utilize the index.
- Queries filtering on `(B)` or `(C)` **cannot use the index**, because the B-tree is sorted primarily by column `A`.

#### Q14: What is an Advisory Lock in PostgreSQL?
Advisory locks are application-level distributed mutex locks managed inside PostgreSQL's shared memory. Unlike row or table locks, advisory locks do not lock actual database tables; they allow microservices to coordinate distributed tasks (e.g. leader election, single-worker batch cron execution):
```sql
SELECT pg_try_advisory_lock(123456); -- Returns true if lock acquired
-- ... run critical batch job ...
SELECT pg_advisory_unlock(123456);
```

#### Q15: What is the difference between `COUNT(*)`, `COUNT(1)`, and `COUNT(column)`?
- `COUNT(*)` and `COUNT(1)`: Identical in performance. They count the total number of rows in the result set, including rows with `NULL` values.
- `COUNT(column)`: Counts only rows where `column` is **NOT NULL**. It incurs extra CPU overhead because it must inspect each row value.
