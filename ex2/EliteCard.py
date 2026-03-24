
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical

class EliteCard(Card , Combatable , Magical):
  def __init__(self, name , cost, rarity, attack_power, defense , mana , spells=None):
    super().__init__(name , cost , rarity)
    self.attack_power= attack_power
    self.defense = defense
    self.mana = mana
    self.spells = spells if spells else []

  def play(self, game_state: dict) -> dict:
    return {
        'card': self.name,
        'cost_paid': self.cost,
        'game_state': game_state
    }
  def attack(self, target) -> dict:
    return {
        'attacker': self.name,
        'target': target,
        'damage': self.attack_power,
        'combat_type': 'melee'
    }
  def defend(self, incoming_damage: int) -> dict:
    blocked = min(self.defense, incoming_damage)
    taken = incoming_damage - blocked
    self.mana = max(0 , self.mana - taken)
    return {
      'defender': self.name,
      'damage_taken': taken,
      'damage_blocked': blocked,
      'still_alive': taken < self.attack_power   # alive if not one-shot

    }
  def get_combat_stats(self) -> dict:
    return {
      'name': self.name,
      'attack_power': self.attack_power,
      'defense': self.defense
    }
  #Magical
  def cast_spell(self, spell_name: str, targets: list) -> dict:
    return {
      "caster": self.name,
      "spell": spell_name,
      "targets": targets,
      "mana_used": self.mana
      }
  def channel_mana(self, amount: int) -> dict:
        self.mana += amount
        return {
            "channeled": amount,
            "total_mana": self.mana
        }
  def get_magic_stats(self) -> dict:
        return {
            "mana": self.mana
        }