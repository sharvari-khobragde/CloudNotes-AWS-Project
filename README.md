# ☁️ CodeNotes – Scalable Programming Notes Application Using AWS

CodeNotes is a cloud-based programming notes application developed using Python, Flask, MySQL, and Amazon Web Services (AWS).

The application allows users to create, save, view, search, and upload programming notes and files. It demonstrates how AWS services can be integrated to build a scalable, secure, and highly available cloud-based application.

## 🌐 Live Application

**Custom Domain:** https://www.sharvari.cloud

**File Delivery Domain:** https://files.sharvari.cloud

## 🏗️ AWS Architecture

The application uses AWS services for application hosting, traffic distribution, database management, file storage, content delivery, domain management, and secure communication.

Add your AWS architecture diagram here:

```text
## 🏗️ AWS Architecture
## 🏗️ AWS Architecture
[![CloudNotes AWS Architecture](https://github.com/sharvari-khobragde/CloudNotes-AWS-Project/blob/main/cloudnotes-architecture.png)](https://github.com/sharvari-khobragde/CloudNotes-AWS-Project/blob/main/cloudnotes-architecture.png)
```

## 🚀 AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon VPC | Provides network infrastructure and isolation |
| Amazon EC2 | Hosts the Flask backend and frontend |
| Application Load Balancer (ALB) | Distributes incoming application traffic |
| EC2 Auto Scaling Group | Manages EC2 instances for scalability |
| Amazon RDS (MySQL) | Stores and manages programming notes |
| Amazon S3 | Stores uploaded files |
| Amazon CloudFront | Delivers uploaded files securely |
| Amazon Route 53 | Manages custom domain and DNS routing |
| AWS Certificate Manager (ACM) | Provides SSL/TLS certificates for HTTPS |
| AWS IAM | Manages permissions using IAM roles |

## ⚙️ Application Workflow

1. Users access the CodeNotes application through the custom domain.
2. Amazon Route 53 manages DNS resolution.
3. AWS Certificate Manager provides HTTPS certificate support.
4. Application Load Balancer distributes incoming requests across EC2 instances.
5. EC2 instances host the frontend and Flask backend.
6. Flask communicates with Amazon RDS MySQL to create, retrieve, and manage notes.
7. Users can upload programming files through the dashboard.
8. Uploaded files are stored in a private Amazon S3 bucket.
9. Amazon CloudFront delivers uploaded files through the custom file delivery domain.

## 💻 Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript

**Backend**
- Python
- Flask

**Database**
- MySQL
- Amazon RDS

**Cloud Platform**
- Amazon Web Services (AWS)

## ✨ Application Features

- Create and save programming notes.
- View all saved notes.
- Search programming notes.
- Organize notes by programming language.
- Upload programming files.
- Store uploaded files in Amazon S3.
- Access uploaded files through CloudFront.
- Secure application access using HTTPS.

## 🔐 Security Features

- HTTPS communication using AWS Certificate Manager.
- IAM role-based access for EC2 instances.
- Private S3 bucket with CloudFront access configuration.
- Environment variables for database credentials.
- Controlled network access to application and database resources.

## 📈 Scalability and Availability

- Application Load Balancer for traffic distribution.
- EC2 Auto Scaling Group for managing application instances.
- Multiple EC2 instances across Availability Zones.
- Amazon RDS for managed relational database storage.
- CloudFront for content delivery.

## 🎯 Learning Outcomes

Through this project, I gained hands-on experience in:

- Designing and deploying AWS cloud architecture.
- Configuring VPC and networking components.
- Deploying applications on Amazon EC2.
- Configuring Application Load Balancer.
- Implementing EC2 Auto Scaling.
- Connecting Flask applications with Amazon RDS MySQL.
- Integrating Amazon S3 for file uploads.
- Configuring CloudFront for content delivery.
- Managing custom domains using Route 53.
- Configuring HTTPS certificates using ACM.
- Implementing IAM roles for secure AWS access.

## 📌 Deployment Note

The application has been successfully deployed on AWS using a custom domain.

However, the deployment is not continuously active because the project was developed using limited AWS Free Tier credits. To manage cloud costs, AWS resources may be stopped when the application is not being used. Therefore, the website may be temporarily unavailable.

## 👩‍💻 Project Information

**Project Name:** CodeNotes – Scalable Programming Notes Application

**Domain:** https://www.sharvari.cloud

**Project Category:** AWS Cloud Computing / Cloud & DevOps

**Purpose:** Hands-on implementation and learning of AWS cloud services.

---

*This project demonstrates the practical integration of AWS services to develop, deploy, and manage a cloud-based web application.*
