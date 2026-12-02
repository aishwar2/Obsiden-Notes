---
title: "NGINX High-Performance Web Server, Reverse Proxy & Security Master Guide"
tags:
  - devops
  - nginx
  - webserver
  - reverse-proxy
  - load-balancer
  - ssl
  - performance-tuning
  - security
  - networking
date_created: 2026-11-02
status: complete
---

# NGINX High-Performance Web Server, Reverse Proxy & Security Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Networking & Ports**: [[Ports]] | [[Harding Linux server]] | [[Linux]]
> - **Containers & Cloud**: [[Docker]] | [[CKA]] | [[AWS]] | [[Terraform]] | [[Ansible]] | [[Bash]]

---

## 1. Visual Architecture & NGINX Ecosystem Mind Map

```mermaid
mindmap
  root((NGINX Architecture))
    Core Process Engine
      Master Process Privileged Root
      Worker Processes Non-Privileged
      Event-Driven epoll kqueue
      Zero-Copy sendfile and tcp_nopush
    Context Hierarchy
      Main Context Core Worker Limits
      Events Context Worker Connections
      HTTP Context Global HTTP Policies
      Upstream Context Backend Pools
      Server Context Virtual Hosts
      Location Context URI Routing Engine
    Load Balancing & Reverse Proxy
      proxy_pass Trailing Slash Nuances
      Algorithms Round Robin Least Connections IP Hash
      Upstream Keepalive Persistent Sockets
      Passive and Active Health Checks
      WebSocket Proxying Upgrade Headers
    Security & DDoS Mitigation
      Rate Limiting limit_req_zone Leaky Bucket
      Connection Limiting limit_conn
      SSL TLS Termination Modern Ciphers
      OCSP Stapling and HTTP 2 HTTP 3
      Security Headers HSTS CSP X-Frame
    High Performance Caching
      Microcaching proxy_cache
      Cache Revalidation and Stale Serving
      Gzip and Brotli Compression
      open_file_cache Inode Buffers
    Troubleshooting & Telemetry
      Structured JSON Access Logs
      502 Bad Gateway Upstream Crashes
      504 Gateway Timeout Upstream Hangs
      499 Client Closed Connection
      413 Request Entity Too Large
```

---

## 2. Event-Driven Architecture & Process Model

Unlike legacy thread-per-client web servers (e.g., Apache Prefork) which consume tens of megabytes of RAM per connection, NGINX is built on an **asynchronous, event-driven, non-blocking architecture**.

```mermaid
graph TD
    Client1([Client Request 1]) -->|Non-blocking Socket| Workers
    Client2([Client Request 2]) -->|Non-blocking Socket| Workers
    ClientN([Client Request 10,000]) -->|Non-blocking Socket| Workers

    subgraph NGINX_Process_Tree ["NGINX Architecture"]
        Master[Master Process: Root<br>• Reads configuration<br>• Binds privileged ports 80/443<br>• Spawns & monitors workers]
        
        Master --> W1[Worker Process 1: nginx<br>Single-threaded Event Loop: epoll]
        Master --> W2[Worker Process 2: nginx<br>Single-threaded Event Loop: epoll]
        Master --> CacheLoader[Cache Loader & Manager]
    end

    Workers --> W1
    Workers --> W2

    W1 -->|Non-blocking Upstream Proxy| Backend1[Microservice Cluster]
    W2 -->|Zero-Copy sendfile| DiskCache[(Static NVMe Cache)]
```

### Key Operating System System Calls
- **`epoll_create` / `epoll_wait` (Linux)**: Instead of polling thousands of sockets sequentially ($O(N)$), the Linux kernel notifies NGINX only when an active I/O event occurs ($O(1)$).
- **`sendfile(2)` (Zero-Copy)**: Enables transferring data directly from disk page cache to the network network interface card (NIC) buffer inside the kernel, completely bypassing user-space memory copies.
- **`tcp_nopush` & `tcp_nodelay`**: `tcp_nopush` packages HTTP response headers and the beginning of a file into a single packet; `tcp_nodelay` disables Nagle's algorithm for instant packet delivery.

---

## 3. Context Hierarchy & Configuration Directives

NGINX configuration is structured in a strict parent-child tree:

```nginx
# ==============================================================================
# 1. MAIN CONTEXT (Global system settings)
# ==============================================================================
user nginx;
worker_processes auto; # Spawns 1 worker per CPU core
worker_rlimit_nofile 65535; # Max file descriptors per worker process
pid /var/run/nginx.pid;

# ==============================================================================
# 2. EVENTS CONTEXT (Connection handling)
# ==============================================================================
events {
    worker_connections 8192; # Max simultaneous connections per worker
    use epoll;               # Linux high-performance event loop
    multi_accept on;         # Accept all incoming connections immediately
}

# ==============================================================================
# 3. HTTP CONTEXT (Global HTTP and Web protocols)
# ==============================================================================
http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;
    
    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;

    # ==========================================================================
    # 4. UPSTREAM CONTEXT (Backend Server Pools)
    # ==========================================================================
    upstream backend_api {
        least_conn; # Route to backend with fewest active connections
        server 10.0.1.10:8080 max_fails=3 fail_timeout=10s;
        server 10.0.1.11:8080 max_fails=3 fail_timeout=10s;
        keepalive 32; # Pool of reusable idle TCP connections to upstreams
    }

    # ==========================================================================
    # 5. SERVER CONTEXT (Virtual Hosts / Server Blocks)
    # ==========================================================================
    server {
        listen 80;
        server_name api.enterprise.com;
        return 301 https://$host$request_uri; # Force HTTPS
    }

    server {
        listen 443 ssl http2;
        server_name api.enterprise.com;

        # ======================================================================
        # 6. LOCATION CONTEXT (URI Route Handlers)
        # ======================================================================
        location / {
            proxy_pass http://backend_api;
        }
    }
}
```

---

## 4. Location Block Matching Logic & Priority Order

When evaluating a request URI, NGINX searches location blocks in a specific order:

```mermaid
graph TD
    Req[Incoming Request URI] --> Step1{1. Exact Match = ?}
    Step1 -->|Yes| ExecExact[Execute Exact Location: STOP]
    Step1 -->|No| Step2{2. Longest Prefix with ^~ ?}
    Step2 -->|Yes| ExecPrefixNoRegex[Execute Prefix Location: STOP]
    Step2 -->|No| Step3{3. Regex Matches ~ or ~* in order of appearance?}
    Step3 -->|Yes| ExecRegex[Execute Matching Regex Location: STOP]
    Step3 -->|No| Step4[4. Fallback to Longest Standard Prefix Match]
```

| Modifier | Match Type | Priority | Example |
|:---:|:---|:---:|:---|
| `=` | **Exact match** | **1 (Highest)** | `location = /login { ... }` |
| `^~` | **Non-regex prefix** (disables regex search) | **2** | `location ^~ /static/ { ... }` |
| `~` | **Case-sensitive regex** | **3** | `location ~ \.(php\|py)$ { ... }` |
| `~*` | **Case-insensitive regex** | **3** | `location ~* \.(jpg\|png\|gif\|ico)$ { ... }` |
| *(None)* | **Standard prefix match** | **4 (Lowest)** | `location /app { ... }` |

---

## 5. Reverse Proxy: The Trailing Slash Nuance

A critical detail that causes thousands of routing bugs in production:

```nginx
# CASE A: NO TRAILING SLASH ON PROXY_PASS
# The full original URI is appended directly to the target URL.
location /api/v1/ {
    proxy_pass http://10.0.1.10:8080;
}
# Request:  GET /api/v1/users/list
# Backend receives: GET /api/v1/users/list

# CASE B: TRAILING SLASH ON PROXY_PASS (URI Normalization)
# The matched prefix (/api/v1/) is STRIPPED and replaced with the path in proxy_pass!
location /api/v1/ {
    proxy_pass http://10.0.1.10:8080/;
}
# Request:  GET /api/v1/users/list
# Backend receives: GET /users/list
```

### Upstream Keepalive Sockets (Crucial Performance Tuning)
By default, NGINX opens and closes a new TCP socket to upstream servers for *every single client request*, leading to high latency and TCP port exhaustion. To enable persistent HTTP/1.1 keepalive connections:

```nginx
upstream nodejs_cluster {
    server 127.0.0.1:3000;
    server 127.0.0.1:3001;
    
    # Maintain up to 64 idle keepalive connections in pool
    keepalive 64;
}

server {
    location / {
        proxy_pass http://nodejs_cluster;
        
        # Mandatory directives for upstream keepalive!
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        
        # Propagate real client metadata
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

---

## 6. Rate Limiting Architecture (Leaky Bucket)

NGINX implements the **Leaky Bucket algorithm** using shared memory zones:

```mermaid
graph TD
    ClientReqs[Surge of Client Requests] --> Zone[limit_req_zone: Shared Memory Rate Bucket]
    Zone -->|Requests within rate: 10r/s| Upstream[Processed Immediately]
    Zone -->|Surge within burst=20 nodelay| Upstream
    Zone -->|Excess above burst| Dropped[HTTP 429 / 503 Rejected]
```

```nginx
http {
    # 1. Allocate 10MB memory zone 'api_limit' tracking client binary IPs ($binary_remote_addr).
    # Allows 10 requests per second.
    limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
    
    # Connection limiting zone (max 10 simultaneous TCP connections per IP)
    limit_conn_zone $binary_remote_addr zone=conn_limit:10m;

    server {
        location /api/ {
            # Apply rate limiting: allows burst of up to 20 requests without delay
            limit_req zone=api_limit burst=20 nodelay;
            limit_req_status 429;
            
            # Limit concurrent TCP sockets per IP
            limit_conn conn_limit 10;

            proxy_pass http://backend_api;
        }
    }
}
```

---

## 7. 8 Production NGINX Configuration Blueprints

### Blueprint 1: Hardened SSL/TLS HTTPS Virtual Host (A+ SSL Labs Score)

```nginx
server {
    listen 80;
    listen [::]:80;
    server_name enterprise.com www.enterprise.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name enterprise.com www.enterprise.com;

    # SSL Certificates
    ssl_certificate /etc/letsencrypt/live/enterprise.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/enterprise.com/privkey.pem;
    ssl_dhparam /etc/nginx/ssl/dhparam4096.pem;

    # Protocols and Ciphers (Mozilla Modern Standard)
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305;
    ssl_prefer_server_ciphers off;

    # Session Cache & Tickets
    ssl_session_timeout 1d;
    ssl_session_cache shared:SSL:50m;
    ssl_session_tickets off;

    # OCSP Stapling (Speeds up TLS handshake by embedding CA revocation check)
    ssl_stapling on;
    ssl_stapling_verify on;
    ssl_trusted_certificate /etc/letsencrypt/live/enterprise.com/chain.pem;
    resolver 1.1.1.1 8.8.8.8 valid=300s;
    resolver_timeout 5s;

    # Enterprise Security Headers
    add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
    add_header X-Frame-Options "DENY" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header Content-Security-Policy "default-src 'self' https: data: 'unsafe-inline' 'unsafe-eval';" always;

    root /var/www/enterprise/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

---

### Blueprint 2: High-Performance Microcaching Configuration

Microcaching caches dynamic backend API responses for very short durations (e.g. 1 to 5 seconds), absorbing massive traffic spikes while serving near-instant data:

```nginx
http {
    # Define cache zone in RAM/Disk: 10MB keys, 1GB disk capacity, inactive after 60m
    proxy_cache_path /var/cache/nginx/micro levels=1:2 keys_zone=MICROCACHE:10m max_size=1g inactive=60m use_temp_path=off;

    server {
        listen 443 ssl http2;
        server_name api.enterprise.com;

        # Bypass cache for authenticated sessions or POST requests
        set $skip_cache 0;
        if ($request_method = POST) { set $skip_cache 1; }
        if ($http_authorization != "") { set $skip_cache 1; }
        if ($arg_nocache = "1") { set $skip_cache 1; }

        location / {
            proxy_pass http://backend_pool;
            proxy_cache MICROCACHE;
            proxy_cache_key "$scheme$request_method$host$request_uri";
            
            # Cache 200/302 for 5 seconds; 404 for 1 minute
            proxy_cache_valid 200 302 5s;
            proxy_cache_valid 404 1m;

            proxy_cache_bypass $skip_cache;
            proxy_no_cache $skip_cache;

            # Serve stale cache while upstream is updating or down
            proxy_cache_use_stale error timeout updating http_500 http_502 http_503 http_504;
            proxy_cache_background_update on;
            proxy_cache_lock on; # Mutex: only 1 request goes upstream to populate cache

            # Expose cache status to client headers (HIT, MISS, BYPASS, EXPIRED)
            add_header X-Cache-Status $upstream_cache_status always;
        }
    }
}
```

---

### Blueprint 3: Full-Duplex WebSocket Reverse Proxy (Socket.io)

```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    '' close;
}

upstream websocket_cluster {
    ip_hash; # Sticky sessions for stateful socket handshakes
    server 10.0.1.20:4000;
    server 10.0.1.21:4000;
}

server {
    listen 443 ssl http2;
    server_name ws.enterprise.com;

    location /socket.io/ {
        proxy_pass http://websocket_cluster;
        proxy_http_version 1.1;
        
        # Upgrade TCP connection to WebSocket protocol
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;

        # Disable buffering and extend timeouts for long-lived sockets
        proxy_buffering off;
        proxy_read_timeout 86400s;
        proxy_send_timeout 86400s;
    }
}
```

---

### Blueprint 4: Zero-Downtime Maintenance Fallback Switch

When backend instances crash or are taken down for schema upgrades, NGINX seamlessly renders a custom maintenance page without throwing raw 502/503 errors:

```nginx
server {
    listen 443 ssl http2;
    server_name app.enterprise.com;

    error_page 502 503 504 = @maintenance;

    location / {
        proxy_pass http://app_cluster;
        proxy_connect_timeout 3s;
        proxy_read_timeout 10s;
    }

    location @maintenance {
        root /var/www/maintenance;
        rewrite ^(.*)$ /maintenance.html break;
    }
}
```

---

### Blueprint 5: High-Performance Static Asset Delivery with Gzip & Brotli

```nginx
server {
    listen 443 ssl http2;
    server_name cdn.enterprise.com;
    root /var/www/static;

    # Gzip Compression
    gzip on;
    gzip_comp_level 6;
    gzip_min_length 256;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript image/svg+xml;

    # Inode / File Descriptor Caching in RAM
    open_file_cache max=10000 inactive=30s;
    open_file_cache_valid 60s;
    open_file_cache_min_uses 2;
    open_file_cache_errors on;

    # Aggressive Cache-Control for immutable static assets
    location ~* \.(css|js|jpg|jpeg|png|gif|ico|webp|svg|woff|woff2|ttf)$ {
        expires 1y;
        add_header Cache-Control "public, no-transform, immutable";
        access_log off;
        log_not_found off;
    }
}
```

---

### Blueprint 6: Enterprise Structured JSON Access Logging for Datadog / ELK

```nginx
http {
    log_format json_analytics escape=json '{'
        '"timestamp":"$time_iso8601",'
        '"client_ip":"$remote_addr",'
        '"x_forwarded_for":"$http_x_forwarded_for",'
        '"request_method":"$request_method",'
        '"request_uri":"$request_uri",'
        '"server_protocol":"$server_protocol",'
        '"status":$status,'
        '"body_bytes_sent":$body_bytes_sent,'
        '"request_time":$request_time,'
        '"upstream_response_time":"$upstream_response_time",'
        '"upstream_addr":"$upstream_addr",'
        '"upstream_status":"$upstream_status",'
        '"http_referrer":"$http_referer",'
        '"http_user_agent":"$http_user_agent"'
    '}';

    access_log /var/log/nginx/access.json.log json_analytics buffer=32k flush=5s;
}
```

---

## 9. Production Incident Playbooks & Debugging

### Incident 1: HTTP 502 Bad Gateway
- **Meaning**: NGINX received an invalid response (or socket reset / refused) from upstream server.
- **Troubleshooting Steps**:
  1. Inspect error log: `tail -n 20 /var/log/nginx/error.log`.
  2. If log shows `connect() failed (111: Connection refused)`: Upstream service (Node.js, Tomcat, Gunicorn) is stopped or crashed. Check `systemctl status <service>` or `docker ps`.
  3. If log shows `upstream sent too big header while reading response header`: The application returned excessively large cookies or headers. Fix by increasing buffer sizes:
     ```nginx
     proxy_buffer_size 128k;
     proxy_buffers 4 256k;
     proxy_busy_buffers_size 256k;
     ```

### Incident 2: HTTP 504 Gateway Timeout
- **Meaning**: NGINX successfully established a connection, but the upstream failed to return data within `proxy_read_timeout`.
- **Root Cause & Fix**:
  - Slow SQL queries or downstream third-party API deadlocks.
  - Temporarily extend read timeouts if running large report exports:
    ```nginx
    proxy_read_timeout 300s;
    proxy_connect_timeout 60s;
    ```

### Incident 3: HTTP 499 Client Closed Request
- **Meaning**: A custom NGINX status code indicating the client browser closed the connection before NGINX finished receiving upstream response.
- **Root Cause**: Client timeout was shorter than server response time (e.g. mobile app has a 5s HTTP timeout, but backend took 8s to query the database).

---

## 10. 15 Senior DevOps NGINX Interview Questions & Deep Answers

#### Q1: What is the exact difference between NGINX and Apache HTTP Server architecture?
- **Apache (Traditional Prefork/Worker)**: Process-driven or thread-driven. Each client connection requires an allocated process or OS thread. Under high concurrency (10,000+ connections), context switching and RAM consumption spike dramatically, causing memory starvation (C10K problem).
- **NGINX**: Event-driven and asynchronous. A small, fixed number of worker processes (typically 1 per CPU core) handle thousands of non-blocking client connections multiplexed through the Linux `epoll` kernel interface. Memory consumption is constant and minimal ($O(1)$).

#### Q2: What happens when you run `nginx -s reload`? How is zero-downtime reconfiguration achieved?
1. The Master process parses and validates syntax of the new configuration file. If invalid, the reload aborts without disrupting running traffic.
2. The Master spawns a new generation of Worker processes running the new configuration.
3. The Master sends `SIGQUIT` (graceful shutdown) to the old generation of workers.
4. Old workers stop accepting *new* connections, finish servicing all in-flight active client requests, and terminate cleanly once idle.

#### Q3: What is the difference between `proxy_pass http://upstream/` and `proxy_pass http://upstream`?
- Without trailing slash (`http://upstream`): NGINX passes the original request URI unchanged to the upstream server.
- With trailing slash (`http://upstream/`): NGINX strips the URI matching the `location` prefix and replaces it with the URI specified in `proxy_pass`.

#### Q4: How does `proxy_cache_use_stale` prevent cascading failures in production?
When upstream servers become overloaded, crash, or return 500/502/504 errors, `proxy_cache_use_stale` instructs NGINX to serve the previously cached version of the content to clients rather than returning an error. Combined with `proxy_cache_lock`, only a single request goes upstream to revalidate the cache, preventing "cache stampedes" from crushing recovering databases.

#### Q5: What is OCSP Stapling and why is it critical for TLS performance?
Online Certificate Status Protocol (OCSP) verifies if an SSL certificate has been revoked. Without stapling, the client browser must pause the TLS handshake and make a separate DNS and HTTP connection to the Certificate Authority's OCSP responder. With OCSP Stapling, NGINX queries the CA periodically, caches the cryptographically signed time-stamped proof, and "staples" it directly to the TLS handshake, eliminating extra client network roundtrips.

#### Q6: How does NGINX rate limiting handle request bursts with `burst` and `nodelay`?
- `limit_req zone=api rate=10r/s;`: Strictly permits 1 request every 100 milliseconds. Any incoming request arriving within 100ms of another is dropped.
- `burst=20`: Allows a client to burst up to 20 extra requests above the rate limit into a virtual queue. Requests are processed at 10r/s (delayed).
- `burst=20 nodelay`: Accommodates up to 20 burst requests **immediately without artificial delay**, but marks those bucket slots as consumed. If subsequent requests exceed the bucket before it leaks at 10r/s, they are rejected with HTTP 429.

#### Q7: What is the purpose of `open_file_cache`?
When serving thousands of static files, opening, reading metadata, and closing files consumes expensive disk inodes and system calls. `open_file_cache` caches open file descriptors, file sizes, modification times, and directory existence in RAM, radically decreasing system call overhead.

#### Q8: How do you configure NGINX to handle gRPC microservices traffic?
NGINX supports gRPC via `grpc_pass`:
```nginx
server {
    listen 50051 ssl http2;
    server_name grpc.enterprise.internal;
    
    location / {
        grpc_pass grpc://backend_grpc_cluster;
        grpc_set_header X-Real-IP $remote_addr;
    }
}
```

#### Q9: What does the directive `worker_rlimit_nofile` do?
It sets the maximum limit of open file descriptors (`RLIMIT_NOFILE`) for worker processes. Because each active client socket, upstream connection, and static file consumes a file descriptor, this parameter must be configured to at least $2 \times \text{worker\_connections}$.

#### Q10: What is the difference between Round Robin, Least Connections, and IP Hash load balancing?
- **Round Robin (Default)**: Distributes requests sequentially across backends. Best for uniform workloads.
- **Least Connections (`least_conn`)**: Directs traffic to the server with the fewest active connections. Best for long-lived transactions or variable-duration requests.
- **IP Hash (`ip_hash`)**: Hashes the first 3 octets of client IPv4 to guarantee session stickiness to the same backend server.

#### Q11: How do you protect NGINX against Slowloris DDoS attacks?
Slowloris attacks hold HTTP connections open by sending partial headers very slowly. Mitigate by setting aggressive header and body read timeouts:
```nginx
client_body_timeout 10s;
client_header_timeout 10s;
keepalive_timeout 15s;
send_timeout 10s;
```

#### Q12: How do you pass the true client IP to application servers through multiple proxy layers (CloudFront -> ALB -> NGINX)?
Use the `ngx_http_realip_module`:
```nginx
set_real_ip_from 10.0.0.0/16; # Trust ALB CIDR
real_ip_header X-Forwarded-For;
real_ip_recursive on;
```
This strips internal proxy hops and sets `$remote_addr` to the original client IP.

#### Q13: What is the difference between `rewrite` and `return 301`?
- `return 301 https://$host$request_uri;`: Fast, simple HTTP redirection that stops all further processing immediately without invoking the regex engine.
- `rewrite regex replacement [flag];`: Rewrites the internal URI within NGINX for further location matching (`break`, `last`), or issues client redirects (`redirect`, `permanent`). `return` is preferred for clean redirects.

#### Q14: How does NGINX support HTTP/3 (QUIC)?
NGINX 1.25+ supports HTTP/3 running over UDP on port 443:
```nginx
server {
    listen 443 quic reuseport;
    listen 443 ssl http2;
    
    ssl_protocols TLSv1.3;
    add_header Alt-Svc 'h3=":443"; ma=86400';
}
```

#### Q15: How do you prevent sensitive files (`.git`, `.env`, `.htaccess`) from being accessed?
Add a regex block with highest priority:
```nginx
location ~ /\.(?!well-known).* {
    deny all;
    access_log off;
    log_not_found off;
    return 404;
}
```
