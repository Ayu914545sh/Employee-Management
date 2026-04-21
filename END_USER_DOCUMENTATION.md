# End User Documentation
## Employee Management System - Employee Creation Module

---

## 1. Introduction

The **Employee Management System** is a web-based module designed to manage employee information in an organization. It helps Admin/HR users maintain employee records, assign departments and roles, and define reporting hierarchies.

The Employee Creation Module ensures that each employee is created with:
- Correct role assignment
- Department mapping
- Reporting manager relationship

This structure helps organizations maintain a clear chain of command and accurate workforce records.

---

## 2. System Overview

The system is built with:
- Python Flask (backend)
- SQLite (database)
- Flask-SQLAlchemy (ORM)
- Jinja2 templates (dynamic pages)
- Bootstrap (responsive UI)

Primary actors:
- **Admin/HR**: Can log in and manage employees
- **Employees**: Managed records in the system

Core modules:
- Login
- Dashboard
- Add Employee
- Update Employee
- Delete Employee (Soft Delete)

---

## 3. Features Explanation

### 3.1 Dashboard
- Displays list of all active employees
- Shows basic details: ID, Name, Username, Email, Mobile, Department, Role, Reporting Manager, Date of Joining
- Provides action buttons for Edit and Delete

### 3.2 Add Employee
- Create a new employee record
- Mandatory fields are validated before saving
- Dropdown values are loaded from database tables

### 3.3 Update Employee
- Modify existing employee details
- Optionally change password
- On successful update, user is redirected back to Dashboard

### 3.4 Delete Employee (Soft Delete)
- Employee is not physically removed from database
- Record is marked inactive (`is_deleted=True`)
- Deleted employee no longer appears in dashboard list

### 3.5 Role and Department Mapping
- Role dropdown values:
  - Admin
  - Manager
  - Team Leader
  - Employee
- Department dropdown values:
  - IT
  - Sales
  - Accounts
  - Operations

### 3.6 Reporting Hierarchy
- Reporting manager is selected from existing active employees
- Establishes manager-reportee hierarchy
- If a manager is deleted, reportees are detached to avoid invalid references

---

## 4. Step-by-Step User Guide

## 4.1 How to Add Employee

1. Log in as Admin/HR user.
2. Open Dashboard.
3. Click **Add Employee**.
4. Fill in required fields:
   - First Name
   - Last Name
   - Username
   - Password
   - Email
   - Mobile
   - Department (dropdown)
   - Role (dropdown)
   - Reporting Manager (dropdown, optional)
   - Date of Joining
5. Click **Add Employee**.
6. System validates input and creates employee.
7. You are redirected to Dashboard where new employee appears.

## 4.2 How to Update Employee

1. Open Dashboard.
2. Find the target employee in list.
3. Click **Edit**.
4. Modify required details.
5. Optional: enter new password to reset password.
6. Click **Update Employee**.
7. System saves changes.
8. You are redirected to Dashboard with updated details.

## 4.3 How to Delete Employee (Soft Delete)

1. Open Dashboard.
2. Find the employee to remove.
3. Click **Delete**.
4. Confirm deletion in confirmation prompt.
5. System marks employee as deleted (soft delete).
6. Employee disappears from active dashboard list.

---

## 5. Dashboard Explanation

The Dashboard is the central screen for employee management.

Main components:
- Header with module title and Add Employee button
- Employee listing table
- Action buttons per employee row
- Flash message alerts for success/error actions

Information displayed in each row:
- Employee ID
- Full Name
- Username
- Email
- Mobile Number
- Department
- Role
- Reporting Manager
- Date of Joining

Actions:
- **Edit**: Opens update form
- **Delete**: Soft deletes employee

---

## 6. Screens Description

### Screen 1: Login Screen
Purpose:
- Authenticate Admin/HR user

Elements:
- Username field
- Password field
- Login button

### Screen 2: Dashboard Screen
Purpose:
- View and manage all active employees

Elements:
- Employee table
- Add Employee button
- Edit/Delete actions

### Screen 3: Add Employee Screen
Purpose:
- Register a new employee in the system

Elements:
- Input fields for employee details
- Dropdowns for role, department, and reporting manager
- Submit button

### Screen 4: Update Employee Screen
Purpose:
- Edit employee details and hierarchy mappings

Elements:
- Pre-filled form with existing employee data
- Optional password reset field
- Update button

---

## 7. Data and Relationship Notes

- Employee data is stored in the `users` table.
- `dept_id` references the department master table.
- `role_id` references the role master table.
- `reporting_manager_id` references another employee in the same users table.
- Dropdown lists are populated directly from database records.

This ensures data consistency and relational integrity.

---

## 8. Conclusion

The Employee Creation Module provides a complete and reliable workflow for managing employee records, role assignments, departmental mapping, and reporting hierarchy.

By using soft delete and relational dropdowns, the system maintains both usability and data integrity. The module is scalable and can be extended with additional HR features such as attendance, payroll, leave management, and audit tracking.

---

## 9. Appendix (For Deployment Reference)

### Run Locally
1. Install Python 3.10+
2. Install dependencies from `requirements.txt`
3. Run `python app.py`
4. Open `http://127.0.0.1:5000`

### Default Credentials
- Username: `admin`
- Password: `admin123`

(Recommended to change credentials after first login.)
