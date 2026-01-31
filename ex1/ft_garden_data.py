class PlantSpecs:
    """Plant specifications class."""

    def __init__(self, name, height, age):
        """Initialize plant specifications with name, height, and age."""
        self.name = name
        self.height = height
        self.age = age


if __name__ == "__main__":
    plant = PlantSpecs("Lilac", "70cm", "10 days")
    print(f"{plant.name}")
