from abc import ABC, abstractmethod
from typing import cast
from ex0.creature import Creature
from ex1.family1 import HealCapability
from ex1.family2 import TransformCapability


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception(f"Invalid Creature '{creature.creature_name}'"
                            " for this aggressive strategy")
        creaturee = cast(TransformCapability, creature)
        print(creaturee.transform())
        print(creature.attack())
        print(creaturee.revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception(f"Invalid Creature '{creature.creature_name}'"
                            " for this defensive strategy")
        creaturee = cast(HealCapability, creature)
        print(creature.attack())
        print(creaturee.heal())
