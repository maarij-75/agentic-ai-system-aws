# Agentic AI System on AWS

## Project Overview

This project is an Agentic AI application deployed on
Amazon Web Services (AWS).

It uses Amazon Bedrock with the Nova Lite model
to process user requests and execute available tools.

## Technologies

- Python
- Flask
- Amazon Bedrock
- Amazon Nova Lite
- AWS EC2
- MySQL
- PyMySQL
- Boto3
- Linux Ubuntu
- Nginx

## Main Features

1. AI-powered request processing.
2. Calculator tool for mathematical operations.
3. Server monitoring for RAM, disk and uptime.
4. MySQL database integration.
5. Automatic saving of agent responses.
6. API health checking.
7. Agent history retrieval.

## Project Structure

agentic-ai-system-aws/
├── app.py
├── agent_tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── database/
│   └── schema.sql
└── deployment/
    └── aws-deployment.md

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | / | Application home |
| GET | /health | Health check |
| POST | /agent | Process AI request |
| GET | /history | Retrieve agent history |

## Example API Request

POST /agent

Content-Type: application/json

{
  "user_request": "Calculate 250 multiplied by 4"
}

## Installation

1. Clone this repository.
2. Create a Python virtual environment.
3. Install requirements.
4. Configure environment variables.
5. Create the MySQL database.
6. Configure AWS credentials and Bedrock access.
7. Start the application using the deployment setup.

## Install Dependencies

pip install -r requirements.txt

## Security

Never upload .env files, AWS credentials,
database passwords or private keys to GitHub.

## Academic Project

Systems and Network Administration (NSA)

Cloud Infrastructure Setup for an Agentic AI System and Its Network.
