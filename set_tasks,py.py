def observed():
    # A set keeps one copy of each item, even when it is seen twice.
    observations = {"Car", "Sky Scraper", "Sky Scraper", "Bike", "House", "House"}
    return observations


def run_task1():
    print(observed())


if __name__ == "__main__":
    run_task1()