from typing import List
from ex0.Card import Card
import random

class Deck:
  def __init__(self):
    self.cards: List[Card] = []  # start with an empty deck
  def add_card(self, card : Card) -> None:
    self.cards.append(card)
  def remove_card(self, card_name :str) -> bool:
    for i , card in enumerate(self.cards):
      if card.name == card_name:
        del self.cards[i]
        return True
    return False
  def shuffle(self) -> None:
    random.shuffle(self.cards)
  def draw_card(self) -> Card:
    if self.cards:
      return self.cards.pop(0)  # remove and return the first card
    return None #if empty none

  def get_deck_stats(self) -> dict:
    stats = {
        "total_cards": len(self.cards),
        "creatures": sum(1 for c in self.cards if c.__class__.__name__ == "CreatureCard"),
        "spells": sum(1 for c in self.cards if c.__class__.__name__ == "SpellCard"),
        "artifacts": sum(1 for c in self.cards if c.__class__.__name__ == "ArtifactCard"),
        "avg_cost": round(sum(c.cost for c in self.cards) / len(self.cards), 1) if self.cards else 0
  }
    return stats