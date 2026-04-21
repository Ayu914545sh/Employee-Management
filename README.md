# Employee Management System (Flask + SQLite)

A complete Employee Management System built with **Python Flask**, **Flask-SQLAlchemy**, **SQLite**, **Jinja2**, and **Bootstrap**.

This project supports employee lifecycle operations and hierarchy management:
- Add Employee
- Update Employee
- Delete Employee (soft delete)
- Dashboard listing
- Role assignment
- Department assignment
- Reporting manager mapping from existing employees

## 1. Features

- Secure login for Admin/HR users (default admin user seeded)
- Employee dashboard with tabular overview
- Add employee with dynamic dropdowns:
  - Role (Admin, Manager, Team Leader, Employee)
  - Department (IT, Sales, Accounts, Operations)
  - Reporting Manager (from existing active employees)
- Update employee details and optional password change
- Soft delete employee (record retained in DB, hidden from active list)
- Bootstrap-based clean and professional UI

## 2. Tech Stack

- Python 3.10+
- Flask
- Flask-SQLAlchemy
- SQLite
- Jinja2 Templates
- Bootstrap 5

## 3. Project Structure

```text
Employee Management/
|-- app.py
|-- models.py
|-- requirements.txt
|-- README.md
|-- END_USER_DOCUMENTATION.md
|-- templates/
|   |-- base.html
|   |-- login.html
|   |-- dashboard.html
|   |-- employee_form.html
|-- static/
|   |-- css/
|       |-- styles.css
```

## 4. Database Design

### users table
- `employee_id` (Primary Key, Auto Increment)
- `first_name`
- `last_name`
- `username`
- `password`
- `email`
- `mobile`
- `dept_id` (Foreign Key -> departments.dept_id)
- `role_id` (Foreign Key -> roles.role_id)
- `reporting_manager_id` (Foreign Key -> users.employee_id)
- `date_of_joining`
- `created_at`
- `updated_at`
- `is_deleted` (for soft delete)

### departments table
- `dept_id` (Primary Key)
- `name`

### roles table
- `role_id` (Primary Key)
- `name`

## 5. Setup & Run Locally

1. Clone repository:
```bash
git clone <your-github-repo-url>
cd Employee\ Management
```

2. Create virtual environment:
```bash
python -m venv .venv
```

3. Activate environment:
- Windows (PowerShell):
```powershell
.\.venv\Scripts\Activate.ps1
```
- macOS/Linux:
```bash
source .venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run application:
```bash
python app.py
```

6. Open in browser:
```text
http://127.0.0.1:5000
```

### Default Login
- Username: `admin`
- Password: `admin123`

## 6. How Soft Delete Works

When deleting an employee:
- `is_deleted` is set to `True`
- Record remains in database for traceability
- Employee is hidden from active dashboard and manager dropdown

## 7. GitHub Submission Checklist

- Push source code to GitHub
- Include this README
- Add your project screenshots in repository
- Provide deployed link (Render or Railway)

## 8. Screenshots

Add screenshots in your GitHub repo under a `screenshots/` folder, then update links below:

- Login Page: `screenshots/login.png`
- Dashboard: `screenshots/dashboard.png`
- Add Employee Form: `screenshots/add-employee.png`
- Update Employee Form: `screenshots/update-employee.png`

## 9. Deployment (Free Hosting)

### Option A: Render

1. Push project to GitHub.
2. Sign in to [https://render.com](https://render.com).
3. Click **New +** -> **Web Service**.
4. Connect GitHub repository.
5. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
6. Set environment variable:
   - `PYTHON_VERSION=3.11.9` (optional but recommended)
7. Deploy and copy the generated URL.

### Option B: Railway

1. Push project to GitHub.
2. Sign in to [https://railway.app](https://railway.app).
3. Create new project -> Deploy from GitHub.
4. Select repository.
5. Railway auto-detects Python app.
6. Add start command if required:
   - `gunicorn app:app`
7. Deploy and copy public URL.

## 10. Production Notes

- Change `SECRET_KEY` in `app.py` before production
- Use strong passwords for admin users
- Consider PostgreSQL for production-scale environments
- Add Flask-WTF CSRF protection for enhanced security

---

If you need, this project can be extended with search, pagination, export to Excel/PDF, role-based permissions, and audit logs.
