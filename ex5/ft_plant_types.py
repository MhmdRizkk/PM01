class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int,
                 color: str) -> None:
        super().__init__(name, height, age)
        self.color = color.lower()

    def get_info(self) -> str:
        return (f"{self.name} (Flower): "
                f"{self.height}cm, {self.age} days, "
                f"{self.color} color")

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def get_info(self) -> str:
        return (f"{self.name} (Tree): "
                f"{self.height}cm, {self.age} days, "
                f"{self.trunk_diameter}cm diameter")

    def produce_shade(self) -> None:
        shade_area = int(self.trunk_diameter * 1.56)
        print(f"{self.name} provides {shade_area} square meters of shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season.lower()
        self.nutritional_value = nutritional_value

    def get_info(self) -> str:
        return (f"{self.name} (Vegetable): "
                f"{self.height}cm, {self.age} days, "
                f"{self.harvest_season} harvest")

    def show_nutrition(self) -> None:
        print(f"{self.name} is rich in {self.nutritional_value.lower()}")


def main() -> None:
    rose = Flower("Rose", 25, 30, "Red")
    oak = Tree("Oak", 500, 1825, 50)
    tomato = Vegetable("Tomato", 80, 90, "Summer", "Vitamin C")
    print("=== Garden Plant Types ===")
    print()
    print(rose.get_info())
    rose.bloom()
    print()
    print(oak.get_info())
    oak.produce_shade()
    print()
    print(tomato.get_info())
    tomato.show_nutrition()


if __name__ == "__main__":
    main()
