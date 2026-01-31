class Plant:
    """Base plant class."""

    def __init__(self, name, age, height):
        """Initialize a plant with name, age, and height."""
        self.name = name
        self.age = age
        self.height = height

    def print_elements(self):
        """Print each attribute of the plant object."""
        i = 0
        for element in self.__dict__.values():
            if i == 1:
                print(f"({type(self).__name__})", end=": |")
            print(f"{element}", end=" |")
            i += 1
        print("")


class Flower(Plant):
    """Flower plant subclass."""

    def __init__(self, name, age, height, color):
        """Initialize a flower with name, age, height, and color."""
        super().__init__(name, age, height)
        self.color = color

    def blooming(self):
        """Check if flower is blooming based on age."""
        num = int(self.age[:2])
        if num > 15:
            print(f"The {self.name} is blooming perfet\n")
        else:
            print(f"The {self.name} is still yet to bloom\n")


class Tree(Plant):
    """Tree plant subclass."""

    def __init__(self, name, age, height, trunk_diameter):
        """Initialize a tree with name, age, height, and trunk diameter."""
        super().__init__(name, age, height)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        """Calculate and print the shade area provided by the tree."""
        shade_height = int(self.height[:2])
        if shade_height > 0:
            tree_shade = int(shade_height / 6.4)
            print(f"{self.name} provides {tree_shade}square meters of shade\n")
        else:
            print(f"{self.name} currently provides no shade\n")


class Vegetables(Plant):
    """Vegetables plant subclass."""

    def __init__(self, name, age, height, harvest_season, nutritional_value):
        """Initialize a vegetable with name, age, height, harvest season,
        and nutritional value."""
        super().__init__(name, age, height)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def print_nutr_value(self):
        """Print the nutritional value of the vegetable."""
        print(f"{self.name} is rich in {self.nutritional_value}")


if __name__ == "__main__":

    rose = Flower("Sunflower", "25 days", "120 cm", "yellow color")
    rose.print_elements()
    rose.blooming()

    oak = Tree("Oak", "1825 days", "500cm", "50cm diameter")
    oak.print_elements()
    oak.produce_shade()

    tomato = Vegetables("Tomato", "90 days", "80cm", "summer", "Vitamin C")
    tomato.print_elements()
    tomato.print_nutr_value()
