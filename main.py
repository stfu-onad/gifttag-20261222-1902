import os

TEXT = "To: Grandma. From: Grandpa's dentures. We met our twins inside the turkey. Next year: separate tables, please."

def main():
    # Gate: 1-120 characters, not only whitespace.
    assert 1 <= len(TEXT) <= 120 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
