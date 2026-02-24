"""Exercise 4: Garden Security System."""


class SecurePlant:
    def __init__(self, name: str) -> None:
        self.name = name
        self.height = 0
        self.age = 0

    def set_height(self, height: int) -> None:
        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.height = height
            print(f"Height updated: {self.height}cm [OK]")

    def set_age(self, age: int) -> None:
        if age < 0:
            print("Security: Negative age rejected")
        else:
            self.age = age
            print(f"Age updated: {self.age} days [OK]")

    def get_height(self) -> int:
        return self.height

    def get_age(self) -> int:
        return self.age

    def get_info(self) -> str:
        return f"{self.name} ({self.height}cm, {self.age} days)"


def main() -> None:
    print("=== Garden Security System ===")
    plant = SecurePlant("Rose")
    print("Plant created: Rose")
    plant.set_height(25)
    plant.set_age(30)
    print()
    plant.set_height(-5)
    print()
    print("Current plant:", plant.get_info())

if __name__ == "__main__":
    main()
