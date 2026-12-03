from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, brand: str, model: str, year: int):
        self.brand = brand
        self.model = model
        self.year = year
        self._speed = 0

    @property
    def speed(self) -> int:
        return self._speed

    @speed.setter
    def speed(self, value: int):
        if value < 0:
            raise ValueError("Скорость не может быть отрицательной")
        self._speed = value

    def accelerate(self, value: int):
        self.speed += value

    def brake(self, value: int):
        self.speed = max(0, self.speed - value)

    def stop(self):
        self.speed = 0

    def get_info(self):
        return f"{self.brand} {self.model} ({self.year}), скорость: {self.speed} км/ч"

    @abstractmethod
    def move(self):
        pass

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year}), текущая скорость: {self.speed} км/ч"