class Plant:
    """Plant with security validation for height and age."""

    def __init__(self, name, height, age):
        """Initialize a Plant with name, height, and age."""
        self.name = name
        self._height = height
        self._age = age

    def get_height(self):
        """Return the current height of the plant in cm."""
        return self._height

    def set_height(self, height):
        """Set the height of the plant, rejecting negative values."""
        if height < 0:
            msg = f"Invalid operation attempted: height {height}cm [REJECTED]"
            print(msg)
            print("Security: Negative height rejected")
        else:
            self._height = height
            print(f"Height updated successfully: {self._height}cm [OK]")

    def get_age(self):
        """Return the current age of the plant in days."""
        return self._age

    def set_age(self, age):
        """Set the age of the plant, rejecting negative values."""
        if age < 0:
            msg = f"Invalid operation attempted: age {age}days [REJECTED]"
            print(msg)
            print("Security: Negative age rejected")
        else:
            self._age = age
            print(f"Age updated successfully: {self._age}days [OK]")


if __name__ == "__main__":
    print("=== Garden Security System ===")

    plant = Plant("Rose", 5, 10)
    plant.set_height(0)
    plant.set_age(0)

    status = (f"Current plant: {plant.name} "
              f"({plant.get_age()}days, {plant.get_height()}cm)")
    print(status)
