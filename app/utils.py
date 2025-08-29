def is_number(s):
    return s.isdigit()

def is_alpha(s):
    return s.isalpha()

def is_special(s):
    return not s.isalnum()

def alternate_caps(s):
    result = ""
    for i, c in enumerate(s[::-1]):
        result += c.upper() if i % 2 == 0 else c.lower()
    return result
