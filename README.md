# User Registration CLI

A simple command-line interface (CLI) program for user registration written in Python.

## Description

This script provides a basic user registration flow. It prompts the user for their name, email, and password, validates the inputs according to a set of rules, and then either confirms the registration or provides an error message.

## Features

-   **Name Validation:** Ensures the name is a string and has at least 2 characters (excluding leading/trailing whitespace).
-   **Email Validation:**
    -   Checks for a basic email format (`user@domain.tld`).
    -   Restricts the top-level domain (TLD) to `.com`, `.org`, or `.net`.
-   **Password Validation:**
    -   Must be at least 8 characters long.
    -   Must contain at least one uppercase letter.
    -   Must contain at least one lowercase letter.
    -   Must contain at least one digit.

## Requirements

-   Python 3.x

No external libraries are required to run this script.

## How to Run

To run the program, navigate to the directory containing the script and execute the following command in your terminal:

```bash
python register-user-function/register_user.py
```

The script will then guide you through the registration process.

## Code Overview

-   `validate_name(name)`: Validates the user's name.
-   `validate_email(email)`: Validates the user's email address.
-   `validate_password(password)`: Validates the user's password.
-   `register_user(name, email, password)`: The core function that orchestrates the validation and returns a success status and a message or user data.
-   `main()`: The entry point for the CLI application, handling user input and output.

## Example Usage

### Successful Registration

```
Welcome to User Registration!
-------------------------
Enter your name: Jane Doe
Enter your email: jane.doe@example.com
Enter your password: StrongPassword123

Registration successful!
User details:
Name: Jane Doe
Email: jane.doe@example.com
Password: *****************
```

### Failed Registration

```
Welcome to User Registration!
-------------------------
Enter your name: J
Enter your email: invalid-email@test.io
Enter your password: weak

Registration failed!
Error: Name must have at least 2 characters
```