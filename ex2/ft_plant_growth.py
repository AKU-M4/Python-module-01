class PlantStats:
    """Plant statistics and growth tracking."""

    def __init__(self, name, age, height):
        """Initialize plant with name, age, and height."""
        self.name = name
        self.age = age
        self.height = height

    def grow(self):
        """Increase plant height by 2cm."""
        self.height += 2

    def age_plant(self):
        """Increment plant age by 1 day."""
        self.age += 1

    def get_info(self):
        """Print plant information: name, height, and age."""
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    plant = PlantStats("Lilac", 50, 25)
    pre_height = plant.height
    print("=== Day 1 ===")

    plant.get_info()
    for i in range(6):
        plant.grow()
        plant.age_plant()

    print("=== Day 7 ===")
    curr_height = plant.height
    plant.get_info()
    print(f"\nGrowth this week: {curr_height - pre_height}cm")
