---
title: "AWS Cloud Infrastructure & Enterprise Architecture Master Guide"
tags:
  - devops
  - aws
  - cloud
  - infrastructure
  - ec2
  - s3
  - vpc
  - iam
  - eks
  - rds
  - cloud-architecture
  - sre
date_created: 2026-11-02
status: complete
---

# AWS Cloud Infrastructure & Enterprise Architecture Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **AWS Command Line Reference**: [[AWS CLI]]
> - **Infrastructure as Code & Containers**: [[Terraform]] | [[Docker]] | [[CKA]] | [[kubernetes_hands_on_master_guide]]
> - **Automation & Networking**: [[Python]] | [[Bash]] | [[Ports]] | [[Ansible]] | [[NGINX]]

---

## 1. Visual Architecture & AWS Cloud Ecosystem Mind Map

```mermaid
mindmap
  root((AWS Cloud Ecosystem))
    Networking & Connectivity
      VPC Virtual Private Cloud
        Public Private Database Subnets
        Internet Gateway and NAT Gateways
        Route Tables and Local Peering
      Transit Gateway Regional Hub and Spoke
      AWS PrivateLink Interface and Gateway Endpoints
      Direct Connect Dedicated Hybrid Fiber
      Route 53 DNS Latency Geolocation Failover
      CloudFront Global CDN and Edge WAF
    Compute Architecture
      EC2 Elastic Compute Cloud
        Graviton Arm vs x86 Architectures
        On-Demand Spot Savings Plans
      Auto Scaling Groups Target Tracking and Lifecycle Hooks
      Elastic Load Balancing ALB NLB GLB
      Containers EKS Managed Kubernetes and ECS Fargate
      Serverless Lambda EventBridge Step Functions
    Storage Hierarchy
      S3 Object Storage Classes Lifecycle WORM
      EBS Elastic Block Store gp3 io2 Block Express
      EFS Elastic File System Multi-AZ NFS
      FSx for Lustre High Performance HPC
    Databases & Caching
      RDS Multi-AZ Automated Synchronous Failover
      Amazon Aurora Distributed 6-Way Replication
      DynamoDB Single-Digit Millisecond NoSQL
      ElastiCache Redis and Memcached
    Security & Governance
      IAM Users Roles Instance Profiles Policies
      AWS Organizations & Service Control Policies SCPs
      KMS Key Management Service Envelope Encryption
      Secrets Manager & SSM Parameter Store
      GuardDuty Security Hub Shield DDoS
    Observability & Telemetry
      CloudWatch Metrics Logs Alarms
      CloudTrail Immutable API Audit Trails
      AWS X-Ray Distributed Tracing
```

---

## 2. Production Multi-AZ 3-Tier Enterprise VPC Architecture

A production-grade cloud foundation segregates workloads into three distinct network tiers across multiple Availability Zones to ensure zero single points of failure.

```mermaid
graph TD
    Internet([Global Internet Clients]) --> CloudFront[CloudFront Global CDN + AWS WAF]
    CloudFront --> IGW[Internet Gateway]
    IGW --> PublicRoute[Public Route Table: 0.0.0.0/0 -> IGW]

    subgraph AWS_VPC ["Enterprise AWS VPC: 10.0.0.0/16"]
        subgraph AZ_1A ["Availability Zone 1 (us-east-1a)"]
            PubSubnet1["Public Subnet 1: 10.0.1.0/24<br>• NAT Gateway 1<br>• Public ALB Endpoint"]
            AppSubnet1["Private App Subnet 1: 10.0.10.0/24<br>• EKS Worker Nodes<br>• EC2 Auto Scaling Instances"]
            DBSubnet1["Private DB Subnet 1: 10.0.20.0/24<br>• Amazon Aurora Writer (Primary)"]
        end

        subgraph AZ_1B ["Availability Zone 2 (us-east-1b)"]
            PubSubnet2["Public Subnet 2: 10.0.2.0/24<br>• NAT Gateway 2<br>• Public ALB Endpoint"]
            AppSubnet2["Private App Subnet 2: 10.0.11.0/24<br>• EKS Worker Nodes<br>• EC2 Auto Scaling Instances"]
            DBSubnet2["Private DB Subnet 2: 10.0.21.0/24<br>• Amazon Aurora Reader (Replica)"]
        end

        PublicRoute --> PubSubnet1
        PublicRoute --> PubSubnet2
        
        PubSubnet1 -->|ALB forwards to Target Group| AppSubnet1
        PubSubnet2 -->|ALB forwards to Target Group| AppSubnet2
        
        AppSubnet1 -->|Outbound Egress via NAT GW 1| PubSubnet1
        AppSubnet2 -->|Outbound Egress via NAT GW 2| PubSubnet2
        
        AppSubnet1 --> DBSubnet1
        AppSubnet2 --> DBSubnet1
        
        DBSubnet1 -.->|Cluster Shared Storage Engine 6-way| DBSubnet2
    end
```

### Subnet Sizing and Architectural Best Practices
1. **Public Subnet**: Contains only external load balancers, NAT gateways, and bastion jump hosts. Workload compute never sits in the public subnet.
2. **Private Application Subnet**: Contains container workloads (EKS, ECS) and application servers. Route table routes `0.0.0.0/0` to the AZ's local NAT Gateway.
3. **Private Database Subnet**: Has **NO route to the Internet** (neither IGW nor NAT Gateway). Prevents zero-day outbound data exfiltration.

---

## 3. Transit Gateway vs VPC Peering vs AWS PrivateLink

```mermaid
graph LR
    subgraph VPC_Peering ["VPC Peering (Mesh)"]
        P1[VPC A] <--> P2[VPC B]
        P2 <--> P3[VPC C]
        P1 <--> P3
        Note1["Non-Transitive<br>Requires N(N-1)/2 Links"]
    end

    subgraph Transit_Gateway ["AWS Transit Gateway (Hub-and-Spoke)"]
        T1[VPC A] --> TGW((Transit Gateway))
        T2[VPC B] --> TGW
        T3[VPC C] --> TGW
        VPN[Corporate VPN / DX] --> TGW
        Note2["Transitive Routing<br>Scales to 5,000+ VPCs"]
    end
```

### AWS PrivateLink: Interface Endpoints vs Gateway Endpoints

| Endpoint Type | Supported Services | Pricing Model | DNS Integration | Routing Mechanism |
|:---|:---|:---|:---|:---|
| **Gateway Endpoints** | **Amazon S3** and **DynamoDB** only | **100% FREE** | No DNS change | Injects direct target into VPC Route Tables (`pl-xxxx`) |
| **Interface Endpoints** | EC2, ECR, SSM, KMS, Secrets Manager, Custom APIs | \$0.01/hr + Data Processing | Private DNS (replaces public DNS query with local ENI IP) | Deploys Elastic Network Interfaces (ENIs) inside subnets |

> [!tip] Cost Optimization Architecture
> Always deploy free **S3 Gateway Endpoints** in all VPC route tables. This routes gigabytes of S3 traffic (backups, logs, artifact pulls) over internal AWS backbones, instantly saving thousands in NAT Gateway data processing charges (\$0.045/GB).

---

## 4. IAM Architecture, Policy Evaluation & Governance

```mermaid
graph TD
    Request[Incoming AWS API Request] --> Evaluation{IAM Policy Evaluation Engine}
    Evaluation -->|1. Explicit Deny found?| Deny[ACCESS DENIED]
    Evaluation -->|2. Organizations SCP Denies?| Deny
    Evaluation -->|3. Permissions Boundary Denies?| Deny
    Evaluation -->|4. Identity / Resource Allow found?| Allow[ACCESS GRANTED]
    Evaluation -->|5. No Explicit Allow found| DefaultDeny[DEFAULT ACCESS DENIED]
```

### Anatomy of an Enterprise Least-Privilege IAM Policy

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowListObjectsWithinSpecificFolder",
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket"
      ],
      "Resource": "arn:aws:s3:::enterprise-data-vault",
      "Condition": {
        "StringLike": {
          "s3:prefix": [
            "production-reports/*",
            "backups/*"
          ]
        }
      }
    },
    {
      "Sid": "EnforceTlsAndKmsEncryptionOnUpload",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::enterprise-data-vault/production-reports/*",
      "Condition": {
        "Bool": {
          "aws:SecureTransport": "true"
        },
        "StringEquals": {
          "s3:x-amz-server-side-encryption": "aws:kms"
        }
      }
    }
  ]
}
```

### Cross-Account IAM Role Assumption Architecture
Allows microservices or CI/CD pipelines in a **Dev Account (111111111111)** to safely deploy resources to a **Prod Account (222222222222)** without static API keys:

```json
// Trust Policy inside Prod Account Role: arn:aws:iam::222222222222:role/DeployerRole
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::111111111111:root"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "sts:ExternalId": "SecretEnterpriseToken2026"
        }
      }
    }
  ]
}
```

---

## 5. Compute Deep Dive: EC2, Auto Scaling & Load Balancing

### EC2 Instance Types & Pricing Comparison

| Family | Generation | Processor Architecture | Best Enterprise Use Case |
|:---|:---|:---|:---|
| **C7g / C6g** | Compute Optimized | AWS Graviton3 / Graviton2 (ARM64) | High-performance computing, video encoding, batch jobs (40% better price/perf) |
| **M7i / M6i** | General Purpose | Intel Xeon Scalable (x86_64) | Web servers, container nodes, microservice fleets, small databases |
| **R7i / R7g** | Memory Optimized | Intel / Graviton ARM | Redis, PostgreSQL, MySQL, Apache Spark, In-memory databases |
| **I4i / I3en** | Storage Optimized | High-IOPS NVMe SSDs | Cassandra, Elasticsearch / OpenSearch, NoSQL, Kafka clusters |

### Elastic Load Balancers: ALB vs NLB vs GLB

| Feature | Application Load Balancer (ALB) | Network Load Balancer (NLB) | Gateway Load Balancer (GLB) |
|:---|:---|:---|:---|
| **OSI Layer** | **Layer 7** (HTTP, HTTPS, HTTP/2, gRPC) | **Layer 4** (TCP, UDP, TLS) | **Layer 3/4** (GENEVE encapsulation) |
| **Routing Logic** | Path-based, Host-header, HTTP headers, Query strings | IP address and TCP/UDP port | Third-party virtual appliances |
| **Throughput & Latency**| Millions of requests; ~10-15ms latency | Millions of requests/sec; **Ultra-low sub-millisecond latency** | High-throughput firewall traffic |
| **Static IP Support** | Dynamic DNS only (changes IPs automatically) | **Elastic Static IPs** per Availability Zone | Dynamic appliance endpoints |
| **Security Features** | Direct integration with AWS WAF | Client IP preservation, TLS termination | Centralized IDS/IPS traffic inspection |

---

## 6. Storage Hierarchy: S3, EBS, and EFS Deep Dive

### Amazon S3 Storage Class Lifecycle Matrix

```mermaid
graph LR
    S3Std[S3 Standard<br>Immediate Access] -->|30 Days| S3IA[S3 Standard-IA<br>Infrequent Access]
    S3IA -->|90 Days| Glacier[S3 Glacier Flexible<br>Minutes to Hours]
    Glacier -->|180 Days| DeepArchive[S3 Glacier Deep Archive<br>12-48 Hours / Cheapest]
    DeepArchive -->|365 Days| Expire([Permanently Purged / Expired])
```

### Elastic Block Store (EBS) Performance Tuning

- **`gp3` (General Purpose SSD)**: Delivers 3,000 baseline IOPS and 125 MB/s throughput at \$0.08/GB-month. You can scale IOPS to 16,000 and throughput to 1,000 MB/s without increasing disk capacity.
- **`io2 Block Express`**: Delivers sub-millisecond latency, up to 256,000 IOPS, 4,000 MB/s throughput, and 99.999% durability. Standard for mission-critical Oracle, MS SQL Server, and SAP HANA.

---

## 7. Databases: Amazon Aurora vs Standard RDS vs DynamoDB

### Amazon Aurora Storage Engine Mechanics
Standard RDS MySQL/PostgreSQL replicates data by having the primary database write to EBS, while worker read replicas pull entire page blocks through standard database engines.
**Amazon Aurora decouples Compute from Storage:**
1. Aurora compute instances write **only the redo log stream** across a private 10Gbps AWS network backplane.
2. The distributed Aurora storage fleet replicates logs across **6 storage nodes distributed over 3 Availability Zones**.
3. Storage nodes assemble database pages independently in the background. Aurora achieves **5x MySQL throughput** and near-instantaneous crash recovery without waiting on checkpoints.

---

## 8. 5 Production Terraform AWS Infrastructure Blueprints

### Blueprint 1: Complete Enterprise Multi-AZ VPC with NAT Gateways

```hcl
# ==============================================================================
# File: vpc.tf
# Description: Production 3-tier Multi-AZ VPC Architecture
# ==============================================================================
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "vpc_cidr" { default = "10.0.0.0/16" }
variable "azs" { default = ["us-east-1a", "us-east-1b"] }

resource "aws_vpc" "main" {
  cidr_block           = var.vpc_cidr
  enable_dns_hostnames = true
  enable_dns_support   = true
  tags = { Name = "production-enterprise-vpc" }
}

resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.main.id
  tags = { Name = "prod-igw" }
}

# Public Subnets (ALB & NAT Gateways)
resource "aws_subnet" "public" {
  count                   = length(var.azs)
  vpc_id                  = aws_vpc.main.id
  cidr_block              = cidrsubnet(var.vpc_cidr, 8, count.index + 1)
  availability_zone       = var.azs[count.index]
  map_public_ip_on_launch = true
  tags = { Name = "prod-public-${var.azs[count.index]}" }
}

# Private App Subnets (EKS / EC2)
resource "aws_subnet" "private_app" {
  count             = length(var.azs)
  vpc_id            = aws_vpc.main.id
  cidr_block        = cidrsubnet(var.vpc_cidr, 8, count.index + 10)
  availability_zone = var.azs[count.index]
  tags = { Name = "prod-app-${var.azs[count.index]}" }
}

# Private Database Subnets (Aurora / RDS)
resource "aws_subnet" "private_db" {
  count             = length(var.azs)
  vpc_id            = aws_vpc.main.id
  cidr_block        = cidrsubnet(var.vpc_cidr, 8, count.index + 20)
  availability_zone = var.azs[count.index]
  tags = { Name = "prod-db-${var.azs[count.index]}" }
}

# Elastic IPs & NAT Gateways (One per AZ for High Availability)
resource "aws_eip" "nat" {
  count  = length(var.azs)
  domain = "vpc"
}

resource "aws_nat_gateway" "nat" {
  count         = length(var.azs)
  allocation_id = aws_eip.nat[count.index].id
  subnet_id     = aws_subnet.public[count.index].id
  tags = { Name = "prod-nat-${var.azs[count.index]}" }
}

# Public Route Table
resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id
  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }
}

resource "aws_route_table_association" "public" {
  count          = length(var.azs)
  subnet_id      = aws_subnet.public[count.index].id
  route_table_id = aws_route_table.public.id
}

# Private App Route Tables (Routes 0.0.0.0/0 to AZ-specific NAT Gateway)
resource "aws_route_table" "private_app" {
  count  = length(var.azs)
  vpc_id = aws_vpc.main.id
  route {
    cidr_block     = "0.0.0.0/0"
    nat_gateway_id = aws_nat_gateway.nat[count.index].id
  }
}

resource "aws_route_table_association" "private_app" {
  count          = length(var.azs)
  subnet_id      = aws_subnet.private_app[count.index].id
  route_table_id = aws_route_table.private_app[count.index].id
}

# Free S3 Gateway Endpoint to bypass NAT Gateway data processing fees
resource "aws_vpc_endpoint" "s3" {
  vpc_id            = aws_vpc.main.id
  service_name      = "com.amazonaws.us-east-1.s3"
  vpc_endpoint_type = "Gateway"
  route_table_ids   = concat([aws_route_table.public.id], aws_route_table.private_app[*].id)
}
```

---

### Blueprint 2: Production S3 Vault with KMS Encryption, Object Lock & Versioning

```hcl
resource "aws_kms_key" "s3_vault" {
  description             = "KMS Key for Production S3 Bucket Encryption"
  deletion_window_in_days = 30
  enable_key_rotation     = true
}

resource "aws_s3_bucket" "vault" {
  bucket        = "enterprise-production-secure-vault-2026"
  force_destroy = false
}

resource "aws_s3_bucket_versioning" "vault" {
  bucket = aws_s3_bucket.vault.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "vault" {
  bucket = aws_s3_bucket.vault.id
  rule {
    apply_server_side_encryption_by_default {
      kms_master_key_id = aws_kms_key.s3_vault.arn
      sse_algorithm     = "aws:kms"
    }
  }
}

# Enforce TLS 1.2+ and Deny Unencrypted Uploads
resource "aws_s3_bucket_policy" "enforce_tls" {
  bucket = aws_s3_bucket.vault.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid       = "DenyInsecureHTTPSTraffic"
        Effect    = "Deny"
        Principal = "*"
        Action    = "s3:*"
        Resource = [
          aws_s3_bucket.vault.arn,
          "${aws_s3_bucket.vault.arn}/*"
        ]
        Condition = {
          Bool = {
            "aws:SecureTransport" = "false"
          }
        }
      }
    ]
  })
}
```

---

## 9. Production Incident Playbooks & Troubleshooting

### Incident 1: 504 Gateway Timeout on Application Load Balancer
- **Symptoms**: Clients receiving HTTP 504. CloudWatch metric `HTTPCode_ELB_504_Count` spikes.
- **Root Cause Analysis**:
  1. ALB established connection to backend EC2/Pod, but backend did not respond within `idle_timeout` (default 60s).
  2. Backend worker thread pool exhausted (e.g. database locks, slow upstream external APIs).
  3. Keepalive timeout mismatch: backend webserver (NGINX/Apache) closed keepalive connection *before* ALB, causing race condition on reused sockets.
- **Remediation**:
  1. Increase backend keepalive timeout so it is **greater** than ALB idle timeout (e.g., NGINX `keepalive_timeout 65;` for ALB timeout of 60s).
  2. Check backend CPU/RAM saturation and database connection pool queues.

### Incident 2: NAT Gateway Port Allocation Exhaustion (Connection Failures)
- **Symptoms**: Microservices fail to reach external APIs; timeout errors in application logs; CloudWatch metric `ErrorPortAllocation` > 0.
- **Root Cause**: A single NAT Gateway supports 55,000 concurrent connections per destination IP. High-frequency microservices without HTTP connection reuse exhaust source ports.
- **Remediation**:
  1. Enable HTTP connection pooling in applications (e.g. `requests.Session()` in Python).
  2. Attach secondary Elastic IPs to the NAT Gateway (supports up to 8 IP addresses, scaling to 440,000 concurrent sockets).
  3. Deploy VPC Interface Endpoints for target AWS APIs.

---

## 10. 15 Senior AWS Cloud Architect & DevOps Interview Questions

#### Q1: What is the architectural difference between Amazon RDS Multi-AZ and Read Replicas?
- **Multi-AZ**: Designed for **High Availability and Disaster Recovery**. Uses synchronous physical block-level replication to a standby instance in a different AZ. The standby instance cannot serve client traffic. During an outage, AWS performs an automated DNS failover (typically 60-120s) with zero data loss ($RPO=0$).
- **Read Replicas**: Designed for **Read Scalability**. Uses asynchronous replication. Replicas actively serve read-only queries, can span multiple AWS regions, and can be manually promoted to independent databases during a regional disaster.

#### Q2: How does AWS IAM evaluate conflicting policies on an incoming API request?
The evaluation follows a strict deterministic pipeline:
1. Starts with a default **Deny**.
2. Checks for an **Explicit Deny** in any applicable policy (SCP, Identity Policy, Resource Policy, Permissions Boundary). If found, request is immediately rejected.
3. Checks AWS Organizations **Service Control Policies (SCPs)**. If the action is not allowed by SCP, denied.
4. Checks **Permissions Boundary** (if attached to the identity).
5. Checks for an **Explicit Allow** in Identity-based or Resource-based policies.
6. If an explicit allow exists and no deny applies, access is **Granted**. Otherwise, the default deny applies.

#### Q3: What is the difference between an AWS Application Load Balancer and a Network Load Balancer?
- **ALB (Layer 7)**: Inspects HTTP/HTTPS headers, cookies, URL paths, and query strings. Modifies traffic (redirects, header injection, authentication via Cognito/OIDC). Latency is ~10-15ms. Operates with dynamic IP addresses.
- **NLB (Layer 4)**: Operates at the transport layer (TCP/UDP). Does not inspect application payloads. Capable of handling tens of millions of requests per second with ultra-low sub-millisecond latency. Supports assigning static Elastic IPs per AZ. Preserves source IP without `X-Forwarded-For`.

#### Q4: How do you migrate an existing running EC2 instance to a different VPC or Availability Zone?
1. Stop the instance to ensure filesystem consistency (or take a consistent snapshot).
2. Create an Amazon Machine Image (AMI) from the EC2 instance.
3. Launch a new instance from that AMI, specifying the target VPC, target Subnet/AZ, and appropriate Security Groups.
4. Reassign Elastic IP or update Route 53 DNS records to point to the new instance.

#### Q5: What is the difference between Security Groups and Network ACLs (NACLs)?
- **Security Groups**: Stateful (outbound return traffic is allowed automatically). Attached to Elastic Network Interfaces (ENIs). Evaluates all rules before making a decision. Supports Allow rules only.
- **NACLs**: Stateless (return traffic must be explicitly permitted by inbound/outbound rules). Attached to Subnet boundaries. Evaluates rules in numerical order (first match wins). Supports both Allow and Deny rules.

#### Q6: How does AWS KMS Envelope Encryption work?
AWS KMS does not encrypt large files directly. Instead:
1. Application requests a **Data Encryption Key (DEK)** from KMS by providing the KMS Customer Master Key (CMK) ARN.
2. KMS generates the DEK and returns two copies: a **Plaintext DEK** and an **Encrypted DEK** (encrypted under the CMK).
3. The application uses the Plaintext DEK in RAM to encrypt the large dataset (using AES-GCM).
4. The application immediately destroys the Plaintext DEK from RAM.
5. The application stores the Encrypted DEK alongside the encrypted ciphertext.
To decrypt, the application sends the Encrypted DEK back to KMS, which decrypts it and returns the Plaintext DEK to decrypt the data.

#### Q7: What are S3 Object Lock and WORM compliance?
WORM stands for **Write Once, Read Many**. S3 Object Lock prevents objects from being deleted or overwritten for a fixed retention period or indefinitely:
- **Governance Mode**: Users with specific IAM permissions (`s3:BypassGovernanceRetention`) can alter retention settings or delete the object.
- **Compliance Mode**: **No one**—not even the AWS Account Root User—can delete or overwrite the object or reduce the retention period until the duration expires. Enforced for SEC Rule 17a-4 compliance.

#### Q8: What is AWS Global Accelerator and how does it differ from CloudFront?
- **CloudFront**: A Content Delivery Network (CDN) that caches HTTP/HTTPS content at 450+ Edge Locations globally.
- **Global Accelerator**: Uses AWS anycast IP addresses to ingest TCP/UDP traffic at edge locations and route it over the private, congestion-free AWS global fiber network directly to regional ALBs, NLBs, or EC2 instances. It does NOT cache HTTP content; it accelerates non-HTTP/HTTP dynamic traffic with static IP addresses and fast failover.

#### Q9: How do you protect against catastrophic data loss in Amazon S3 caused by accidental bucket deletion or ransomware?
1. Enable **S3 Versioning**.
2. Enable **MFA Delete** (requires hardware MFA token to delete object versions).
3. Enable **S3 Object Lock** in Compliance Mode.
4. Configure **Cross-Region Replication (CRR)** with **Ownership Overwrite** to a separate AWS account with separate IAM credentials.
5. Apply S3 Bucket Policy with explicit Deny on `s3:DeleteBucket` and `s3:DeleteObject*`.

#### Q10: When would you choose Amazon DynamoDB over Amazon Aurora PostgreSQL?
- **DynamoDB**: Massive scale (>100,000 TPS), predictable single-digit millisecond latency at any scale, schemaless key-value / document access patterns, zero maintenance serverless architecture, automatic horizontal sharding.
- **Aurora PostgreSQL**: Complex relational joins, multi-table ACID transactions across entities, full-text search, analytical aggregations, geospatial querying with PostGIS, vector search with `pgvector`.

#### Q11: What is AWS PrivateLink and how does it solve cross-VPC communication challenges?
AWS PrivateLink provides private, secure connectivity between VPCs, AWS services, and on-premises networks over the AWS private network backbone without exposing traffic to the public Internet. It eliminates the need for Internet Gateways, NAT Gateways, public IPs, or complex CIDR routing management (avoids overlapping IP CIDR conflicts).

#### Q12: How do you achieve zero-downtime rolling deployments on EC2 Auto Scaling Groups?
Use AWS Auto Scaling **Instance Refresh**:
1. Update the Launch Template with the new AMI or user-data script.
2. Trigger `StartInstanceRefresh` with parameters:
   - `MinHealthyPercentage`: 100% (ensures full cluster capacity remains operational during rollout).
   - `InstanceWarmup`: Time needed for app healthchecks to pass before terminating older instances.
3. Auto Scaling launches new instances, attaches them to the ALB target group, waits for healthy checks, and terminates old instances sequentially.

#### Q13: What is the purpose of AWS Systems Manager (SSM) Session Manager?
Session Manager allows engineers to access Linux and Windows EC2 instances via a secure browser shell or CLI without opening inbound SSH port 22, without maintaining bastion hosts, and without managing static SSH keys. All sessions and shell commands are authenticated via IAM and logged immutably to CloudWatch and S3.

#### Q14: Explain the difference between Route 53 Latency Routing, Geolocation Routing, and Geoproximity Routing.
- **Latency Routing**: Directs users to the AWS Region that provides the lowest network latency for that specific client.
- **Geolocation Routing**: Directs users based on the geographic location of the DNS query origin (e.g., European clients to Frankfurt, Asian clients to Tokyo).
- **Geoproximity Routing**: Routes traffic based on geographic location of resources, allowing engineers to expand or shrink the geographic coverage zone using a "bias" value.

#### Q15: How do you prevent split-brain in an Amazon EKS cluster spanning multiple Availability Zones?
EKS control plane runs `etcd` in a 3-node or 5-node distributed cluster across 3 separate Availability Zones. Etcd uses the Raft consensus algorithm, which requires a strict majority quorum ($\lfloor N/2 \rfloor + 1$). If an entire AZ fails, the remaining 2 AZs still hold 2 out of 3 nodes (majority), allowing the control plane to continue operating without split-brain.
