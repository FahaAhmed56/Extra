def main():
    name = input("What is your name? ").strip()
    if not name:
        name = "there"
    print(f"Hello, {name}! Welcome to Python.")


if __name__ == "__main__":
    main()
