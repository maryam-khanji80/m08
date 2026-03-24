from ex3.CardFactory import CardFactory
from ex0.Card import Card
from ex1.SpellCard import SpellCard
import random

# Minimal concrete Card class for abstract Card
class BasicCard(Card):
    def play(self, game_state: dict) -> dict:
        return {"card": self.name, "status": "played"}

class FantasyCardFactory(CardFactory):

    def __init__(self):
        self.supported = {
            'creatures': ['dragon', 'goblin'],
            'spells': ['fireball'],
            'artifacts': ['mana_ring']
        }

    def create_creature(self, name_or_power=None) -> Card:
        templates = {
            'dragon': ('Fire Dragon', 5, 'legendary'),
            'goblin': ('Goblin Warrior', 2, 'common'),
        }
        key = name_or_power if name_or_power in templates else random.choice(list(templates))
        name, cost, rarity = templates[key]
        return BasicCard(name, cost, rarity)

    def create_spell(self, name_or_power=None) -> Card:
        templates = {
            'fireball': ('Lightning Bolt', 3, 'rare', 'damage')
        }
        key = name_or_power if name_or_power in templates else random.choice(list(templates))
        name, cost, rarity, effect = templates[key]
        return SpellCard(name, cost, rarity, effect)

    def create_artifact(self, name_or_power=None) -> Card:
        templates = {
            'mana_ring': ('Mana Ring', 1, 'uncommon')
        }
        key = name_or_power if name_or_power in templates else random.choice(list(templates))
        name, cost, rarity = templates[key]
        return BasicCard(name, cost, rarity)

    def create_themed_deck(self, size: int) -> dict:
        deck = []
        creators = [self.create_creature, self.create_spell, self.create_artifact]
        for i in range(size):
            deck.append(creators[i % 3]())
        return {
            'factory': 'FantasyCardFactory',
            'size': size,
            'cards': deck
        }

    def get_supported_types(self) -> dict:
        return self.supported