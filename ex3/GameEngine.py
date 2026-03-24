from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy

class GameEngine:

    def __init__(self):
        self._factory: CardFactory = None
        self._strategy: GameStrategy = None
        self._turns_simulated = 0
        self._total_damage = 0
        self._cards_created = 0
        self._hand: list = []

    def configure_engine(self, factory: CardFactory, strategy: GameStrategy) -> None:
        self._factory = factory
        self._strategy = strategy
        self._hand = [
            self._factory.create_creature('dragon'),
            self._factory.create_creature('goblin'),
            self._factory.create_spell('fireball'),
        ]
        self._cards_created = len(self._hand)

    def simulate_turn(self) -> dict:
        if not self._factory or not self._strategy:
            raise RuntimeError("Engine not configured")

        battlefield = [{"name": "Enemy Player"}]
        result = self._strategy.execute_turn(self._hand, battlefield)

        self._turns_simulated += 1
        self._total_damage += result.get("damage_dealt", 0)

        return {"strategy": self._strategy.get_strategy_name(), "actions": result}

    def get_engine_status(self) -> dict:
        return {
            "turns_simulated": self._turns_simulated,
            "strategy_used": self._strategy.get_strategy_name() if self._strategy else None,
            "total_damage": self._total_damage,
            "cards_created": self._cards_created
        }