"""Input validation shared by every screen.

Owner: Member 1

Each function either returns a clean value or raises ValueError with a
message that can be shown to the user as-is.
"""


def require_text(value, field_name):
    """Return the text without surrounding spaces, or fail if it is empty."""
    text = value.strip()
    if text == "":
        raise ValueError(f"{field_name} is required.")
    return text


def parse_int(value, field_name, low, high):
    """Convert text to a whole number between low and high (inclusive)."""
    text = str(value).strip()
    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"{field_name} must be a whole number.")
    if number < low or number > high:
        raise ValueError(f"{field_name} must be between {low} and {high}.")
    return number


def require_choice(value, choices, field_name):
    """Make sure the value is one of the allowed choices."""
    if value not in choices:
        raise ValueError(f"Choose a valid {field_name.lower()}.")
    return value
