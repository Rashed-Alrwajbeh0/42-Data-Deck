from .factory import CreatureFactory
from .flameling import Flameling
from .pyrodon import Pyrodon


class FlameFactory(CreatureFactory):
    def create_base(self, Name: str = "Flameling",
                    Type: str = "Fire") -> Flameling:
        return Flameling(Name, Type)

    def create_evolved(self, Name: str = "Pyrodon",
                       Type: str = "Fire/Flying") -> Pyrodon:
        return Pyrodon(Name, Type)
