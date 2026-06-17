# Healthcare Backend API

## Overview

This project is a Healthcare Backend System built using Django, Django REST Framework (DRF), PostgreSQL, and JWT Authentication.

The system allows users to:

* Register and log in securely using JWT authentication
* Manage patient records
* Manage doctor records
* Assign doctors to patients
* Retrieve patient-doctor mappings
* Perform CRUD operations through RESTful APIs

The project follows Django best practices and uses PostgreSQL for data storage and Django ORM for database interactions.

---

## Tech Stack

### Backend

* Django 4.2
* Django REST Framework (DRF)

### Database

* PostgreSQL

### Authentication

* JWT Authentication using djangorestframework-simplejwt

### Configuration

* python-decouple (.env support)

---

## Features

### Authentication

* User Registration
* User Login
* JWT Access Token
* JWT Refresh Token

### Patient Management

* Create Patient
* Retrieve Patient List
* Retrieve Single Patient
* Update Patient
* Delete Patient

### Doctor Management

* Create Doctor
* Retrieve Doctor List
* Retrieve Single Doctor
* Update Doctor
* Delete Doctor

### Patient-Doctor Mapping

* Assign Doctor to Patient
* Retrieve All Mappings
* Retrieve Doctors Assigned to a Patient
* Remove Doctor Assignment

---

## Project Structure

```text
healthcare_backend/
│
├── accounts/
├── patients/
├── doctors/
├── mappings/
├── config/
│
├── manage.py
├── requirements.txt
├── .env
└── README.md
```

---

## Installation & Setup

### 1. Clone Repository

```bash
git clone <repository_url>
cd healthcare_backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows (Git Bash)

```bash
source venv/Scripts/activate
```

Windows (CMD)

```cmd
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
SECRET_KEY=your_secret_key

DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE healthcare_db;
```

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Server will start at:

```text
http://127.0.0.1:8000/
```

---

## PostgreSQL Configuration

Database configuration is managed using environment variables.

Example Django configuration:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST'),
        'PORT': config('DB_PORT'),
    }
}
```

---

## JWT Authentication

This project uses:

```text
djangorestframework-simplejwt
```

### Login

```http
POST /api/auth/login/
```

Returns:

```json
{
  "refresh": "jwt_refresh_token",
  "access": "jwt_access_token"
}
```

Use the Access Token for authenticated requests:

```http
Authorization: Bearer <access_token>
```

---

## API Endpoints

### Authentication APIs

#### Register User

```http
POST /api/auth/register/
```

Request:

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123"
}
```

---

#### Login User

```http
POST /api/auth/login/
```

Request:

```json
{
  "username": "john@example.com",
  "password": "password123"
}
```

---

## Patient APIs

### Create Patient

```http
POST /api/patients/
```

Request:

```json
{
  "name": "John Doe",
  "age": 30,
  "gender": "Male"
}
```

---

### Get All Patients

```http
GET /api/patients/
```

Returns all patients created by the authenticated user.

---

### Get Single Patient

```http
GET /api/patients/<id>/
```

---

### Update Patient

```http
PUT /api/patients/<id>/
```

---

### Delete Patient

```http
DELETE /api/patients/<id>/
```

---

## Doctor APIs

### Create Doctor

```http
POST /api/doctors/
```

Request:

```json
{
  "name": "Dr Sharma",
  "specialization": "General",
  "experience_years": 10
}
```

---

### Get All Doctors

```http
GET /api/doctors/
```

---

### Get Single Doctor

```http
GET /api/doctors/<id>/
```

---

### Update Doctor

```http
PUT /api/doctors/<id>/
```

---

### Delete Doctor

```http
DELETE /api/doctors/<id>/
```

---

## Patient-Doctor Mapping APIs

### Assign Doctor to Patient

```http
POST /api/mappings/
```

Request:

```json
{
  "patient": 1,
  "doctor": 1
}
```

---

### Get All Mappings

```http
GET /api/mappings/
```

---

### Get Doctors Assigned to a Patient

```http
GET /api/mappings/patient/<patient_id>/
```

Note: This endpoint is implemented using `/patient/<patient_id>/` to avoid conflicts with DRF's default detail routes.

---

### Remove Doctor Assignment

```http
DELETE /api/mappings/<id>/
```

---

## Validation & Error Handling

### Patient Validation

* Age must be greater than 0.

Example:

```json
{
  "age": [
    "Age must be greater than zero."
  ]
}
```

### Doctor Validation

* Experience years cannot be negative.

Example:

```json
{
  "experience_years": [
    "Ensure this value is greater than or equal to 0."
  ]
}
```

---

## Security Features

* JWT Authentication
* Protected API Endpoints
* Environment Variable Configuration
* User-specific Patient Access
* PostgreSQL Secure Storage

---

## Testing

All APIs were tested using:

* Django REST Framework Browsable API
* Postman

Tested functionality includes:

* User Registration
* User Login
* Patient CRUD Operations
* Doctor CRUD Operations
* Patient-Doctor Mapping Operations
* Authentication & Authorization
* Validation & Error Handling

---

## Author

Umer Rehman


