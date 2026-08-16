# Student Management System

A web-based Student Management System developed using Python and Django.

## Technologies Used

- Python
- Django
- HTML
- CSS
- Bootstrap
- SQLite

## Features

- Add Student
- View Student List
- Search Students
- Edit Student Details
- Delete Student
- Student Date of Birth Management

## Project Structure

```text
Student-Management-System/
│
├── manage.py
├── studentmanagement/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── migrations/
│   ├── templates/
│   │   ├── add_student.html
│   │   ├── base.html
│   │   ├── delete_student.html
│   │   ├── edit_student.html
│   │   ├── home.html
│   │   └── student_list.html
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
└── .gitignore
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/harshitha031104/Student-Management-System.git
```

2. Open the project folder:

```bash
cd Student-Management-System
```

3. Install Django:

```bash
pip install django
```

4. Run migrations:

```bash
python manage.py migrate
```

5. Start the Django server:

```bash
python manage.py runserver
```

6. Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Author

Harshitha
