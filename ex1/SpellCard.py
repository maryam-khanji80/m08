from ex0.Card import Card

class SpellCard(Card):
  def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
    super().__init__(name , cost ,rarity)
    self.effect_type = effect_type
  def play(self, game_state: dict) -> dict:
    return{
      "card_played":self.name,
      "mana_used":self.cost,
      "effect": self.resolve_effect(game_state.get("targets", []))
    }
  def resolve_effect(self, targets: list) -> dict:
    if self.effect_type == "damage":
      return f"Deal {self.cost} damage to target"
    elif self.effect_type == "heal":
      return f"Heal {self.cost} health to target"
    elif self.effect_type == "buff":
      return f"Buff target by {self.cost}"
    elif self.effect_type == "debuff":
      return f"Debuff target by {self.cost}"
    else:
      return "No effect"

  def get_card_info(self) -> dict:
    info = super().get_card_info()
    info["type"] = "Spell"
    info["effect_type"] = self.effect_type
    return info