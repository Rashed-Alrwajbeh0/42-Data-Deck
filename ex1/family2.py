from ex0.creature import Creature
from ex0.factory import CreatureFactory
from abc import ABC, abstractmethod


class TransformCapability(ABC):
    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass


class Shiftling(Creature, TransformCapability):
    def __init__(self, Name: str, Type: str) -> None:
        super().__init__(Name, Type)
        self.attribute: str = "normal"

    def transform(self) -> str:
        self.attribute = "transformed"
        return f"{self.creature_name} shifts into a sharper form!"

    def revert(self) -> str:
        self.attribute = "normal"
        return f"{self.creature_name} returns to normal."

    def attack(self) -> str:
        if self.attribute == "transformed":
            return f"{self.creature_name} performs a boosted strike!"
        return f"{self.creature_name} attacks normally."


class Morphagon(Creature, TransformCapability):
    def __init__(self, Name: str, Type: str) -> None:
        super().__init__(Name, Type)
        self.attribute: str = "normal"

    def transform(self) -> str:
        self.attribute = "transformed"
        return f"{self.creature_name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self.attribute = "normal"
        return f"{self.creature_name} stabilizes its form."

    def attack(self) -> str:
        if self.attribute == "transformed":
            return (f"{self.creature_name}"
                    " unleashes a devastating morph strike!")
        return f"{self.creature_name} attacks normally."


class TransformCreatureFactory(CreatureFactory):
    def create_base(self, Name: str = "Shiftling",
                    Type: str = "Normal") -> Shiftling:
        return Shiftling(Name, Type)

    def create_evolved(self, Name: str = "Morphagon",
                       Type: str = "Normal/Dragon") -> Morphagon:
        return Morphagon(Name, Type)
