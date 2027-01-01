def check_password(password):
    if len(password)>8:
        return "Storng"
    else:
        return "Weak"

result =check_password("python123")
print(result)