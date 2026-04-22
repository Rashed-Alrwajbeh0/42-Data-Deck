from ex2 import AggressiveStrategy, DefensiveStrategy, NormalStrategy
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0 import FlameFactory, AquaFactory
from ex0.factory import CreatureFactory
from ex2.strategys import BattleStrategy


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]):
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved\n")
    idx = 1
    for i, s in opponents:
        for z, x in opponents[idx:]:
            creature_1 = i.create_base()
            creature_2 = z.create_base()
            print("* Battle *")
            print(creature_1.describe())
            print("vs.")
            print(creature_2.describe())
            print("now fight!")
            try:
                s.act(creature_1)
                x.act(creature_2)
            except Exception as e:
                print(f"Battle error, aborting tournament: {e}")
            print()
        idx += 1


normal: NormalStrategy = NormalStrategy()
aggressive: AggressiveStrategy = AggressiveStrategy()
defensive: DefensiveStrategy = DefensiveStrategy()
flame_factory: FlameFactory = FlameFactory()
aqua_factory: AquaFactory = AquaFactory()
heal_factory: HealingCreatureFactory = HealingCreatureFactory()
transform_factory: TransformCreatureFactory = TransformCreatureFactory()
print("Tournament 0 (basic)")
print("[ (Flameling+Normal), (Healing+Defensive) ]")
lst1 = [(flame_factory, normal), (heal_factory, defensive)]
battle(lst1)
print("Tournament 1 (error)")
print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
lst2 = [(flame_factory, aggressive), (heal_factory, defensive)]
battle(lst2)
print("Tournament 2 (multiple)")
print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
lst3 = [(aqua_factory, normal), (heal_factory, defensive),
        (transform_factory, aggressive)]
battle(lst3)
