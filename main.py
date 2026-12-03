from garage import Garage
from models.car import Car
from models.electric_car import ElectricCar
from models.motorcycle import Motorcycle
from models.truck import Truck


def main() -> None:
    garage = Garage()

    car = Car("Toyota", "Camry", 2024, doors=4)
    truck = Truck("Volvo", "FH16", 2021, max_load=25.0)
    moto = Motorcycle("Yamaha", "MT-07", 2023, has_sidecar=False)
    ev = ElectricCar("Tesla", "Model 3", 2025, battery_capacity=75.0, range_km=560)

    car.accelerate(80)
    truck.accelerate(60)
    moto.accelerate(110)
    ev.accelerate(95)

    vehicles = [car, truck, moto, ev]

    for vehicle in vehicles:
        garage.add_vehicle(vehicle)

    print("=== Все транспортные средства в гараже ===")
    garage.show_all()

    print("\n=== Движение (полиморфизм) ===")
    for vehicle in vehicles:
        print(vehicle.move())

    print("\n=== Поиск по марке 'Tesla' ===")
    for vehicle in garage.find_by_brand("Tesla"):
        print(vehicle.get_info())


if __name__ == "__main__":
    main()