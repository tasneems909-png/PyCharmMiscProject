# User Authentication System

A simple user authentication system developed using Python, FastAPI, MongoDB, HTML, CSS, and JavaScript.

## Project Overview

This project allows users to create an account, sign in, and update their passwords. It uses FastAPI for backend API development and MongoDB for storing user information.

## Technologies Used

- Python
- FastAPI
- MongoDB
- HTML
- CSS
- JavaScript
- Pydantic
- Bcrypt

## Features

- User registration (Sign Up)
- User login (Sign In)
- Password validation
- Secure password hashing using Bcrypt
- Password update functionality
- Input validation using Pydantic
- Error logging using Python logging

## Project Structure

```text
PyCharmMiscProject/
├── backend/
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
└── README.md
```

## Backend API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /test-db | Test database connection |
| POST | /signup | Register a new user |
| POST | /signin | Authenticate a user |
| PUT | /update/{username} | Update password |
| GET | /users | Retrieve users |
| DELETE | /delete/{username} | Delete a user |

## How to Run

1. Install Python and MongoDB.
2. Install the required Python packages.
3. Start the MongoDB service.
4. Run the FastAPI backend:

```bash
uvicorn main:app --reload
```

5. Open the frontend `index.html` file in your browser.

## Security

- Passwords are hashed using Bcrypt before storage.
- Input validation is performed using Pydantic.

## Author

Developed as a personal learning project.
