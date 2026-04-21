from datetime import datetime
from functools import wraps

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from models import Department, Role, User, db


app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-in-production"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employee_management.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


DEFAULT_DEPARTMENTS = ["IT", "Sales", "Accounts", "Operations"]
DEFAULT_ROLES = ["Admin", "Manager", "Team Leader", "Employee"]


def seed_master_data() -> None:
    for department_name in DEFAULT_DEPARTMENTS:
        if not Department.query.filter_by(name=department_name).first():
            db.session.add(Department(name=department_name))

    for role_name in DEFAULT_ROLES:
        if not Role.query.filter_by(name=role_name).first():
            db.session.add(Role(name=role_name))

    db.session.commit()


def seed_admin_user() -> None:
    admin_role = Role.query.filter_by(name="Admin").first()
    it_department = Department.query.filter_by(name="IT").first()

    if not admin_role or not it_department:
        return

    if User.query.filter_by(username="admin").first():
        return

    admin_user = User(
        first_name="System",
        last_name="Admin",
        username="admin",
        password=generate_password_hash("admin123"),
        email="admin@example.com",
        mobile="9999999999",
        dept_id=it_department.dept_id,
        role_id=admin_role.role_id,
        reporting_manager_id=None,
        date_of_joining=datetime.utcnow().date(),
    )
    db.session.add(admin_user)
    db.session.commit()


def current_user() -> User | None:
    user_id = session.get("user_id")
    if not user_id:
        return None
    return User.query.filter_by(employee_id=user_id, is_deleted=False).first()


def login_required(view_func):
    @wraps(view_func)
    def wrapped_view(*args, **kwargs):
        if not current_user():
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return view_func(*args, **kwargs)

    return wrapped_view


def admin_or_hr_required(view_func):
    @wraps(view_func)
    def wrapped_view(*args, **kwargs):
        user = current_user()
        if not user:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))

        role_name = user.role.name if user.role else ""
        if role_name != "Admin" and user.username.lower() != "hr":
            flash("Only Admin/HR users can access this module.", "danger")
            return redirect(url_for("logout"))

        return view_func(*args, **kwargs)

    return wrapped_view


@app.route("/")
def index():
    if current_user():
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username, is_deleted=False).first()

        if not user or not check_password_hash(user.password, password):
            flash("Invalid username or password.", "danger")
            return render_template("login.html")

        session["user_id"] = user.employee_id
        flash("Login successful.", "success")
        return redirect(url_for("dashboard"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
@admin_or_hr_required
def dashboard():
    employees = (
        User.query.filter_by(is_deleted=False)
        .order_by(User.employee_id.desc())
        .all()
    )
    user = current_user()
    return render_template("dashboard.html", employees=employees, user=user)


def parse_date(raw_date: str):
    try:
        return datetime.strptime(raw_date, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None


def get_employee_form_data(employee: User | None = None):
    roles = Role.query.order_by(Role.name.asc()).all()
    departments = Department.query.order_by(Department.name.asc()).all()

    managers_query = User.query.filter_by(is_deleted=False).order_by(User.first_name.asc(), User.last_name.asc())
    managers = managers_query.all()

    if employee:
        managers = [manager for manager in managers if manager.employee_id != employee.employee_id]

    return roles, departments, managers


@app.route("/employees/add", methods=["GET", "POST"])
@login_required
@admin_or_hr_required
def add_employee():
    roles, departments, managers = get_employee_form_data()

    if request.method == "POST":
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        email = request.form.get("email", "").strip().lower()
        mobile = request.form.get("mobile", "").strip()
        dept_id = request.form.get("dept_id")
        role_id = request.form.get("role_id")
        reporting_manager_id = request.form.get("reporting_manager_id")
        date_of_joining = parse_date(request.form.get("date_of_joining"))

        if not all([first_name, last_name, username, password, email, mobile, dept_id, role_id, date_of_joining]):
            flash("Please fill all required fields.", "danger")
            return render_template(
                "employee_form.html",
                mode="add",
                roles=roles,
                departments=departments,
                managers=managers,
                employee=None,
            )

        if User.query.filter_by(username=username).first():
            flash("Username already exists.", "danger")
            return render_template(
                "employee_form.html",
                mode="add",
                roles=roles,
                departments=departments,
                managers=managers,
                employee=None,
            )

        if User.query.filter_by(email=email).first():
            flash("Email already exists.", "danger")
            return render_template(
                "employee_form.html",
                mode="add",
                roles=roles,
                departments=departments,
                managers=managers,
                employee=None,
            )

        manager_id = int(reporting_manager_id) if reporting_manager_id else None

        employee = User(
            first_name=first_name,
            last_name=last_name,
            username=username,
            password=generate_password_hash(password),
            email=email,
            mobile=mobile,
            dept_id=int(dept_id),
            role_id=int(role_id),
            reporting_manager_id=manager_id,
            date_of_joining=date_of_joining,
        )

        db.session.add(employee)
        db.session.commit()

        flash("Employee added successfully.", "success")
        return redirect(url_for("dashboard"))

    return render_template(
        "employee_form.html",
        mode="add",
        roles=roles,
        departments=departments,
        managers=managers,
        employee=None,
    )


@app.route("/employees/<int:employee_id>/edit", methods=["GET", "POST"])
@login_required
@admin_or_hr_required
def update_employee(employee_id: int):
    employee = User.query.filter_by(employee_id=employee_id, is_deleted=False).first_or_404()
    roles, departments, managers = get_employee_form_data(employee)

    if request.method == "POST":
        employee.first_name = request.form.get("first_name", "").strip()
        employee.last_name = request.form.get("last_name", "").strip()
        employee.username = request.form.get("username", "").strip()
        employee.email = request.form.get("email", "").strip().lower()
        employee.mobile = request.form.get("mobile", "").strip()
        employee.dept_id = int(request.form.get("dept_id"))
        employee.role_id = int(request.form.get("role_id"))

        manager_id = request.form.get("reporting_manager_id")
        employee.reporting_manager_id = int(manager_id) if manager_id else None

        parsed_doj = parse_date(request.form.get("date_of_joining"))
        if parsed_doj:
            employee.date_of_joining = parsed_doj

        new_password = request.form.get("password", "")
        if new_password.strip():
            employee.password = generate_password_hash(new_password)

        db.session.commit()
        flash("Employee updated successfully.", "success")
        return redirect(url_for("dashboard"))

    return render_template(
        "employee_form.html",
        mode="edit",
        roles=roles,
        departments=departments,
        managers=managers,
        employee=employee,
    )


@app.route("/employees/<int:employee_id>/delete", methods=["POST"])
@login_required
@admin_or_hr_required
def delete_employee(employee_id: int):
    employee = User.query.filter_by(employee_id=employee_id, is_deleted=False).first_or_404()

    employee.is_deleted = True
    employee.updated_at = datetime.utcnow()

    # Detach reportees when a manager is soft-deleted to keep hierarchy valid.
    for reportee in employee.reportees:
        reportee.reporting_manager_id = None

    db.session.commit()
    flash("Employee deleted successfully (soft delete).", "warning")
    return redirect(url_for("dashboard"))


with app.app_context():
    db.create_all()
    seed_master_data()
    seed_admin_user()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
