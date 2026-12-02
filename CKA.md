---
title: "Kubernetes Certified Administrator (CKA) & Enterprise Architecture Master Guide"
tags:
  - devops
  - cka
  - kubernetes
  - k8s
  - orchestration
  - cloud-native
  - etcd
  - rbac
  - networking
  - sre
date_created: 2026-11-02
status: complete
---

# Kubernetes Certified Administrator (CKA) & Enterprise Architecture Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Question Banks & Practical Exams**:
>   - [[CKA_1000_Question_Bank/00_CKA_1000_Master_Index|CKA 1000 Question Bank (5 Domains, 1000 Scenarios)]]
>   - [[CKA_HandsOn_Exam_QnA]] | [[kubernetes_hands_on_master_guide]]
> - **Foundation & Infrastructure**: [[Docker]] | [[Linux]] | [[Ports]] | [[Terraform]] | [[AWS]] | [[Bash]]

---

## 1. Visual Architecture & Kubernetes Ecosystem Mind Map

```mermaid
mindmap
  root((Kubernetes Core))
    Control Plane Architecture
      kube-apiserver REST Authentication RBAC Admission
      etcd Distributed Raft KV Snapshot Backup
      kube-scheduler Filtering Predicates Scoring
      kube-controller-manager Node Deployment Endpoint
      cloud-controller-manager AWS GCP Azure
    Worker Node Architecture
      kubelet Pod Lifecycle Static Pods CRI
      kube-proxy iptables IPVS Modes
      Container Runtime containerd CRI-O
      CoreDNS Internal Service Discovery
    Workload Primitives
      Pods Init Sidecar Ephemeral QoS Classes
      Deployments RollingUpdate maxSurge
      StatefulSets Ordinal Index Headless Service
      DaemonSets One Per Node Agents
      Jobs and CronJobs Batch Completions
    Networking & Ingress
      CNI Plugins Calico Cilium Flannel
      Services ClusterIP NodePort LoadBalancer Headless
      Ingress Controllers Path TLS Rules
      NetworkPolicies Default Deny Egress Ingress
    Storage Subsystem
      PersistentVolume PV and PVC Claims
      StorageClasses Dynamic Provisioning
      Access Modes RWO ROX RWX RWOP
      Reclaim Policies Retain Delete
    Security & Governance
      RBAC Roles ClusterRoles Bindings
      SecurityContext runAsNonRoot capabilities
      Pod Security Standards Restricted Baseline
    Cluster Operations & Troubleshooting
      Kubeadm Node Upgrades drain uncordon
      Etcd Disaster Recovery Snapshot Restore
      Imperative CLI Cheatsheet
```

---

## 2. Control Plane & Worker Node Internals

```mermaid
graph TD
    User([DevOps / Kubectl Client]) -->|HTTPS 6443| APIServer[kube-apiserver]

    subgraph Control_Plane ["Kubernetes Control Plane (Master Node)"]
        APIServer <-->|Raft Consensus: Port 2379| Etcd[(etcd Cluster Store)]
        Scheduler[kube-scheduler] <--> APIServer
        KCM[kube-controller-manager] <--> APIServer
    end

    subgraph Worker_Node_1 ["Worker Node 1"]
        Kubelet1[kubelet: Port 10250] <--> APIServer
        Proxy1[kube-proxy] <--> APIServer
        CRI1[Container Runtime: containerd] <--> Kubelet1
        
        subgraph Pods_1 ["Scheduled Pods"]
            PodA[Pod: App Container + Pause]
        end
        CRI1 --> Pods_1
    end

    subgraph Worker_Node_2 ["Worker Node 2"]
        Kubelet2[kubelet: Port 10250] <--> APIServer
        Proxy2[kube-proxy] <--> APIServer
        CRI2[Container Runtime: containerd] <--> Kubelet2
        
        subgraph Pods_2 ["Scheduled Pods"]
            PodB[Pod: Database Container + Pause]
        end
        CRI2 --> Pods_2
    end
```

### Component Breakdown
1. **`kube-apiserver`**: The central brain. Only component that reads or writes directly to `etcd`. Exposes declarative REST APIs, validates authentication (Certs/Tokens), enforces authorization (RBAC), and invokes Mutating/Validating Admission Controllers.
2. **`etcd`**: A consistent, highly available key-value database implementing the **Raft consensus algorithm**. Stores the entire desired and runtime cluster state.
3. **`kube-scheduler`**: Watches for newly created unscheduled Pods (`nodeName == ""`). Filters nodes meeting requirements (Predicates) and ranks surviving nodes (Priorities) before binding the Pod to a node.
4. **`kubelet`**: The node agent. Registers the node with `apiserver`, executes Pod specifications, provisions volumes, monitors container health probes, and runs Static Pods.
5. **`kube-proxy`**: Maintains network rules on nodes (`iptables` or `IPVS`), translating Service virtual cluster IPs into real backend Pod IPs.

---

## 3. Pod Internals: Lifecycle, Probes & Quality of Service (QoS)

```mermaid
graph TD
    Pending[1. Pending: Scheduled to Node] --> Init[2. Init Containers Run to Completion]
    Init --> App[3. App Containers Launch & Startup Probe passes]
    App --> Ready{Readiness Probe Passes?}
    Ready -->|Yes| Endpoints[Added to Service Endpoints: Serves Traffic]
    Ready -->|No| NoTraffic[Removed from Service Endpoints]
    
    App --> Live{Liveness Probe Passes?}
    Live -->|Fails > threshold| Restart[Kubelet Kills & Restarts Container]
    Live -->|Passes| KeepRunning[Healthy: Continues Execution]

    App --> Terminate[Termination Initiated: SIGTERM]
    Terminate --> Drain[preStop Hook Runs -> Grace Period: 30s]
    Drain --> Kill[SIGKILL: Pod Removed from etcd]
```

### Quality of Service (QoS) Classes & Linux OOM Scoring
When a worker node experiences memory pressure, the Linux kernel terminates Pods based on their QoS class:

| QoS Class | Resource Criteria | OOM Score | Eviction Priority |
|:---|:---|:---:|:---:|
| **Guaranteed** | `limits` and `requests` are set and **strictly equal** for CPU and Memory | -997 | **Last to be killed** (Highest stability) |
| **Burstable** | `requests` are specified, but `limits` are greater than requests | 100 - 999 | Intermediate (Killed if exceeding request) |
| **BestEffort** | Neither `requests` nor `limits` are defined | **1000** | **First to be killed immediately!** |

---

## 4. Workload Controllers: Deployments, StatefulSets & DaemonSets

### Production RollingUpdate Strategy Configuration

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: enterprise-api
  namespace: production
spec:
  replicas: 4
  revisionHistoryLimit: 10
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 25%         # Can temporarily spawn 1 extra pod (5 total)
      maxUnavailable: 0     # Guarantees 100% capacity (4 pods) remain available at all times!
  selector:
    matchLabels:
      app: enterprise-api
  template:
    metadata:
      labels:
        app: enterprise-api
    spec:
      containers:
        - name: api
          image: enterprise/api:v1.2.0
          resources:
            requests:
              cpu: "250m"
              memory: "256Mi"
            limits:
              cpu: "500m"
              memory: "512Mi"
          readinessProbe:
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 5
            periodSeconds: 5
          livenessProbe:
            httpGet:
              path: /live
              port: 8080
            initialDelaySeconds: 15
            periodSeconds: 10
```

---

## 5. Kubernetes Networking: Services, Ingress & NetworkPolicies

### Service Types Deep Dive

```mermaid
graph TD
    ExtClient([External Client]) --> Ingress[Ingress Controller / ALB]
    Ingress --> SvcClusterIP[ClusterIP Service: 10.96.0.100]
    
    NodePortClient([Client via NodePort: Port 30080]) --> NodeNIC[Node IP: 192.168.1.50:30080]
    NodeNIC --> SvcClusterIP
    
    subgraph Pod_Endpoints ["EndpointSlice / Pods"]
        SvcClusterIP -->|iptables / IPVS round-robin| Pod1[Pod 1: 10.244.1.15:8080]
        SvcClusterIP -->|iptables / IPVS round-robin| Pod2[Pod 2: 10.244.2.22:8080]
    end
```

### Production NetworkPolicy: Default Deny + Least Privilege

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: isolate-database-tier
  namespace: production
spec:
  podSelector:
    matchLabels:
      role: database
  policyTypes:
    - Ingress
    - Egress
  ingress:
    # Allow incoming traffic ONLY from Pods labeled role=api on port 5432
    - from:
        - podSelector:
            matchLabels:
              role: api
      ports:
        - protocol: TCP
          port: 5432
  egress:
    # Allow outbound traffic ONLY to CoreDNS for name resolution
    - to:
        - namespaceSelector: {}
          podSelector:
            matchLabels:
              k8s-app: kube-dns
      ports:
        - protocol: UDP
          port: 53
```

---

## 6. Storage Architecture: PV, PVC & StorageClasses

```mermaid
graph LR
    Dev[Developer / App Manifest] -->|Creates| PVC[PersistentVolumeClaim: 50Gi RWO]
    PVC -->|Binds to| SC[StorageClass: gp3-retain]
    SC -->|CSI Driver Provisions| PV[PersistentVolume: gp3-vol-01]
    PV -->|Mounts Block Storage| CloudStorage[(AWS EBS gp3 Volume)]
```

```yaml
# 1. StorageClass with Dynamic Provisioning
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast-ssd
provisioner: ebs.csi.aws.com
volumeBindingMode: WaitForFirstConsumer # Delays EBS volume creation until Pod is scheduled!
reclaimPolicy: Retain
parameters:
  type: gp3
  iops: "3000"
  throughput: "125"

---
# 2. PersistentVolumeClaim
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgres-pvc
  namespace: production
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: fast-ssd
  resources:
    requests:
      storage: 100Gi
```

---

## 7. Security: Role-Based Access Control (RBAC) & SecurityContext

### Least-Privilege Role & RoleBinding

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  namespace: staging
  name: pod-manager
rules:
  - apiGroups: [""]
    resources: ["pods", "pods/log"]
    verbs: ["get", "list", "watch", "create", "delete"]
  - apiGroups: ["apps"]
    resources: ["deployments"]
    verbs: ["get", "list", "watch"]

---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: bind-pod-manager
  namespace: staging
subjects:
  - kind: User
    name: dev-alice
    apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: Role
  name: pod-manager
  apiGroup: rbac.authorization.k8s.io
```

### Hardened Container SecurityContext

```yaml
spec:
  securityContext:
    runAsNonRoot: true
    runAsUser: 10001
    runAsGroup: 10001
    fsGroup: 10001
    seccompProfile:
      type: RuntimeDefault
  containers:
    - name: hardened-app
      image: enterprise/app:v1
      securityContext:
        allowPrivilegeEscalation: false
        readOnlyRootFilesystem: true
        capabilities:
          drop:
            - ALL
```

---

## 8. Cluster Administration & Exam Playbooks

### Playbook 1: Production Etcd Backup & Disaster Recovery

```bash
# ==============================================================================
# 1. ETCD BACKUP (Run on Control Plane Master Node)
# ==============================================================================
ETCDCTL_API=3 etcdctl --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key \
  snapshot save /var/backups/etcd-snapshot-$(date +%Y%m%d).db

# Verify Snapshot Integrity
ETCDCTL_API=3 etcdctl --write-out=table snapshot status /var/backups/etcd-snapshot-*.db

# ==============================================================================
# 2. ETCD RESTORE (Disaster Recovery)
# ==============================================================================
# Stop API Server to prevent conflicting writes
mv /etc/kubernetes/manifests/kube-apiserver.yaml /tmp/

# Restore snapshot to a NEW data directory
ETCDCTL_API=3 etcdctl snapshot restore /var/backups/etcd-snapshot-20261103.db \
  --data-dir=/var/lib/etcd-restored

# Update etcd static pod manifest (/etc/kubernetes/manifests/etcd.yaml)
# Update hostPath volume: /var/lib/etcd -> /var/lib/etcd-restored

# Move kube-apiserver manifest back
mv /tmp/kube-apiserver.yaml /etc/kubernetes/manifests/
```

---

### Playbook 2: Step-by-Step Node Upgrade with `kubeadm`

```bash
# ------------------------------------------------------------------------------
# STEP 1: UPGRADE CONTROL PLANE MASTER
# ------------------------------------------------------------------------------
# 1. Drain control plane node
kubectl drain master-01 --ignore-daemonsets

# 2. Upgrade kubeadm binary
apt-mark unhold kubeadm && apt-get update && apt-get install -y kubeadm=1.30.0-1.1 && apt-mark hold kubeadm

# 3. Plan & apply upgrade
kubeadm upgrade plan
sudo kubeadm upgrade apply v1.30.0

# 4. Upgrade kubelet and kubectl
apt-mark unhold kubelet kubectl && apt-get install -y kubelet=1.30.0-1.1 kubectl=1.30.0-1.1 && apt-mark hold kubelet kubectl
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 5. Uncordon control plane node
kubectl uncordon master-01

# ------------------------------------------------------------------------------
# STEP 2: UPGRADE WORKER NODES (One at a time)
# ------------------------------------------------------------------------------
# 1. Drain worker node from master
kubectl drain worker-01 --ignore-daemonsets --delete-emptydir-data

# 2. On worker-01:
apt-mark unhold kubeadm && apt-get update && apt-get install -y kubeadm=1.30.0-1.1 && apt-mark hold kubeadm
sudo kubeadm upgrade node
apt-mark unhold kubelet kubectl && apt-get install -y kubelet=1.30.0-1.1 kubectl=1.30.0-1.1 && apt-mark hold kubelet kubectl
sudo systemctl daemon-reload && sudo systemctl restart kubelet

# 3. Back on master:
kubectl uncordon worker-01
```

---

## 9. 15 Senior CKA & Kubernetes Architect Interview Questions

#### Q1: What happens under the hood when you run `kubectl run nginx --image=nginx`?
1. **Authentication & Authorization**: `kubectl` authenticates with `kube-apiserver` (via TLS cert / token). RBAC rules verify if the user can create pods in that namespace.
2. **Admission Controllers**: Mutating webhooks apply defaults (inject sidecars, default storage classes); Validating webhooks verify security constraints.
3. **etcd Write**: `kube-apiserver` persists the Pod object to `etcd` in the `Pending` state.
4. **Scheduling**: `kube-scheduler` detects the unscheduled Pod (`nodeName == ""`), filters nodes via Predicates, scores nodes via Priorities, selects `worker-01`, and writes the binding back to `apiserver`.
5. **Kubelet Execution**: `kubelet` on `worker-01` watches `apiserver` via a long-polling HTTP/2 connection. It detects the assignment, calls the Container Runtime (via CRI gRPC) to pull the image and create the container, calls CNI to attach networking (IP assignment), runs health probes, and streams status back to `apiserver`.

#### Q2: What is the difference between `kube-proxy` in iptables mode vs IPVS mode?
- **iptables Mode**: Kube-proxy writes sequential filter rules for every Service and Endpoint. Under large clusters (10,000+ Services), routing requires linear rule scanning ($O(N)$), causing packet processing delays and slow kernel updates.
- **IPVS Mode**: Built into the Linux kernel (Netfilter L4 load balancer). It uses **Hash Tables** ($O(1)$ lookup complexity), scales seamlessly to tens of thousands of services, and supports advanced load-balancing algorithms (least connection, weighted response, source hashing).

#### Q3: What is the purpose of the `pause` container inside a Pod?
The `pause` container is the foundational infrastructure container launched first in every Pod. It executes a minimal sleep loop and holds the Linux **Network, IPC, and UTS Namespaces**. All user application containers inside the Pod join the pause container's namespaces using `container_join`. If an application container crashes and restarts, the Pod's IP address and network socket state remain intact because the pause container never dies.

#### Q4: How does CoreDNS resolve services inside a Kubernetes cluster?
Standard service FQDN format: `<service-name>.<namespace>.svc.cluster.local`.
- When an application queries a short name like `postgres`, `/etc/resolv.conf` inside the container appends search domains:
  1. `default.svc.cluster.local`
  2. `svc.cluster.local`
  3. `cluster.local`
- CoreDNS intercepts UDP port 53 traffic, resolves the ClusterIP, and returns it to the client.

#### Q5: What is the difference between a DaemonSet and a Deployment?
- **Deployment**: Schedules a specified number of replicas across the cluster based on available resources. Nodes may run 0, 1, or multiple replicas.
- **DaemonSet**: Guarantees that **exactly one copy** of the Pod runs on every eligible node in the cluster. When new nodes are added, the DaemonSet controller automatically schedules a Pod to the new node. Standard for node monitoring (`node-exporter`), logging (`fluentd`, `filebeat`), and networking (`cilium`, `calico`).

#### Q6: How does Kubernetes handle container resource starvation (CPU vs Memory)?
- **CPU (Compressible Resource)**: If containers exceed their CPU limits or host CPU is saturated, the Linux CFS scheduler throttles CPU cycles. Applications run slower, but are **not terminated**.
- **Memory (Incompressible Resource)**: Memory cannot be throttled. If a container exceeds its memory limit (`limits.memory`) or the node runs out of physical RAM, the Linux kernel terminates the process immediately via the **OOM Killer** (Exit Code 137).

#### Q7: What are Static Pods and how are they managed?
Static Pods are managed directly by the `kubelet` daemon on a specific node without the control plane `kube-apiserver` or `scheduler` managing them.
- `kubelet` monitors a local directory (`/etc/kubernetes/manifests/`). Any YAML placed in this directory is automatically launched as a Pod.
- If a static pod crashes, `kubelet` restarts it locally.
- In `kubeadm` clusters, the control plane components (`kube-apiserver`, `etcd`, `kube-controller-manager`, `kube-scheduler`) run as Static Pods!

#### Q8: What is the difference between `ClusterRole` and `Role`?
- **`Role`**: Namespaced. Grants permissions to resources strictly within a single namespace (e.g. pods in namespace `prod`).
- **`ClusterRole`**: Cluster-scoped. Grants permissions across all namespaces or to non-namespaced resources (e.g. `nodes`, `persistentvolumes`, `namespaces`, `/healthz`).

#### Q9: How do you gracefully drain a node for maintenance without dropping traffic?
```bash
kubectl drain <node_name> --ignore-daemonsets --delete-emptydir-data
```
1. Cordon the node (marks it unschedulable).
2. Sends `SIGTERM` to evict running Pods.
3. Deployments detect terminated pods and spawn replacements on other healthy cluster nodes.
4. DaemonSet pods are ignored (`--ignore-daemonsets`).

#### Q10: What is the difference between `ReadWriteOnce` (RWO) and `ReadWriteMany` (RWX) access modes?
- **`ReadWriteOnce` (RWO)**: The volume can be mounted as read-write by a **single node** only (standard block storage like AWS EBS, Azure Managed Disk, GCE Persistent Disk).
- **`ReadWriteMany` (RWX)**: The volume can be mounted as read-write simultaneously by **multiple nodes** (distributed network file systems like NFS, AWS EFS, GlusterFS, CephFS).
- **`ReadWriteOncePod` (RWOP)**: Restricts volume access to a **single Pod** only across the entire cluster (Kubernetes 1.22+).

#### Q11: How do Admission Controllers enforce governance in Kubernetes?
Admission controllers intercept API requests **after** authentication and authorization, but **before** objects are written to `etcd`:
1. **Mutating Phase**: Can modify or inject fields into the object (e.g. injecting Istio Envoy sidecars, injecting default resource requests).
2. **Validating Phase**: Enforces policy validation (e.g. rejecting images with `:latest` tag, denying containers running as root). If any validating webhook rejects the request, the API request fails.

#### Q12: What is the difference between Liveness, Readiness, and Startup Probes?
- **Startup Probe**: Runs first. Disables liveness and readiness checks until the application has fully initialized (useful for legacy apps that take 2 minutes to boot).
- **Liveness Probe**: Determines if the container is healthy. If it fails `failureThreshold` times, `kubelet` **kills and restarts the container**.
- **Readiness Probe**: Determines if the container is ready to accept incoming user traffic. If it fails, the Pod's IP is **removed from the Service Endpoints**, stopping traffic without restarting the container.

#### Q13: What is the Raft Consensus Algorithm in etcd and what is the minimum quorum?
Raft ensures distributed consensus across cluster nodes.
- Quorum formula: $\lfloor N/2 \rfloor + 1$ (Strict majority).
- In a 3-node etcd cluster, quorum is 2. The cluster tolerates 1 node failure.
- In a 5-node etcd cluster, quorum is 3. The cluster tolerates 2 node failures.
Even-numbered clusters (e.g. 4 nodes) provide no additional fault tolerance over odd-numbered clusters (4 nodes still requires 3 for quorum), which is why etcd clusters always deploy in odd numbers (3, 5).

#### Q14: How does Pod Topology Spread Constraints prevent localized outages?
Topology spread constraints instruct the `kube-scheduler` to distribute replicas evenly across geographic failure domains (Availability Zones, racks, nodes) using `maxSkew`:
```yaml
topologySpreadConstraints:
  - maxSkew: 1
    topologyKey: topology.kubernetes.io/zone
    whenUnsatisfiable: DoNotSchedule
    labelSelector:
      matchLabels:
        app: enterprise-web
```
This guarantees no single Availability Zone runs disproportionately more pods than another.

#### Q15: How do you troubleshoot a Pod stuck in `CrashLoopBackOff`?
1. Check Pod events: `kubectl describe pod <pod_name>`. Look for failed probes, volume mount errors, or OOM alerts.
2. Inspect current container logs: `kubectl logs <pod_name>`.
3. If container crashed immediately, inspect logs of the **previous failed instance**:
   ```bash
   kubectl logs <pod_name> --previous
   ```
4. Verify exit code:
   - `Exit Code 137`: OOMKilled (Increase memory limit).
   - `Exit Code 1`: Application syntax error or unhandled exception.
   - `Exit Code 127`: Executable binary not found (bad path or missing shared library).
