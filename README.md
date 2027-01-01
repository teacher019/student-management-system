# Student Management System

A Django-based Student Management System with user authentication, student CRUD operations, profile picture uploads, and a Django REST Framework API.

## Features

### Student Management
- Create, view, update, and delete student records.
- Store student name, email, phone number, age, department, and profile picture.
- Validate student information using Django ModelForm.
- Upload and display student profile pictures.
- Search and manage records through Django Admin.
- Paginated student list.

### User Authentication
- User registration.
- Login and logout.
- Password validation.
- Student management pages require authentication.

### REST API
- Django REST Framework ModelSerializer.
- List and retrieve student records.
- Create, update, and partially update records.
- Delete student records.
- Session-based authentication.
- API access requires authentication.

### Testing
- Automated tests for models, forms, views, authentication, and API endpoints.

## Technology Stack

- Python
- Django
- Django REST Framework
- SQLite
- Pillow
- HTML
- CSS
- JavaScript

## Project Structure

```text
student-management-system/
├── accounts/
├── config/
├── students/
├── media/
├── static/
├── templates/
├── .env
├── .gitignore
├── manage.py
└── requirements.txt

git clone https://github.com/teacher019/student-management-system.git
cd student-management-system
