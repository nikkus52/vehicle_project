from models.vehicle import Vehicle


class Garage:
    def __init__(self):
        self.vehicles: list[Vehicle] = []

    def add_vehicle(self, vehicle: Vehicle):
        self.vehicles.append(vehicle)

    def remove_vehicle(self, vehicle: Vehicle):
        if vehicle in self.vehicles:
            self.vehicles.remove(vehicle)

    def show_all(self):
        if not self.vehicles:
            print("Гараж пуст.")
            return
        for vehicle in self.vehicles:
            print(vehicle.get_info())

    def find_by_brand(self, brand: str):
        return [
            vehicle
            for vehicle in self.vehicles
            if vehicle.brand.lower() == brand.lower()
        ]