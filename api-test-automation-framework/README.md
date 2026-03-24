# API Test Automation Framework

A simple API testing project built with Python, Requests, and Pytest.

## Overview
This project validates REST API endpoints from JSONPlaceholder.  
It checks response status codes, response structure, required fields, and negative scenarios.

## Technologies Used
- Python
- Requests
- Pytest

## Project Structure
api-test-automation-framework/
- utils/api_client.py
- utils/__init__.py
- tests/test_users.py
- tests/test_posts.py
- tests/test_negative_cases.py
- requirements.txt
- pytest.ini
- README.md

## Tested Endpoints
- `/users`
- `/posts`
- invalid endpoint case

## Validations Included
- status code validation
- JSON type validation
- non-empty response validation
- required key validation
- negative testing for invalid endpoint

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt