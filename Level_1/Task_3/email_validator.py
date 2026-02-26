def validate_email(email):
    if "@" not in email:
        return False
    
    parts = email.split("@")
    if len(parts) != 2:
        return False
    
    name, domain = parts

    if name == "" or domain == "":
        return False
    
    if ".com" not in domain:
        return False
    
    if "gmail" not in domain:
        return False
    
    return True

email = input("Enter an email address: ")
is_valid = validate_email(email)
if is_valid:
    print("Valid email address")
else:
    print("Invalid email address")