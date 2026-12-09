def ft_harvest_total() -> None:
    total: int = 0
    i: int = 0
    while i < 3:
        day_harvest = int(input(f"Day {i + 1} harvest: "))
        total += day_harvest
        i += 1
    print(f"Total harvest: {total}")
