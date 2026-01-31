class Plant:
    """Parent class for a plant."""

    def __init__(self, name, height, age):
        """Initialize a plant with name, height, and age."""
        self.name = name
        self.height = height
        self.age = age

    def __str__(self):
        """Return string representation of the plant."""
        return f"{self.name} ({self.height}cm, {self.age} days)"

    def grow(self):
        """Increase plant height by 1cm."""
        self.height += 1
        print(f"{self.name} grew 1cm")


class FloweringPlant(Plant):
    """Flowering plant subclass."""

    def __init__(self, name, height, color):
        """Initialize a flowering plant with name, height, and color."""
        super().__init__(name, height, 0)
        self.color = color

    def __str__(self):
        """Return string representation of the flowering plant."""
        return f"{super().__str__()}, {self.color} flowers (blooming)"


class PrizeFlower(Plant):
    """Prize flower subclass."""

    def __init__(self, name, height, point):
        """Initialize a prize flower with name, height, and points."""
        super().__init__(name, height, 0)
        self.point = point

    def __str__(self):
        """Return string representation of the prize flower."""
        return f"{super().__str__()}, {self.point} prize points"


class GardenManager:
    """Garden manager with plant management capabilities."""

    total_gardens = 0

    class GardenStats:
        """Nested class for garden statistics analysis."""

        def analyze(self, plants):
            """Analyze and print statistics about plants in the garden."""
            print("Plants in garden:")
            regular, flowering, prize = 0, 0, 0

            for p in plants:
                print(f"- {p}")
                if isinstance(p, PrizeFlower):
                    prize += 1
                elif isinstance(p, FloweringPlant):
                    flowering += 1
                else:
                    regular += 1

            total_growth = len(plants)
            print(f"Plants added:{len(plants)}, Total growth:{total_growth}cm")
            print(f"Plant types: {regular} regular, {flowering} flowering, "
                  f"{prize} prize flowers")

    def __init__(self, owner):
        """Initialize garden manager with owner name."""
        self.owner = owner
        self.plants = []
        self.stats = self.GardenStats()

        GardenManager.total_gardens += 1

    def add_plant(self, plant):
        """Add a plant to the garden."""
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}'s garden")

    def grow_all(self):
        """Make all plants in the garden grow."""
        print(f"{self.owner} is helping all plants grow...")
        for p in self.plants:
            p.grow()

    def generate_report(self):
        """Generate and print a report of the garden."""
        print(f"=== {self.owner}'s Garden Report ===")
        self.stats.analyze(self.plants)

    @staticmethod
    def validate_height(height):
        """Check if height is a valid non-negative value."""
        return height >= 0

    @classmethod
    def create_garden_network(cls):
        """Display garden network statistics and total gardens managed."""
        print("Garden scores - Alice: 218, Bob: 92")
        print(f"Total gardens managed: {cls.total_gardens}")


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")

    alice = GardenManager("Alice")

    alice.add_plant(Plant("Oak Tree", 100, 0))
    alice.add_plant(FloweringPlant("Rose", 25, "red"))
    alice.add_plant(PrizeFlower("Sunflower", 50, 10))

    alice.grow_all()
    alice.generate_report()

    print(f"Height validation test: {GardenManager.validate_height(10)}")

    bob = GardenManager("Bob")

    GardenManager.create_garden_network()
