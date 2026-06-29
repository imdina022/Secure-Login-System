import re


def validate_registration(username, email, password, confirm_password):

    errors = []

    if not username.strip():
        errors.append("Username is required.")

    elif len(username) < 3:
        errors.append("Username must be at least 3 characters.")

    if not email.strip():
        errors.append("Email is required.")

    elif not re.match(r"^[^@]+@[^@]+\.[^@]+$", email):
        errors.append("Enter a valid email address.")

    if len(password) < 8:
        errors.append("Password must be at least 8 characters.")

    if password != confirm_password:
        errors.append("Passwords do not match.")

    return errors