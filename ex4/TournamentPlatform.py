from ex4.TournamentCard import TournamentCard


class TournamentPlatform:

    def __init__(self):
        self.cards = {}
        self.matches_played = 0

    def register_card(self, card: TournamentCard) -> str:
        self.cards[card.card_id] = card
        return card.card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        card1  = self.cards[card1_id]
        card2  = self.cards[card2_id]
        result = card1.play({"opponent": card2})
        self.matches_played += 1
        return result

    def get_leaderboard(self) -> list:
        return sorted(self.cards.values(), key=lambda c: c.rating, reverse=True)

    def generate_tournament_report(self) -> dict:
        total_cards = len(self.cards)
        avg_rating  = sum(c.rating for c in self.cards.values()) // total_cards
        return {
            "total_cards":     total_cards,
            "matches_played":  self.matches_played,
            "avg_rating":      avg_rating,
            "platform_status": "active",
        }
