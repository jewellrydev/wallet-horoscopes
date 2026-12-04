import os

LINE = "Wallet: a stranger's memecoin moons Tuesday, yours bleeds Thursday; by Sunday you'll call refreshing the chart at 3am 'research.'"


def main():
    # One line only, at most 140 characters, written exactly as-is.
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
