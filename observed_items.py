def observed():
    # A set keeps one copy of each item, even when it is seen twice.
    observations = {"Car", "Sky Scraper", "Sky Scraper", "Bike", "House", "House"}
    return observations


def run_task1():
    print(observed())


def observed_items():
    observations = []

    # Keep repeated entries so each sighting contributes to the count.
    for _ in range(7):
        item = input("Please enter an observation:\n")
        observations.append(item)

    return observations


def run_task2():
    print("Counting observations...")
    observations = observed_items()
    counts = set()

    # Repeated items produce identical tuples, which the set stores only once.
    for item in observations:
        counts.add((item, observations.count(item)))

    print()
    for item, count in counts:
        unit = "time" if count == 1 else "times"
        print(f"{item} observed {count} {unit}.")


if __name__ == "__main__":
    run_task2()