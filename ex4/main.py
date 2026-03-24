from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main() -> None:
    print("=== DataDeck Tournament Platform ===")

    platform = TournamentPlatform()

    print("Registering Tournament Cards...\n")

    card1 = TournamentCard("Fire Dragon", 5, "Legendary", 7, 5, "dragon_001")  # fixed typo
    card2 = TournamentCard("Ice Wizard",  4, "rare",      3, 4, "wizard_001")

    platform.register_card(card1)
    platform.register_card(card2)
    card2.rating = 1150

    for card in [card1, card2]:
        print(f"{card.name} (ID: {card.card_id}):")
        print(f"- Interfaces: {card.interfaces}")
        print(f"- Rating: {card.rating}")
        print(f"- Record: {card.wins}-{card.losses}")

    print("\nCreating tournament match...")

    result = platform.create_match("dragon_001", "wizard_001")
    print("Match result:", result)

    print("\nTournament Leaderboard:")
    leaderboard = platform.get_leaderboard()
    for rank, card in enumerate(leaderboard, start=1):
        print(f"{rank}. {card.name} - Rating: {card.rating} ({card.wins}-{card.losses})")

    report = platform.generate_tournament_report()
    print("Platform Report:", report)

    print("\n=== Tournament Platform Successfully Deployed! ===")


if __name__ == "__main__":
    main()
