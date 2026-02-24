class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name: str = name
        self.height: int = height
        self.age: int = age
    def display_info(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

def main() -> None:
    plant1: Plant = Plant("Rose", 25, 30)
    plant2: Plant = Plant("Sunflower", 80, 45)
    plant3: Plant = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    plant1.display_info()
    plant2.display_info()
    plant3.display_info()

if __name__ == "__main__":
    main()
