from .aquabub import Aquabub
from .torragon import Torragon
from .factory import CreatureFactory


class AquaFactory(CreatureFactory):
    def create_base(self, Name: str = "Aquabub",
                    Type: str = "Water") -> Aquabub:
        return Aquabub(Name, Type)

    def create_evolved(self, Name: str = "Torragon",
                       Type: str = "Water") -> Torragon:
        return Torragon(Name, Type)
