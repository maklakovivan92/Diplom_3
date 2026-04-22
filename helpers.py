import random
import string

# Генерация случайной строки
def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


# Генерация payload для регистрации пользователя
def generate_payload_email_password_name():
    return {
        "email": f"{generate_random_string()}@gmail.com",
        "password": generate_random_string(),
        "name": generate_random_string()
    }
