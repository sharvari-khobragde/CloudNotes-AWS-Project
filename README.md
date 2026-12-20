# CloudNotes-AWS-Project
Scalable and Secure Online Notes Application using AWS


# CloudNotes ☁️

### Scalable and Secure Online Notes Application Using AWS

CloudNotes is a cloud-based online notes application designed using Amazon Web Services (AWS). It provides scalable application hosting, secure data storage, file uploads, and automatic email notifications.

## 🌐 Custom Domain
https://sharvari.cloud

## 🏗️ AWS Architecture

![CloudNotes Architecture](Architecture/cloudnotes-architecture.png)

## 🚀 AWS Services Used

- Amazon VPC - Network isolation
- Amazon EC2 - Application hosting
- Application Load Balancer - Traffic distribution
- Auto Scaling - Automatic scaling
- Amazon RDS (MySQL) - Notes database
- Amazon S3 - File storage
- AWS Lambda - File processing
- Amazon DynamoDB - Application logs
- Amazon SNS - Email notifications
- Amazon CloudFront - Content delivery
- Amazon Route 53 - Domain management
- AWS Certificate Manager - HTTPS/SSL certificates
- AWS IAM - Access management
- Amazon CloudWatch - Monitoring

## ⚙️ Application Workflow

1. Users access CloudNotes through the custom domain.
2. Route 53 manages domain resolution.
3. HTTPS secures communication using ACM certificates.
4. ALB distributes traffic between EC2 instances.
5. EC2 connects to the MySQL RDS database.
6. Uploaded files are stored in Amazon S3.
7. Lambda processes S3 upload events.
8. DynamoDB stores upload logs.
9. SNS sends email notifications.
10. CloudFront delivers uploaded images.

## 🔐 Security Features

- HTTPS using AWS Certificate Manager
- IAM-based access control
- Private subnets for application and database resources
- S3 server-side encryption
- Secure database access

## 📈 Scalability

- Application Load Balancer
- EC2 Auto Scaling Group
- CloudWatch monitoring

## 🎯 Learning Outcomes

- AWS cloud architecture
- Networking and VPC configuration
- Cloud storage and databases
- Serverless computing
- Domain and SSL configuration
- Application scalability and security

## 👨‍💻 Project
CloudNotes - AWS Cloud Computing Project

## 📌 Note
This repository contains project documentation,
architecture and implementation resources.
