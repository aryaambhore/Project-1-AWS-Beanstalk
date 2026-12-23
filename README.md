# Project 1 – AWS Elastic Beanstalk, RDS and EC2

## 🚀 Overview

In this project, I deployed a Python Flask web application using AWS Elastic Beanstalk. I connected the application to an Amazon RDS MySQL database. I also launched a separate EC2 instance and connected it to the same RDS database from the same VPC.

The main purpose of this project was to understand how a web application and an EC2 instance can communicate with an RDS database using AWS networking and security groups.

## 📌 Prerequisites

The following services and tools were used:

- AWS Account
- AWS Elastic Beanstalk
- Amazon RDS (MySQL)
- Amazon EC2
- Amazon VPC, Subnets and Security Groups
- Python and Flask
- Gunicorn
- PyMySQL
- MySQL Client
- SSH Client

## 📂 Project Structure

```text
Project-1-AWS-Beanstalk/
│
├── app.py
├── Procfile
├── requirements.txt
├── .gitignore
├── README.md
├── architecture.png
│
├── templates/
│   └── index.html
│
├── static/
│   └── css/
│       └── style.css
│
└── screenshots/
    ├── 01-local-flask-app.png
    ├── 02-elastic-beanstalk-environment.png
    ├── 03-deployed-flask-website.png
    ├── 04-flask-app-rds-connected.png
    ├── 05- MySQL client installed on EC2.png
    └── 06-ec2-rds-read-write-test.png
```

## 🏗️ Step 1: Create the Flask Application

I created a basic Flask web application and tested it locally before deploying it to AWS.

The application used Python Flask, HTML and CSS.

## ☁️ Step 2: Deploy the Application Using Elastic Beanstalk

I created an application environment using AWS Elastic Beanstalk and selected the Python platform.

I uploaded the Flask application package and checked the deployed website using the environment URL.

The application was running successfully after deployment.

## 🗄️ Step 3: Configure Amazon RDS

I used Amazon RDS with the MySQL database engine.

I configured the database in the same VPC used by the application environment.

The Flask application received its database connection settings through environment variables:

- `DB_HOST`
- `DB_PORT`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`

I kept the database password out of the application source code.
### RDS Configuration Note

The Amazon RDS MySQL database was created separately through the AWS RDS console instead of during Elastic Beanstalk environment creation.

The database was configured within the same VPC, and connectivity from the Flask application and separate EC2 instance was successfully tested.

## 🔐 Step 4: Configure Security Groups

I configured security groups to control access to the RDS database.

The database used MySQL port `3306`.

Access was allowed from:

- The Elastic Beanstalk environment.
- The separate EC2 database-client instance.

SSH access to the EC2 instance was restricted to my IP address during testing.

## 💻 Step 5: Launch a Separate EC2 Instance

I launched a separate EC2 instance inside the same VPC.

After connecting to the instance through SSH, I installed the MySQL client to access the RDS database.

## 🔌 Step 6: Connect to RDS from EC2

I used the following command format to connect to the RDS database:

```bash
mysql -h <RDS_ENDPOINT> -P 3306 -u <DB_USERNAME> -p
```

After entering the password, I selected the project database:

```sql
USE project1db;
```

## 🧪 Step 7: Test Database Read and Write Operations

I tested the database connection from the EC2 instance.

The test included creating a table, inserting data and retrieving the inserted record.

Example SQL statements:

```sql
CREATE TABLE IF NOT EXISTS project_test (
    id INT AUTO_INCREMENT PRIMARY KEY,
    message VARCHAR(100) NOT NULL
);

INSERT INTO project_test (message)
VALUES ('RDS connection test from EC2');

SELECT * FROM project_test;
```

The database read and write test completed successfully.

I also checked the Flask website and confirmed that it displayed:

```text
Connected to AWS RDS MySQL
```

## 🖼️ Step 8: Screenshots

I saved screenshots during the project to show the completed steps.

The screenshots are kept in the `screenshots` folder:

- `01-local-flask-app.png` – Local Flask website
- `02-elastic-beanstalk-environment.png` – Elastic Beanstalk environment
- `03-deployed-flask-website.png` – Deployed Flask website
- `04-flask-app-rds-connected.png` – Flask application connected to RDS
- `05- MySQL client installed on EC2.png` – MySQL client installed on EC2
- `06-ec2-rds-read-write-test.png` – EC2 to RDS read/write test


## 🧭 Architecture Diagram



The architecture diagram is available in this repository:



![AWS Architecture Diagram](architecture.png)



It shows the Flask application hosted using Elastic Beanstalk and the separate EC2 instance connected to Amazon RDS MySQL within the same VPC.

