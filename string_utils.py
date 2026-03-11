def reverse_string(s):
    return s[::-1]

def capitalize_words(s):
    return " ".join(word.capitalize() for word in s.split())

def is_palindrome(s):
    s_clean = ''.join(filter(str.isalnum, s)).lower()
    return s_clean == s_clean[::-1]