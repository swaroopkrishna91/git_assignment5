import random


def generate_random_code(length=12):
    """Generate a random alphanumeric code."""
    characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    return "".join(random.choice(characters) for _ in range(length))


def generate_random_codes(count=1, length=12):
    """Generate a list of random alphanumeric codes."""
    if count < 1:
        raise ValueError("count must be at least 1")
    if length < 1:
        raise ValueError("length must be at least 1")
    return [generate_random_code(length) for _ in range(count)]


if __name__ == "__main__":
    print("\n".join(generate_random_codes()))

