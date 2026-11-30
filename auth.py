"""Logging in and managing user accounts.

Owner: Member 2
"""

import validate

MAX_ATTEMPTS = 3
ROLES = ("admin", "student")


def find_user(users, user_id, password):
    """Return the user whose ID and password both match, or None."""
    for user in users:
        if user["user_id"] == user_id.strip() and user["password"] == password:
            return user
    return None


def get_user(users, user_id):
    """Return the user with this ID, or None."""
    for user in users:
        if user["user_id"] == user_id:
            return user
    return None


def add_user(users, user_id, name, password, role):
    """Validate and add a new account. Returns the new user record."""
    user_id = validate.require_text(user_id, "User ID")
    name = validate.require_text(name, "Name")
    password = validate.require_text(password, "Password")
    role = validate.require_choice(role, ROLES, "Role")

    if " " in user_id:
        raise ValueError("User ID cannot contain spaces.")
    if get_user(users, user_id) is not None:
        raise ValueError(f"User ID '{user_id}' is already taken.")
    if len(password) < 4:
        raise ValueError("Password must be at least 4 characters.")

    user = {"user_id": user_id, "name": name, "password": password, "role": role}
    users.append(user)
    return user


def remove_user(users, user_id, current_user_id):
    """Remove an account, refusing anything that would lock admins out."""
    user = get_user(users, user_id)
    if user is None:
        raise ValueError("That user no longer exists.")
    if user_id == current_user_id:
        raise ValueError("You cannot remove your own account.")

    admin_count = 0
    for other in users:
        if other["role"] == "admin":
            admin_count += 1
    if user["role"] == "admin" and admin_count == 1:
        raise ValueError("At least one admin account must remain.")

    users.remove(user)


def initials(name):
    """Two-letter initials for the avatar, e.g. 'Sara Ahmed' -> 'SA'."""
    parts = name.split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return name[:2].upper()
