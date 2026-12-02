# The Ultimate Kubernetes Hands-On Master Guide
## Production Blueprint, Visual Architecture, Hands-On Labs & Manifests

> [!IMPORTANT]
> **Author & Architect**: Antigravity AI (Pair Programming with DevOps Engineers)  
> **Target Audience**: DevOps Engineers, SREs, Cloud Architects, and MLOps Engineers preparing for real-world cluster management, production workloads, and CKA/CKAD/CKS certifications.

---

# Table of Contents
1. [Module 1: Architecture & Mental Models](#module-1-architecture--mental-models)
2. [Module 2: Cluster Setup Labs (Kind, Kubeadm & AWS EKS)](#module-2-cluster-setup-labs)
3. [Module 3: kubectl Mastery & Productivity Hacks](#module-3-kubectl-mastery--productivity-hacks)
4. [Module 4: Native Objects & Workloads Hands-on Labs](#module-4-native-objects--workloads-hands-on-labs)
5. [Module 5: Advanced Networking, Ingress & Gateway API](#module-5-advanced-networking-ingress--gateway-api)
6. [Module 6: Storage Engine & Persistent Volumes](#module-6-storage-engine--persistent-volumes)
7. [Module 7: RBAC, Service Accounts & Cluster Security](#module-7-rbac-service-accounts--cluster-security)
8. [Module 8: Production Observability Stack (Prometheus, Grafana & Loki)](#module-8-production-observability-stack)
9. [Module 9: Package Management & GitOps (Helm, Kustomize & ArgoCD)](#module-9-package-management--gitops)
10. [Module 10: CI/CD Pipelines in K8s (Jenkins & Kaniko)](#module-10-cicd-pipelines-in-k8s)
11. [Module 11: Cluster Backup, Etcd Maintenance & Troubleshooting](#module-11-cluster-backup-etcd-maintenance--troubleshooting)
12. [Module 12: Security Hardening (Vault, CIS Kube-bench & Seccomp)](#module-12-security-hardening)
13. [Module 13: Service Mesh Deep Dive (Istio Sidecar & Ambient Mode)](#module-13-service-mesh-deep-dive)
14. [Module 14: AI/ML & MLOps Workloads on Kubernetes](#module-14-aiml--mlops-workloads-on-kubernetes)
15. [Module 15: CKA / CKAD / CKS Certification Exam Survival Guide](#module-15-cka--ckad--cks-certification-exam-survival-guide)

---

# Module 1: Architecture & Mental Models

## 1.1 High-Level Architecture Diagram

Kubernetes follows a master/worker architecture designed around a **declarative, event-driven loop**: `Desired State (Manifests) vs. Current State (Cluster Status)`.

![Kubernetes Cluster Architecture Diagram](/home/Aishwar/.gemini/antigravity-cli/brain/e711a673-45d9-4c98-b0bf-cdd2397e9bb0/k8s_architecture_diagram_1785933535078.jpg)

> [!NOTE]
> **Control Plane Components**:
> * **`kube-apiserver`**: Central REST API gateway. All operations authenticate and pass through here.
> * **`etcd`**: Consistent and highly-available key-value store holding the complete state of the cluster.
> * **`kube-scheduler`**: Selects optimal worker nodes for unscheduled Pods based on CPU/Memory requests, taints, and affinity.
> * **`kube-controller-manager`**: Continuous control loops enforcing desired state (ReplicaSets, Deployments, Nodes).
>
> **Worker Node Components**:
> * **`kubelet`**: Primary node agent communicating with `kube-apiserver` and container runtime.
> * **`containerd / CRI-O`**: OCI container engine running actual container processes.
> * **`kube-proxy`**: Manages node networking rules (`iptables` / `IPVS`) for K8s Services.

---

# Module 2: Cluster Setup Labs

## 2.1 Lab 1: Multi-Node Local Cluster with Kind

> [!TIP]
> Kind (Kubernetes in Docker) allows running a complete multi-node cluster locally in seconds.

### Step 1: Create Kind Cluster Config (`kind-config.yaml`)
```yaml
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
  - role: control-plane
    kubeadmConfigPatches:
      - |
        kind: InitConfiguration
        nodeRegistration:
          kubeletExtraArgs:
            node-labels: "ingress-ready=true"
    extraPortMappings:
      - containerPort: 80
        hostPort: 80
        protocol: TCP
      - containerPort: 443
        hostPort: 443
        protocol: TCP
  - role: worker
  - role: worker
```

### Step 2: Provision Cluster & Verify Nodes
```bash
# Create cluster
kind create cluster --name dev-cluster --config kind-config.yaml

# Verify nodes
kubectl get nodes -o wide
```

---

## 2.2 Lab 2: Production Multi-Node Setup using Kubeadm

```bash
# Disable swap & load kernel modules
sudo swapoff -a
sudo sed -i '/ swap / s/^\(.*\)$/#\1/g' /etc/fstab

cat <<EOF | sudo tee /etc/modules-load.d/k8s.conf
overlay
br_netfilter
EOF

sudo modprobe overlay
sudo modprobe br_netfilter

# System sysctl parameters
cat <<EOF | sudo tee /etc/sysctl.d/k8s.conf
net.bridge.bridge-nf-call-iptables  = 1
net.bridge.bridge-nf-call-ip6tables = 1
net.ipv4.ip_forward                 = 1
EOF
sudo sysctl --system

# Install containerd & configure systemd cgroup
sudo apt-get update && sudo apt-get install -y containerd
sudo mkdir -p /etc/containerd
containerd config default | sudo tee /etc/containerd/config.toml
sudo sed -i 's/SystemdCgroup = false/SystemdCgroup = true/g' /etc/containerd/config.toml
sudo systemctl restart containerd

# Install Kubeadm binaries
sudo apt-get update && sudo apt-get install -y apt-transport-https ca-certificates curl
curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.30/deb/Release.key | sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo 'deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.30/deb/ /' | sudo tee /etc/apt/sources.list.d/kubernetes.list
sudo apt-get update
sudo apt-get install -y kubelet kubeadm kubectl
sudo apt-mark hold kubelet kubeadm kubectl
```

### Initialize Control Plane
```bash
sudo kubeadm init \
  --pod-network-cidr=192.168.0.0/16 \
  --apiserver-advertise-address=$(hostname -I | awk '{print $1}')

# Setup Kubeconfig
mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config

# Install Calico CNI
kubectl apply -f https://raw.githubusercontent.com/projectcalico/calico/v3.27.0/manifests/calico.yaml
```

---

# Module 3: kubectl Mastery & Productivity Hacks

```bash
# Key Aliases for speed
alias k="kubectl"
alias kgp="kubectl get pods"
alias kgd="kubectl get deployments"
alias kgs="kubectl get svc"
alias kgn="kubectl get nodes"
alias kdp="kubectl describe pod"
alias ksys="kubectl -n kube-system"

# Imperative generators
kubectl run nginx-pod --image=nginx:alpine --dry-run=client -o yaml > pod.yaml
kubectl create deployment web-app --image=nginx:alpine --replicas=3 --dry-run=client -o yaml > deployment.yaml
kubectl expose deployment web-app --port=80 --target-port=8080 --name=web-service --dry-run=client -o yaml > service.yaml
```

---

# Module 4: Native Objects & Workloads Hands-on Labs

## 4.1 Pod Lifecycle & Health Check Flow

![Kubernetes Pod Lifecycle & Health Checks Diagram](/home/Aishwar/.gemini/antigravity-cli/brain/e711a673-45d9-4c98-b0bf-cdd2397e9bb0/k8s_pod_lifecycle_diagram_1785933550938.jpg)

> [!NOTE]
> * **Init Containers**: Run sequentially to completion before main app containers start.
> * **Startup Probe**: Holds off Liveness/Readiness probes until the app completes initial startup.
> * **Readiness Probe**: Determines if Pod is ready to accept HTTP/TCP traffic from Services.
> * **Liveness Probe**: Determines if container process is healthy; triggers container restart upon failure.

```yaml
# pod-advanced.yaml
apiVersion: v1
kind: Pod
metadata:
  name: secure-web-pod
  namespace: default
  labels:
    app: secure-web
spec:
  securityContext:
    runAsNonRoot: true
    runAsUser: 10001
  initContainers:
    - name: wait-for-db
      image: busybox:1.36
      command: ['sh', '-c', 'until nc -z -w 2 db-service 5432; do echo waiting for db...; sleep 2; done;']
  containers:
    - name: web-app
      image: nginx:alpine-slim
      ports:
        - containerPort: 8080
      resources:
        requests:
          memory: "128Mi"
          cpu: "100m"
        limits:
          memory: "256Mi"
          cpu: "500m"
      readinessProbe:
        httpGet:
          path: /healthz
          port: 8080
        initialDelaySeconds: 5
        periodSeconds: 5
      livenessProbe:
        httpGet:
          path: /healthz
          port: 8080
        initialDelaySeconds: 15
        periodSeconds: 10
```

---

# Module 5: Advanced Networking, Ingress & Gateway API

## 5.1 Traffic Flow Architecture

![Kubernetes Ingress vs Gateway API Traffic Flow Diagram](/home/Aishwar/.gemini/antigravity-cli/brain/e711a673-45d9-4c98-b0bf-cdd2397e9bb0/k8s_ingress_gateway_diagram_1785933565348.jpg)

> [!TIP]
> The **Gateway API** replaces legacy Ingress with a role-oriented schema:
> * **`GatewayClass`**: Defined by infrastructure provider (e.g. Envoy, Istio).
> * **`Gateway`**: Managed by Cluster Admins (defines listeners, TLS certificates, ports).
> * **`HTTPRoute`**: Managed by Application Developers (defines routing logic, path matching, headers).

```yaml
# gateway-api-demo.yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: prod-gateway
  namespace: default
spec:
  gatewayClassName: envoy
  listeners:
    - name: http
      protocol: HTTP
      port: 80
---
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: api-route
  namespace: default
spec:
  parentRefs:
    - name: prod-gateway
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /api/v1
      backendRefs:
        - name: api-service
          port: 8080
```

---

# Module 6: Storage Engine & Persistent Volumes

```yaml
# storage-stack.yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast-ebs-sc
provisioner: ebs.csi.aws.com
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
parameters:
  type: gp3
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: app-data-pvc
  namespace: default
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: fast-ebs-sc
  resources:
    requests:
      storage: 20Gi
```

---

# Module 7: RBAC, Service Accounts & Cluster Security

```yaml
# rbac-developer.yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: developer-sa
  namespace: dev
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-manager-role
  namespace: dev
rules:
  - apiGroups: [""]
    resources: ["pods", "services"]
    verbs: ["get", "list", "watch", "create", "delete"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: bind-developer-sa
  namespace: dev
subjects:
  - kind: ServiceAccount
    name: developer-sa
    namespace: dev
roleRef:
  kind: Role
  name: pod-manager-role
  apiGroup: rbac.authorization.k8s.io
```

---

# Module 8: Production Observability Stack

## 8.1 Observability Architecture Diagram

![Kubernetes Observability Architecture Diagram](/home/Aishwar/.gemini/antigravity-cli/brain/e711a673-45d9-4c98-b0bf-cdd2397e9bb0/k8s_observability_stack_diagram_1785933580692.jpg)

> [!NOTE]
> * **Prometheus**: Pulls time-series metrics from nodes (Node Exporter) and apps (`/metrics`).
> * **Grafana Loki**: Efficient log aggregation engine storing compressed chunks in S3.
> * **Grafana**: Unified dashboards combining metrics, logs, and alerts.

```bash
# Helm installation
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

helm install kube-prometheus prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  --create-namespace \
  --set grafana.adminPassword="PrometheusGrafanaPass123!"
```

---

# Module 9: Package Management & GitOps

```yaml
# argocd-app.yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: production-web-app
  namespace: argocd
spec:
  project: default
  source:
    repoURL: 'https://github.com/myorg/k8s-gitops-manifests.git'
    targetRevision: HEAD
    path: environments/production
  destination:
    server: 'https://kubernetes.default.svc'
    namespace: production
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
```

---

# Module 10: CI/CD Pipelines in K8s

```yaml
# kaniko-job.yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: kaniko-build-job
spec:
  template:
    spec:
      containers:
        - name: kaniko
          image: gcr.io/kaniko-project/executor:latest
          args:
            - "--dockerfile=Dockerfile"
            - "--context=git://github.com/myorg/my-repo.git#refs/heads/main"
            - "--destination=myregistry.azurecr.io/app:v1.0.0"
          volumeMounts:
            - name: docker-config
              mountPath: /kaniko/.docker/
      restartPolicy: Never
      volumes:
        - name: docker-config
          secret:
            secretName: regcred
            items:
              - key: .dockerconfigjson
                path: config.json
```

---

# Module 11: Cluster Backup, Etcd Maintenance & Troubleshooting

```bash
# Etcd Snapshot Backup
ETCDCTL_API=3 etcdctl \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key \
  snapshot save /tmp/etcd-backup-$(date +%Y-%m-%d).db
```

---

# Module 12: Security Hardening

> [!WARNING]
> Always run non-root containers and audit host access with `kube-bench`.

```yaml
# pod-seccomp.yaml
apiVersion: v1
kind: Pod
metadata:
  name: seccomp-hardened-pod
spec:
  securityContext:
    seccompProfile:
      type: RuntimeDefault
  containers:
    - name: app
      image: nginx:alpine
```

---

# Module 13: Service Mesh Deep Dive (Istio)

```yaml
# traffic-split.yaml
apiVersion: networking.istio.io/v1alpha3
kind: VirtualService
metadata:
  name: api-virtual-service
spec:
  hosts:
    - api-service
  http:
    - route:
        - destination:
            host: api-service
            subset: v1
          weight: 90
        - destination:
            host: api-service
            subset: v2
          weight: 10
```

---

# Module 14: AI/ML & MLOps Workloads on Kubernetes

```yaml
# ml-inference.yaml
apiVersion: serving.kserve.io/v1beta1
kind: InferenceService
metadata:
  name: sklearn-iris
  namespace: mlops
spec:
  predictor:
    model:
      modelFormat:
        name: sklearn
      storageUri: "gs://kfserving-examples/models/sklearn/1.0/model"
      resources:
        limits:
          cpu: "1"
          memory: "2Gi"
          nvidia.com/gpu: "1"
```

---

# Module 15: CKA / CKAD / CKS Certification Exam Survival Guide

> [!TIP]
> **Golden Exam Commands**:
> ```bash
> # List non-running pods
> kubectl get pods -A --field-selector=status.phase!=Running
>
> # Sort pods by memory
> kubectl top pods -A --sort-by='memory'
>
> # Base64 decode secret
> kubectl get secret db-secret -o jsonpath='{.data.password}' | base64 --decode
> ```
