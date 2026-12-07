def print_recursive(day: int, max_days: int):
    if day <= max_days:
        print(f"Day {day}")
        print_recursive(day + 1, max_days)
    else:
        print("Harvest time!")


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    print_recursive(1, days)
