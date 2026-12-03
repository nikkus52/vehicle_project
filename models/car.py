from models.vehicle import Vehicle


class Car(Vehicle):
    def __init__(self, brand: str, model: str, year: int, doors: int) -> None:
        super().__init__(brand, model, year)
        self.doors = doors

    def get_info(self) -> str:
        return (
            f"Автомобиль: {self.brand} {self.model} ({self.year}), "
            f"дверей: {self.doors}, скорость: {self.speed} км/ч"
        )

    def move(self) -> str:
        return f"Автомобиль {self.brand} {self.model} едет по дороге со скоростью {self.speed} км/ч"