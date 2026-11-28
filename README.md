# AWS Cloud-Based User Login and Authentication System

## Project Overview

This project demonstrates a cloud-based user authentication system hosted on Amazon Web Services (AWS). Users can register through a web-based login page, and their credentials are securely stored in a cloud-hosted database.

When an existing user attempts to log in, the application validates the submitted credentials against the database.

- **Valid credentials:** Redirects the user to the Successful Login page.
- **Invalid credentials:** Displays an Invalid Username or Password message.

The entire infrastructure was configured and deployed using AWS services and Linux.

## Technologies Used

- **Cloud Platform:** AWS
- **Operating System:** Linux
- **Compute:** Amazon EC2
- **Networking:** Amazon VPC, Subnets, Internet Gateway, Route Tables, Security Groups
- **Database:** Amazon RDS
- **Database Connectivity:** Application-to-Database Connection
- **Web Technologies:** HTML, CSS, JavaScript (and backend technology used in the project)
- **Remote Access:** SSH using PuTTY
- **Security:** IAM, Security Groups, Database Authentication

## AWS Infrastructure Setup

### 1. Create a VPC
- Created a Virtual Private Cloud (VPC) to isolate the project infrastructure.
- Configured the IPv4 CIDR block.
- Created the required network environment.

### 2. Configure Subnets
- Created public and private subnets based on the application architecture.
- Allocated network ranges within the VPC.

### 3. Configure Internet Gateway
- Created and attached an Internet Gateway to the VPC.
- Enabled internet connectivity for resources in the public subnet.

### 4. Configure Route Tables
- Created and associated route tables with the appropriate subnets.
- Added the internet gateway route for public connectivity.

### 5. Configure Security Groups
- Configured inbound and outbound rules.
- Allowed SSH access for Linux administration.
- Allowed HTTP/HTTPS traffic for web application access.
- Configured database access from the application server only.

### 6. Launch EC2 Instance
- Launched an EC2 instance with Linux.
- Configured the required instance settings and security group.
- Connected to the instance using SSH through PuTTY.

### 7. Linux Server Configuration
- Updated the Linux system.
- Installed and configured the required application dependencies.
- Set up the application files and web server.
- Configured the application to communicate with the cloud database.

### 8. Create and Configure Amazon RDS
- Created an RDS database instance.
- Configured database credentials and connectivity.
- Created the required database and user table.
- Connected the application running on EC2 to the RDS database.

### 9. Deploy the Login Application
- Deployed the login page on the Linux EC2 instance.
- Integrated the application with the RDS database.
- Implemented user registration and login validation.
- Configured successful and unsuccessful login responses.

## Application Workflow

1. User opens the web-based login page.
2. New users enter their registration details.
3. Application receives the submitted information.
4. Application stores the user details in the cloud database.
5. Existing users enter their login credentials.
6. Application checks the submitted credentials against the database.
7. If the credentials match, the user is redirected to the Successful Login page.
8. If the credentials do not match, an Invalid Credentials message is displayed.

## Architecture Flow

             User
               |
               v
          Login Page
               |
               v
        AWS VPC Network
               |
               v
          EC2 Instance
          (Linux Server)
               |
               v
       Application Backend
               |
               v
          Amazon RDS
         (User Database)
               |
          Credential Check
               |
         +-----+-----+
         |           |
      Valid        Invalid
         |           |
         v           v
     Successful   Invalid
       Login      Credentials
       Page        Message

