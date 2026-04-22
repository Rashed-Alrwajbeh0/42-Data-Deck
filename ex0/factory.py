from .creature import Creature
from abc import ABC, abstractmethod


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self, Name: str = "Default",
                    Type: str = "Default") -> Creature:
        pass

    @abstractmethod
    def create_evolved(self, Name: str = "Default",
                       Type: str = "Default") -> Creature:
        pass
