---
title: "CKA Module 1: Workloads & Scheduling (250 Questions)"
tags:
  - kubernetes
  - cka
  - question-bank
  - devops
  - hands-on
created: 2026-11-01
updated: 2026-11-01
---

# CKA Module 1: Workloads & Scheduling (250 Questions)

> 📚 **Part of CKA 1000 Question Bank** | Master Index: [[00_CKA_1000_Master_Index]]  
> **Domain:** Workloads & Scheduling | **Total Labs in this Module:** 250

---

### Q0001: Imperative Pod Creation: Create Standalone Nginx Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `default`, create a standalone Pod named `web` running image `nginx:1.25`. If the namespace does not exist, create it first. Expose container port 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace default --dry-run=client -o yaml | kubectl apply -f -
kubectl run web --image=nginx:1.25 --port=80 -n default
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod web -n default
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n default`.

---

### Q0002: Imperative Pod Creation: Create Redis Cache Pod with Environment
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `backend`, create a standalone Pod named `cache` running image `redis:7.2-alpine`. If the namespace does not exist, create it first. Expose container port 6379.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace backend --dry-run=client -o yaml | kubectl apply -f -
kubectl run cache --image=redis:7.2-alpine --port=6379 -n backend
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod cache -n backend
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n backend`.

---

### Q0003: Imperative Pod Creation: Create Busybox Sleep Utility Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `tools`, create a standalone Pod named `util` running image `busybox:1.36`. If the namespace does not exist, create it first.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace tools --dry-run=client -o yaml | kubectl apply -f -
kubectl run util --image=busybox:1.36 -n tools
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod util -n tools
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n tools`.

---

### Q0004: Imperative Pod Creation: Create Memcached Service Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `cache-ns`, create a standalone Pod named `memcache` running image `memcached:1.6-alpine`. If the namespace does not exist, create it first. Expose container port 11211.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace cache-ns --dry-run=client -o yaml | kubectl apply -f -
kubectl run memcache --image=memcached:1.6-alpine --port=11211 -n cache-ns
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod memcache -n cache-ns
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n cache-ns`.

---

### Q0005: Imperative Pod Creation: Create Apache HTTPD Static Server
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `frontend`, create a standalone Pod named `httpd` running image `httpd:2.4-alpine`. If the namespace does not exist, create it first. Expose container port 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace frontend --dry-run=client -o yaml | kubectl apply -f -
kubectl run httpd --image=httpd:2.4-alpine --port=80 -n frontend
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod httpd -n frontend
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n frontend`.

---

### Q0006: Imperative Pod Creation: Create Node.js Microservice Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `services`, create a standalone Pod named `api` running image `node:20-alpine`. If the namespace does not exist, create it first. Expose container port 3000.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace services --dry-run=client -o yaml | kubectl apply -f -
kubectl run api --image=node:20-alpine --port=3000 -n services
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod api -n services
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n services`.

---

### Q0007: Imperative Pod Creation: Create Python Flask Gateway Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `core`, create a standalone Pod named `gateway` running image `python:3.11-slim`. If the namespace does not exist, create it first. Expose container port 5000.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace core --dry-run=client -o yaml | kubectl apply -f -
kubectl run gateway --image=python:3.11-slim --port=5000 -n core
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod gateway -n core
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n core`.

---

### Q0008: Imperative Pod Creation: Create PostgreSQL Database Pod with Custom Env
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `database`, create a standalone Pod named `db` running image `postgres:16-alpine`. If the namespace does not exist, create it first. Expose container port 5432.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace database --dry-run=client -o yaml | kubectl apply -f -
kubectl run db --image=postgres:16-alpine --port=5432 -n database
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod db -n database
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n database`.

---

### Q0009: Imperative Pod Creation: Create MariaDB Pod with Root Password Env
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `database`, create a standalone Pod named `mariadb` running image `mariadb:11.2`. If the namespace does not exist, create it first. Expose container port 3306.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace database --dry-run=client -o yaml | kubectl apply -f -
kubectl run mariadb --image=mariadb:11.2 --port=3306 -n database
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod mariadb -n database
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n database`.

---

### Q0010: Imperative Pod Creation: Create RabbitMQ Messaging Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `messaging`, create a standalone Pod named `queue` running image `rabbitmq:3.13-management`. If the namespace does not exist, create it first. Expose container port 5672.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace messaging --dry-run=client -o yaml | kubectl apply -f -
kubectl run queue --image=rabbitmq:3.13-management --port=5672 -n messaging
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod queue -n messaging
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n messaging`.

---

### Q0011: Imperative Pod Creation: Create Alpine Debug Pod with Curl Installed
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `debug-ns`, create a standalone Pod named `debugger` running image `alpine:3.19`. If the namespace does not exist, create it first.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace debug-ns --dry-run=client -o yaml | kubectl apply -f -
kubectl run debugger --image=alpine:3.19 -n debug-ns
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod debugger -n debug-ns
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n debug-ns`.

---

### Q0012: Imperative Pod Creation: Create Golang Health Probe Microservice
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `monitor`, create a standalone Pod named `health-svc` running image `golang:1.22-alpine`. If the namespace does not exist, create it first. Expose container port 8080.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace monitor --dry-run=client -o yaml | kubectl apply -f -
kubectl run health-svc --image=golang:1.22-alpine --port=8080 -n monitor
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod health-svc -n monitor
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n monitor`.

---

### Q0013: Imperative Pod Creation: Create Envoy Proxy Ingress Edge Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `networking`, create a standalone Pod named `edge` running image `envoyproxy/envoy:v1.29-latest`. If the namespace does not exist, create it first. Expose container port 10000.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace networking --dry-run=client -o yaml | kubectl apply -f -
kubectl run edge --image=envoyproxy/envoy:v1.29-latest --port=10000 -n networking
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod edge -n networking
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n networking`.

---

### Q0014: Imperative Pod Creation: Create Elasticsearch Single-Node Search Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `logging`, create a standalone Pod named `search` running image `elasticsearch:8.12.0`. If the namespace does not exist, create it first. Expose container port 9200.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace logging --dry-run=client -o yaml | kubectl apply -f -
kubectl run search --image=elasticsearch:8.12.0 --port=9200 -n logging
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod search -n logging
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n logging`.

---

### Q0015: Imperative Pod Creation: Create Kibana Dashboard UI Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `logging`, create a standalone Pod named `dashboard` running image `kibana:8.12.0`. If the namespace does not exist, create it first. Expose container port 5601.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace logging --dry-run=client -o yaml | kubectl apply -f -
kubectl run dashboard --image=kibana:8.12.0 --port=5601 -n logging
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod dashboard -n logging
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n logging`.

---

### Q0016: Imperative Pod Creation: Create Fluentd Log Collector Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `logging`, create a standalone Pod named `logger` running image `fluent/fluentd:v1.16`. If the namespace does not exist, create it first. Expose container port 24224.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace logging --dry-run=client -o yaml | kubectl apply -f -
kubectl run logger --image=fluent/fluentd:v1.16 --port=24224 -n logging
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod logger -n logging
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n logging`.

---

### Q0017: Imperative Pod Creation: Create Prometheus Scraper Instance Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `monitoring`, create a standalone Pod named `prom` running image `prom/prometheus:v2.50.0`. If the namespace does not exist, create it first. Expose container port 9090.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace monitoring --dry-run=client -o yaml | kubectl apply -f -
kubectl run prom --image=prom/prometheus:v2.50.0 --port=9090 -n monitoring
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod prom -n monitoring
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n monitoring`.

---

### Q0018: Imperative Pod Creation: Create Grafana Metrics Visualization Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `monitoring`, create a standalone Pod named `grafana` running image `grafana/grafana:10.3.0`. If the namespace does not exist, create it first. Expose container port 3000.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace monitoring --dry-run=client -o yaml | kubectl apply -f -
kubectl run grafana --image=grafana/grafana:10.3.0 --port=3000 -n monitoring
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod grafana -n monitoring
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n monitoring`.

---

### Q0019: Imperative Pod Creation: Create Consul Service Discovery Agent Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `service-mesh`, create a standalone Pod named `consul` running image `consul:1.18`. If the namespace does not exist, create it first. Expose container port 8500.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace service-mesh --dry-run=client -o yaml | kubectl apply -f -
kubectl run consul --image=consul:1.18 --port=8500 -n service-mesh
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod consul -n service-mesh
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n service-mesh`.

---

### Q0020: Imperative Pod Creation: Create Vault Secrets Engine Dev Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `security`, create a standalone Pod named `vault` running image `hashicorp/vault:1.15`. If the namespace does not exist, create it first. Expose container port 8200.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace security --dry-run=client -o yaml | kubectl apply -f -
kubectl run vault --image=hashicorp/vault:1.15 --port=8200 -n security
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod vault -n security
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n security`.

---

### Q0021: Imperative Pod Creation: Create MinIO S3 Compatible Object Storage Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `storage-ns`, create a standalone Pod named `s3` running image `minio/minio:RELEASE.2024-01-31`. If the namespace does not exist, create it first. Expose container port 9000.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace storage-ns --dry-run=client -o yaml | kubectl apply -f -
kubectl run s3 --image=minio/minio:RELEASE.2024-01-31 --port=9000 -n storage-ns
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod s3 -n storage-ns
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n storage-ns`.

---

### Q0022: Imperative Pod Creation: Create Traefik Reverse Proxy Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `ingress-ns`, create a standalone Pod named `traefik` running image `traefik:v3.0`. If the namespace does not exist, create it first. Expose container port 80.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace ingress-ns --dry-run=client -o yaml | kubectl apply -f -
kubectl run traefik --image=traefik:v3.0 --port=80 -n ingress-ns
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod traefik -n ingress-ns
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n ingress-ns`.

---

### Q0023: Imperative Pod Creation: Create Etcd Standalone Key-Value Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `infra`, create a standalone Pod named `etcd-dev` running image `quay.io/coreos/etcd:v3.5.12`. If the namespace does not exist, create it first. Expose container port 2379.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace infra --dry-run=client -o yaml | kubectl apply -f -
kubectl run etcd-dev --image=quay.io/coreos/etcd:v3.5.12 --port=2379 -n infra
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod etcd-dev -n infra
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n infra`.

---

### Q0024: Imperative Pod Creation: Create Kafka Stream Processing Worker Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `streaming`, create a standalone Pod named `kafka` running image `confluentinc/cp-kafka:7.6.0`. If the namespace does not exist, create it first. Expose container port 9092.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace streaming --dry-run=client -o yaml | kubectl apply -f -
kubectl run kafka --image=confluentinc/cp-kafka:7.6.0 --port=9092 -n streaming
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod kafka -n streaming
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n streaming`.

---

### Q0025: Imperative Pod Creation: Create Zookeeper Coordination Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `streaming`, create a standalone Pod named `zk` running image `zookeeper:3.9.1`. If the namespace does not exist, create it first. Expose container port 2181.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace streaming --dry-run=client -o yaml | kubectl apply -f -
kubectl run zk --image=zookeeper:3.9.1 --port=2181 -n streaming
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod zk -n streaming
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n streaming`.

---

### Q0026: Imperative Pod Creation: Create MongoDB Document Store Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `data`, create a standalone Pod named `nosql` running image `mongo:7.0`. If the namespace does not exist, create it first. Expose container port 27017.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace data --dry-run=client -o yaml | kubectl apply -f -
kubectl run nosql --image=mongo:7.0 --port=27017 -n data
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod nosql -n data
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n data`.

---

### Q0027: Imperative Pod Creation: Create InfluxDB Time-Series Metric Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `telemetry`, create a standalone Pod named `metrics-db` running image `influxdb:2.7-alpine`. If the namespace does not exist, create it first. Expose container port 8086.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace telemetry --dry-run=client -o yaml | kubectl apply -f -
kubectl run metrics-db --image=influxdb:2.7-alpine --port=8086 -n telemetry
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod metrics-db -n telemetry
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n telemetry`.

---

### Q0028: Imperative Pod Creation: Create Jaeger Tracing All-in-One Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `telemetry`, create a standalone Pod named `jaeger` running image `jaegertracing/all-in-one:1.54`. If the namespace does not exist, create it first. Expose container port 16686.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace telemetry --dry-run=client -o yaml | kubectl apply -f -
kubectl run jaeger --image=jaegertracing/all-in-one:1.54 --port=16686 -n telemetry
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod jaeger -n telemetry
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n telemetry`.

---

### Q0029: Imperative Pod Creation: Create Registry Local Image Cache Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `ci-cd`, create a standalone Pod named `local-reg` running image `registry:2.8`. If the namespace does not exist, create it first. Expose container port 5000.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace ci-cd --dry-run=client -o yaml | kubectl apply -f -
kubectl run local-reg --image=registry:2.8 --port=5000 -n ci-cd
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod local-reg -n ci-cd
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n ci-cd`.

---

### Q0030: Imperative Pod Creation: Create SonarQube Code Quality Analyzer Pod
**Domain:** Workloads & Scheduling | **Topic:** Pods & Imperative CLI | **Difficulty:** Easy | **Target Time:** 2 mins

#### 📝 Scenario & Task
In namespace `ci-cd`, create a standalone Pod named `sonar` running image `sonarqube:lts-community`. If the namespace does not exist, create it first. Expose container port 9000.

#### 💡 Solution (Command / Manifest)
```bash
kubectl create namespace ci-cd --dry-run=client -o yaml | kubectl apply -f -
kubectl run sonar --image=sonarqube:lts-community --port=9000 -n ci-cd
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod sonar -n ci-cd
# STATUS must be Running and READY 1/1
```

#### 🧠 Key Explanation & Exam Pro-Tip
Using `kubectl run` is the fastest way during the CKA exam to create isolated test Pods without writing YAML manually. Always verify target namespace with `-n ci-cd`.

---

### Q0031: Multi-Container Pod: App Engine with Log Sidecar #1
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-1` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-1.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-1.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-1
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 1 OK" >> /var/log/app-1.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-1.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-1 -n workloads
# READY must display 2/2
kubectl logs composite-app-1 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0032: Multi-Container Pod: App Engine with Log Sidecar #2
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-2` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-2.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-2.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-2
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 2 OK" >> /var/log/app-2.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-2.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-2 -n workloads
# READY must display 2/2
kubectl logs composite-app-2 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0033: Multi-Container Pod: App Engine with Log Sidecar #3
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-3` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-3.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-3.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-3
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 3 OK" >> /var/log/app-3.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-3.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-3 -n workloads
# READY must display 2/2
kubectl logs composite-app-3 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0034: Multi-Container Pod: App Engine with Log Sidecar #4
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-4` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-4.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-4.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-4
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 4 OK" >> /var/log/app-4.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-4.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-4 -n workloads
# READY must display 2/2
kubectl logs composite-app-4 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0035: Multi-Container Pod: App Engine with Log Sidecar #5
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-5` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-5.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-5.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-5
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 5 OK" >> /var/log/app-5.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-5.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-5 -n workloads
# READY must display 2/2
kubectl logs composite-app-5 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0036: Multi-Container Pod: App Engine with Log Sidecar #6
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-6` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-6.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-6.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-6
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 6 OK" >> /var/log/app-6.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-6.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-6 -n workloads
# READY must display 2/2
kubectl logs composite-app-6 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0037: Multi-Container Pod: App Engine with Log Sidecar #7
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-7` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-7.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-7.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-7
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 7 OK" >> /var/log/app-7.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-7.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-7 -n workloads
# READY must display 2/2
kubectl logs composite-app-7 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0038: Multi-Container Pod: App Engine with Log Sidecar #8
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-8` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-8.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-8.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-8
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 8 OK" >> /var/log/app-8.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-8.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-8 -n workloads
# READY must display 2/2
kubectl logs composite-app-8 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0039: Multi-Container Pod: App Engine with Log Sidecar #9
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-9` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-9.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-9.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-9
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 9 OK" >> /var/log/app-9.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-9.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-9 -n workloads
# READY must display 2/2
kubectl logs composite-app-9 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0040: Multi-Container Pod: App Engine with Log Sidecar #10
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-10` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-10.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-10.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-10
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 10 OK" >> /var/log/app-10.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-10.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-10 -n workloads
# READY must display 2/2
kubectl logs composite-app-10 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0041: Multi-Container Pod: App Engine with Log Sidecar #11
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-11` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-11.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-11.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-11
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 11 OK" >> /var/log/app-11.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-11.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-11 -n workloads
# READY must display 2/2
kubectl logs composite-app-11 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0042: Multi-Container Pod: App Engine with Log Sidecar #12
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-12` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-12.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-12.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-12
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 12 OK" >> /var/log/app-12.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-12.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-12 -n workloads
# READY must display 2/2
kubectl logs composite-app-12 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0043: Multi-Container Pod: App Engine with Log Sidecar #13
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-13` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-13.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-13.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-13
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 13 OK" >> /var/log/app-13.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-13.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-13 -n workloads
# READY must display 2/2
kubectl logs composite-app-13 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0044: Multi-Container Pod: App Engine with Log Sidecar #14
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-14` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-14.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-14.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-14
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 14 OK" >> /var/log/app-14.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-14.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-14 -n workloads
# READY must display 2/2
kubectl logs composite-app-14 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0045: Multi-Container Pod: App Engine with Log Sidecar #15
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-15` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-15.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-15.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-15
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 15 OK" >> /var/log/app-15.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-15.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-15 -n workloads
# READY must display 2/2
kubectl logs composite-app-15 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0046: Multi-Container Pod: App Engine with Log Sidecar #16
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-16` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-16.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-16.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-16
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 16 OK" >> /var/log/app-16.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-16.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-16 -n workloads
# READY must display 2/2
kubectl logs composite-app-16 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0047: Multi-Container Pod: App Engine with Log Sidecar #17
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-17` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-17.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-17.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-17
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 17 OK" >> /var/log/app-17.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-17.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-17 -n workloads
# READY must display 2/2
kubectl logs composite-app-17 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0048: Multi-Container Pod: App Engine with Log Sidecar #18
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-18` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-18.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-18.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-18
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 18 OK" >> /var/log/app-18.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-18.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-18 -n workloads
# READY must display 2/2
kubectl logs composite-app-18 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0049: Multi-Container Pod: App Engine with Log Sidecar #19
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-19` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-19.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-19.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-19
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 19 OK" >> /var/log/app-19.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-19.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-19 -n workloads
# READY must display 2/2
kubectl logs composite-app-19 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0050: Multi-Container Pod: App Engine with Log Sidecar #20
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-20` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-20.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-20.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-20
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 20 OK" >> /var/log/app-20.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-20.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-20 -n workloads
# READY must display 2/2
kubectl logs composite-app-20 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0051: Multi-Container Pod: App Engine with Log Sidecar #21
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-21` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-21.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-21.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-21
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 21 OK" >> /var/log/app-21.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-21.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-21 -n workloads
# READY must display 2/2
kubectl logs composite-app-21 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0052: Multi-Container Pod: App Engine with Log Sidecar #22
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-22` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-22.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-22.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-22
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 22 OK" >> /var/log/app-22.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-22.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-22 -n workloads
# READY must display 2/2
kubectl logs composite-app-22 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0053: Multi-Container Pod: App Engine with Log Sidecar #23
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-23` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-23.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-23.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-23
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 23 OK" >> /var/log/app-23.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-23.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-23 -n workloads
# READY must display 2/2
kubectl logs composite-app-23 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0054: Multi-Container Pod: App Engine with Log Sidecar #24
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-24` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-24.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-24.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-24
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 24 OK" >> /var/log/app-24.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-24.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-24 -n workloads
# READY must display 2/2
kubectl logs composite-app-24 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0055: Multi-Container Pod: App Engine with Log Sidecar #25
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-25` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-25.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-25.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-25
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 25 OK" >> /var/log/app-25.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-25.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-25 -n workloads
# READY must display 2/2
kubectl logs composite-app-25 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0056: Multi-Container Pod: App Engine with Log Sidecar #26
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-26` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-26.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-26.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-26
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 26 OK" >> /var/log/app-26.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-26.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-26 -n workloads
# READY must display 2/2
kubectl logs composite-app-26 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0057: Multi-Container Pod: App Engine with Log Sidecar #27
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-27` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-27.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-27.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-27
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 27 OK" >> /var/log/app-27.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-27.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-27 -n workloads
# READY must display 2/2
kubectl logs composite-app-27 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0058: Multi-Container Pod: App Engine with Log Sidecar #28
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-28` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-28.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-28.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-28
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 28 OK" >> /var/log/app-28.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-28.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-28 -n workloads
# READY must display 2/2
kubectl logs composite-app-28 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0059: Multi-Container Pod: App Engine with Log Sidecar #29
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-29` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-29.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-29.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-29
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 29 OK" >> /var/log/app-29.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-29.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-29 -n workloads
# READY must display 2/2
kubectl logs composite-app-29 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0060: Multi-Container Pod: App Engine with Log Sidecar #30
**Domain:** Workloads & Scheduling | **Topic:** Multi-Container Pods | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `composite-app-30` in namespace `workloads`. The Pod must have two containers sharing an `emptyDir` volume named `shared-logs`:
1. `producer`: `busybox:1.36` writing timestamp strings to `/var/log/app-30.log` every 2s.
2. `consumer`: `busybox:1.36` reading and tailing `/var/log/app-30.log`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: composite-app-30
  namespace: workloads
spec:
  volumes:
  - name: shared-logs
    emptyDir: {}
  containers:
  - name: producer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - while true; do echo "$(date) - Service 30 OK" >> /var/log/app-30.log; sleep 2; done
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
  - name: consumer
    image: busybox:1.36
    command: ["/bin/sh", "-c"]
    args:
    - tail -f /var/log/app-30.log
    volumeMounts:
    - name: shared-logs
      mountPath: /var/log
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod composite-app-30 -n workloads
# READY must display 2/2
kubectl logs composite-app-30 -c consumer -n workloads
```

#### 🧠 Key Explanation & Exam Pro-Tip
Multi-container pods share the network namespace (localhost) and storage volumes (emptyDir). In the exam, remember to pass `-c <container-name>` to `kubectl logs` and `kubectl exec`.

---

### Q0061: Init Container Readiness Gate #1
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-1` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-1
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-1 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0062: Init Container Readiness Gate #2
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-2` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-2
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-2 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0063: Init Container Readiness Gate #3
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-3` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-3
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-3 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0064: Init Container Readiness Gate #4
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-4` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-4
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-4 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0065: Init Container Readiness Gate #5
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-5` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-5
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-5 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0066: Init Container Readiness Gate #6
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-6` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-6
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-6 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0067: Init Container Readiness Gate #7
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-7` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-7
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-7 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0068: Init Container Readiness Gate #8
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-8` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-8
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-8 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0069: Init Container Readiness Gate #9
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-9` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-9
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-9 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0070: Init Container Readiness Gate #10
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-10` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-10
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-10 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0071: Init Container Readiness Gate #11
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-11` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-11
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-11 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0072: Init Container Readiness Gate #12
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-12` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-12
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-12 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0073: Init Container Readiness Gate #13
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-13` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-13
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-13 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0074: Init Container Readiness Gate #14
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-14` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-14
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-14 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0075: Init Container Readiness Gate #15
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-15` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-15
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-15 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0076: Init Container Readiness Gate #16
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-16` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-16
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-16 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0077: Init Container Readiness Gate #17
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-17` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-17
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-17 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0078: Init Container Readiness Gate #18
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-18` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-18
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-18 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0079: Init Container Readiness Gate #19
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-19` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-19
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-19 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0080: Init Container Readiness Gate #20
**Domain:** Workloads & Scheduling | **Topic:** Init Containers & Lifecycle | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a Pod named `init-gated-pod-20` in namespace `default`. It must contain an init container `init-check` using `busybox:1.36` that sleeps for 5 seconds before completing, and a main container `web` running `nginx:alpine`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: init-gated-pod-20
spec:
  initContainers:
  - name: init-check
    image: busybox:1.36
    command: ['sh', '-c', 'sleep 5 && echo "Init completed"']
  containers:
  - name: web
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl get pod init-gated-pod-20 -w
# Observe transition: Init:0/1 -> PodInitializing -> Running
```

#### 🧠 Key Explanation & Exam Pro-Tip
Init containers run to completion sequentially before any application containers start. If an init container fails, Kubernetes restarts the pod unless restartPolicy is Never.

---

### Q0081: Deployment Rolling Strategy & Rollback #1
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-1` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-1
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-1
  template:
    metadata:
      labels:
        app: worker-1
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-1 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-1 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-1 -n apps
kubectl get deploy deploy-worker-1 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0082: Deployment Rolling Strategy & Rollback #2
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-2` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-2
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-2
  template:
    metadata:
      labels:
        app: worker-2
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-2 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-2 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-2 -n apps
kubectl get deploy deploy-worker-2 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0083: Deployment Rolling Strategy & Rollback #3
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-3` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-3
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-3
  template:
    metadata:
      labels:
        app: worker-3
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-3 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-3 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-3 -n apps
kubectl get deploy deploy-worker-3 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0084: Deployment Rolling Strategy & Rollback #4
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-4` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-4
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-4
  template:
    metadata:
      labels:
        app: worker-4
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-4 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-4 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-4 -n apps
kubectl get deploy deploy-worker-4 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0085: Deployment Rolling Strategy & Rollback #5
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-5` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-5
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-5
  template:
    metadata:
      labels:
        app: worker-5
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-5 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-5 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-5 -n apps
kubectl get deploy deploy-worker-5 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0086: Deployment Rolling Strategy & Rollback #6
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-6` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-6
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-6
  template:
    metadata:
      labels:
        app: worker-6
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-6 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-6 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-6 -n apps
kubectl get deploy deploy-worker-6 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0087: Deployment Rolling Strategy & Rollback #7
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-7` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-7
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-7
  template:
    metadata:
      labels:
        app: worker-7
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-7 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-7 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-7 -n apps
kubectl get deploy deploy-worker-7 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0088: Deployment Rolling Strategy & Rollback #8
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-8` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-8
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-8
  template:
    metadata:
      labels:
        app: worker-8
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-8 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-8 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-8 -n apps
kubectl get deploy deploy-worker-8 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0089: Deployment Rolling Strategy & Rollback #9
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-9` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-9
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-9
  template:
    metadata:
      labels:
        app: worker-9
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-9 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-9 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-9 -n apps
kubectl get deploy deploy-worker-9 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0090: Deployment Rolling Strategy & Rollback #10
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-10` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-10
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-10
  template:
    metadata:
      labels:
        app: worker-10
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-10 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-10 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-10 -n apps
kubectl get deploy deploy-worker-10 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0091: Deployment Rolling Strategy & Rollback #11
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-11` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-11
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-11
  template:
    metadata:
      labels:
        app: worker-11
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-11 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-11 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-11 -n apps
kubectl get deploy deploy-worker-11 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0092: Deployment Rolling Strategy & Rollback #12
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-12` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-12
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-12
  template:
    metadata:
      labels:
        app: worker-12
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-12 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-12 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-12 -n apps
kubectl get deploy deploy-worker-12 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0093: Deployment Rolling Strategy & Rollback #13
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-13` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-13
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-13
  template:
    metadata:
      labels:
        app: worker-13
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-13 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-13 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-13 -n apps
kubectl get deploy deploy-worker-13 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0094: Deployment Rolling Strategy & Rollback #14
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-14` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-14
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-14
  template:
    metadata:
      labels:
        app: worker-14
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-14 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-14 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-14 -n apps
kubectl get deploy deploy-worker-14 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0095: Deployment Rolling Strategy & Rollback #15
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-15` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-15
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-15
  template:
    metadata:
      labels:
        app: worker-15
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-15 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-15 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-15 -n apps
kubectl get deploy deploy-worker-15 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0096: Deployment Rolling Strategy & Rollback #16
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-16` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-16
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-16
  template:
    metadata:
      labels:
        app: worker-16
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-16 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-16 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-16 -n apps
kubectl get deploy deploy-worker-16 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0097: Deployment Rolling Strategy & Rollback #17
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-17` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-17
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-17
  template:
    metadata:
      labels:
        app: worker-17
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-17 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-17 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-17 -n apps
kubectl get deploy deploy-worker-17 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0098: Deployment Rolling Strategy & Rollback #18
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-18` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-18
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-18
  template:
    metadata:
      labels:
        app: worker-18
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-18 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-18 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-18 -n apps
kubectl get deploy deploy-worker-18 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0099: Deployment Rolling Strategy & Rollback #19
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-19` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-19
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-19
  template:
    metadata:
      labels:
        app: worker-19
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-19 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-19 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-19 -n apps
kubectl get deploy deploy-worker-19 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0100: Deployment Rolling Strategy & Rollback #20
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-20` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-20
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-20
  template:
    metadata:
      labels:
        app: worker-20
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-20 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-20 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-20 -n apps
kubectl get deploy deploy-worker-20 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0101: Deployment Rolling Strategy & Rollback #21
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-21` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-21
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-21
  template:
    metadata:
      labels:
        app: worker-21
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-21 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-21 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-21 -n apps
kubectl get deploy deploy-worker-21 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0102: Deployment Rolling Strategy & Rollback #22
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-22` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-22
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-22
  template:
    metadata:
      labels:
        app: worker-22
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-22 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-22 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-22 -n apps
kubectl get deploy deploy-worker-22 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0103: Deployment Rolling Strategy & Rollback #23
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-23` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-23
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-23
  template:
    metadata:
      labels:
        app: worker-23
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-23 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-23 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-23 -n apps
kubectl get deploy deploy-worker-23 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0104: Deployment Rolling Strategy & Rollback #24
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-24` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-24
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-24
  template:
    metadata:
      labels:
        app: worker-24
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-24 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-24 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-24 -n apps
kubectl get deploy deploy-worker-24 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0105: Deployment Rolling Strategy & Rollback #25
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-25` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-25
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-25
  template:
    metadata:
      labels:
        app: worker-25
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-25 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-25 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-25 -n apps
kubectl get deploy deploy-worker-25 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0106: Deployment Rolling Strategy & Rollback #26
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-26` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-26
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-26
  template:
    metadata:
      labels:
        app: worker-26
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-26 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-26 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-26 -n apps
kubectl get deploy deploy-worker-26 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0107: Deployment Rolling Strategy & Rollback #27
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-27` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-27
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-27
  template:
    metadata:
      labels:
        app: worker-27
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-27 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-27 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-27 -n apps
kubectl get deploy deploy-worker-27 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0108: Deployment Rolling Strategy & Rollback #28
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-28` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-28
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-28
  template:
    metadata:
      labels:
        app: worker-28
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-28 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-28 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-28 -n apps
kubectl get deploy deploy-worker-28 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0109: Deployment Rolling Strategy & Rollback #29
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-29` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-29
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-29
  template:
    metadata:
      labels:
        app: worker-29
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-29 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-29 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-29 -n apps
kubectl get deploy deploy-worker-29 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0110: Deployment Rolling Strategy & Rollback #30
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-30` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-30
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-30
  template:
    metadata:
      labels:
        app: worker-30
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-30 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-30 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-30 -n apps
kubectl get deploy deploy-worker-30 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0111: Deployment Rolling Strategy & Rollback #31
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-31` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-31
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-31
  template:
    metadata:
      labels:
        app: worker-31
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-31 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-31 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-31 -n apps
kubectl get deploy deploy-worker-31 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0112: Deployment Rolling Strategy & Rollback #32
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-32` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-32
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-32
  template:
    metadata:
      labels:
        app: worker-32
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-32 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-32 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-32 -n apps
kubectl get deploy deploy-worker-32 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0113: Deployment Rolling Strategy & Rollback #33
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-33` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-33
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-33
  template:
    metadata:
      labels:
        app: worker-33
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-33 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-33 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-33 -n apps
kubectl get deploy deploy-worker-33 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0114: Deployment Rolling Strategy & Rollback #34
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-34` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-34
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-34
  template:
    metadata:
      labels:
        app: worker-34
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-34 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-34 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-34 -n apps
kubectl get deploy deploy-worker-34 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0115: Deployment Rolling Strategy & Rollback #35
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-35` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-35
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-35
  template:
    metadata:
      labels:
        app: worker-35
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-35 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-35 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-35 -n apps
kubectl get deploy deploy-worker-35 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0116: Deployment Rolling Strategy & Rollback #36
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-36` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-36
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-36
  template:
    metadata:
      labels:
        app: worker-36
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-36 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-36 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-36 -n apps
kubectl get deploy deploy-worker-36 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0117: Deployment Rolling Strategy & Rollback #37
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-37` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-37
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-37
  template:
    metadata:
      labels:
        app: worker-37
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-37 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-37 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-37 -n apps
kubectl get deploy deploy-worker-37 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0118: Deployment Rolling Strategy & Rollback #38
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-38` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-38
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-38
  template:
    metadata:
      labels:
        app: worker-38
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-38 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-38 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-38 -n apps
kubectl get deploy deploy-worker-38 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0119: Deployment Rolling Strategy & Rollback #39
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-39` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-39
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-39
  template:
    metadata:
      labels:
        app: worker-39
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-39 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-39 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-39 -n apps
kubectl get deploy deploy-worker-39 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0120: Deployment Rolling Strategy & Rollback #40
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-40` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-40
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-40
  template:
    metadata:
      labels:
        app: worker-40
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-40 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-40 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-40 -n apps
kubectl get deploy deploy-worker-40 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0121: Deployment Rolling Strategy & Rollback #41
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-41` with 3 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-41
  namespace: apps
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-41
  template:
    metadata:
      labels:
        app: worker-41
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-41 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-41 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-41 -n apps
kubectl get deploy deploy-worker-41 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0122: Deployment Rolling Strategy & Rollback #42
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-42` with 4 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-42
  namespace: apps
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-42
  template:
    metadata:
      labels:
        app: worker-42
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-42 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-42 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-42 -n apps
kubectl get deploy deploy-worker-42 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0123: Deployment Rolling Strategy & Rollback #43
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-43` with 5 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-43
  namespace: apps
spec:
  replicas: 5
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-43
  template:
    metadata:
      labels:
        app: worker-43
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-43 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-43 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-43 -n apps
kubectl get deploy deploy-worker-43 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0124: Deployment Rolling Strategy & Rollback #44
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-44` with 6 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-44
  namespace: apps
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-44
  template:
    metadata:
      labels:
        app: worker-44
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-44 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-44 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-44 -n apps
kubectl get deploy deploy-worker-44 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0125: Deployment Rolling Strategy & Rollback #45
**Domain:** Workloads & Scheduling | **Topic:** Deployments & Rollouts | **Difficulty:** Medium | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Deployment named `deploy-worker-45` with 2 replicas running image `nginx:1.21` in namespace `apps`. Configure a RollingUpdate strategy with `maxSurge: 1` and `maxUnavailable: 0`. Then perform an in-place image update to `nginx:1.24` and verify zero downtime.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: deploy-worker-45
  namespace: apps
spec:
  replicas: 2
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: worker-45
  template:
    metadata:
      labels:
        app: worker-45
    spec:
      containers:
      - name: nginx
        image: nginx:1.21
```
```bash
# Update image
kubectl set image deployment/deploy-worker-45 nginx=nginx:1.24 -n apps --record
kubectl rollout status deployment/deploy-worker-45 -n apps
```

#### 🔍 Verification & Expected Output
```bash
kubectl rollout history deployment/deploy-worker-45 -n apps
kubectl get deploy deploy-worker-45 -n apps
```

#### 🧠 Key Explanation & Exam Pro-Tip
Setting maxUnavailable to 0 guarantees that 100% of required replicas remain online throughout the entire rollout process.

---

### Q0126: Batch Processing Job & Scheduled CronJob #1
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-1` scheduled to run every hour at minute `1` (`1 * * * *`). It should execute `busybox:1.36` running `echo Batch job 1 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-1
spec:
  schedule: "1 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 1 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-1
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-1 test-run-1
kubectl get job test-run-1
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0127: Batch Processing Job & Scheduled CronJob #2
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-2` scheduled to run every hour at minute `2` (`2 * * * *`). It should execute `busybox:1.36` running `echo Batch job 2 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-2
spec:
  schedule: "2 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 2 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-2
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-2 test-run-2
kubectl get job test-run-2
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0128: Batch Processing Job & Scheduled CronJob #3
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-3` scheduled to run every hour at minute `3` (`3 * * * *`). It should execute `busybox:1.36` running `echo Batch job 3 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-3
spec:
  schedule: "3 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 3 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-3
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-3 test-run-3
kubectl get job test-run-3
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0129: Batch Processing Job & Scheduled CronJob #4
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-4` scheduled to run every hour at minute `4` (`4 * * * *`). It should execute `busybox:1.36` running `echo Batch job 4 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-4
spec:
  schedule: "4 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 4 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-4
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-4 test-run-4
kubectl get job test-run-4
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0130: Batch Processing Job & Scheduled CronJob #5
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-5` scheduled to run every hour at minute `5` (`5 * * * *`). It should execute `busybox:1.36` running `echo Batch job 5 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-5
spec:
  schedule: "5 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 5 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-5
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-5 test-run-5
kubectl get job test-run-5
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0131: Batch Processing Job & Scheduled CronJob #6
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-6` scheduled to run every hour at minute `6` (`6 * * * *`). It should execute `busybox:1.36` running `echo Batch job 6 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-6
spec:
  schedule: "6 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 6 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-6
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-6 test-run-6
kubectl get job test-run-6
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0132: Batch Processing Job & Scheduled CronJob #7
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-7` scheduled to run every hour at minute `7` (`7 * * * *`). It should execute `busybox:1.36` running `echo Batch job 7 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-7
spec:
  schedule: "7 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 7 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-7
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-7 test-run-7
kubectl get job test-run-7
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0133: Batch Processing Job & Scheduled CronJob #8
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-8` scheduled to run every hour at minute `8` (`8 * * * *`). It should execute `busybox:1.36` running `echo Batch job 8 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-8
spec:
  schedule: "8 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 8 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-8
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-8 test-run-8
kubectl get job test-run-8
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0134: Batch Processing Job & Scheduled CronJob #9
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-9` scheduled to run every hour at minute `9` (`9 * * * *`). It should execute `busybox:1.36` running `echo Batch job 9 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-9
spec:
  schedule: "9 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 9 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-9
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-9 test-run-9
kubectl get job test-run-9
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0135: Batch Processing Job & Scheduled CronJob #10
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-10` scheduled to run every hour at minute `10` (`10 * * * *`). It should execute `busybox:1.36` running `echo Batch job 10 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-10
spec:
  schedule: "10 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 10 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-10
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-10 test-run-10
kubectl get job test-run-10
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0136: Batch Processing Job & Scheduled CronJob #11
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-11` scheduled to run every hour at minute `11` (`11 * * * *`). It should execute `busybox:1.36` running `echo Batch job 11 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-11
spec:
  schedule: "11 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 11 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-11
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-11 test-run-11
kubectl get job test-run-11
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0137: Batch Processing Job & Scheduled CronJob #12
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-12` scheduled to run every hour at minute `12` (`12 * * * *`). It should execute `busybox:1.36` running `echo Batch job 12 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-12
spec:
  schedule: "12 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 12 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-12
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-12 test-run-12
kubectl get job test-run-12
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0138: Batch Processing Job & Scheduled CronJob #13
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-13` scheduled to run every hour at minute `13` (`13 * * * *`). It should execute `busybox:1.36` running `echo Batch job 13 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-13
spec:
  schedule: "13 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 13 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-13
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-13 test-run-13
kubectl get job test-run-13
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0139: Batch Processing Job & Scheduled CronJob #14
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-14` scheduled to run every hour at minute `14` (`14 * * * *`). It should execute `busybox:1.36` running `echo Batch job 14 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-14
spec:
  schedule: "14 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 14 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-14
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-14 test-run-14
kubectl get job test-run-14
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0140: Batch Processing Job & Scheduled CronJob #15
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-15` scheduled to run every hour at minute `15` (`15 * * * *`). It should execute `busybox:1.36` running `echo Batch job 15 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-15
spec:
  schedule: "15 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 15 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-15
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-15 test-run-15
kubectl get job test-run-15
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0141: Batch Processing Job & Scheduled CronJob #16
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-16` scheduled to run every hour at minute `16` (`16 * * * *`). It should execute `busybox:1.36` running `echo Batch job 16 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-16
spec:
  schedule: "16 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 16 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-16
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-16 test-run-16
kubectl get job test-run-16
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0142: Batch Processing Job & Scheduled CronJob #17
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-17` scheduled to run every hour at minute `17` (`17 * * * *`). It should execute `busybox:1.36` running `echo Batch job 17 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-17
spec:
  schedule: "17 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 17 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-17
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-17 test-run-17
kubectl get job test-run-17
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0143: Batch Processing Job & Scheduled CronJob #18
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-18` scheduled to run every hour at minute `18` (`18 * * * *`). It should execute `busybox:1.36` running `echo Batch job 18 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-18
spec:
  schedule: "18 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 18 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-18
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-18 test-run-18
kubectl get job test-run-18
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0144: Batch Processing Job & Scheduled CronJob #19
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-19` scheduled to run every hour at minute `19` (`19 * * * *`). It should execute `busybox:1.36` running `echo Batch job 19 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-19
spec:
  schedule: "19 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 19 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-19
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-19 test-run-19
kubectl get job test-run-19
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0145: Batch Processing Job & Scheduled CronJob #20
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-20` scheduled to run every hour at minute `20` (`20 * * * *`). It should execute `busybox:1.36` running `echo Batch job 20 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-20
spec:
  schedule: "20 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 20 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-20
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-20 test-run-20
kubectl get job test-run-20
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0146: Batch Processing Job & Scheduled CronJob #21
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-21` scheduled to run every hour at minute `21` (`21 * * * *`). It should execute `busybox:1.36` running `echo Batch job 21 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-21
spec:
  schedule: "21 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 21 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-21
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-21 test-run-21
kubectl get job test-run-21
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0147: Batch Processing Job & Scheduled CronJob #22
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-22` scheduled to run every hour at minute `22` (`22 * * * *`). It should execute `busybox:1.36` running `echo Batch job 22 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-22
spec:
  schedule: "22 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 22 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-22
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-22 test-run-22
kubectl get job test-run-22
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0148: Batch Processing Job & Scheduled CronJob #23
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-23` scheduled to run every hour at minute `23` (`23 * * * *`). It should execute `busybox:1.36` running `echo Batch job 23 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-23
spec:
  schedule: "23 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 23 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-23
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-23 test-run-23
kubectl get job test-run-23
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0149: Batch Processing Job & Scheduled CronJob #24
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-24` scheduled to run every hour at minute `24` (`24 * * * *`). It should execute `busybox:1.36` running `echo Batch job 24 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-24
spec:
  schedule: "24 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 24 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-24
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-24 test-run-24
kubectl get job test-run-24
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0150: Batch Processing Job & Scheduled CronJob #25
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-25` scheduled to run every hour at minute `25` (`25 * * * *`). It should execute `busybox:1.36` running `echo Batch job 25 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-25
spec:
  schedule: "25 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 25 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-25
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-25 test-run-25
kubectl get job test-run-25
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0151: Batch Processing Job & Scheduled CronJob #26
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-26` scheduled to run every hour at minute `26` (`26 * * * *`). It should execute `busybox:1.36` running `echo Batch job 26 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-26
spec:
  schedule: "26 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 26 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-26
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-26 test-run-26
kubectl get job test-run-26
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0152: Batch Processing Job & Scheduled CronJob #27
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-27` scheduled to run every hour at minute `27` (`27 * * * *`). It should execute `busybox:1.36` running `echo Batch job 27 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-27
spec:
  schedule: "27 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 27 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-27
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-27 test-run-27
kubectl get job test-run-27
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0153: Batch Processing Job & Scheduled CronJob #28
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-28` scheduled to run every hour at minute `28` (`28 * * * *`). It should execute `busybox:1.36` running `echo Batch job 28 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-28
spec:
  schedule: "28 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 28 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-28
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-28 test-run-28
kubectl get job test-run-28
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0154: Batch Processing Job & Scheduled CronJob #29
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-29` scheduled to run every hour at minute `29` (`29 * * * *`). It should execute `busybox:1.36` running `echo Batch job 29 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-29
spec:
  schedule: "29 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 29 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-29
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-29 test-run-29
kubectl get job test-run-29
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0155: Batch Processing Job & Scheduled CronJob #30
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-30` scheduled to run every hour at minute `30` (`30 * * * *`). It should execute `busybox:1.36` running `echo Batch job 30 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-30
spec:
  schedule: "30 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 30 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-30
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-30 test-run-30
kubectl get job test-run-30
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0156: Batch Processing Job & Scheduled CronJob #31
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-31` scheduled to run every hour at minute `31` (`31 * * * *`). It should execute `busybox:1.36` running `echo Batch job 31 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-31
spec:
  schedule: "31 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 31 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-31
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-31 test-run-31
kubectl get job test-run-31
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0157: Batch Processing Job & Scheduled CronJob #32
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-32` scheduled to run every hour at minute `32` (`32 * * * *`). It should execute `busybox:1.36` running `echo Batch job 32 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-32
spec:
  schedule: "32 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 32 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-32
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-32 test-run-32
kubectl get job test-run-32
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0158: Batch Processing Job & Scheduled CronJob #33
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-33` scheduled to run every hour at minute `33` (`33 * * * *`). It should execute `busybox:1.36` running `echo Batch job 33 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-33
spec:
  schedule: "33 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 33 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-33
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-33 test-run-33
kubectl get job test-run-33
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0159: Batch Processing Job & Scheduled CronJob #34
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-34` scheduled to run every hour at minute `34` (`34 * * * *`). It should execute `busybox:1.36` running `echo Batch job 34 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-34
spec:
  schedule: "34 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 34 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-34
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-34 test-run-34
kubectl get job test-run-34
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0160: Batch Processing Job & Scheduled CronJob #35
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-35` scheduled to run every hour at minute `35` (`35 * * * *`). It should execute `busybox:1.36` running `echo Batch job 35 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-35
spec:
  schedule: "35 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 35 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-35
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-35 test-run-35
kubectl get job test-run-35
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0161: Batch Processing Job & Scheduled CronJob #36
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-36` scheduled to run every hour at minute `36` (`36 * * * *`). It should execute `busybox:1.36` running `echo Batch job 36 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-36
spec:
  schedule: "36 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 36 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-36
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-36 test-run-36
kubectl get job test-run-36
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0162: Batch Processing Job & Scheduled CronJob #37
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-37` scheduled to run every hour at minute `37` (`37 * * * *`). It should execute `busybox:1.36` running `echo Batch job 37 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-37
spec:
  schedule: "37 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 37 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-37
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-37 test-run-37
kubectl get job test-run-37
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0163: Batch Processing Job & Scheduled CronJob #38
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-38` scheduled to run every hour at minute `38` (`38 * * * *`). It should execute `busybox:1.36` running `echo Batch job 38 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-38
spec:
  schedule: "38 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 38 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-38
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-38 test-run-38
kubectl get job test-run-38
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0164: Batch Processing Job & Scheduled CronJob #39
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-39` scheduled to run every hour at minute `39` (`39 * * * *`). It should execute `busybox:1.36` running `echo Batch job 39 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-39
spec:
  schedule: "39 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 39 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-39
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-39 test-run-39
kubectl get job test-run-39
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0165: Batch Processing Job & Scheduled CronJob #40
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-40` scheduled to run every hour at minute `40` (`40 * * * *`). It should execute `busybox:1.36` running `echo Batch job 40 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-40
spec:
  schedule: "40 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 40 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-40
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-40 test-run-40
kubectl get job test-run-40
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0166: Batch Processing Job & Scheduled CronJob #41
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-41` scheduled to run every hour at minute `41` (`41 * * * *`). It should execute `busybox:1.36` running `echo Batch job 41 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-41
spec:
  schedule: "41 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 41 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-41
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-41 test-run-41
kubectl get job test-run-41
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0167: Batch Processing Job & Scheduled CronJob #42
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-42` scheduled to run every hour at minute `42` (`42 * * * *`). It should execute `busybox:1.36` running `echo Batch job 42 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-42
spec:
  schedule: "42 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 42 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-42
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-42 test-run-42
kubectl get job test-run-42
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0168: Batch Processing Job & Scheduled CronJob #43
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-43` scheduled to run every hour at minute `43` (`43 * * * *`). It should execute `busybox:1.36` running `echo Batch job 43 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-43
spec:
  schedule: "43 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 43 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-43
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-43 test-run-43
kubectl get job test-run-43
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0169: Batch Processing Job & Scheduled CronJob #44
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-44` scheduled to run every hour at minute `44` (`44 * * * *`). It should execute `busybox:1.36` running `echo Batch job 44 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-44
spec:
  schedule: "44 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 44 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-44
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-44 test-run-44
kubectl get job test-run-44
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0170: Batch Processing Job & Scheduled CronJob #45
**Domain:** Workloads & Scheduling | **Topic:** Jobs & CronJobs | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Create a CronJob named `batch-cleanup-45` scheduled to run every hour at minute `45` (`45 * * * *`). It should execute `busybox:1.36` running `echo Batch job 45 executed`. Ensure `concurrencyPolicy: Forbid` and keep `successfulJobsHistoryLimit: 3`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: batch-cleanup-45
spec:
  schedule: "45 * * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: job
            image: busybox:1.36
            command: ["/bin/sh", "-c", "echo 'Batch job 45 executed'"]
```

#### 🔍 Verification & Expected Output
```bash
kubectl get cronjob batch-cleanup-45
# Test run immediately:
kubectl create job --from=cronjob/batch-cleanup-45 test-run-45
kubectl get job test-run-45
```

#### 🧠 Key Explanation & Exam Pro-Tip
CronJobs manage time-based Jobs. `concurrencyPolicy: Forbid` prevents new jobs from launching if a previous instance is still running.

---

### Q0171: Node Affinity Scheduling Rule #1
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-1` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-1
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-1.yaml
kubectl get pod affinity-pod-1 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0172: Node Affinity Scheduling Rule #2
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-2` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-2
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-2.yaml
kubectl get pod affinity-pod-2 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0173: Node Affinity Scheduling Rule #3
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-3` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-3
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-3.yaml
kubectl get pod affinity-pod-3 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0174: Node Affinity Scheduling Rule #4
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-4` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-4
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-4.yaml
kubectl get pod affinity-pod-4 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0175: Node Affinity Scheduling Rule #5
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-5` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-5
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-5.yaml
kubectl get pod affinity-pod-5 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0176: Node Affinity Scheduling Rule #6
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-6` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-6
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-6.yaml
kubectl get pod affinity-pod-6 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0177: Node Affinity Scheduling Rule #7
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-7` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-7
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-7.yaml
kubectl get pod affinity-pod-7 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0178: Node Affinity Scheduling Rule #8
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-8` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-8
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-8.yaml
kubectl get pod affinity-pod-8 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0179: Node Affinity Scheduling Rule #9
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-9` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-9
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-9.yaml
kubectl get pod affinity-pod-9 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0180: Node Affinity Scheduling Rule #10
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-10` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-10
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-10.yaml
kubectl get pod affinity-pod-10 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0181: Node Affinity Scheduling Rule #11
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-11` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-11
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-11.yaml
kubectl get pod affinity-pod-11 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0182: Node Affinity Scheduling Rule #12
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-12` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-12
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-12.yaml
kubectl get pod affinity-pod-12 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0183: Node Affinity Scheduling Rule #13
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-13` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-13
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-13.yaml
kubectl get pod affinity-pod-13 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0184: Node Affinity Scheduling Rule #14
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-14` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-14
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-14.yaml
kubectl get pod affinity-pod-14 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0185: Node Affinity Scheduling Rule #15
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-15` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-15
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-15.yaml
kubectl get pod affinity-pod-15 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0186: Node Affinity Scheduling Rule #16
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-16` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-16
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-16.yaml
kubectl get pod affinity-pod-16 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0187: Node Affinity Scheduling Rule #17
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-17` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-17
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-17.yaml
kubectl get pod affinity-pod-17 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0188: Node Affinity Scheduling Rule #18
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-18` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-18
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-18.yaml
kubectl get pod affinity-pod-18 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0189: Node Affinity Scheduling Rule #19
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-19` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-19
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-19.yaml
kubectl get pod affinity-pod-19 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0190: Node Affinity Scheduling Rule #20
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-20` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-20
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-20.yaml
kubectl get pod affinity-pod-20 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0191: Node Affinity Scheduling Rule #21
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-21` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-21
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-21.yaml
kubectl get pod affinity-pod-21 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0192: Node Affinity Scheduling Rule #22
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-22` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-22
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-22.yaml
kubectl get pod affinity-pod-22 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0193: Node Affinity Scheduling Rule #23
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-23` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-23
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-23.yaml
kubectl get pod affinity-pod-23 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0194: Node Affinity Scheduling Rule #24
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-24` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-24
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-24.yaml
kubectl get pod affinity-pod-24 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0195: Node Affinity Scheduling Rule #25
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-25` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-25
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-25.yaml
kubectl get pod affinity-pod-25 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0196: Node Affinity Scheduling Rule #26
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-26` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-26
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-26.yaml
kubectl get pod affinity-pod-26 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0197: Node Affinity Scheduling Rule #27
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-27` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-27
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-27.yaml
kubectl get pod affinity-pod-27 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0198: Node Affinity Scheduling Rule #28
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-28` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-28
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-28.yaml
kubectl get pod affinity-pod-28 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0199: Node Affinity Scheduling Rule #29
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-29` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-29
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-29.yaml
kubectl get pod affinity-pod-29 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0200: Node Affinity Scheduling Rule #30
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-30` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-30
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-30.yaml
kubectl get pod affinity-pod-30 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0201: Node Affinity Scheduling Rule #31
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-31` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-31
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-31.yaml
kubectl get pod affinity-pod-31 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0202: Node Affinity Scheduling Rule #32
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-32` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-32
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-32.yaml
kubectl get pod affinity-pod-32 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0203: Node Affinity Scheduling Rule #33
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-33` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-33
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-33.yaml
kubectl get pod affinity-pod-33 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0204: Node Affinity Scheduling Rule #34
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-34` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-34
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-34.yaml
kubectl get pod affinity-pod-34 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0205: Node Affinity Scheduling Rule #35
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-35` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-35
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-35.yaml
kubectl get pod affinity-pod-35 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0206: Node Affinity Scheduling Rule #36
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-36` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-36
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-36.yaml
kubectl get pod affinity-pod-36 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0207: Node Affinity Scheduling Rule #37
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-37` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-37
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-37.yaml
kubectl get pod affinity-pod-37 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0208: Node Affinity Scheduling Rule #38
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-38` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-38
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-38.yaml
kubectl get pod affinity-pod-38 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0209: Node Affinity Scheduling Rule #39
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-39` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-39
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-39.yaml
kubectl get pod affinity-pod-39 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0210: Node Affinity Scheduling Rule #40
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-40` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-40
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-40.yaml
kubectl get pod affinity-pod-40 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0211: Node Affinity Scheduling Rule #41
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-41` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-41
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-41.yaml
kubectl get pod affinity-pod-41 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0212: Node Affinity Scheduling Rule #42
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-42` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-42
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-42.yaml
kubectl get pod affinity-pod-42 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0213: Node Affinity Scheduling Rule #43
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-43` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-2` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-43
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-2
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-43.yaml
kubectl get pod affinity-pod-43 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0214: Node Affinity Scheduling Rule #44
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-44` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-east-3` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-44
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-east-3
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-44.yaml
kubectl get pod affinity-pod-44 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0215: Node Affinity Scheduling Rule #45
**Domain:** Workloads & Scheduling | **Topic:** Node Affinity | **Difficulty:** Hard | **Target Time:** 4 mins

#### 📝 Scenario & Task
Create a Pod named `affinity-pod-45` with image `redis:alpine`. The pod must strictly require being scheduled on a node with label `topology.kubernetes.io/zone=zone-west-1` using `requiredDuringSchedulingIgnoredDuringExecution`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: affinity-pod-45
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: topology.kubernetes.io/zone
            operator: In
            values:
            - zone-west-1
  containers:
  - name: redis
    image: redis:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f affinity-45.yaml
kubectl get pod affinity-pod-45 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
`requiredDuringSchedulingIgnoredDuringExecution` acts as a hard filter. If no node matches the expression, the pod stays in `Pending` state indefinitely.

---

### Q0216: Node Taints and Pod Tolerations #1
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-1=team-1:NoSchedule`. Create a Pod named `tolerated-worker-1` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-1
spec:
  tolerations:
  - key: "dedicated-1"
    operator: "Equal"
    value: "team-1"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-1.yaml
kubectl get pod tolerated-worker-1 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0217: Node Taints and Pod Tolerations #2
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-2=team-2:NoSchedule`. Create a Pod named `tolerated-worker-2` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-2
spec:
  tolerations:
  - key: "dedicated-2"
    operator: "Equal"
    value: "team-2"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-2.yaml
kubectl get pod tolerated-worker-2 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0218: Node Taints and Pod Tolerations #3
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-3=team-3:NoSchedule`. Create a Pod named `tolerated-worker-3` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-3
spec:
  tolerations:
  - key: "dedicated-3"
    operator: "Equal"
    value: "team-3"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-3.yaml
kubectl get pod tolerated-worker-3 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0219: Node Taints and Pod Tolerations #4
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-4=team-4:NoSchedule`. Create a Pod named `tolerated-worker-4` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-4
spec:
  tolerations:
  - key: "dedicated-4"
    operator: "Equal"
    value: "team-4"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-4.yaml
kubectl get pod tolerated-worker-4 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0220: Node Taints and Pod Tolerations #5
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-5=team-5:NoSchedule`. Create a Pod named `tolerated-worker-5` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-5
spec:
  tolerations:
  - key: "dedicated-5"
    operator: "Equal"
    value: "team-5"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-5.yaml
kubectl get pod tolerated-worker-5 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0221: Node Taints and Pod Tolerations #6
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-6=team-6:NoSchedule`. Create a Pod named `tolerated-worker-6` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-6
spec:
  tolerations:
  - key: "dedicated-6"
    operator: "Equal"
    value: "team-6"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-6.yaml
kubectl get pod tolerated-worker-6 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0222: Node Taints and Pod Tolerations #7
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-7=team-7:NoSchedule`. Create a Pod named `tolerated-worker-7` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-7
spec:
  tolerations:
  - key: "dedicated-7"
    operator: "Equal"
    value: "team-7"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-7.yaml
kubectl get pod tolerated-worker-7 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0223: Node Taints and Pod Tolerations #8
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-8=team-8:NoSchedule`. Create a Pod named `tolerated-worker-8` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-8
spec:
  tolerations:
  - key: "dedicated-8"
    operator: "Equal"
    value: "team-8"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-8.yaml
kubectl get pod tolerated-worker-8 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0224: Node Taints and Pod Tolerations #9
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-9=team-9:NoSchedule`. Create a Pod named `tolerated-worker-9` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-9
spec:
  tolerations:
  - key: "dedicated-9"
    operator: "Equal"
    value: "team-9"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-9.yaml
kubectl get pod tolerated-worker-9 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0225: Node Taints and Pod Tolerations #10
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-10=team-10:NoSchedule`. Create a Pod named `tolerated-worker-10` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-10
spec:
  tolerations:
  - key: "dedicated-10"
    operator: "Equal"
    value: "team-10"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-10.yaml
kubectl get pod tolerated-worker-10 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0226: Node Taints and Pod Tolerations #11
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-11=team-11:NoSchedule`. Create a Pod named `tolerated-worker-11` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-11
spec:
  tolerations:
  - key: "dedicated-11"
    operator: "Equal"
    value: "team-11"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-11.yaml
kubectl get pod tolerated-worker-11 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0227: Node Taints and Pod Tolerations #12
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-12=team-12:NoSchedule`. Create a Pod named `tolerated-worker-12` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-12
spec:
  tolerations:
  - key: "dedicated-12"
    operator: "Equal"
    value: "team-12"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-12.yaml
kubectl get pod tolerated-worker-12 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0228: Node Taints and Pod Tolerations #13
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-13=team-13:NoSchedule`. Create a Pod named `tolerated-worker-13` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-13
spec:
  tolerations:
  - key: "dedicated-13"
    operator: "Equal"
    value: "team-13"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-13.yaml
kubectl get pod tolerated-worker-13 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0229: Node Taints and Pod Tolerations #14
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-14=team-14:NoSchedule`. Create a Pod named `tolerated-worker-14` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-14
spec:
  tolerations:
  - key: "dedicated-14"
    operator: "Equal"
    value: "team-14"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-14.yaml
kubectl get pod tolerated-worker-14 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0230: Node Taints and Pod Tolerations #15
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-15=team-15:NoSchedule`. Create a Pod named `tolerated-worker-15` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-15
spec:
  tolerations:
  - key: "dedicated-15"
    operator: "Equal"
    value: "team-15"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-15.yaml
kubectl get pod tolerated-worker-15 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0231: Node Taints and Pod Tolerations #16
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-16=team-16:NoSchedule`. Create a Pod named `tolerated-worker-16` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-16
spec:
  tolerations:
  - key: "dedicated-16"
    operator: "Equal"
    value: "team-16"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-16.yaml
kubectl get pod tolerated-worker-16 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0232: Node Taints and Pod Tolerations #17
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-17=team-17:NoSchedule`. Create a Pod named `tolerated-worker-17` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-17
spec:
  tolerations:
  - key: "dedicated-17"
    operator: "Equal"
    value: "team-17"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-17.yaml
kubectl get pod tolerated-worker-17 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0233: Node Taints and Pod Tolerations #18
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-18=team-18:NoSchedule`. Create a Pod named `tolerated-worker-18` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-18
spec:
  tolerations:
  - key: "dedicated-18"
    operator: "Equal"
    value: "team-18"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-18.yaml
kubectl get pod tolerated-worker-18 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0234: Node Taints and Pod Tolerations #19
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-19=team-19:NoSchedule`. Create a Pod named `tolerated-worker-19` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-19
spec:
  tolerations:
  - key: "dedicated-19"
    operator: "Equal"
    value: "team-19"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-19.yaml
kubectl get pod tolerated-worker-19 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0235: Node Taints and Pod Tolerations #20
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-20=team-20:NoSchedule`. Create a Pod named `tolerated-worker-20` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-20
spec:
  tolerations:
  - key: "dedicated-20"
    operator: "Equal"
    value: "team-20"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-20.yaml
kubectl get pod tolerated-worker-20 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0236: Node Taints and Pod Tolerations #21
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-21=team-21:NoSchedule`. Create a Pod named `tolerated-worker-21` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-21
spec:
  tolerations:
  - key: "dedicated-21"
    operator: "Equal"
    value: "team-21"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-21.yaml
kubectl get pod tolerated-worker-21 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0237: Node Taints and Pod Tolerations #22
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-22=team-22:NoSchedule`. Create a Pod named `tolerated-worker-22` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-22
spec:
  tolerations:
  - key: "dedicated-22"
    operator: "Equal"
    value: "team-22"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-22.yaml
kubectl get pod tolerated-worker-22 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0238: Node Taints and Pod Tolerations #23
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-23=team-23:NoSchedule`. Create a Pod named `tolerated-worker-23` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-23
spec:
  tolerations:
  - key: "dedicated-23"
    operator: "Equal"
    value: "team-23"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-23.yaml
kubectl get pod tolerated-worker-23 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0239: Node Taints and Pod Tolerations #24
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-24=team-24:NoSchedule`. Create a Pod named `tolerated-worker-24` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-24
spec:
  tolerations:
  - key: "dedicated-24"
    operator: "Equal"
    value: "team-24"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-24.yaml
kubectl get pod tolerated-worker-24 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0240: Node Taints and Pod Tolerations #25
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-25=team-25:NoSchedule`. Create a Pod named `tolerated-worker-25` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-25
spec:
  tolerations:
  - key: "dedicated-25"
    operator: "Equal"
    value: "team-25"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-25.yaml
kubectl get pod tolerated-worker-25 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0241: Node Taints and Pod Tolerations #26
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-26=team-26:NoSchedule`. Create a Pod named `tolerated-worker-26` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-26
spec:
  tolerations:
  - key: "dedicated-26"
    operator: "Equal"
    value: "team-26"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-26.yaml
kubectl get pod tolerated-worker-26 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0242: Node Taints and Pod Tolerations #27
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-27=team-27:NoSchedule`. Create a Pod named `tolerated-worker-27` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-27
spec:
  tolerations:
  - key: "dedicated-27"
    operator: "Equal"
    value: "team-27"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-27.yaml
kubectl get pod tolerated-worker-27 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0243: Node Taints and Pod Tolerations #28
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-28=team-28:NoSchedule`. Create a Pod named `tolerated-worker-28` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-28
spec:
  tolerations:
  - key: "dedicated-28"
    operator: "Equal"
    value: "team-28"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-28.yaml
kubectl get pod tolerated-worker-28 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0244: Node Taints and Pod Tolerations #29
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-29=team-29:NoSchedule`. Create a Pod named `tolerated-worker-29` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-29
spec:
  tolerations:
  - key: "dedicated-29"
    operator: "Equal"
    value: "team-29"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-29.yaml
kubectl get pod tolerated-worker-29 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0245: Node Taints and Pod Tolerations #30
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-30=team-30:NoSchedule`. Create a Pod named `tolerated-worker-30` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-30
spec:
  tolerations:
  - key: "dedicated-30"
    operator: "Equal"
    value: "team-30"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-30.yaml
kubectl get pod tolerated-worker-30 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0246: Node Taints and Pod Tolerations #31
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-31=team-31:NoSchedule`. Create a Pod named `tolerated-worker-31` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-31
spec:
  tolerations:
  - key: "dedicated-31"
    operator: "Equal"
    value: "team-31"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-31.yaml
kubectl get pod tolerated-worker-31 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0247: Node Taints and Pod Tolerations #32
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-32=team-32:NoSchedule`. Create a Pod named `tolerated-worker-32` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-32
spec:
  tolerations:
  - key: "dedicated-32"
    operator: "Equal"
    value: "team-32"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-32.yaml
kubectl get pod tolerated-worker-32 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0248: Node Taints and Pod Tolerations #33
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-33=team-33:NoSchedule`. Create a Pod named `tolerated-worker-33` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-33
spec:
  tolerations:
  - key: "dedicated-33"
    operator: "Equal"
    value: "team-33"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-33.yaml
kubectl get pod tolerated-worker-33 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0249: Node Taints and Pod Tolerations #34
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-34=team-34:NoSchedule`. Create a Pod named `tolerated-worker-34` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-34
spec:
  tolerations:
  - key: "dedicated-34"
    operator: "Equal"
    value: "team-34"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-34.yaml
kubectl get pod tolerated-worker-34 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

### Q0250: Node Taints and Pod Tolerations #35
**Domain:** Workloads & Scheduling | **Topic:** Taints & Tolerations | **Difficulty:** Medium | **Target Time:** 3 mins

#### 📝 Scenario & Task
Worker node `node01` is tainted with `dedicated-35=team-35:NoSchedule`. Create a Pod named `tolerated-worker-35` with image `nginx:alpine` that has a toleration matching this taint so it can schedule onto `node01`.

#### 💡 Solution (Command / Manifest)
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: tolerated-worker-35
spec:
  tolerations:
  - key: "dedicated-35"
    operator: "Equal"
    value: "team-35"
    effect: "NoSchedule"
  containers:
  - name: worker
    image: nginx:alpine
```

#### 🔍 Verification & Expected Output
```bash
kubectl apply -f pod-tol-35.yaml
kubectl get pod tolerated-worker-35 -o wide
```

#### 🧠 Key Explanation & Exam Pro-Tip
Taints repel pods. A pod cannot schedule onto a tainted node unless it possesses an explicit matching toleration with identical key, value, and effect.

---

