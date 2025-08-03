# Pokemon Battles
A turn-based battle simulator featuring 77 unique Pokemon, each with distinct stats. This game leverages carefully chosen data structures to ensure efficient performance and clean, maintainable code architecture.


# Pokemon
Each Pokemon is defined by nine core attributes that determine their battle performance and growth potential:

- **Health**: Hit points before fainting (reduced by attacks, Pokemon faints at 0)
- **Level**: Current level that increases after defeating opponents, boosting other stats
- **Defence**: Damage resistance when attacked
- **Type**: Determines damage effectiveness against other Pokemon types
- **Battle Power**: Base attack damage dealt to opponents
- **Name**: Pokemon identifier
- **Evolution Line**: List of possible evolutions (varies from none to multiple stages)
- **Experience**: Battle experience gained from combat
- **Speed**: Determines attack order (faster Pokemon attacks first)


# Battle Mechanics

## Turn-Based Combat
Battles occur between two teams, with each team fielding one Pokemon while others wait in reserve. Combat continues until one or both teams are eliminated.

## Battle Modes

### SET Mode
"King of the Hill" style combat where one Pokemon fights continuously until defeated. The same Pokemon remains on the field, gaining experience and leveling up from victories, but never retreats. Teams are assembled in reverse order - the last Pokemon selected fights first.


### ROTATE Mode  
Pokemon fight one round then return to the back of their team, cycling through all team members. Battles end when at least one team is completely eliminated.


### OPTIMISE Mode
Similar to ROTATE, but teams are ordered by a chosen attribute (Level, HP, Attack, Defence, or Speed). This ordering is maintained throughout the battle, even as stats change from leveling up.

## Special Abilities
At the start of battle, you may choose to apply a special ability to your team based on the battle mode:

- **SET MODE**: Reverses the first half of the team
- **ROTATE MODE**: Reverses the bottom half of the team  
- **OPTIMISE MODE**: Toggles the sorting order (from ascending to descending and vice-versa)

## Turn Order
Pokemon attack based on their speed stat:
- Higher speed Pokemon attacks first
- Slower Pokemon retaliates if still alive (HP > 0)
- Equal speed results in simultaneous attacks

## Leveling and Evolution
When one Pokemon survives a turn while the opponent faints, the survivor levels up, boosting their stats. If the Pokemon has an available evolution, leveling up triggers automatic evolution.

## Victory Conditions
Battle ends when a team has no Pokemon remaining on the field or in reserve. Fainted Pokemon (HP <= 0) are automatically replaced at turn's end.


# Battle Tower
## Overview
In Battle Tower mode, the player faces a gauntlet of enemy trainer teams. Each team (player and enemies) starts with a certain number of lives.

## Battle Results
- **Win/Loss**: Losing team loses one life
- **Draw**: Both teams lose one life

## Battle Order
Enemy teams fight the player in a predetermined initial order. After all enemies have battled once, surviving teams (with ≥1 life) face the player again in the same order.

## Team Regeneration
Before each battle, both teams fully heal and revive all Pokemon.

## Victory Conditions
Battle Tower ends when either the player team or all enemy teams have no lives remaining.

# Setup
1. Clone the repository:
2. Run the script `example.py` to see the battle mechanics in action.
3. Change configuration constants such as `BATTLE_MODE`, `TOWER_MIN_LIVES` at the top of the file to customise the battle experience.
4. Change `RANDOM_SEED` to control the team compositions of trainers' Pokemon.