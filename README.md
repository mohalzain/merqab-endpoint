MERQ Endpoint
Overview

MERQ Endpoint is a REST API built using FastAPI that classifies security incident reports according to their severity using an OpenAI Large Language Model (LLM).

The API receives a security incident report containing a title and description, validates the request, authenticates the client using a password, and generates an AI-powered severity classification with a brief justification.

The system supports reports written in Arabic, English, or a combination of both languages.

Features
AI-Powered Classification: Uses an OpenAI LLM to analyze security incident reports.
Three Severity Levels: Classifies incidents into low, medium, or critical.
Multilingual Support: Supports Arabic, English, and mixed-language reports.
Request Validation: Uses Pydantic models to validate incoming requests.
Password Authentication: Protects the API using a password stored in environment variables.
Asynchronous Processing: Uses asynchronous FastAPI endpoints and the OpenAI client.
Structured Responses: Returns the incident classification and a brief explanation.
Project Structure
text
merq_endpoint/
│
├── src/
│ ├── **pycache**/
│ ├── llm.py
│ ├── main.py
│ ├── request_handler.py
│ └── validation_model.py
│
├── venv/
├── .env
└── .gitignore

File Description
File Description
main.py Initializes the FastAPI application and defines the API endpoint.
request_handler.py Handles incoming requests, validates JSON data, checks authentication, and processes API responses.
validation_model.py Defines Pydantic models for validating request and response data.
llm.py Handles communication with the OpenAI API and generates incident classifications.
.env Stores environment variables and API credentials.
.gitignore Specifies files and directories excluded from version control.
venv/ Contains the Python virtual environment.
Technologies Used
Python
FastAPI
Pydantic
OpenAI API
Python-dotenv
Uvicorn
Installation and Setup

1. Clone the Repository
   bash
   git clone [<repository-url>](https://github.com/Qassim-Univ-Proj/LLM-endpoint.git)
   cd merq_endpoint

2. Create a Virtual Environment
   bash
   python -m venv venv

Activate the virtual environment:

Windows:

bash
venv\Scripts\activate

Linux / macOS:

bash
source venv/bin/activate

3. Install Dependencies
   bash
   pip install fastapi uvicorn pydantic openai python-dotenv

4. Configure Environment Variables

Create a .env file in the project root directory:

env
PASSWORD=your_api_password
OPENAI_API_KEY=your_openai_api_key

Replace the placeholder values with your actual credentials.

Important: Never expose your API keys or commit your .env file to version control.

Running the Application

From the project root directory, run:

bash
uvicorn main:app --reload --app-dir src

The API will be available at:

text
http://127.0.0.1:8000

Interactive API Documentation

FastAPI automatically generates interactive API documentation.

Access Swagger UI at:

text
http://127.0.0.1:8000/docs

Or access the alternative documentation at:

text
http://127.0.0.1:8000/redoc

API Documentation
Endpoint
Property Value
Endpoint /llm/api
HTTP Method POST
Content-Type application/json
Authentication Password-based
Request Body

The API expects a JSON request containing three fields:

json
{
"password": "your_api_password",
"title": "Unauthorized Access Detected",
"description": "An unauthorized person was detected attempting to access a restricted area."
}

Request Parameters
Parameter Data Type Required Description
password String Yes Password used to authenticate the request.
title String Yes Title of the security incident.
description String Yes Detailed description of the security incident.

All three fields are required and must be strings.

Successful Response

When the request is valid, authentication succeeds, and the LLM generates a classification, the API returns:

json
{
"status": "success",
"classification": "medium",
"description": "An unauthorized access attempt was detected, indicating a potential security concern that requires attention."
}

The classification and explanation are generated dynamically based on the provided incident report.

Classification Levels

The LLM evaluates the incident title and description and assigns exactly one of three severity levels.

1. LOW

Used for routine or non-urgent incidents that do not present an immediate safety or security risk.

Examples:

Routine maintenance issues.
Minor cosmetic damage.
General inquiries.
False alarms.
Non-urgent observations. 2. MEDIUM

Used for incidents involving potential safety hazards or suspicious activities that require timely attention but do not present an immediate threat.

Examples:

Suspicious activity without an immediate threat.
Minor property damage.
Unauthorized access to non-sensitive areas.
Malfunctioning equipment requiring attention. 3. CRITICAL

Used for incidents involving immediate danger to human life, safety, or critical infrastructure that require urgent response.

Examples:

Immediate danger to human life or safety.
Active physical intrusion or violence.
Fire.
Hazardous leaks.
Structural collapse.
Critical infrastructure or security system failure.
Classification Output Rules
The classification must always be in lowercase English: low, medium, or critical.
The justification must be a brief, objective, one-sentence explanation.
The justification must use the same language as the incident report (Arabic or English).
Error Handling

The API handles different types of request failures and returns appropriate HTTP status codes.

HTTP Status Description Possible Cause
200 OK Request successfully processed.
403 Forbidden Missing Content-Type header, invalid JSON, validation failure, incorrect password, or unsupported content type.
502 Bad Gateway LLM failed to generate a classification.
Example Error Responses

Missing Content-Type Header

json
{
"status": "failed",
"message": "missing content-type header"
}

Invalid JSON

json
{
"status": "failed",
"msg": "bad json"
}

Incorrect Password

json
{
"status": "failed",
"message": "U WILL NEVER KNOW"
}

Invalid Request Data

json
{
"status": "failed",
"error": [
{
"error_type": "missing",
"error_field": ["title"],
"message": "Field required"
}
]
}

LLM Failure

json
{
"status": "failed",
"message": "LLM failed to generate a response"
}

Request Processing Workflow

The API follows this processing sequence:

The client sends a POST request to /llm/api.
The API checks for the Content-Type header.
The API verifies that the request uses application/json.
The JSON body is extracted and validated using the Request_validation Pydantic model.
The provided password is compared with the configured environment variable.
If authentication succeeds, the incident title and description are passed to the LLM.
The LLM analyzes the report using predefined classification criteria.
The generated response is validated using the Response_validation Pydantic model.
The API returns the classification and justification to the client.
Security Considerations
Store sensitive credentials in environment variables.
Never expose passwords or API keys in application logs.
Keep .env excluded from Git.
Use HTTPS when deploying the API publicly.
Consider implementing rate limiting to prevent excessive requests.
Use a more robust authentication mechanism for production deployments.
License

Specify the project's license here.
