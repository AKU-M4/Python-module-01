class PlantStats:
    """Plant statistics and factory class."""

    def __init__(self, name, height, age):
        """Initialize plant with name, height in cm, and age in days."""
        self.name = name
        self.height = height
        self.age = age

    def display_plants(self):
        """Print plant creation information."""
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


if __name__ == "__main__":

    plant_list = [
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120)
    ]
    count = 0
    print("=== Plant Factory Output ===")
    for name, height, age in plant_list:
        new_plant = PlantStats(name, height, age)

        new_plant.display_plants()
        count += 1
    print(f"\nTotal plants created: {count}")
