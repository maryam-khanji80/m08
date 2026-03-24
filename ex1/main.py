from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck

def main():
    print("=== DataDeck Deck Builder ===\n")
    print("Building deck with different card types...")

    deck = Deck()

    creature1 = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    spell1 = SpellCard("Lightning Bolt", 3, "Common", "damage")
    artifact1 = ArtifactCard("Mana Crystal", 2, "Rare", 10, "+1 mana per turn")

    deck.add_card(creature1)
    deck.add_card(spell1)
    deck.add_card(artifact1)

    print("Deck stats:", deck.get_deck_stats())

    deck.shuffle()

    print("\nDrawing and playing cards:\n")

    for _ in range(3):
        card = deck.draw_card()
        if card:
            print(f"Drew: {card.name} ({card.__class__.__name__.replace('Card', '')})")
            print("Play result:", card.play({}))

    print("\nPolymorphism in action: Same interface, different card behaviors!")


if __name__ == "__main__":
    main()