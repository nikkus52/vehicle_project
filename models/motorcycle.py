from models.vehicle import Vehicle


class Motorcycle(Vehicle):
    def __init__(self, brand: str, model: str, year: int, has_sidecar: bool):
        super().__init__(brand, model, year)
        self.has_sidecar = has_sidecar

    def get_info(self):
        sidecar_text = "с коляской" if self.has_sidecar else "без коляски"
        return (
            f"Мотоцикл: {self.brand} {self.model} ({self.year}), "
            f"{sidecar_text}, скорость: {self.speed} км/ч"
        )

    def move(self) -> str:
        return f"Мотоцикл {self.brand} {self.model} мчится по трассе со скоростью {self.speed} км/ч"