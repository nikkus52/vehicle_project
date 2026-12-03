from models.vehicle import Vehicle


class ElectricCar(Vehicle):
    def __init__(
        self,
        brand: str,
        model: str,
        year: int,
        battery_capacity: float,
        range_km: int,
    ):
        super().__init__(brand, model, year)
        self.battery_capacity = battery_capacity
        self.range_km = range_km

    def get_info(self):
        return (
            f"Электромобиль: {self.brand} {self.model} ({self.year}), "
            f"батарея: {self.battery_capacity} кВт·ч, запас хода: {self.range_km} км, "
            f"скорость: {self.speed} км/ч"
        )

    def move(self):
        return (
            f"Электромобиль {self.brand} {self.model} бесшумно движется "
            f"со скоростью {self.speed} км/ч"
        )