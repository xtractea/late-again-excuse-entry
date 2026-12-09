import os

LINE = "Sorry I'm late — my alarm snoozed me, my bus ghosted me, and my left shoe is still in a committed relationship with the couch."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
