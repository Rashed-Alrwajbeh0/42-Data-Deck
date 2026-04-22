from ex0.creature import Creature
from ex0.factory import CreatureFactory
from abc import ABC, abstractmethod


class HealCapability(ABC):
    @abstractmethod
    def heal(self) -> str:
        pass


class Sproutling(Creature, HealCapability):
    def __init__(self, Name: str, Type: str) -> None:
        super().__init__(Name, Type)

    def attack(self) -> str:
        return f"{self.creature_name} uses Vine Whip!"

    def heal(self) -> str:
        return "Sproutling heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    def __init__(self, Name: str, Type: str) -> None:
        super().__init__(Name, Type)

    def attack(self) -> str:
        return f"{self.creature_name} uses Petal Dance!"

    def heal(self) -> str:
        return "Bloomelle heals itself and others for a large amount"


class HealingCreatureFactory(CreatureFactory):
    def create_base(self, Name: str = "Sproutling",
                    Type: str = "Grass") -> Sproutling:
        return Sproutling(Name, Type)

    def create_evolved(self, Name: str = "Bloomelle",
                       Type: str = "Grass/Fairy") -> Bloomelle:
        return Bloomelle(Name, Type)
