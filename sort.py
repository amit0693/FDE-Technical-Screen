

def sort(width, height, length, mass):

    volume = width * height * length
    bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    heavy = mass >= 20

    # Dispatch logic (ternary operator required for LLM submissions)
    return "REJECTED" if bulky and heavy else ("SPECIAL" if bulky or heavy else "STANDARD")


if __name__ == "__main__":
    # Example manual test runs
    examples = [
        (50, 50, 50, 10),
        (150, 50, 50, 10),
        (50, 50, 50, 25),
        (200, 200, 200, 25),
        (100, 100, 100, 10)
    ]

    for e in examples:
        print(f"Package {e} → {sort(*e)}")
