---
title: "CKA Hands-On Exam: 40 Scenario-Based Questions & Answers"
tags:
  - kubernetes
  - cka
  - exam-questions
  - devops
  - hands-on
  - cheatsheet
created: 2026-11-01
updated: 2026-11-01
---

# CKA Hands-On Exam: 40 Scenario-Based Questions & Answers

A master lab workbook formatted for the actual **Linux Foundation CKA Exam environment**. Each lab contains an exact exam-style **Question/Task**, **Imperative / YAML Solution**, **Expected Output**, **Verification Command**, and **Exam Traps & Pro-Tips**.

> 🔗 **Related Notes**: 
> - [[CKA]] — 30-Day Preparation Roadmap & Architecture Guide
> - [[00_CKA_1000_Master_Index]] — **The 1,000 Hands-On Question Bank** (All 5 Exam Modules)

---

## 🧭 CKA Exam Navigation & Scenario Map

```mermaid
flowchart TD
    Exam["CKA Hands-On Question Bank"]

    Exam --> Sec1["1. Workloads & Scheduling (Labs 1-10)"]
    Sec1 --> S1_1["Sidecar & Multi-Container"]
    Sec1 --> S1_2["Deployments & Rollbacks"]
    Sec1 --> S1_3["Node Affinity & Taints"]
    Sec1 --> S1_4["Static Pods & Manual Scheduling"]

    Exam --> Sec2["2. Config, Security & Storage (Labs 11-16)"]
    Sec2 --> S2_1["ConfigMaps & Secrets"]
    Sec2 --> S2_2["SecurityContext & Privileges"]
    Sec2 --> S2_3["PV, PVC & StorageClass"]

    Exam --> Sec3["3. Services & Networking (Labs 17-24)"]
    Sec3 --> S3_1["ClusterIP & NodePort Services"]
    Sec3 --> S3_2["CoreDNS & Service Discovery"]
    Sec3 --> S3_3["Ingress Routing & TLS"]
    Sec3 --> S3_4["Zero-Trust NetworkPolicies"]

    Exam --> Sec4["4. Architecture & Cluster Admin (Labs 25-33)"]
    Sec4 --> S4_1["RBAC Roles & Bindings"]
    Sec4 --> S4_2["Kubeadm Cluster Upgrades"]
    Sec4 --> S4_3["etcd Disaster Recovery"]
    Sec4 --> S4_4["Node Drainage & Maintenance"]

    Exam --> Sec5["5. Troubleshooting Marathon (Labs 34-40)"]
    Sec5 --> S5_1["CrashLoopBackOff & OOMKilled"]
    Sec5 --> S5_2["Pending Pods & Unscheduled"]
    Sec5 --> S5_3["Node NotReady & Kubelet Down"]
    Sec5 --> S5_4["Service Selector Mismatch"]

    classDef main fill:#0288d1,stroke:#01579b,stroke-width:2px,color:#fff;
    classDef sub fill:#f5f7fa,stroke:#455a64,stroke-width:1px;
    class Exam main;
    class Sec1,Sec2,Sec3,Sec4,Sec5 sub;
```

---

## 📦 Section 1: Workloads & Scheduling (Labs 1 to 10)

### Lab 1: Multi-Container Pod with Shared Volume (Sidecar Pattern)

#### 📝 Question
> **Context:** Cluster `k8s`, Namespace: `production`.  
> Create a multi-container Pod named `order-processor` with two containers:
> 1. `main-app`: uses image `busybox`, writes date strings to `/var/logs/order.log` every 3 seconds.
> 2. `sidecar-shipper`: uses image `busybox`, continuously streams the contents of `/var/logs/order.log` to standard output.
> Mount an `emptyDir` volume named `log-volume` to `/var/logs` in both containers.

#### 💡 Solution (YAML Manifest)
Save as `lab01-sidecar.yaml`:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: order-processor
  namespace: production
  labels:
    tier: backend
spec:
  volumes:
  - name: log-volume
    emptyDir: {}
  containers:
  - name: main-app
    image: busybox
    command: ["/bin/sh", "-c"]
    args:
      - while true; do echo "$(date) - Order processed" >> /var/logs/order.log; sleep 3; done
    volumeMounts:
    - name: log-volume
      mountPath: /var/logs
  - name: sidecar-shipper
    image: busybox
    command: ["/bin/sh", "-c"]
    args:
      - tail -F /var/logs/order.log
    volumeMounts:
    - name: log-volume
      mountPath: /var/logs
```

Execute:
```bash
kubectl apply -f lab01-sidecar.yaml
```

#### 🔍 Verification & Expected Output
```bash
# Check both containers are ready (2/2)
kubectl get pod order-processor -n production
# Output:
# NAME              READY   STATUS    RESTARTS   AGE
# order-processor   2/2     Running   0          10s

# Verify sidecar is tailing the shared file
kubectl logs order-processor -c sidecar-shipper -n production
# Output:
# Sun Nov  1 22:30:01 UTC 2026 - Order processed
# Sun Nov  1 22:30:04 UTC 2026 - Order processed
```

> [!TIP]
> **Exam Trap:** Always use `-c <container-name>` when checking logs or executing commands in multi-container pods; otherwise, `kubectl` defaults to the first container.

---

### Lab 2: Deployment Rolling Update, History & Rollback

#### 📝 Question
> Create a Deployment named `frontend-app` in namespace `default` with 3 replicas using image `nginx:1.20`.  
> 1. Update the image to `nginx:1.25` with revision history recording enabled.  
> 2. Confirm the rollout finishes cleanly.  
> 3. Rollback the deployment to the initial revision (`1.20`).

#### 💡 Solution
```bash
# 1. Create deployment imperatively
kubectl create deployment frontend-app --image=nginx:1.20 --replicas=3

# 2. Update image and record revision
kubectl set image deployment/frontend-app nginx=nginx:1.25 --record

# 3. Monitor rollout
kubectl rollout status deployment/frontend-app

# 4. View history
kubectl rollout history deployment/frontend-app

# 5. Undo to revision 1
kubectl rollout undo deployment/frontend-app --to-revision=1
```

#### 🔍 Verification & Expected Output
```bash
kubectl describe deployment frontend-app | grep -i Image
# Expected Output:
# Image:        nginx:1.20
```

---

### Lab 3: Scale Deployment to Zero and Up

#### 📝 Question
> Scale deployment `frontend-app` to 0 replicas to simulate maintenance. Then scale it to 4 replicas.

#### 💡 Solution
```bash
# Scale to 0
kubectl scale deployment frontend-app --replicas=0

# Verify 0 pods
kubectl get pods -l app=frontend-app

# Scale to 4
kubectl scale deployment frontend-app --replicas=4
```

#### 🔍 Verification
```bash
kubectl get deployment frontend-app
# Output:
# NAME           READY   UP-TO-DATE   AVAILABLE   AGE
# frontend-app   4/4     4            4           5m
```

---

### Lab 4: NodeSelector Scheduling

#### 📝 Question
> Label worker node `node01` with `disk=ssd`. Create a Pod named `fast-db` with image `redis` configured to schedule strictly on nodes with `disk=ssd`.

#### 💡 Solution
```bash
# 1. Label the node
kubectl label node node01 disk=ssd

# 2. Generate and apply Pod
kubectl run fast-db --image=redis --dry-run=client -o yaml > fast-db.yaml
```

Edit `fast-db.yaml` to include `nodeSelector`:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: fast-db
spec:
  nodeSelector:
    disk: ssd
  containers:
  - name: fast-db
    image: redis
```

Apply:
```bash
kubectl apply -f fast-db.yaml
```

#### 🔍 Verification
```bash
kubectl get pod fast-db -o wide
# Node column must show: node01
```

---

### Lab 5: Node Affinity (Required vs Preferred)

#### 📝 Question
> Create a Pod named `analytics-worker` using image `python:alpine` (command `sleep 3600`).  
> Must require node with label `tier=compute` AND prefer node with `zone=us-east1` (weight 1).

#### 💡 Solution
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: analytics-worker
spec:
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
        - matchExpressions:
          - key: tier
            operator: In
            values:
            - compute
      preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 1
        preference:
          matchExpressions:
          - key: zone
            operator: In
            values:
            - us-east1
  containers:
  - name: worker
    image: python:alpine
    command: ["sleep", "3600"]
```

#### 🔍 Verification
```bash
kubectl apply -f analytics.yaml
kubectl get pod analytics-worker -o wide
```

---

### Lab 6: Pod Anti-Affinity for High Availability

#### 📝 Question
> Create a Deployment named `cache-layer` with 3 replicas using image `redis:alpine`. Ensure that no two `cache-layer` Pods are scheduled on the same worker node (use `kubernetes.io/hostname` as topologyKey).

#### 💡 Solution
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cache-layer
spec:
  replicas: 3
  selector:
    matchLabels:
      app: cache-service
  template:
    metadata:
      labels:
        app: cache-service
    spec:
      affinity:
        podAntiAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
          - labelSelector:
              matchExpressions:
              - key: app
                operator: In
                values:
                - cache-service
            topologyKey: "kubernetes.io/hostname"
      containers:
      - name: redis
        image: redis:alpine
```

---

### Lab 7: Taints & Tolerations

#### 📝 Question
> 1. Taint node `node01` with `env=prod:NoSchedule`.  
> 2. Create a Pod named `normal-pod` with `nginx` (observe its scheduling).  
> 3. Create a Pod named `prod-pod` with `nginx` and a toleration for the taint.

#### 💡 Solution
```bash
# 1. Apply taint
kubectl taint node node01 env=prod:NoSchedule

# 2. Normal pod (will NOT land on node01)
kubectl run normal-pod --image=nginx

# 3. Pod with toleration
cat << 'EOF' | kubectl apply -f -
apiVersion: v1
kind: Pod
metadata:
  name: prod-pod
spec:
  tolerations:
  - key: "env"
    operator: "Equal"
    value: "prod"
    effect: "NoSchedule"
  containers:
  - name: nginx
    image: nginx
EOF
```

#### 🔍 Verification
```bash
kubectl get pods -o wide
# prod-pod can run on node01; normal-pod stays off node01 or Pending if no other node exists.
```

---

### Lab 8: Static Pod Creation

#### 📝 Question
> Schedule a static pod named `my-static-web` with image `nginx` running on worker node `node01`.

#### 💡 Solution
```bash
# 1. Find static pod path on node01 by checking kubelet config
ssh node01
cat /var/lib/kubelet/config.yaml | grep -i staticPodPath
# Typically: /etc/kubernetes/manifests

# 2. Create YAML in that directory
cat << 'EOF' > /etc/kubernetes/manifests/my-static-web.yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-static-web
spec:
  containers:
  - name: nginx
    image: nginx
EOF

# 3. Exit back to control plane
exit
```

#### 🔍 Verification
```bash
kubectl get pod | grep my-static-web
# Output:
# my-static-web-node01   1/1   Running   0   30s
```

---

### Lab 9: Manual Scheduling without a Scheduler

#### 📝 Question
> Create a Pod named `manual-pod` using image `nginx` directly bound to node `node01` without relying on `kube-scheduler`.

#### 💡 Solution
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: manual-pod
spec:
  nodeName: node01
  containers:
  - name: nginx
    image: nginx
```
Apply:
```bash
kubectl apply -f manual-pod.yaml
```

---

### Lab 10: Resource Requests, Limits & OOMKilled Trigger

#### 📝 Question
> Create a Pod named `mem-heavy` with memory request `64Mi` and limit `128Mi`. Run a command that allocates `200Mi` of memory to observe `OOMKilled`.

#### 💡 Solution
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mem-heavy
spec:
  containers:
  - name: stress
    image: polinux/stress
    resources:
      requests:
        memory: "64Mi"
      limits:
        memory: "128Mi"
    command: ["stress"]
    args: ["--vm", "1", "--vm-bytes", "200M", "--vm-hang", "1"]
```

#### 🔍 Verification
```bash
kubectl apply -f mem-heavy.yaml
sleep 5
kubectl get pod mem-heavy
# Status shows: OOMKilled or CrashLoopBackOff
kubectl describe pod mem-heavy | grep -i "Last State"
# Reason: OOMKilled (Exit Code 137)
```

---

## 🔐 Section 2: Config, Security & Storage (Labs 11 to 16)

### Lab 11: ConfigMap from Literal & File, Injected via Env & Volume

#### 📝 Question
> 1. Create a ConfigMap named `app-config` with keys: `DB_HOST=10.0.0.5` and `DB_PORT=5432`.  
> 2. Create a Pod named `config-consumer` running `busybox` (sleep 3600) injecting `DB_HOST` as an environment variable and mounting all keys at `/etc/config`.

#### 💡 Solution
```bash
# 1. Create ConfigMap
kubectl create cm app-config \
  --from-literal=DB_HOST=10.0.0.5 \
  --from-literal=DB_PORT=5432
```

2. Create Pod Manifest:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: config-consumer
spec:
  containers:
  - name: app
    image: busybox
    command: ["sleep", "3600"]
    env:
    - name: DB_HOST
      valueFrom:
        configMapKeyRef:
          name: app-config
          key: DB_HOST
    volumeMounts:
    - name: cm-vol
      mountPath: /etc/config
  volumes:
  - name: cm-vol
    configMap:
      name: app-config
```

#### 🔍 Verification
```bash
# Check env variable
kubectl exec config-consumer -- env | grep DB_HOST
# Check mounted file
kubectl exec config-consumer -- cat /etc/config/DB_PORT
# Output: 5432
```

---

### Lab 12: Generic Secret Creation & Base64 Decoding

#### 📝 Question
> Create a Secret named `db-credentials` containing `username=dbadmin` and `password=Super$ecret#2026`. Verify decoding using `jsonpath`.

#### 💡 Solution
```bash
# Create secret
kubectl create secret generic db-credentials \
  --from-literal=username=dbadmin \
  --from-literal=password='Super$ecret#2026'

# Decode using jsonpath and base64
kubectl get secret db-credentials -o jsonpath='{.data.password}' | base64 -d
echo ""
```
Expected Output:
`Super$ecret#2026`

---

### Lab 13: Pod SecurityContext (Non-root, Read-only Root FS)

#### 📝 Question
> Create a Pod named `secure-app` with image `busybox` (command `sleep 3600`) configured with:
> - User ID `1000`
> - Group ID `2000`
> - `readOnlyRootFilesystem: true`
> - Capability `NET_ADMIN` added

#### 💡 Solution
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: secure-app
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 2000
  containers:
  - name: runner
    image: busybox
    command: ["sleep", "3600"]
    securityContext:
      readOnlyRootFilesystem: true
      capabilities:
        add: ["NET_ADMIN"]
```

#### 🔍 Verification
```bash
kubectl apply -f secure-app.yaml
kubectl exec secure-app -- id
# Output: uid=1000 gid=2000
kubectl exec secure-app -- touch /tmp/test.txt
# Output: touch: /tmp/test.txt: Read-only file system
```

---

### Lab 14: PersistentVolume (PV) with HostPath & Retain Policy

#### 📝 Question
> Create a PersistentVolume named `data-pv` with capacity `2Gi`, AccessMode `ReadWriteOnce`, ReclaimPolicy `Retain`, hostPath `/data/k8s-store`, and StorageClass `manual`.

#### 💡 Solution
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: data-pv
spec:
  capacity:
    storage: 2Gi
  volumeMode: Filesystem
  accessModes:
  - ReadWriteOnce
  persistentVolumeReclaimPolicy: Retain
  storageClassName: manual
  hostPath:
    path: /data/k8s-store
```

#### 🔍 Verification
```bash
kubectl apply -f pv.yaml
kubectl get pv data-pv
# STATUS must be: Available
```

---

### Lab 15: PVC Binding and Pod Volume Mount

#### 📝 Question
> Create a PVC named `data-pvc` requesting `1Gi` storage with accessMode `ReadWriteOnce` and StorageClass `manual`. Attach it to a Pod named `storage-reader` mounted at `/mnt/storage`.

#### 💡 Solution
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data-pvc
spec:
  storageClassName: manual
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
---
apiVersion: v1
kind: Pod
metadata:
  name: storage-reader
spec:
  volumes:
  - name: persistent-data
    persistentVolumeClaim:
      claimName: data-pvc
  containers:
  - name: writer
    image: busybox
    command: ["/bin/sh", "-c", "echo 'Hello K8s' > /mnt/storage/hello.txt && sleep 3600"]
    volumeMounts:
    - name: persistent-data
      mountPath: /mnt/storage
```

#### 🔍 Verification
```bash
kubectl apply -f pvc-pod.yaml
kubectl get pvc data-pvc
# Output: STATUS: Bound, VOLUME: data-pv
kubectl exec storage-reader -- cat /mnt/storage/hello.txt
# Output: Hello K8s
```

---

### Lab 16: StorageClass & Dynamic Volume Expansion

#### 📝 Question
> Create a StorageClass named `fast-expand` using provisioner `kubernetes.io/no-provisioner` with `allowVolumeExpansion: true`.

#### 💡 Solution
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast-expand
provisioner: kubernetes.io/no-provisioner
allowVolumeExpansion: true
volumeBindingMode: WaitForFirstConsumer
```

---

## 🌐 Section 3: Services & Networking (Labs 17 to 24)

### Lab 17: Expose Deployment as NodePort Service

#### 📝 Question
> Expose the deployment `frontend-app` via a NodePort Service named `frontend-svc` listening on port `80`, targetPort `80`, and exposed externally on node port `30080`.

#### 💡 Solution
```bash
kubectl expose deployment frontend-app \
  --name=frontend-svc \
  --type=NodePort \
  --port=80 \
  --target-port=80 $do > svc-np.yaml
```

Edit `svc-np.yaml` to specify `nodePort: 30080`:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: frontend-svc
spec:
  type: NodePort
  selector:
    app: frontend-app
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30080
```
Apply:
```bash
kubectl apply -f svc-np.yaml
```

#### 🔍 Verification
```bash
kubectl get svc frontend-svc
# Check endpoints populated:
kubectl get endpoints frontend-svc
```

---

### Lab 18: Headless Service for Stateful Workloads

#### 📝 Question
> Create a Headless Service named `db-headless` for Pods labeled `role=master` on port `3306`.

#### 💡 Solution
```bash
kubectl create service clusterip db-headless --clusterip="None" $do > headless.yaml
```
Adjust selector:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: db-headless
spec:
  clusterIP: None
  selector:
    role: master
  ports:
  - port: 3306
    targetPort: 3306
```

---

### Lab 19: CoreDNS Troubleshooting & Pod Resolution

#### 📝 Question
> Verify internal Kubernetes DNS by spinning up a temporary `busybox` pod and resolving `kubernetes.default.svc.cluster.local`.

#### 💡 Solution
```bash
kubectl run test-dns --image=busybox:1.28 --rm -it --restart=Never -- nslookup kubernetes.default
```
Expected Output:
```text
Server:    10.96.0.10
Address 1: 10.96.0.10 kube-dns.kube-system.svc.cluster.local

Name:      kubernetes.default
Address 1: 10.96.0.1 kubernetes.default.svc.cluster.local
```

---

### Lab 20: Ingress Routing Rules with Path & Prefix

#### 📝 Question
> Create an Ingress named `web-ingress` directing requests for `store.example.com/api` to service `api-svc:8080`, and `store.example.com/` to `web-svc:80`.

#### 💡 Solution
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: web-ingress
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: store.example.com
    http:
      paths:
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: api-svc
            port:
              number: 8080
      - path: /
        pathType: Prefix
        backend:
          service:
            name: web-svc
            port:
              number: 80
```

---

### Lab 21: Ingress with TLS Termination

#### 📝 Question
> Configure Ingress `secure-ingress` with host `secure.example.com` routing to `web-svc:80` using a TLS secret named `store-tls-cert`.

#### 💡 Solution
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: secure-ingress
spec:
  tls:
  - hosts:
    - secure.example.com
    secretName: store-tls-cert
  rules:
  - host: secure.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: web-svc
            port:
              number: 80
```

---

### Lab 22: NetworkPolicy - Default Deny All Ingress

#### 📝 Question
> Enforce a default deny rule on all incoming network traffic for all pods in namespace `isolated-zone`.

#### 💡 Solution
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-ingress
  namespace: isolated-zone
spec:
  podSelector: {}
  policyTypes:
  - Ingress
```

---

### Lab 23: NetworkPolicy - Cross-Namespace Allowed Ingress

#### 📝 Question
> In namespace `backend`, create a NetworkPolicy `allow-frontend-to-db` allowing ingress traffic to pods labeled `app=database` on port `5432` ONLY from pods labeled `tier=frontend` residing in namespace labeled `env=production`.

#### 💡 Solution
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-frontend-to-db
  namespace: backend
spec:
  podSelector:
    matchLabels:
      app: database
  policyTypes:
  - Ingress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          env: production
      podSelector:
        matchLabels:
          tier: frontend
    ports:
    - protocol: TCP
      port: 5432
```

> [!IMPORTANT]
> Notice that `namespaceSelector` and `podSelector` are combined under a single item list without a dash. If you put a dash before `podSelector`, it becomes an OR condition (allows any pod in production namespace OR any pod with tier=frontend in any namespace)!

---

### Lab 24: NetworkPolicy - Strict Egress with DNS Whitelist

#### 📝 Question
> Apply a policy to pods labeled `role=crawler` that blocks all egress except DNS traffic (UDP/TCP port 53) and HTTP traffic to CIDR `192.168.1.0/24` on port `80`.

#### 💡 Solution
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: strict-crawler-egress
spec:
  podSelector:
    matchLabels:
      role: crawler
  policyTypes:
  - Egress
  egress:
  - ports:
    - protocol: UDP
      port: 53
    - protocol: TCP
      port: 53
  - to:
    - ipBlock:
        cidr: 192.168.1.0/24
    ports:
    - protocol: TCP
      port: 80
```

---

## 🛠️ Section 4: Cluster Architecture & Admin (Labs 25 to 33)

### Lab 25: RBAC Role & RoleBinding

#### 📝 Question
> Create a ServiceAccount named `developer-bob` in namespace `development`.  
> Create a Role named `pod-admin` allowing verbs `create, delete, list, get` on `pods`.  
> Bind the role to `developer-bob` via RoleBinding `bob-pod-admin`.

#### 💡 Solution
```bash
# 1. Create ServiceAccount
kubectl create sa developer-bob -n development

# 2. Create Role
kubectl create role pod-admin \
  --verb=create,delete,list,get \
  --resource=pods \
  -n development

# 3. Create RoleBinding
kubectl create rolebinding bob-pod-admin \
  --role=pod-admin \
  --serviceaccount=development:developer-bob \
  -n development

# 4. Verify permissions
kubectl auth can-i create pods -n development --as=system:serviceaccount:development:developer-bob
# Output: yes
kubectl auth can-i delete deployments -n development --as=system:serviceaccount:development:developer-bob
# Output: no
```

---

### Lab 26: ClusterRole & ClusterRoleBinding

#### 📝 Question
> Create a ClusterRole named `cluster-node-inspector` granting read-only access (`get, list, watch`) to `nodes`. Bind it to user `auditor-alice`.

#### 💡 Solution
```bash
# 1. Create ClusterRole
kubectl create clusterrole cluster-node-inspector \
  --verb=get,list,watch \
  --resource=nodes

# 2. Create ClusterRoleBinding
kubectl create clusterrolebinding alice-node-inspector \
  --clusterrole=cluster-node-inspector \
  --user=auditor-alice

# 3. Test authorization
kubectl auth can-i get nodes --as=auditor-alice
# Output: yes
```

---

### Lab 27: ServiceAccount Token Secret Binding

#### 📝 Question
> In Kubernetes v1.24+, ServiceAccounts no longer auto-generate long-lived Secrets. Create a token Secret named `app-sa-token` bound to ServiceAccount `app-sa` in namespace `default`.

#### 💡 Solution
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: app-sa-token
  namespace: default
  annotations:
    kubernetes.io/service-account.name: app-sa
type: kubernetes.io/service-account-token
```

---

### Lab 28: Kubeadm Control Plane Upgrade (1.29 to 1.30)

#### 📝 Question
> Upgrade the control plane node `controlplane` from version `1.29.0` to `1.30.0`.

#### 💡 Solution
```bash
# 1. Upgrade kubeadm
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# 2. Verify upgrade plan
sudo kubeadm upgrade plan

# 3. Apply upgrade
sudo kubeadm upgrade apply v1.30.0 -y

# 4. Drain controlplane node
kubectl drain controlplane --ignore-daemonsets --delete-emptydir-data

# 5. Upgrade kubelet and kubectl
sudo apt-mark unhold kubelet kubectl
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1 kubectl=1.30.0-1.1
sudo apt-mark hold kubelet kubectl

# 6. Restart daemon & kubelet
sudo systemctl daemon-reload
sudo systemctl restart kubelet

# 7. Uncordon node
kubectl uncordon controlplane
```

---

### Lab 29: Kubeadm Worker Node Upgrade

#### 📝 Question
> Drain and upgrade worker node `node01` to version `1.30.0`.

#### 💡 Solution
```bash
# On Control Plane:
kubectl drain node01 --ignore-daemonsets --delete-emptydir-data

# SSH into node01:
ssh node01
sudo apt-mark unhold kubeadm
sudo apt-get update && sudo apt-get install -y kubeadm=1.30.0-1.1
sudo apt-mark hold kubeadm

# Run kubeadm upgrade node (NOT apply!)
sudo kubeadm upgrade node

# Upgrade kubelet & kubectl
sudo apt-mark unhold kubelet kubectl
sudo apt-get update && sudo apt-get install -y kubelet=1.30.0-1.1 kubectl=1.30.0-1.1
sudo apt-mark hold kubelet kubectl

sudo systemctl daemon-reload
sudo systemctl restart kubelet
exit

# Back on Control Plane:
kubectl uncordon node01
```

---

### Lab 30: etcd Snapshot Backup

#### 📝 Question
> Save an etcd snapshot to `/var/backups/etcd-snapshot.db` using the certificates located in `/etc/kubernetes/pki/etcd/`.

#### 💡 Solution
```bash
ETCDCTL_API=3 etcdctl snapshot save /var/backups/etcd-snapshot.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### 🔍 Verification
```bash
ETCDCTL_API=3 etcdctl snapshot status /var/backups/etcd-snapshot.db --write-out=table
```

---

### Lab 31: etcd Snapshot Restore

#### 📝 Question
> Restore the etcd backup from `/var/backups/etcd-snapshot.db` into a new data directory `/var/lib/etcd-backup-restore`. Update the cluster to use this directory.

#### 💡 Solution
```bash
# 1. Restore to target directory
ETCDCTL_API=3 etcdctl snapshot restore /var/backups/etcd-snapshot.db \
  --data-dir=/var/lib/etcd-backup-restore

# 2. Modify etcd static manifest
sudo vim /etc/kubernetes/manifests/etcd.yaml

# Update hostPath:
# - hostPath:
#     path: /var/lib/etcd-backup-restore
#   name: etcd-data
```

#### 🔍 Verification
Wait 60 seconds for etcd container to restart:
```bash
kubectl get nodes
kubectl get pods -A
```

---

### Lab 32: Join Worker Node with Kubeadm

#### 📝 Question
> Generate a fresh kubeadm join command and token to add a new worker node to the cluster.

#### 💡 Solution
```bash
sudo kubeadm token create --print-join-command
```
Output:
```bash
kubeadm join 192.168.10.10:6443 --token abcdef.1234567890abcdef \
  --discovery-token-ca-cert-hash sha256:7f8e...
```

---

### Lab 33: Node Maintenance (Cordon & Drain with Eviction)

#### 📝 Question
> Put `node02` into maintenance mode so no new pods are scheduled, and evict all existing workloads safely.

#### 💡 Solution
```bash
# Drain node safely
kubectl drain node02 --ignore-daemonsets --delete-emptydir-data --force

# Check status (SchedulingDisabled)
kubectl get nodes
```

---

## 🚨 Section 5: Troubleshooting Marathon (Labs 34 to 40)

### Lab 34: Fix `CrashLoopBackOff`

#### 📝 Question
> Pod `api-server` in namespace `default` is failing with `CrashLoopBackOff`. Identify the root cause and repair the manifest.

#### 💡 Diagnostic Steps & Solution
```bash
# 1. Inspect status and recent termination reason
kubectl get pod api-server
kubectl describe pod api-server

# 2. Check logs (previous container instance)
kubectl logs api-server --previous
# Example Error: "exec: /start.sh: not found" or "database credentials missing"

# 3. Export YAML, fix wrong command/arg, and re-apply
kubectl get pod api-server -o yaml > fix-pod.yaml
# Edit fix-pod.yaml to fix incorrect parameter
kubectl replace --force -f fix-pod.yaml
```

---

### Lab 35: Fix `Pending` Pod (Insufficient Resources / Taints)

#### 📝 Question
> Pod `batch-worker` remains in `Pending` state indefinitely. Diagnose and schedule it.

#### 💡 Diagnostic Steps & Solution
```bash
kubectl describe pod batch-worker
```
- **Scenario A:** If Events show `0/3 nodes are available: 3 Insufficient memory`:
  ```bash
  kubectl edit pod batch-worker # reduce resources.requests.memory
  ```
- **Scenario B:** If Events show `0/3 nodes are available: 1 node(s) had untolerated taint`:
  ```bash
  # Check node taints
  kubectl describe node | grep -i taints
  # Either add toleration to batch-worker or remove taint from node:
  kubectl taint node node01 node-role.kubernetes.io/control-plane:NoSchedule-
  ```

---

### Lab 36: Fix `ImagePullBackOff`

#### 📝 Question
> Pod `catalog-web` has status `ImagePullBackOff`. Fix it.

#### 💡 Diagnostic Steps & Solution
```bash
kubectl describe pod catalog-web | grep -i events -A 10
# Often: Error response from daemon: manifest for nginxx:latest not found
# Fix image typo from nginxx to nginx:
kubectl set image pod/catalog-web catalog-web=nginx
```

---

### Lab 37: Fix Service `<none>` Endpoints (Selector Mismatch)

#### 📝 Question
> Service `auth-svc` is reachable on ClusterIP, but requests return `connection refused`. Fix the issue.

#### 💡 Diagnostic Steps & Solution
```bash
# 1. Check endpoints
kubectl get endpoints auth-svc
# Output: auth-svc   <none>

# 2. Compare Service selector with Pod labels
kubectl get svc auth-svc -o yaml | grep -A 3 selector
kubectl get pods --show-labels

# 3. If Service looks for "app=auth" but Pod has "app=auth-backend", update Service:
kubectl patch svc auth-svc -p '{"spec":{"selector":{"app":"auth-backend"}}}'
```

---

### Lab 38: Fix Node `NotReady` (Kubelet Inactive)

#### 📝 Question
> Node `node01` is reporting `NotReady`. Restore it to `Ready`.

#### 💡 Diagnostic Steps & Solution
```bash
# 1. SSH into the failed node
ssh node01

# 2. Inspect kubelet service status
sudo systemctl status kubelet

# 3. Check logs if failed
sudo journalctl -u kubelet -n 50 --no-pager

# 4. Common issue: kubelet stopped or swapped memory on
sudo swapoff -a
sudo systemctl daemon-reload
sudo systemctl restart kubelet
sudo systemctl enable kubelet
exit

# 5. Check Ready status on control plane
kubectl get nodes
```

---

### Lab 39: Fix CoreDNS Down

#### 📝 Question
> Pods report `lookup failed: i/o timeout` for internal domain names. Fix the cluster DNS mechanism.

#### 💡 Diagnostic Steps & Solution
```bash
# 1. Check CoreDNS pods in kube-system
kubectl get pods -n kube-system -l k8s-app=kube-dns
# If CrashLoopBackOff or 0/2:
kubectl logs -n kube-system -l k8s-app=kube-dns

# 2. Check CoreDNS service and endpoints
kubectl get svc -n kube-system kube-dns
kubectl get ep -n kube-system kube-dns

# 3. If CoreDNS has loop detected, check /etc/resolv.conf on host nodes
# Restart deployment if required:
kubectl rollout restart deployment coredns -n kube-system
```

---

### Lab 40: Troubleshoot PVC in `Pending` State

#### 📝 Question
> PVC `task-pvc` remains in `Pending` state and is not binding to any PersistentVolume. Fix the binding.

#### 💡 Diagnostic Steps & Solution
```bash
# 1. Describe PVC
kubectl describe pvc task-pvc
# Events:
# "no persistent volumes available for this claim and no storage class is set"

# 2. Check available PVs
kubectl get pv

# 3. Check mismatch in:
# - Capacity (PVC requests 5Gi, PV only has 2Gi)
# - AccessModes (PVC has ReadWriteMany, PV only has ReadWriteOnce)
# - storageClassName (PVC has 'manual', PV has '')

# 4. Align PVC with matching PV specs and re-apply.
```

---

## ⏱️ Exam Speed Summary Matrix

| Domain | Must-Know Command / Strategy | Target Execution Time |
| :--- | :--- | :--- |
| **Pod & Sidecar** | `kubectl run $do > pod.yaml` + edit volumes | **< 3 mins** |
| **Deployments** | `kubectl create deploy --image=... --replicas=3` | **< 2 mins** |
| **Services** | `kubectl expose deploy <name> --port=80` | **< 90 secs** |
| **NetworkPolicy** | Copy skeleton from K8s docs, adjust selectors | **< 4 mins** |
| **PV / PVC** | Define capacity, `accessModes`, `storageClassName` | **< 3 mins** |
| **RBAC** | `kubectl create role` + `kubectl create rolebinding` | **< 2 mins** |
| **etcd Backup** | `ETCDCTL_API=3 etcdctl snapshot save ...` | **< 5 mins** |
| **etcd Restore** | `etcdctl snapshot restore --data-dir=...` + edit manifest | **< 7 mins** |
| **Cluster Upgrade**| `apt update` + `kubeadm upgrade apply` + `drain` + `kubelet` | **< 8 mins** |
| **Troubleshooting**| `describe` → `logs --previous` → `get ep` → `fix` | **< 5 mins** |
