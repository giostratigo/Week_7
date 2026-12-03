def short_pattern():
    pattern = {"sequence": "101", "occurrences": 5}
    return pattern


def medium_pattern():
    pattern = {"sequence": "111000", "occurrences": 25}
    return pattern


def long_pattern():
    pattern = {"sequence": "1100110011001100", "occurrences": 50}
    return pattern


def run_task3():
    print("Analysing patterns...")

    # Each label points to a dictionary containing the sequence and its count.
    patterns = {
        "short sequence": short_pattern(),
        "medium sequence": medium_pattern(),
        "long sequence": long_pattern(),
    }

    # items() gives us both the label and the pattern on each iteration.
    for label, pattern in patterns.items():
        print(f"{label}: {pattern}")


if __name__ == "__main__":
    run_task3()