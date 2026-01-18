def count_valid_emails(emails):
    """
    Counts the number of valid email addresses in the input list.
    A valid email must contain exactly one '@' symbol, have at least one character
    before the '@', and at least one character after the '@' (basic validation).
    
    Args:
        emails: List of strings representing email addresses.
    
    Returns:
        int: Number of valid email addresses in the list.
    """
    if not isinstance(emails, list):
        raise TypeError("Input must be a list")
    
    count = 0
    
    for email in emails:
        if email is None:
            continue
        if not isinstance(email, str):
            continue
        if email.count("@") == 1:
            parts = email.split("@")
            if len(parts) == 2 and len(parts[0]) > 0 and len(parts[1]) > 0:
                count += 1
    
    return count
