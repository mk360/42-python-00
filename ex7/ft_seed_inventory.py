def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    descriptive_string = ""
    if unit not in ("packets", "grams", "area"):
        print("Unknown unit type")
    elif unit == "area":
        descriptive_string = f"covers {quantity} square meters"
    elif unit == "grams":
        descriptive_string = f"{quantity} grams total"
    else:
        descriptive_string = f"{quantity} packets available"
    if unit in ("packets", "grams", "area"):
        print(f"{seed_type.capitalize()} seeds: {descriptive_string}")
