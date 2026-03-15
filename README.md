# Secure Sudoku Score Backend API

## Description
This is a secure and robust backend API built with FastAPI. It allows users to register, login, and securely store their Sudoku game scores in an SQL database (using SQLAlchemy ORM). The authentication is handled using JWT (JSON Web Tokens) with hashed passwords for enhanced security.

## Features
* **User Authentication**: Secure registration and login with hashed passwords using Bcrypt.
* **JWT Token**: Generate and verify JWT tokens for authorized requests.
* **Scores Management**: Allows authenticated users to add their Sudoku game scores and retrieve all scores.
* **Security**: Hardcoded keys are avoided; sensitive information is managed via environment variables.
* **Automated Documentation**: Utilizes FastAPI's built-in Swagger UI for API documentation and testing.

## Prerequisites
* Python 3.10+
* Pip

## Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone [https://github.com/irmakoznrgz/secure-backend-fastapi.git](https://github.com/irmakoznrgz/secure-backend-fastapi.git)
    cd secure-backend-fastapi
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    # Windows:
    .\venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install the dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file**:
    Create a file named `.env` in the root directory and add a secret key for token signing:
    ```bash
    SECRET_KEY=your_generated_secure_secret_key_here
    ```

## Running the Application

Start the development server with Uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at http://127.0.0.1:8000.

Testing with Swagger UI
FastAPI provides automatic interactive documentation with Swagger UI. You can access it at:

http://127.0.0.1:8000/docs

You can use this interface to test all the API endpoints:

Register a new user: Use the /register endpoint to create an account.

Login: Use the /login endpoint to obtain an access_token.

Authorize: Click the "Authorize" button at the top and paste the token from the login response.

Add a score: After authorization, use the /add-score endpoint. The user name will be automatically derived from the token.

Get all scores: Use the /scores endpoint.

Below is a screenshot of the Swagger UI interface in action, showing a successful register and login flow:
<img src="img/swagger_ui_screenshot.png" alt="Swagger UI Screenshot" width="80%">