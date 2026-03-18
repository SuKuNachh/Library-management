import re

def is_valid_phone_number(phone):
    # Pattern: Start with 98 or 97, followed by exactly 8 digits
    pattern = r'^(98|97)\d{8}$'
    return bool(re.match(pattern, phone))