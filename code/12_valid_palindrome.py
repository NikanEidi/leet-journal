m_text = "A, b a!"

def is_palindrome(m_text):
    p_left = 0
    p_right = len(m_text) - 1
    while p_left < p_right:
        if not m_text[p_right].isalnum():
            p_right -= 1
            continue
        if not m_text[p_left].isalnum():
            p_left += 1
            continue
        if m_text[p_left].lower() ==  m_text[p_right].lower():
            p_left += 1
            p_right -= 1
        else:
            return False
    return True 

print(is_palindrome(m_text))
            
