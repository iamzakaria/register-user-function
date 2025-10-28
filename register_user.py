import re

top_level_domains = ["com", "org", "net"]

def validate_name(name):
    return isinstance(name, str) and len(name.strip()) >= 2

def validate_email(email):
    if not isinstance(email, str):
        return False
    if not re.match(r'^[^@]+@[^@]+\.[^@]+$', email):
        return False
    return email.rsplit('.', 1)[-1].lower() in top_level_domains

def validate_password(password):
    if not isinstance(password, str) or len(password) < 8:
        return False
    return (any(c.isupper() for c in password) and 
            any(c.islower() for c in password) and 
            any(c.isdigit() for c in password))
def register_user(name, email, password):
    """Register a user with name, email, and password.
    
    Returns:
    tuple: (bool, str) - (Success status, Error message if any)
    """
    if not validate_name(name):
        return False, "Name must have at least 2 characters"
    
    if not validate_email(email):
        return False, "Email must be valid and end with .com, .org, or .net"
    
    if not validate_password(password):
        return False, "Password must be at least 8 characters and contain uppercase, lowercase, and digit"
    
    return True, {"name": name, "email": email, "password": password}

def main():
    print("Welcome to User Registration!")
    print("-" * 25)
    
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    
    success, result = register_user(name, email, password)
    
    if success:
        print("\nRegistration successful!")
        print("User details:")
        print(f"Name: {result['name']}")
        print(f"Email: {result['email']}")
        print("Password: *" * len(result['password']))
    else:
        print("\nRegistration failed!")
        print(f"Error: {result}")

if __name__ == "__main__":
    main()