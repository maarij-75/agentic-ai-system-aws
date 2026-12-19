# AWS Deployment Guide

## Infrastructure

The project was deployed using:

- Amazon EC2
- Ubuntu Server 24.04
- AWS VPC
- Public subnet
- Internet Gateway
- Security Groups
- Amazon Bedrock
- MySQL database
- Nginx reverse proxy
- Gunicorn application server

## Application Configuration

Configure the following environment variables:

DB_HOST
DB_USER
DB_PASSWORD
DB_NAME

AWS_REGION=ap-southeast-2

## Application Model

Amazon Bedrock model:

amazon.nova-lite-v1:0

## Verification

Check application health:

curl http://127.0.0.1/health

Expected response:

{"service":"agentic-ai","status":"ok"}

Test the agent:

curl -X POST http://127.0.0.1/agent \
-H "Content-Type: application/json" \
-d '{"user_request":"Calculate 250 multiplied by 4"}'

Check application history:

curl http://127.0.0.1/history

## Security Notes

- Keep AWS credentials private.
- Do not upload .env files.
- Restrict SSH access.
- Use appropriate IAM permissions.
- Protect database credentials.
