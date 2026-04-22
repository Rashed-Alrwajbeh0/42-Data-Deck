from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, Name: str, Type: str) -> None:
        self.creature_name: str = Name
        self.creature_type: str = Type

    @abstractmethod
    def attack(self) -> str:
        ...

    def describe(self) -> str:
        return f"{self.creature_name} is a {self.creature_type} type Creature"
