from ex2.EliteCard import EliteCard
from ex2.Combatable import Combatable
from ex2.Magical import Magical
from ex0.Card import Card

def main():
    print("=== DataDeck Ability System ===")

    # Create the card with values that match the expected output
    arcane_warrior = EliteCard(
        name="Arcane Warrior",
        cost=3,
        rarity="legendary",
        attack_power=5,
        defense=3,
        mana=8,
        spells=["Fireball"]
    )

    # Show capabilities per interface
    print("\nEliteCard capabilities:")
    print(f"  - Card: {['play', 'get_card_info', 'is_playable']}")
    print(f"  - Combatable: {['attack', 'defend', 'get_combat_stats']}")
    print(f"  - Magical: {['cast_spell', 'channel_mana', 'get_magic_stats']}")


    print(f"\nPlaying {arcane_warrior.name} (Elite Card):")

    print("\n  Combat phase:")
    attack_result = arcane_warrior.attack("Enemy")
    print(f"    Attack result: {attack_result}")

    defense_result = arcane_warrior.defend(5)
    print(f"    Defense result: {defense_result}")

    print("\n  Magic phase:")
    spell_result = arcane_warrior.cast_spell("Fireball", ["Enemy1", "Enemy2"])
    print(f"    Spell cast: {spell_result}")

    mana_result = arcane_warrior.channel_mana(3)
    print(f"    Mana channel: {mana_result}")

    print("\nMultiple interface implementation successful!")

if __name__ == "__main__":
    main()