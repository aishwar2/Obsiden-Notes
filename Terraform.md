---
title: "Terraform Infrastructure as Code (IaC) Enterprise Master Guide"
tags:
  - devops
  - terraform
  - iac
  - hcl
  - cloud
  - aws
  - state-management
  - automation
  - sre
date_created: 2026-11-02
status: complete
---

# Terraform Infrastructure as Code (IaC) Enterprise Master Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **Cloud Architecture**: [[AWS]] | [[AWS CLI]]
> - **Configuration & Containers**: [[Ansible]] | [[Docker]] | [[CKA]] | [[kubernetes_hands_on_master_guide]] | [[GIT]] | [[Bash]]

---

## 1. Visual Architecture & Terraform Ecosystem Mind Map

```mermaid
mindmap
  root((Terraform IaC))
    Core Engine & Execution
      Declarative HCL2 Language
      Directed Acyclic Graph DAG
      Provider Plugins Dynamic gRPC Download
      State Reconciler Plan and Apply
    State Management
      terraform.tfstate JSON Schema
      Remote Backends S3 and DynamoDB Locking
      State Inspection list show mv rm
      Zero-Downtime Refactoring moved Blocks
      Resource Import via import Blocks
      Drift Detection plan -refresh-only
    HCL2 Language Primitives
      Input Variables Type Constraints & Validation
      Local Values Reusable Computations
      Output Values Inter-Module Contract
      Meta-arguments count vs for_each
      Dynamic Blocks & Splat Operators
      Lifecycle create_before_destroy prevent_destroy
    Modular Architecture
      Root Module Project Orchestrator
      Child Modules Encapsulation & Reusability
      Public & Private Module Registries
      Terragrunt DRY Multi-Account Architecture
    Enterprise CI/CD & Governance
      GitOps with Atlantis PR Automation
      Security Policy as Code Checkov tfsec OPA
      Cloud Cost Estimation Infracost
```

---

## 2. Terraform Core Engine & Graph Lifecycle Mechanics

Terraform operates by compiling declarative configuration files into a **Directed Acyclic Graph (DAG)** of dependencies.

```mermaid
graph TD
    HCL[*.tf Configuration Files] --> Parser[HCL2 Lexer & AST Parser]
    StateFile[(Remote State: tfstate)] --> Parser
    
    Parser --> Graph[DAG Dependency Graph Builder]
    
    subgraph DAG_Engine ["Execution Engine"]
        Graph -->|Topological Sort| Nodes[Independent Resource Nodes]
        Nodes -->|Parallel gRPC calls default -parallelism=10| Providers[Cloud Provider Plugins: AWS / Azure]
    end

    Providers -->|Query Cloud APIs| LiveInfra[(Live Cloud Resources)]
    LiveInfra --> Diff[Plan Engine: Desired State vs Actual State]
    Diff --> Execution[Apply Engine: Creates / Updates / Destroys]
```

### The State Locking Lifecycle (AWS S3 + DynamoDB)
To prevent two engineers or CI/CD pipelines from corrupting the state simultaneously:
1. Terraform calculates the MD5 checksum of the target configuration.
2. Terraform issues a `PutItem` request to the **DynamoDB Lock Table** with a unique Lock ID.
3. If another process holds the lock, DynamoDB rejects the operation and Terraform aborts with an error:
   ```text
   Error: Error acquiring the state lock: ConditionalCheckFailedException
   Lock Info: ID: xxxxx-xxxx, Who: alice@enterprise, Created: 2026-11-03
   ```
4. Terraform downloads the latest state from S3, executes the plan/apply, updates S3, and deletes the DynamoDB lock row.

---

## 3. Remote Backend Configuration: S3 + DynamoDB Locking

```hcl
# backend.tf
terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  backend "s3" {
    bucket         = "enterprise-tfstate-production-us-east-1"
    key            = "networking/vpc/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-state-locks"
    encrypt        = true # Enforces server-side AES256 / KMS encryption
  }
}
```

---

## 4. HCL2 Advanced Primitives & Language Constructs

### 1. `for_each` vs `count` (Why `count` Causes Outages)
- **`count`**: References resources by an integer index (`aws_subnet.public[0]`, `aws_subnet.public[1]`). If an item is deleted from the middle of a list, Terraform shifts all subsequent indices down by 1, causing it to **destroy and recreate completely unrelated production resources!**
- **`for_each`**: References resources by a stable map key or set string (`aws_subnet.public["us-east-1a"]`). Deleting one key only deletes that specific resource without affecting others.

```hcl
# ✅ RECOMMENDED: Using for_each with Maps
variable "subnets" {
  type = map(object({
    cidr = string
    az   = string
  }))
  default = {
    "public-1"  = { cidr = "10.0.1.0/24", az = "us-east-1a" }
    "public-2"  = { cidr = "10.0.2.0/24", az = "us-east-1b" }
    "private-1" = { cidr = "10.0.10.0/24", az = "us-east-1a" }
  }
}

resource "aws_subnet" "managed" {
  for_each          = var.subnets
  vpc_id            = aws_vpc.main.id
  cidr_block        = each.value.cidr
  availability_zone = each.value.az
  tags = {
    Name = each.key
  }
}
```

### 2. Dynamic Blocks
Eliminates repetitive configuration blocks (e.g. security group rules):

```hcl
variable "ingress_rules" {
  type = list(object({
    port        = number
    description = string
    cidr_blocks = list(string)
  }))
  default = [
    { port = 80,   description = "HTTP Public",   cidr_blocks = ["0.0.0.0/0"] },
    { port = 443,  description = "HTTPS Public",  cidr_blocks = ["0.0.0.0/0"] },
    { port = 8080, description = "Internal Web", cidr_blocks = ["10.0.0.0/8"] }
  ]
}

resource "aws_security_group" "alb" {
  name        = "alb-security-group"
  vpc_id      = aws_vpc.main.id

  dynamic "ingress" {
    for_each = var.ingress_rules
    content {
      description = ingress.value.description
      from_port   = ingress.value.port
      to_port     = ingress.value.port
      protocol    = "tcp"
      cidr_blocks = ingress.value.cidr_blocks
    }
  }
}
```

### 3. Resource Lifecycle Blocks

```hcl
resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.medium"

  lifecycle {
    # 1. Launches replacement server BEFORE destroying existing one (Zero Downtime)
    create_before_destroy = true

    # 2. Hard block against accidental destruction (e.g. Production RDS, S3 Buckets)
    prevent_destroy = false

    # 3. Ignores changes made by external systems (e.g. Auto Scaling changing desired_capacity)
    ignore_changes = [
      tags["LastUpdated"],
      ami
    ]
  }
}
```

### 4. Input Variable Type Constraints & Validation

```hcl
variable "environment" {
  type        = string
  description = "Deployment target environment name"
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "The environment variable must be one of: dev, staging, prod."
  }
}

variable "cidr_block" {
  type = string
  validation {
    condition     = can(cidrnetmask(var.cidr_block))
    error_message = "Must be a valid IPv4 CIDR range (e.g. 10.0.0.0/16)."
  }
}
```

---

## 5. Zero-Downtime Refactoring & State Operations

### 1. Refactoring Code with `moved` Blocks (Terraform 1.1+)
When reorganizing files or moving resources into child modules, Terraform would historically treat this as destroying the old resource and creating a new one. The `moved` block instructs Terraform to update the state pointer without touching live cloud infrastructure:

```hcl
# Refactoring monolithic resource into a child module
moved {
  from = aws_security_group.web
  to   = module.security.aws_security_group.web
}
```

### 2. Declarative Import with `import` Blocks (Terraform 1.5+)
Instead of manual, non-auditable `terraform import` CLI commands:

```hcl
import {
  to = aws_s3_bucket.legacy_data
  id = "my-legacy-unmanaged-bucket-name"
}

resource "aws_s3_bucket" "legacy_data" {
  bucket = "my-legacy-unmanaged-bucket-name"
}
```

### 3. Essential State CLI Commands

```bash
# List all resources tracked in the remote state
terraform state list

# Show detailed attributes of a specific resource
terraform state show aws_instance.web

# Rename/move resource in state manually
terraform state mv aws_instance.old_name aws_instance.new_name

# Remove resource from state (stops managing it WITHOUT deleting from AWS)
terraform state rm aws_s3_bucket.legacy

# Force-unlock a hung state lock (Use with extreme caution!)
terraform force-unlock <LOCK-ID>

# Refresh state against live infrastructure without applying changes
terraform plan -refresh-only
```

---

## 6. Directory Structure: Workspaces vs Multi-Account Folders

### Why Workspaces Fail for Multi-Environment Production
Terraform workspaces (`terraform workspace new prod`) only isolate the state file inside the same backend. They share the exact same backend credentials, same provider configuration, and same AWS account. A typo can destroy production while intending to target dev.

### The Enterprise Standard: Directory-Isolated Environments

```text
infrastructure/
├── modules/
│   ├── vpc/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   └── versions.tf
│   ├── eks/
│   └── rds/
└── environments/
    ├── dev/
    │   ├── backend.tf       # Points to dev S3 bucket
    │   ├── main.tf          # Instantiates modules with dev sizing
    │   └── terraform.tfvars
    ├── staging/
    │   ├── backend.tf
    │   ├── main.tf
    │   └── terraform.tfvars
    └── prod/
        ├── backend.tf       # Points to prod S3 bucket (isolated AWS Account)
        ├── main.tf          # Multi-AZ high-availability sizing
        └── terraform.tfvars
```

---

## 7. 4 Production Terraform Module Blueprints

### Blueprint 1: Production AWS Remote State Backend Bootstrap

```hcl
# Run once to provision the S3 Bucket and DynamoDB Lock table for other projects
provider "aws" { region = "us-east-1" }

resource "aws_kms_key" "tfstate_key" {
  description             = "KMS Key for Terraform State Encryption"
  deletion_window_in_days = 30
  enable_key_rotation     = true
}

resource "aws_s3_bucket" "tfstate" {
  bucket        = "enterprise-tfstate-production-vault"
  force_destroy = false
}

resource "aws_s3_bucket_versioning" "tfstate" {
  bucket = aws_s3_bucket.tfstate.id
  versioning_configuration { status = "Enabled" }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "tfstate" {
  bucket = aws_s3_bucket.tfstate.id
  rule {
    apply_server_side_encryption_by_default {
      kms_master_key_id = aws_kms_key.tfstate_key.arn
      sse_algorithm     = "aws:kms"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "tfstate" {
  bucket                  = aws_s3_bucket.tfstate.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_dynamodb_table" "tfstate_locks" {
  name         = "terraform-state-locks"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "LockID"

  attribute {
    name = "LockID"
    type = "S"
  }
}
```

---

### Blueprint 2: Reusable AWS VPC Subnet Module with EKS Tagging

```hcl
# modules/vpc/main.tf
variable "vpc_cidr" { type = string }
variable "cluster_name" { type = string }

resource "aws_vpc" "this" {
  cidr_block           = var.vpc_cidr
  enable_dns_hostnames = true
  enable_dns_support   = true
  tags = {
    Name                                        = "${var.cluster_name}-vpc"
    "kubernetes.io/cluster/${var.cluster_name}" = "shared"
  }
}

data "aws_availability_zones" "available" { state = "available" }

resource "aws_subnet" "public" {
  count                   = 2
  vpc_id                  = aws_vpc.this.id
  cidr_block              = cidrsubnet(var.vpc_cidr, 8, count.index)
  availability_zone       = data.aws_availability_zones.available.names[count.index]
  map_public_ip_on_launch = true
  tags = {
    Name                                        = "public-${data.aws_availability_zones.available.names[count.index]}"
    "kubernetes.io/role/elb"                    = "1" # Required by AWS Load Balancer Controller for Public ALBs
    "kubernetes.io/cluster/${var.cluster_name}" = "shared"
  }
}

resource "aws_subnet" "private" {
  count             = 2
  vpc_id            = aws_vpc.this.id
  cidr_block        = cidrsubnet(var.vpc_cidr, 8, count.index + 10)
  availability_zone = data.aws_availability_zones.available.names[count.index]
  tags = {
    Name                                        = "private-${data.aws_availability_zones.available.names[count.index]}"
    "kubernetes.io/role/internal-elb"           = "1" # Required for Internal Load Balancers
    "kubernetes.io/cluster/${var.cluster_name}" = "shared"
  }
}

output "vpc_id" { value = aws_vpc.this.id }
output "private_subnets" { value = aws_subnet.private[*].id }
output "public_subnets" { value = aws_subnet.public[*].id }
```

---

### Blueprint 3: Auto Scaling Launch Template with IMDSv2 Hardening

```hcl
resource "aws_launch_template" "microservice" {
  name_prefix   = "microservice-template-"
  image_id      = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.medium"

  # Enforce IMDSv2 (Blocks SSRF AWS metadata credential exfiltration attacks!)
  metadata_options {
    http_endpoint               = "enabled"
    http_tokens                 = "required" # Disables insecure IMDSv1
    http_put_response_hop_limit = 1
  }

  monitoring {
    enabled = true # Detailed 1-minute CloudWatch metrics
  }

  vpc_security_group_ids = [aws_security_group.app.id]

  user_data = base64encode(<<-EOF
              #!/bin/bash
              echo "Bootstrapping instance..."
              systemctl start docker
              EOF
  )

  lifecycle {
    create_before_destroy = true
  }
}
```

---

## 8. GitOps Automation Pipeline with GitHub Actions & Infracost

```yaml
# .github/workflows/terraform.yml
name: "Terraform GitOps Engine"

on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

jobs:
  terraform:
    name: "Terraform Pipeline"
    runs-on: ubuntu-latest
    permissions:
      id-token: write # For AWS OIDC authentication (Zero static keys!)
      contents: read
      pull-requests: write

    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Configure AWS Credentials via OIDC
        uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: arn:aws:iam::111111111111:role/GitHubActionsTerraformRole
          aws-region: us-east-1

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
        with:
          terraform_version: 1.7.0

      - name: Terraform Format Check
        run: terraform fmt -check -recursive

      - name: Terraform Init
        run: terraform init

      - name: Terraform Validate
        run: terraform validate

      - name: Security Scan (tfsec / Trivy)
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: 'config'
          exit-code: '1'
          severity: 'CRITICAL,HIGH'

      - name: Terraform Plan
        id: plan
        if: github.event_name == 'pull_request'
        run: terraform plan -no-color -out=tfplan

      - name: Terraform Apply
        if: github.ref == 'refs/heads/main' && github.event_name == 'push'
        run: terraform apply -auto-approve
```

---

## 9. 15 Senior DevOps Terraform Interview Questions & Deep Answers

#### Q1: What is Terraform State and why can't we inspect live cloud resources on every run instead of keeping a state file?
1. **Performance**: In an enterprise infrastructure with 2,000 resources, querying the AWS API for every single resource before every action would hit severe API rate limits (`ThrottlingException`) and take 45+ minutes per plan.
2. **Metadata Mapping**: Cloud providers do not track Terraform-specific dependencies, resource ordering, or track which configuration created which cloud ID.
3. **Tracking Intentional Deletions**: If you delete a resource from your `.tf` file, Terraform needs the state file to know that the resource *used to exist* and must be destroyed via the cloud API.

#### Q2: What is the exact difference between `terraform plan` and `terraform apply`?
- `terraform plan`: Performs a read-only dry run. It queries cloud APIs to refresh state, compares actual cloud state with desired `.tf` configurations, builds the execution DAG, and outputs an execution plan showing what will be created (`+`), modified (`~`), or destroyed (`-`).
- `terraform apply`: Executes the compiled DAG plan against the cloud APIs, streams creation progress, and writes updated resource attributes back to the remote state file.

#### Q3: Why is `for_each` preferred over `count` when provisioning cloud resources?
`count` assigns resources array indices (`[0]`, `[1]`, `[2]`). If an item in index `0` is removed, the remaining resources shift down in the index hierarchy. Terraform sees index `0` modified to look like old index `1`, causing it to destroy and recreate the other resources in place. `for_each` maps resources to unique string keys, ensuring modifications are localized strictly to the changed key.

#### Q4: How do you handle secrets (passwords, tokens, database credentials) securely in Terraform?
1. Mark input variables as `sensitive = true` (masks values in CLI output and logs).
2. Store secrets in **AWS Secrets Manager** or **HashiCorp Vault**, and query them using data sources.
3. **Important SRE Reality**: Marking a variable sensitive does NOT hide it from `terraform.tfstate`—the state file contains plaintext secrets. Therefore, remote state S3 buckets must be encrypted with KMS, access must be strictly restricted via IAM, and state files must never be committed to Git.

#### Q5: How do you recover from a corrupted or locked Terraform state?
1. **State Lock**: Verify no active CI/CD pipeline or engineer is running apply. Retrieve the Lock ID from the error message and run:
   ```bash
   terraform force-unlock <LOCK-ID>
   ```
2. **Corrupted State**: Pull previous state versions from S3 bucket versioning (`aws s3api list-object-versions`), verify integrity, and push back using `terraform state push`.

#### Q6: What is the difference between Terraform Modules and Terragrunt?
- **Terraform Modules**: HCL code packaging reusable sets of resources with inputs and outputs.
- **Terragrunt**: A thin wrapper that sits on top of Terraform. It solves DRY (Don't Repeat Yourself) challenges across dozens of AWS accounts and environments by automatically managing remote backend configurations and passing outputs between decoupled state files without code duplication.

#### Q7: What are `provisioner` blocks (e.g. `local-exec`, `remote-exec`) and why are they considered an anti-pattern?
Provisioners run arbitrary shell commands on resource creation. They are an anti-pattern because:
- They break declarative idempotency (Terraform cannot model what a bash script does).
- They don't run on plan, making drift detection impossible.
- If a provisioner fails, Terraform marks the entire resource as "tainted".
- **Best Practice**: Use `cloud-init` / EC2 user-data, Packer for baking AMIs, or Ansible for configuration management.

#### Q8: How does Terraform handle circular dependencies and how do you resolve them?
If Resource A depends on Resource B, and Resource B depends on Resource A, Terraform cannot construct the DAG and throws a `Cycle` error.
- **Resolution**: Break the cycle by decoupling the mutually dependent attribute into a separate standalone resource (e.g., instead of defining Security Group rules inside `aws_security_group`, use standalone `aws_security_group_rule` resources).

#### Q9: What does `terraform taint` do? How is it handled in modern Terraform?
`terraform taint` marks a specific resource in the state as damaged, forcing it to be destroyed and recreated on the next `apply`.
In modern Terraform (1.0+), `taint` is deprecated in favor of the CLI flag:
```bash
terraform apply -replace="aws_instance.web"
```

#### Q10: What is the purpose of `terraform validate` vs `terraform fmt`?
- `terraform fmt`: Rewrites configuration files to follow canonical HCL style guidelines and indentation.
- `terraform validate`: Verifies syntax and internal consistency of configurations without querying remote APIs or checking state (verifies correct attribute names, valid type assignments).

#### Q11: How do you manage infrastructure drift in production?
Infrastructure drift occurs when resources are altered out-of-band via AWS Console or CLI.
1. Run scheduled daily CI/CD drift detection: `terraform plan -detailed-exitcode`.
   - Exit code `0`: No changes (in sync).
   - Exit code `2`: Drift detected! Triggers Slack/PagerDuty notification.
2. Reconcile by running `terraform apply` to overwrite out-of-band changes with the declarative code.

#### Q12: What is the difference between `data` sources and `resource` blocks?
- `resource`: Declares an infrastructure object that Terraform will **create, manage, and destroy** through its lifecycle.
- `data`: Performs a **read-only query** to fetch metadata about existing infrastructure created outside the current Terraform workspace (e.g. fetching the latest Amazon Linux AMI ID or existing VPC ID).

#### Q13: How do you achieve blue/green or zero-downtime database cutovers using Terraform?
1. Provision the Green database instance in parallel using Terraform.
2. Setup database streaming replication from Blue to Green.
3. Update Route 53 DNS record or application connection strings to point to Green.
4. Once verified, run `terraform apply` to decommission the Blue instance.

#### Q14: What is the `prevent_destroy` lifecycle rule? Does it protect against deleting the entire `.tf` configuration file?
`prevent_destroy = true` causes Terraform to throw an immediate error during `plan` if an execution would destroy the resource.
**Caution**: It protects against accidental destruction during refactoring or updates, but if an engineer completely deletes the `resource` block from the `.tf` file, Terraform will still plan to destroy it unless the resource is manually removed from state via `terraform state rm`.

#### Q15: How does the Terraform DAG engine determine parallel resource provisioning?
Terraform walks the dependency graph starting at root leaf nodes that have zero dependencies. Any resources that do not depend on one another are provisioned concurrently (up to `-parallelism=10` concurrent threads by default). Resources with explicit `depends_on` or implicit attribute references (e.g. `subnet_id = aws_subnet.public.id`) wait until the parent node finishes creation.
