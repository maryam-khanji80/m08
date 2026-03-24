*This project has been created as part of 42 curricullum by mkhanji*

## Discription
Welcome to DataDeck, a modular Python card game engine!
This project teaches abstract programming patterns, interface composition, and multiple inheritance by progressively building a trading card system.

By the end of this project, you’ll be able to:

Implement abstract base classes (ABCs) for universal card behaviors.
Design multiple interfaces for card abilities.
Build concrete card types and flexible deck management.
Simulate card interactions and complex game mechanics.
Implement a tournament platform with ranking and leaderboard management

## Key Concepts by Exercise
## Exercise 0 – Card Foundation
Goal: Create the universal card template.
Components: Card (abstract), CreatureCard (concrete)
Skills: ABCs, abstract methods, polymorphism

## Example:

fire_dragon = CreatureCard("Fire Dragon", cost=5, attack=7, health=5)
fire_dragon.play({"available_mana": 6})
Exercise 1 – Deck Builder
Goal: Manage a deck of different card types.
Components: SpellCard, ArtifactCard, Deck
Skills: Concrete class implementation, polymorphism, deck management

## Example:

deck = Deck()
deck.add_card(fire_dragon)
deck.shuffle()
card = deck.draw_card()
## Exercise 2 – Ability System
Goal: Implement multiple interfaces for flexible abilities.
Components: Combatable, Magical, EliteCard
Skills: Multiple inheritance, interface composition

## Example:

arcane_warrior = EliteCard("Arcane Warrior")
arcane_warrior.attack(enemy)
arcane_warrior.cast_spell("Fireball", targets=[enemy])
## Exercise 3 – Game Engine
Goal: Combine Abstract Factory and Strategy patterns for card interactions.
Components: CardFactory, GameStrategy, GameEngine
Skills: Design patterns, strategy execution, dynamic card creation

## Example:

engine = GameEngine()
engine.configure_engine(FantasyCardFactory(), AggressiveStrategy())
engine.simulate_turn()
## Exercise 4 – Tournament Platform
Goal: Build a tournament system using multiple interfaces.
Components: Rankable, TournamentCard, TournamentPlatform
Skills: Multiple inheritance, ranking system, leaderboards, platform management

## Example:

platform = TournamentPlatform()
platform.register_card(dragon)
platform.register_card(wizard)
result = platform.create_match("dragon_001", "wizard_001")
leaderboard = platform.get_leaderboard()
report = platform.generate_tournament_report()
Authorized Imports
abc – Abstract Base Classes
typing – Type hints
random – Shuffling and random effects
enum – Card types and rarities
datetime – Optional timestamps

Forbidden:

External libraries (no pip install)
File I/O (focus is in-memory)
eval() or exec()
Running the Project

Run each exercise from the repository root:

python3 -m ex0.main
python3 -m ex1.main
python3 -m ex2.main
python3 -m ex3.main
python3 -m ex4.main
Always use absolute imports: from ex0.Card import Card
Avoid relative imports like from ..ex0.Card import Card
Project Highlights
Abstract Programming Patterns: Base classes and interfaces enforce a universal structure.
Polymorphism: Cards with different types behave consistently.
Multiple Inheritance: Combine abilities, combat, and ranking seamlessly.
Factory & Strategy Patterns: Dynamic game engine orchestration.
Tournament Platform: Simulates matches, updates ratings, and produces leaderboards.
In-memory processing: All gameplay and tournaments are handled without file operations.# m08
# m08
