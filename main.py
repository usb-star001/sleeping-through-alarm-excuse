import os

LINE = "Sorry boss, my flatmate heard my 6:15 alarm, knocked twice. Sleep-me mumbled 'I'll present.' Woke at 9:40. I present at ten. No slides."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
