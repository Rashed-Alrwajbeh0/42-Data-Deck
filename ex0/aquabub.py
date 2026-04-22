from .creature import Creature


class Aquabub(Creature):
    def __init__(self, Name: str, Type: str) -> None:
        super().__init__(Name, Type)

    def attack(self) -> str:
        return f"{self.creature_name} uses Water Gun!"
