# MERQ Endpoint

MERQ Endpoint is a FastAPI-based REST API that uses an OpenAI Large Language Model (LLM) to classify security incident reports based on their severity.

The API analyzes an incident's title and description and returns a severity classification (low, medium, or critical) along with a brief explanation.

The system supports reports written in Arabic, English, or a combination of both.

## Features

- AI-powered security incident classification.
- Three severity levels: low, medium, and critical.
- Arabic and English language support.
- Request validation using Pydantic.
- Password-based authentication.
- Asynchronous request processing.
- Structured JSON responses.

## Project Structure

```text
LLM-endpoint/
├── src/
│   ├── llm.py
│   ├── main.py
│   ├── request_handler.py
│   └── validation_model.py
├── .env
├── .gitignore
└── venv/
```

## Technologies Used

- Python
- FastAPI
- Pydantic
- OpenAI API
- Python-dotenv
- Uvicorn

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mohalzain/merqab-endpoint.git
cd LLM-endpoint
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn pydantic openai python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Add the following variables:

```env
PASSWORD=your_password
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder values with your actual credentials.

**Important:** Never commit your `.env` file or expose your API credentials.

## Running the Application

From the project root directory, run:

```bash
uvicorn main:app --reload --app-dir src
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### Interactive API Documentation

FastAPI automatically generates API documentation.

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

## API Reference

### Classify Security Incident

| Property | Value |
|---|---|
| Endpoint | /llm/api |
| Method | POST |
| Content-Type | application/json |
| Authentication | Password-based |

### Request Body

Send a JSON object containing the following fields:

```json
{
    "password": "your_password",
    "title": "Unauthorized Access Detected",
    "description": "An unauthorized person attempted to access a restricted area."
}
```

### Request Parameters

| Parameter | Type | Required | Description |
|---|---|---|---|
| password | string | Yes | Authentication password |
| title | string | Yes | Security incident title |
| description | string | Yes | Security incident description |

### Successful Response

Example:

```json
{
    "status": "success",
    "classification": "medium",
    "description": "An unauthorized access attempt was detected, indicating a potential security concern."
}
```

The classification and explanation are generated dynamically based on the incident report.

## Classification Levels

The LLM evaluates the incident and assigns exactly one of the following severity levels.

### LOW

Used for non-urgent incidents that do not present an immediate safety or security risk.

Examples:

- Routine maintenance issues.
- Minor cosmetic damage.
- General inquiries.
- False alarms.
- Non-urgent observations.

### MEDIUM

Used for incidents involving potential safety hazards or suspicious activities that require timely attention but do not present an immediate threat.

Examples:

- Suspicious activity without an immediate threat.
- Minor property damage.
- Unauthorized access to non-sensitive areas.
- Malfunctioning equipment requiring attention.

### CRITICAL

Used for incidents involving immediate danger to human life, safety, or critical infrastructure that require urgent response.

Examples:

- Immediate danger to human life or safety.
- Active physical intrusion or violence.
- Fire.
- Hazardous leaks.
- Structural collapse.
- Critical infrastructure or security system failure.

### Classification Rules

- Classification values are always returned in lowercase English.
- Allowed values are `low`, `medium`, and `critical`.
- The explanation is generated in the same language as the incident report.
- The explanation consists of one brief, objective sentence.

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Request successfully processed. |
| 403 | Missing Content-Type, invalid JSON, validation failure, incorrect password, or unsupported content type. |
| 502 | LLM failed to generate a classification. |

## Request Processing Workflow

1. The client sends a POST request to `/llm/api`.
2. The API checks for the Content-Type header.
3. The API verifies that the request uses JSON.
4. Pydantic validates the incoming request.
5. The API checks the provided password.
6. The incident title and description are sent to the LLM.
7. The LLM analyzes the incident using predefined classification criteria.
8. The generated classification and explanation are returned to the client.

## Security Considerations

- Store passwords and API keys in environment variables.
- Never print sensitive credentials in application logs.
- Keep the `.env` file excluded from Git.
- Use HTTPS when deploying publicly.
- Consider implementing rate limiting and stronger authentication before production deployment.

## Repository

GitHub: https://github.com/mohalzain/merqab-endpoint
