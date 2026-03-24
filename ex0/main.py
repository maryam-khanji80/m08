from ex0.CreatureCard import CreatureCard

def main():

    print("=== DataDeck Card Foundation ===")
    print("Testing Abstract Base Class Design:\n")


    card1 = CreatureCard("fire Dragon" , 5 , "Legendery", 7,5)


    print("CreatureCard Info:\n")
    print(card1.get_card_info())

    available_mana = 6
    available_mana = 6
    print(f"\nPlaying {card1.name} with {available_mana} mana available:")
    print("Playable:", card1.is_playable(available_mana))
    print("Play result:", card1.play({}))

    target = "Goblin Warrior"
    print(f"\n{card1.name} attacks {target}:")
    print("Attack result:", card1.attack_target(target))

    available_mana = 3
    print(f"\nTesting insufficient mana ({available_mana} available):")
    print("Playable:", card1.is_playable(available_mana))

    print("\nAbstract pattern successfully demonstrated!")

if __name__ == "__main__":
    main()