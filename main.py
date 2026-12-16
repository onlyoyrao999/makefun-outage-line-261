import os

LINE = "3:04 a.m.: service down, coffee up. The database and cache disagree; we're calmly refereeing until sunrise."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
