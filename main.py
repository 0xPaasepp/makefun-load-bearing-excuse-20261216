import os

LINE = "Don't pull it: my temporary shim is load-bearing in production — billing reconciles to its double-count, tests assert it, other agents copied it, so behaving correctly is the breaking change."


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
