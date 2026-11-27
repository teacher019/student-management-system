# Student Management System

A simple Student Management System built with Python and Django. The
project provides basic CRUD (Create, Read, Update, Delete) operations to
manage student records through a Bootstrap-based web interface.

## Features

-   Add a new student
-   View all students in a table
-   Edit student information
-   Delete a student with a confirmation page
-   Manage student records through the Django Admin panel
-   Responsive interface using Bootstrap 5

## Technologies Used

-   Python
-   Django
-   SQLite
-   HTML
-   Bootstrap 5

## Student Information

Each student record contains:

-   Name
-   Email
-   Age
-   Department

## Installation and Setup

### 1. Clone the repository


git clone <your-github-repository-url>
cd student-management-system


### 2. Create and activate a virtual environment

On Windows PowerShell:


python -m venv .venv
.\.venv\Scripts\Activate.ps1


### 3. Install Django


python -m pip install django


### 4. Apply database migrations


python manage.py migrate


### 5. Run the development server

python manage.py runserver


Open the following address in your browser:

http://127.0.0.1:8000/

## Django Admin

To create an administrator account, run:

python manage.py createsuperuser


Then open:

http://127.0.0.1:8000/admin/

## Project Structure

student-management-system/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   └── students/
│       ├── base.html
│       ├── student_list.html
│       ├── student_form.html
│       └── student_confirm_delete.html
│
├── .gitignore
├── README.md
└── manage.py

```

## Note

This is a learning project intended for local development. The Django
development server is not intended for production deployment.

