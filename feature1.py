import random


def generate_random_code(length=12):
    """Generate a random alphanumeric code."""
    characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    return "".join(random.choice(characters) for _ in range(length))


if __name__ == "__main__":
    print(generate_random_code())
 
