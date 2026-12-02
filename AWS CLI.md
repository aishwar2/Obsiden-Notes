# AWS CLI (Command Line Interface) Cheat Sheet
> [!info]
> **AWS CLI** is a unified tool to manage your AWS services. With just one tool to download and configure, you can control multiple AWS services from the command line and automate them through scripts.

---

## 🗺️ Table of Contents
* [EC2 Volumes & Snapshots](#ec2-volumes--snapshots)
* [Amazon Machine Images (AMIs)](#amazon-machine-images-amis)
* [AWS Lambda](#aws-lambda)
* [IAM (Identity & Access Management)](#iam-identity--access-management)
* [S3 & S3API Storage](#s3--s3api-storage)
* [VPC, Subnets & Routing](#vpc-subnets--routing)
* [CloudFront Distributions](#cloudfront-distributions)
* RDS (Relational Database Service)

---

## EC2 Volumes & Snapshots

### 1. Describing Volumes
* **Describe all volumes:**
  ```bash
  aws ec2 describe-volumes
  ```
* **Filter by volume status:**
  ```bash
  aws ec2 describe-volumes --filters Name=status,Values=creating|available|in-use|deleting|deleted|error
  ```
* **Filter by attachment status:**
  ```bash
  aws ec2 describe-volumes --filters Name=attachment.status,Values=attaching|attached|detaching|detached
  ```
* **Filter using a specific AWS User Profile:**
  ```bash
  aws ec2 describe-volumes --filters Name=status,Values=in-use --profile <your_profile_name>
  ```
* **Describe volumes filtered by tag name:**
  ```bash
  aws ec2 describe-volumes --filters Name="tag:Name",Values="some_values" --profile <your_profile_name>
  ```

### 2. Listing Available Volumes
* **List available volume IDs (useful for scripts):**
  ```bash
  aws ec2 describe-volumes --filters Name=status,Values=available | grep VolumeId | awk '{print $2}' | tr '\n|,|"' ' '
  ```

### 3. Deleting Volumes
* **Delete a specific volume:**
  ```bash
  aws ec2 delete-volume --region <region> --volume-id <volume_id>
  ```
* **Delete all unused (available) volumes automatically:**
  > [!WARNING]
  > **Think before you run!** The following loops will delete ALL volumes with an "available" status in the specified region.
  ```bash
  for x in $(aws ec2 describe-volumes --filters Name=status,Values=available | grep VolumeId | awk '{print $2}' | tr ',|"' ' '); do 
    aws ec2 delete-volume --region <region> --volume-id $x; 
  done
  ```
* **Delete unused volumes using a specific profile:**
  ```bash
  for x in $(aws ec2 describe-volumes --filters Name=status,Values=available --profile <your_profile_name> | grep VolumeId | awk '{print $2}' | tr ',|"' ' '); do 
    aws ec2 delete-volume --region <region> --volume-id $x --profile <your_profile_name>; 
  done
  ```

### 4. Creating Snapshots
* **Create snapshot of volume:**
  ```bash
  aws ec2 create-snapshot --volume-id <vol-id>
  ```
* **Create snapshot with dynamic datestamp description:**
  ```bash
  aws ec2 create-snapshot --volume-id <vol-id> --description "snapshot-$(date +'%Y-%m-%d_%H-%M-%S')"
  ```

---

## Amazon Machine Images (AMIs)

### 1. Creating Images from Instances
* **Create AMI from EC2 instance:**
  ```bash
  aws ec2 create-image --instance-id <instance_id> --name "image-$(date +'%Y-%m-%d_%H-%M-%S')" --description "image-$(date +'%Y-%m-%d_%H-%M-%S')"
  ```
* **Create AMI without rebooting the instance:**
  ```bash
  aws ec2 create-image --instance-id <instance_id> --name "image-$(date +'%Y-%m-%d_%H-%M-%S')" --description "image-$(date +'%Y-%m-%d_%H-%M-%S')" --no-reboot
  ```

### 2. Querying AMIs
* **List all AMIs:**
  ```bash
  aws ec2 describe-images
  ```
* **Describe specific AMI:**
  ```bash
  aws ec2 describe-images --image-ids <image_id> --profile <profile> --region <region>
  ```
* **List Amazon-owned public AMIs:**
  ```bash
  aws ec2 describe-images --owners amazon
  ```

---

## AWS Lambda

### 1. Function Management
* **List all Lambda functions:**
  ```bash
  aws lambda list-functions
  ```
* **Describe a specific Lambda function:**
  ```bash
  aws lambda get-function --function-name <func_name>
  ```
* **Invoke a Lambda function locally and save output:**
  ```bash
  aws lambda invoke --function-name <func_name> response.json
  ```
* **Update function deployment package (Zip):**
  ```bash
  aws lambda update-function-code --function-name <func_name> --zip-file fileb://function.zip
  ```
* **Publish a version:**
  ```bash
  aws lambda publish-version --function-name <func_name>
  ```
* **Delete a Lambda function:**
  ```bash
  aws lambda delete-function --function-name <func_name>
  ```

### 2. Layers, Aliases, & Tags
* **List Lambda layers:**
  ```bash
  aws lambda list-layers
  ```
* **List aliases of a function:**
  ```bash
  aws lambda list-aliases --function-name <func_name>
  ```
* **Describe a function alias:**
  ```bash
  aws lambda get-alias --function-name <func_name> --name <alias_name>
  ```
* **Create a new function alias:**
  ```bash
  aws lambda create-alias --function-name <func_name> --name <alias_name> --function-version 1 --description "Production alias"
  ```
* **Delete a function alias:**
  ```bash
  aws lambda delete-alias --function-name <func_name> --name <alias_name>
  ```
* **List tags applied to a function resource:**
  ```bash
  aws lambda list-tags --resource <arn_of_lambda_function>
  ```

### 3. Event Triggers (Scheduled Events)
* **Create a CloudWatch Event Rule (cron/rate):**
  ```bash
  aws events put-rule --name my-scheduled-rule --schedule-expression "rate(5 minutes)"
  ```

---

## IAM (Identity & Access Management)

### 1. Querying IAM Resources
* **List users:**
  ```bash
  aws iam list-users
  ```
* **List customer-managed policies:**
  ```bash
  aws iam list-policies
  ```
* **List groups:**
  ```bash
  aws iam list-groups
  ```
* **Get users inside a specific group:**
  ```bash
  aws iam get-group --group-name <group_name>
  ```
* **Describe a policy definition:**
  ```bash
  aws iam get-policy --policy-arn <policy_arn>
  ```

### 2. User Credentials & SSH Keys
* **List access keys for current credentials:**
  ```bash
  aws iam list-access-keys
  ```
* **List access keys for a specific user:**
  ```bash
  aws iam list-access-keys --user-name <username>
  ```
* **List SSH public keys assigned to a user:**
  ```bash
  aws iam list-ssh-public-keys --user-name <username>
  ```

---

## S3 & S3API Storage

### 1. Bucket Operations
* **List all buckets (S3 CLI):**
  ```bash
  aws s3 ls
  ```
* **List only bucket names (S3API query):**
  ```bash
  aws s3api list-buckets --query "Buckets[].Name"
  ```
* **Find the AWS Region of a bucket:**
  ```bash
  aws s3api get-bucket-location --bucket <bucket_name>
  ```
* **Delete a bucket:**
  ```bash
  aws s3 rb s3://<bucket_name> --force
  ```

### 2. Object Management
* **List content of a bucket:**
  ```bash
  aws s3 ls s3://<bucket_name>
  ```
* **Sync local folder with S3 bucket (upload changes only):**
  ```bash
  aws s3 sync ./local-folder s3://<bucket_name>
  ```
* **Copy file to S3:**
  ```bash
  aws s3 cp file.txt s3://<bucket_name>/path/
  ```
* **Copy folder to S3 recursively:**
  ```bash
  aws s3 cp ./folder s3://<bucket_name>/path/ --recursive
  ```
* **Remove file from S3:**
  ```bash
  aws s3 rm s3://<bucket_name>/file.txt
  ```
* **Empty a bucket (remove all content):**
  ```bash
  aws s3 rm s3://<bucket_name> --recursive
  ```

---

## VPC, Subnets & Routing

### 1. Creating VPC & Subnets
* **Create a VPC:**
  ```bash
  aws ec2 create-vpc --cidr-block 10.0.0.0/16
  ```
* **Enable DNS hostnames on a VPC:**
  ```bash
  aws ec2 modify-vpc-attribute --vpc-id <vpc_id> --enable-dns-hostnames "{\"Value\":true}"
  ```
* **Create a subnet inside a VPC:**
  ```bash
  aws ec2 create-subnet --vpc-id <vpc_id> --cidr-block 10.0.1.0/24
  ```
* **Configure subnet to auto-assign public IPs to launched instances:**
  ```bash
  aws ec2 modify-subnet-attribute --subnet-id <subnet_id> --map-public-ip-on-launch
  ```

### 2. Gateways & Routing
* **Create an Internet Gateway (IGW):**
  ```bash
  aws ec2 create-internet-gateway
  ```
* **Attach Internet Gateway to VPC:**
  ```bash
  aws ec2 attach-internet-gateway --internet-gateway-id <igw_id> --vpc-id <vpc_id>
  ```
* **Allocate an Elastic IP for NAT Gateway:**
  ```bash
  aws ec2 allocate-address --domain vpc
  ```
* **Create NAT Gateway:**
  ```bash
  aws ec2 create-nat-gateway --subnet-id <subnet_id> --allocation-id <eip_allocation_id>
  ```
* **Create Route Table:**
  ```bash
  aws ec2 create-route-table --vpc-id <vpc_id>
  ```
* **Add route to Route Table directing external traffic (0.0.0.0/0) to IGW:**
  ```bash
  aws ec2 create-route --route-table-id <route_table_id> --destination-cidr-block 0.0.0.0/0 --gateway-id <igw_id>
  ```

---

## CloudFront Distributions

### 1. CloudFront Operations
* **List distributions:**
  ```bash
  aws cloudfront list-distributions
  ```
* **Invalidate files from distribution cache:**
  ```bash
  aws cloudfront create-invalidation --distribution-id <dist_id> --paths "/*"
  ```
* **Sync local folder with S3 bucket and invalidate CloudFront cache at the same time:**
  ```bash
  aws s3 sync ./dist s3://mybucket && aws cloudfront create-invalidation --distribution-id <dist_id> --paths "/*"
  ```

---

## RDS (Relational Database Service)

### 1. Querying RDS Instances
* **List DB Instances (names only):**
  ```bash
  aws rds describe-db-instances --query "DBInstances[].DBInstanceIdentifier"
  ```
* **List publicly accessible databases:**
  ```bash
  aws rds describe-db-instances --query "DBInstances[?PubliclyAccessible==\`true\`].DBInstanceIdentifier"
  ```
* **List databases with Deletion Protection disabled:**
  ```bash
  aws rds describe-db-instances --query "DBInstances[?DeletionProtection==\`false\`].DBInstanceIdentifier"
  ```
* **Describe automated backups for an instance:**
  ```bash
  aws rds describe-db-instance-automated-backups --db-instance-identifier <db_instance_id>
  ```

### 2. RDS Management
* **Create DB Cluster:**
  ```bash
  aws rds create-db-cluster --db-cluster-identifier <cluster_id> --engine aurora-postgresql
  ```
* **Create DB Instance:**
  ```bash
  aws rds create-db-instance --db-instance-identifier <db_id> --db-instance-class db.t3.micro --engine postgres
  ```
* **Create DB Security Group:**
  ```bash
  aws rds create-db-security-group --db-security-group-name <group_name> --db-security-group-description "My DB group"
  ```
* **Create Read Replica of an existing DB:**
  ```bash
  aws rds create-db-instance-read-replica --db-instance-identifier <replica_id> --source-db-instance-identifier <source_db_id>
  ```
* **Create Custom Endpoint for a DB Cluster:**
  ```bash
  aws rds create-db-cluster-endpoint --db-cluster-identifier <cluster_id> --db-cluster-endpoint-identifier <endpoint_id> --endpoint-type custom
  ```
* **Create Cluster Snapshot:**
  ```bash
  aws rds create-db-cluster-snapshot --db-cluster-identifier <cluster_id> --db-cluster-snapshot-identifier <snapshot_id>
  ```
* **Apply resource Tag to a DB:**
  ```bash
  aws rds add-tags-to-resource --resource-name <db_arn> --tags Key=Environment,Value=Production
  ```
* **Create a CloudWatch Metric Alarm for an RDS instance:**
  ```bash
  aws cloudwatch put-metric-alarm --alarm-name rds-cpu-alarm --metric-name CPUUtilization --namespace AWS/RDS --statistic Average --period 300 --threshold 80 --comparison-operator GreaterThanOrEqualToThreshold --dimensions Name=DBInstanceIdentifier,Value=<db_id> --evaluation-periods 2
  ```
