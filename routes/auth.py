from flask import Blueprint, render_template, redirect, url_for, request, flash

from flask_login import login_user, login_required, logout_user, current_user

from models.user import User
from extensions import db, bcrypt
from utils.validators import validate_registration

auth = Blueprint("auth", __name__)


@auth.route("/")
def home():
    return redirect(url_for("auth.register"))


@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        errors = validate_registration(
            username,
            email,
            password,
            confirm_password
        )

        if User.query.filter_by(username=username).first():
            errors.append("Username already exists.")

        if User.query.filter_by(email=email).first():
            errors.append("Email already exists.")

        if errors:
            for error in errors:
                flash(error, "danger")
            return render_template("register.html")

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please login.", "success")

        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        user = User.query.filter(
            (User.username == username) |
            (User.email == username)
        ).first()

        if user and bcrypt.check_password_hash(user.password, password):

            login_user(user)

            flash("Login successful!", "success")

            return redirect(url_for("auth.dashboard"))

        flash("Invalid username/email or password.", "danger")

    return render_template("login.html")


@auth.route("/dashboard")
@login_required
def dashboard():
    return render_template(
        "dashboard.html",
        username=current_user.username
    )


@auth.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged out successfully.", "success")

    return redirect(url_for("auth.login"))