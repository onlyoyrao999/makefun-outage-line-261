import os

ENTRY = '3:04 a.m. update: the database is awake, the cache is lying, and we are politely asking both to reconcile before sunrise.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
