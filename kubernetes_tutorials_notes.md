# Comprehensive Notes: DevOpsCube Kubernetes Tutorials for Beginners

> **Source**: [DevOpsCube - Kubernetes Tutorials for Beginners](https://devopscube.com/kubernetes-tutorials-beginners/)  
> **Author**: Bibin Wilson (Cloud & DevOps Consultant)  
> **Target Audience**: Beginners to Advanced Engineers building production-ready Kubernetes & MLOps skills.

---

## 1. Overview & Learning Path Strategy

Kubernetes (K8s) is an API-driven, distributed container orchestration system. While it has a steep learning curve, mastering its core building blocks provides a foundation for modern Cloud Native, DevOps, and MLOps engineering.

### Prerequisites to Learn Kubernetes
* **Basic Web APIs & REST concepts** (Kubernetes is entirely driven by declarative API calls).
* **YAML Syntax & Serialization** (used for manifest files).
* **Networking Fundamentals** (IP routing, DNS, reverse proxies, ingress, firewalls, TLS).
* **Containerization Basics** (Docker, container runtime specifications, OCI images).

### Recommended 6-Step Learning Strategy
1. **Follow a Structured Roadmap**: Understand the conceptual hierarchy before diving into commands.
2. **Hands-on Local Cluster Setup**: Build local clusters (`minikube`, `kind`, `kubeadm` on Vagrant) to understand control plane and node interactions.
3. **Master Native Objects**: Move from Pods → Deployments → Services → Ingress → StatefulSets → CRDs.
4. **Leverage Interactive Scenarios**: Practice on interactive environments like Killercoda for real-time scenario solving.
5. **Explore Official Documentation & KubeCon Talks**: Reference the official Kubernetes docs and CNCF videos for deep dives.
6. **Work on Production Realities**: Learn Observability (Prometheus/Grafana/Loki), Security (RBAC, Vault, kube-bench), Package Management (Helm/Kustomize), and GitOps (ArgoCD).

---

## 2. Cluster Architecture & Setup Guides

### Local & Workstation Clusters
* **Minikube**: Single/multi-node cluster inside a local VM or Docker driver—ideal for rapid local testing.
* **Kind (Kubernetes in Docker)**: Runs Kubernetes nodes as Docker containers—fast startup, ideal for local development and CI pipelines.

### Self-Hosted & Custom Bare-Metal / VM Clusters
* **Kubeadm**: The standard tool for bootstrapping production-conformant Kubernetes clusters.
  * *Automated Vagrant Setup*: Multi-node local cluster automated with Vagrant scripts.
  * *Feature Gates*: Enabling experimental/alpha features on new releases via Kubeadm configs.
  * *Upgrades*: Step-by-step master and worker node upgrade processes.
* **Building K8s "The Hard Way"**: Deep-dive manual configuration of TLS certificates, etcd clusters, control plane binaries (`kube-apiserver`, `kube-controller-manager`, `kube-scheduler`), and worker nodes (`kubelet`, `kube-proxy`, container runtime).

### Managed Cloud Clusters
* **AWS EKS (Elastic Kubernetes Service)**:
  * Provisioning with `eksctl`.
  * Secondary VPC networks (CNI IP exhaustion prevention).
  * EBS/EFS Persistent Volumes & Volume Resizing.
  * Autoscaling via Cluster Autoscaler / Karpenter.
* **Google Cloud GKE**:
  * Cluster provisioning, GKE Ingress controllers, and Persistent Volume management.
* **Multi-Cluster Management**: Using **Rancher** for unified UI management across multiple cloud and on-prem clusters.

---

## 3. Core Architecture & Native Kubernetes Objects

### Key Architectural Terminology
* **Objects vs. Resources vs. Custom Resources**:
  * *Object*: A persistent entity representing cluster state (e.g., Pod, Service).
  * *Resource*: An endpoint in the Kubernetes API URL hierarchy (e.g., `/api/v1/pods`).
  * *Custom Resource Definition (CRD)*: Extension of the Kubernetes API to define custom domain-specific objects.

### Pods & Pod Lifecycle
* **Pod**: The smallest deployable unit containing one or more co-located containers sharing network namespaces and storage volumes.
* **Pod Lifecycle**: `Pending` → `Running` → `Succeeded` / `Failed` (with conditions like `Initialized`, `Ready`, `ContainersReady`).
* **Init Containers**: Specialized containers that run to completion *before* app containers start (used for initialization scripts, DB readiness checks).
* **Static Pods**: Managed directly by `kubelet` on a specific node without `kube-apiserver` supervision.
* **Advanced Pod Features**:
  * *Pod PriorityClass & Preemption*: Guarantees high-priority pods displace lower-priority pods during resource starvation.
  * *Graceful Shutdown*: Intercepting `SIGTERM`, handling preStop hooks, and configuring `terminationGracePeriodSeconds`.
  * *In-Place Pod Resize*: Adjusting Pod CPU/Memory requests & limits dynamically via VPA without restarting containers.
  * *OCI Image Volume Mounts*: Mounting container images directly as volumes in Pods.

### Workload Controllers
* **Deployments**: Manages stateless applications, handling rolling updates, rollbacks, and replica scaling.
* **DaemonSets**: Guarantees a Pod copy runs on all (or select) nodes (e.g., logging agents, node exporters).
* **StatefulSets**: Manages stateful applications requiring stable network identifiers, ordinal indices, and persistent storage (e.g., databases).
* **Jobs & CronJobs**: Runs batch tasks to completion once or on a cron schedule.

### Authentication, Security & RBAC
* **Service Accounts**: Provides an identity for processes running inside Pods to interact with `kube-apiserver`.
* **RBAC (Role-Based Access Control)**:
  * `Role` / `ClusterRole`: Defines API permissions (verbs: `get`, `list`, `watch`, `create`, etc. on resources).
  * `RoleBinding` / `ClusterRoleBinding`: Binds roles to Users, Groups, or ServiceAccounts.
* **Kubeconfig**: Config file containing cluster endpoints, contexts, user credentials, and CA certificates.

---

## 4. Networking, Ingress & Gateway API

* **Services**: Exposes applications internally or externally (`ClusterIP`, `NodePort`, `LoadBalancer`, `ExternalName`).
* **Ingress Controller**: Layer 7 reverse proxy managing HTTP/HTTPS routing into cluster services.
  * *Nginx Ingress Controller*: Industry standard for path/host-based routing.
  * *SSL/TLS Configuration*: Integrating Cert-Manager / Let's Encrypt for automatic TLS certificate generation.
* **Kubernetes Gateway API**: Next-generation Kubernetes networking API replacing Ingress with role-oriented, expressive routing interfaces (`GatewayClass`, `Gateway`, `HTTPRoute`).
* **Envoy Gateway**: Open-source gateway controller implementing Gateway API using Envoy Proxy.

---

## 5. Storage, Backup & Infrastructure Operations

* **Storage Architecture**: `StorageClass` → `PersistentVolumeClaim (PVC)` → `PersistentVolume (PV)` dynamically provisioned via CSI drivers.
* **Node Management**:
  * *Node Feature Discovery (NFD)*: Automatically labels node hardware features (CPU instructions, GPUs, PCI devices).
  * *Swap on Kubernetes*: Enabling and configuring memory swapping on modern K8s nodes.
* **Backup & Disaster Recovery**:
  * **Etcd Backup & Restore**: Snapshotting the key-value control plane database and restoring cluster state.
  * **Velero**: Backup, restore, and disaster recovery tool for cluster resources and persistent volumes (especially on EKS/GKE).

---

## 6. Observability: Monitoring & Logging

### Monitoring Stack (Prometheus Ecosystem)
* **Prometheus**: Time-series database pulling metrics from cluster endpoints.
* **Node Exporter**: Collects host hardware and OS metrics.
* **Kube State Metrics**: Listens to `kube-apiserver` and generates metrics about object health (Pod status, deployment replicas).
* **JMX Exporter**: Scraping JVM metrics for Java workloads.
* **Prometheus Operator**: Automates Prometheus deployment, configuration (via `ServiceMonitor` / `PodMonitor` CRDs), and rule management.
* **Alertmanager & Grafana**: Handling alert routing/notifications and visualization dashboards.

### Logging Architecture
* **Logging Patterns**: Node-level logging agent (DaemonSet) capturing `stdout`/`stderr` logs from `/var/log/pods`.
* **EFK Stack**: Elasticsearch, Fluentd (or Fluent Bit), and Kibana.
* **Grafana Loki**: Horizontal, multi-tenant log aggregation system (storing logs efficiently on object storage like AWS S3 via Helm).

---

## 7. Package Management, CI/CD & GitOps

### Package & Configuration Management
* **Helm**: Package manager for Kubernetes. Uses templates (`Chart.yaml`, `values.yaml`, `templates/`) for reproducible deployments.
* **Kustomize**: Template-free customization engine built into `kubectl`. Uses `kustomization.yaml` for overlays (dev/prod staging), ConfigMap, and Secret generation.

### CI/CD Pipelines & Container Building
* **Jenkins on K8s**: Running Jenkins controllers and dynamic worker agents inside Kubernetes Pods.
* **Kaniko**: Building container images inside a Kubernetes Pod without needing daemon root access (Docker-in-Docker alternative).
* **Artifact Repositories**: Self-hosting Sonatype Nexus OSS inside Kubernetes.
* **GitHub Actions Runners**: Deploying self-hosted ephemeral runners on EKS.

### GitOps Workflow
* **ArgoCD**: Declarative GitOps continuous delivery tool for Kubernetes. Synchronizes cluster state with Git repositories.
  * Helm Chart integration with ArgoCD.
  * Multi-cluster management from a single ArgoCD instance.

---

## 8. Security & Secret Management

* **Secret Management**:
  * **HashiCorp Vault**: Injecting dynamic database credentials and encrypted secrets directly into Pods via Vault Agent Sidecars or CSI Provider.
  * Cloud Secret Managers (AWS Secrets Manager, GCP Secret Manager) integration via External Secrets Operator.
* **Security Hardening**:
  * **kube-bench**: Automated CIS Kubernetes Benchmark scanner checking control plane, worker nodes, and etcd security.
  * **Seccomp (Secure Computing Mode)**: Restricting Linux system calls available to containers.
  * **Non-Root Containers**: Enforcing `runAsNonRoot: true` and `securityContext` settings in Pod manifests.

---

## 9. Advanced Networking & Service Mesh

* **Service Mesh (Istio)**:
  * **Sidecar Mode**: Envoy proxy sidecar injected next to each application container.
  * **Ambient Mode**: Sidecar-less architecture using node-level ztunnel proxies to reduce CPU/memory overhead.
  * **Gateway API Integration**: Using Istio with Gateway API for ingress and east-west traffic (GAMMA initiative).
  * Core capabilities: Service-to-service mTLS encryption, traffic splitting (Canary deployments), distributed tracing, and fault injection.

---

## 10. AI/ML & MLOps on Kubernetes

Kubernetes has become the de facto substrate for AI/ML training and inference workloads.

* **GPU Operator (NVIDIA)**: Automatically manages NVIDIA GPU drivers, container runtime hooks, and monitoring on K8s nodes.
* **Model Serving (KServe)**: Serverless ML model inference platform supporting auto-scaling (scale-to-zero), canary deployments, and multi-model serving.
* **Feature Store (Feast)**: Deploying Feast on K8s to serve features for real-time model training and inference.
* **Workflow Orchestration**:
  * **Apache Airflow**: Running DAG-based data pipelines on Kubernetes via KubernetesExecutor.
  * **Kubeflow Pipelines (KFP)**: End-to-end ML workflow orchestration platform on K8s.
* **Model Monitoring**: Setting up **Evidently AI** on Kubernetes for tracking ML data drift and model performance metrics.

---

## 11. Kubernetes Certifications Guide

| Certification | Full Name | Focus Area |
| :--- | :--- | :--- |
| **KCNA** | Kubernetes and Cloud Native Associate | Conceptual understanding of K8s ecosystem & cloud-native tools. |
| **KCSA** | Kubernetes and Cloud Native Security Associate | Baseline entry-level security concepts and policies. |
| **CKA** | Certified Kubernetes Administrator | Hands-on administration, networking, troubleshooting, and cluster setup. |
| **CKAD** | Certified Kubernetes Application Developer | Hands-on application design, build, and deployment on K8s. |
| **CKS** | Certified Kubernetes Security Specialist | Advanced hands-on cluster security, hardening, and runtime security. |

---

## Summary Checklist for Learners

- [ ] Practice setting up a cluster with **Kubeadm** or **Kind**.
- [ ] Get comfortable with declarative **YAML manifests** (`kubectl apply -f`).
- [ ] Understand **Pod lifecycle**, **Init containers**, and **Service exposure**.
- [ ] Deploy an app with **Helm** and manage environments with **Kustomize**.
- [ ] Set up **Prometheus & Grafana** for monitoring and **Loki** for logging.
- [ ] Implement **RBAC** policies and secure secrets with **Vault**.
- [ ] Explore **GitOps** using **ArgoCD**.
