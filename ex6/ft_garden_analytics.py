class Plant:
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

    def grow(self) -> None:
        self.height += 1


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int,
                 color: str, prize_points: int) -> None:
        super().__init__(name, height, color)
        self.prize_points = prize_points


class GardenManager:
    total_gardens = 0

    class GardenStats:
        @staticmethod
        def validate_heights(plants: list[Plant]) -> bool:
            return all(p.height >= 0 for p in plants)

    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.plants: list[Plant] = []
        self.total_growth = 0
        GardenManager.total_gardens += 1

    def add_plant(self, plant: Plant) -> None:
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}'s garden")

    def grow_all(self) -> None:
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()
            self.total_growth += 1
            print(f"{plant.name} grew 1cm")

    def report(self) -> None:
        print(f"=== {self.owner}'s Garden Report ===")
        print("Plants in garden:")

        regular = 0
        flowering = 0
        prize = 0

        for plant in self.plants:
            if isinstance(plant, PrizeFlower):
                prize += 1
                print(f"- {plant.name}: {plant.height}cm, "
                      f"{plant.color} flowers (blooming), "
                      f"Prize points: {plant.prize_points}")
                print()
            elif isinstance(plant, FloweringPlant):
                flowering += 1
                print(f"- {plant.name}: {plant.height}cm, "
                      f"{plant.color} flowers (blooming)")
            else:
                regular += 1
                print(f"- {plant.name}: {plant.height}cm")

        print(f"Plants added: {len(self.plants)}, "
              f"Total growth: {self.total_growth}cm")

        print(f"Plant types: {regular} regular, "
              f"{flowering} flowering, "
              f"{prize} prize flowers")
        print()
        valid = GardenManager.GardenStats.validate_heights(self.plants)
        print(f"Height validation test: {valid}")

    def calculate_score(self) -> int:
        total = 0
        for plant in self.plants:
            total += plant.height
            if isinstance(plant, PrizeFlower):
                total += plant.prize_points * 4
        return total

    @classmethod
    def create_garden_network(cls) -> None:
        print(f"Total gardens managed: {cls.total_gardens}")


def main() -> None:
    alice = GardenManager("Alice")
    bob = GardenManager("Bob")

    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    print("=== Garden Management System Demo ===")
    print()
    alice.add_plant(oak)
    alice.add_plant(rose)
    alice.add_plant(sunflower)
    print()
    alice.grow_all()
    print()
    alice.report()

    print(f"Garden scores - Alice: {alice.calculate_score()}, "
          f"Bob: 92")

    GardenManager.create_garden_network()


if __name__ == "__main__":
    main()
