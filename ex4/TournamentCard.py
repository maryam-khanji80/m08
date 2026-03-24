from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):

    def __init__(self, name: str, cost: int, rarity: str,
                 attack_power: int, health: int, card_id: str):
        super().__init__(name, cost, rarity)
        self.card_id      = card_id
        self.name         = name
        self.attack_power = attack_power
        self.health       = health
        self.defense      = health        # defense derived from health
        self.wins         = 0
        self.losses       = 0
        self.rating       = 1200
        self.interfaces   = ['Card', 'Combatable', 'Rankable']

    # ── Card abstract method ─────────────────────────────────

    def play(self, game_state: dict) -> dict:
        opponent = game_state['opponent']
        return self.attack(opponent)

    # ── Combatable methods ───────────────────────────────────

    def attack(self, target) -> dict:
        # Higher rating wins; on a tie the attacker wins
        if self.rating >= target.rating:
            winner, loser = self, target
        else:
            winner, loser = target, self

        winner.update_wins(1)
        loser.update_losses(1)
        winner.calculate_rating()
        loser.calculate_rating()

        return {
            "winner":        winner.card_id,
            "loser":         loser.card_id,
            "winner_rating": winner.rating,
            "loser_rating":  loser.rating,
        }

    def defend(self, incoming_damage: int) -> dict:
        blocked = min(self.defense, incoming_damage)
        taken   = incoming_damage - blocked
        # Reduce health, not mana (mana doesn't exist on this card)
        self.health = max(0, self.health - taken)
        return {
            'defender':       self.name,
            'damage_taken':   taken,
            'damage_blocked': blocked,
            'still_alive':    self.health > 0,
        }

    def get_combat_stats(self) -> dict:
        return {
            'name':         self.name,
            'attack_power': self.attack_power,
            'defense':      self.defense,
        }

    # ── Rankable methods ─────────────────────────────────────

    def calculate_rating(self) -> int:
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating += 16

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.rating -= 16

    def get_rank_info(self) -> dict:
        return {
            'wins':   self.wins,
            'losses': self.losses,
            'rating': self.rating,
        }


    def get_tournament_stats(self) -> dict:
        return {
            'card_id': self.card_id,
            'name':    self.name,
            'wins':    self.wins,
            'losses':  self.losses,
            'rating':  self.rating,
        }
