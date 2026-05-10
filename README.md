# Employee Management System

A Flask API to manage employees, departments, and attendance.

## Features

- User registration and login
- Add, view, update, delete employees
- Add, view, update, delete departments
- Check-in and check-out tracking
- View attendance history

## Tools Used

- Flask (web framework)
- MySQL (database)
- Flask-SQLAlchemy (database connection)
- Flask-RESTx (API documentation)

## What You Need Before Installing

- Python 3.8 or higher
- MySQL Server

## Installation Steps

### 1. Install dependencies
```bash
pip install -r requirement.txt

2. Create .env file
Make a file named .env in your project folder and add:

text
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=employee_mng
SECRET_KEY=any_random_text_here


## Project Structure
emp_system/
│
├── app.py
├── config.py
├── ui.py
├── requirement.txt
├── .env
├── .gitignore
├── README.md
│
├── database/
│ └── db.py
│
├── modules/
├── routes/
├── service/
├── utils/
│
├── theme/
│ └── style.py
│
└── venv/


## Common Problems & Solutions

| Problem | Solution |

| `Module not found` error    | Run `pip install -r requirement.txt` again                           |
| MySQL connection error      | Check MySQL is running in MySQL Workbench                            |
| `.env` file not working     | Make sure file is named exactly `.env` (no extra letters)            |
| Can't see API documentation | Run `python app.py` first, then open `http://127.0.0.1:5001/swagger` |
| Database error              | Check `DB_NAME=employee_mng` in `.env` matches your code             |