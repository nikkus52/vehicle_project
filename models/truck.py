from models.vehicle import Vehicle


class Truck(Vehicle):
    def __init__(self, brand: str, model: str, year: int, max_load: float):
        super().__init__(brand, model, year)
        self.max_load = max_load

    def get_info(self):
        return (
            f"Грузовик: {self.brand} {self.model} ({self.year}), "
            f"грузоподъёмность: {self.max_load} т, скорость: {self.speed} км/ч"
        )

    def move(self) -> str:
        return f"Грузовик {self.brand} {self.model} везёт груз со скоростью {self.speed} км/ч"