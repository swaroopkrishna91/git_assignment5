import secrets
import string

length = 12
characters = string.ascii_letters + string.digits
code = ''.join(secrets.choice(characters) for _ in range(length))

print(code)
