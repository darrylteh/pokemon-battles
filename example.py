"""
Example demonstrations of Pokemon Battle mechanics and Battle Tower gameplay.

This module provides two main example classes:
- BattleExample: Demonstrates the three battle modes (SET, ROTATE, OPTIMISE)
- TowerBattleExample: Demonstrates Battle Tower gauntlet combat

Constants can be modified to change battle modes and see different outcomes.
"""

import random
from poke_team import Trainer, PokeTeam, BattleMode
from battle import Battle
from tower import BattleTower


# =============================================================================
# CONFIGURATION CONSTANTS - Change these to see different battle modes
# =============================================================================

# Battle mode selection - change this to see different battle types
BATTLE_MODE = BattleMode.SET  # Options: BattleMode.SET, BattleMode.ROTATE, BattleMode.OPTIMISE

# Optimise mode criterion (only used when BATTLE_MODE is OPTIMISE)
OPTIMISE_CRITERION = "health"  # Options: "health", "defence", "battle_power", "speed", "level"

# Random seed for reproducible results
RANDOM_SEED = 20

# Battle Tower configuration
TOWER_MIN_LIVES = 2
TOWER_MAX_LIVES = 10
TOWER_ENEMY_COUNT = 2



class BattleExample:
    """
    Demonstrates Pokemon battles in different modes, showing mechanics in action.
    """
    
    def __init__(self):
        """Initialize trainers and prepare for battle."""
        self.trainer1 = Trainer('Gary')
        self.trainer2 = Trainer('Ash')
        
    def create_battle(self, battle_mode: BattleMode = None, criterion: str = None) -> Battle:
        """
        Create a battle with the specified mode and criterion.
        
        Args:
            battle_mode: The battle mode to use (defaults to global BATTLE_MODE)
            criterion: Criterion for OPTIMISE mode (defaults to global OPTIMISE_CRITERION)
            
        Returns:
            Configured Battle instance
        """
        if battle_mode is None:
            battle_mode = BATTLE_MODE
        if criterion is None:
            criterion = OPTIMISE_CRITERION
            
        # Set random seed for reproducible results (same as test cases)
        random.seed(RANDOM_SEED)
        
        # Create battle and teams
        battle = Battle(self.trainer1, self.trainer2, battle_mode, criterion=criterion)
        battle._create_teams()
        
        return battle
    
    def demonstrate_set_battle(self):
        """Demonstrate SET mode battle - 'King of the Hill' style."""
        print("=" * 60)
        print("SET MODE BATTLE DEMONSTRATION")
        print("=" * 60)
        print("'King of the Hill' style - Pokemon fight until defeated")
        print("Teams assembled in reverse order (last selected fights first)")
        print()
        
        battle = self.create_battle(BattleMode.SET)
        
        # Apply special ability (reverses first half of team)
        print("Applying SET mode special ability (reverses first half of team)...")
        self.trainer1.get_team().special(BattleMode.SET)
        print()
        
        # Show initial teams
        print("INITIAL TEAMS:")
        print(f"Gary's team size: {len(self.trainer1.get_team())}")
        print(f"Ash's team size: {len(self.trainer2.get_team())}")
        print()
        
        # Commence battle
        print("BATTLE COMMENCING...")
        winner = battle.commence_battle()
        
        # Show results
        print("\nBATTLE RESULTS:")
        print(f"Winner: {winner.get_name()}")
        print(f"Gary's remaining Pokemon: {len(self.trainer1.get_team())}")
        print(f"Ash's remaining Pokemon: {len(self.trainer2.get_team())}")
        
        # Show surviving Pokemon details
        if len(self.trainer2.get_team()) > 0:
            print("\nAsh's surviving Pokemon:")
            for i in range(len(self.trainer2.get_team())):
                print(f"  {i+1}. {self.trainer2.get_team()[i]}")
        
        # Show Pokedex completion
        print(f"\nPokedex Completion:")
        print(f"Gary: {self.trainer1.get_pokedex_completion():.2%}")
        print(f"Ash: {self.trainer2.get_pokedex_completion():.2%}")
    
    def demonstrate_rotate_battle(self):
        """Demonstrate ROTATE mode battle - Pokemon cycle through team."""
        print("=" * 60)
        print("ROTATE MODE BATTLE DEMONSTRATION")
        print("=" * 60)
        print("Pokemon fight one round then return to back of team")
        print("Battle ends when at least one team is eliminated")
        print()
        
        battle = self.create_battle(BattleMode.ROTATE)
        
        # Show initial teams
        print("INITIAL TEAMS:")
        print(f"Gary's team size: {len(self.trainer1.get_team())}")
        print(f"Ash's team size: {len(self.trainer2.get_team())}")
        print()
        
        # Commence battle
        print("BATTLE COMMENCING...")
        winner = battle.commence_battle()
        
        # Show results
        print("\nBATTLE RESULTS:")
        print(f"Winner: {winner.get_name()}")
        print(f"Gary's remaining Pokemon: {len(self.trainer1.get_team())}")
        print(f"Ash's remaining Pokemon: {len(self.trainer2.get_team())}")
        
        # Show surviving Pokemon details
        if len(self.trainer2.get_team()) > 0:
            print("\nAsh's surviving Pokemon:")
            for i in range(len(self.trainer2.get_team())):
                print(f"  {i+1}. {self.trainer2.get_team()[i]}")
        
        # Show Pokedex completion
        print(f"\nPokedex Completion:")
        print(f"Gary: {self.trainer1.get_pokedex_completion():.2%}")
        print(f"Ash: {self.trainer2.get_pokedex_completion():.2%}")
    
    def demonstrate_optimise_battle(self):
        """Demonstrate OPTIMISE mode battle - Teams ordered by chosen attribute."""
        print("=" * 60)
        print("OPTIMISE MODE BATTLE DEMONSTRATION")
        print("=" * 60)
        print(f"Teams ordered by: {OPTIMISE_CRITERION}")
        print("Ordering maintained throughout battle as stats change")
        print()
        
        battle = self.create_battle(BattleMode.OPTIMISE, OPTIMISE_CRITERION)
        
        # Show team before special ability
        print("BEFORE special ability:")
        print(f"Gary's first Pokemon: {self.trainer1.get_team()[0]}")
        
        # Apply special ability (toggles sort order)
        print(f"\nApplying OPTIMISE mode special ability (toggles sort order)...")
        self.trainer1.get_team().special(BattleMode.OPTIMISE)
        
        # Show team after special ability
        print("AFTER special ability:")
        print(f"Gary's first Pokemon: {self.trainer1.get_team()[0]}")
        print()
        
        # Show initial teams
        print("INITIAL TEAMS:")
        print(f"Gary's team size: {len(self.trainer1.get_team())}")
        print(f"Ash's team size: {len(self.trainer2.get_team())}")
        print()
        
        # Commence battle
        print("BATTLE COMMENCING...")
        winner = battle.commence_battle()
        
        # Show results
        print("\nBATTLE RESULTS:")
        print(f"Winner: {winner.get_name()}")
        print(f"Gary's remaining Pokemon: {len(self.trainer1.get_team())}")
        print(f"Ash's remaining Pokemon: {len(self.trainer2.get_team())}")
        
        # Show surviving Pokemon details
        if len(self.trainer1.get_team()) > 0:
            print("\nGary's surviving Pokemon:")
            for i in range(min(5, len(self.trainer1.get_team()))):  # Show first 5
                print(f"  {i+1}. {self.trainer1.get_team()[i]}")
        
        # Show Pokedex completion
        print(f"\nPokedex Completion:")
        print(f"Gary: {self.trainer1.get_pokedex_completion():.2%}")
        print(f"Ash: {self.trainer2.get_pokedex_completion():.2%}")
    
    def run_battle_demo(self):
        """Run the battle demonstration based on the current BATTLE_MODE setting."""
        if BATTLE_MODE == BattleMode.SET:
            self.demonstrate_set_battle()
        elif BATTLE_MODE == BattleMode.ROTATE:
            self.demonstrate_rotate_battle()
        elif BATTLE_MODE == BattleMode.OPTIMISE:
            self.demonstrate_optimise_battle()
        else:
            print(f"Unknown battle mode: {BATTLE_MODE}")




class TowerBattleExample:
    """
    Demonstrates Battle Tower mechanics.
    
    Player faces a gauntlet of enemy trainers. Each team starts with lives,
    and loses a life when defeated. Tower ends when either player or all
    enemies are eliminated.
    """
    
    def __init__(self):
        """Initialize Battle Tower with same settings as test cases."""
        # Configure tower settings
        BattleTower.MIN_LIVES = TOWER_MIN_LIVES
        BattleTower.MAX_LIVES = TOWER_MAX_LIVES
        
        # Set random seed for reproducible results
        random.seed(RANDOM_SEED)
        
        # Create player trainer
        self.player_trainer = Trainer('Ash')
        self.player_trainer.pick_team("Random")
        self.player_trainer.get_team().assemble_team(BattleMode.ROTATE)
        
        # Create battle tower
        self.battle_tower = BattleTower()
        self.battle_tower.set_my_trainer(self.player_trainer)
        self.battle_tower.generate_enemy_trainers(TOWER_ENEMY_COUNT)
    
    def demonstrate_tower_battle(self):
        """Demonstrate a complete Battle Tower run."""
        print("=" * 60)
        print("BATTLE TOWER DEMONSTRATION")
        print("=" * 60)
        print("Player faces gauntlet of enemy trainers")
        print("Teams lose lives when defeated, tower ends when one side eliminated")
        print()
        
        print("TOWER SETUP:")
        print(f"Player: {self.player_trainer.get_name()}")
        print(f"Enemy trainers: {TOWER_ENEMY_COUNT}")
        print(f"Lives range: {TOWER_MIN_LIVES} - {TOWER_MAX_LIVES}")
        print()
        
        print("INITIAL PLAYER TEAM:")
        for i in range(len(self.player_trainer.get_team())):
            print(f"  {i+1}. {self.player_trainer.get_team()[i]}")
        print()
        
        print("BATTLE TOWER COMMENCING...")
        print("=" * 40)
        
        battle_count = 0
        while self.battle_tower.battles_remaining():
            battle_count += 1
            print(f"Battle #{battle_count}")
            
            # Show current status
            enemies_defeated = self.battle_tower.enemies_defeated()
            print(f"Enemies defeated so far: {enemies_defeated}")
            
            # Fight next battle
            result = self.battle_tower.next_battle()
            battle_winner = result[0]
            player_remaining_lives = result[3]
            enemy_remaining_lives = result[4]


            print("BATTLE RESULTS:")
            print(f"Winner: {battle_winner.get_name()}")

            print(f"Player lives remaining: {player_remaining_lives}")
            print(f"Enemy lives remaining: {enemy_remaining_lives}")

            print()
        
        print("=" * 40)
        print("TOWER BATTLE COMPLETE!")
        print()
        
        final_enemies_defeated = self.battle_tower.enemies_defeated()
        print(f"FINAL RESULTS:")
        print(f"Total enemies defeated: {final_enemies_defeated}")
        print(f"Player team survived: {len(self.player_trainer.get_team()) > 0}")
        
        # Show final team state
        if len(self.player_trainer.get_team()) > 0:
            print("\nFINAL PLAYER TEAM:")
            for i in range(len(self.player_trainer.get_team())):
                print(f"  {i+1}. {self.player_trainer.get_team()[i]}")
    
    
    
    def run_tower_demo(self):
        """Run the complete tower demonstration."""
        self.demonstrate_tower_battle()



def main():
    """Main function to run all demonstrations."""
    print("POKEMON BATTLES - DEMONSTRATION")
    print("Change the constants at the top of this file to see different modes!")
    print(f"Current battle mode: {BATTLE_MODE}")
    if BATTLE_MODE == BattleMode.OPTIMISE:
        print(f"Current optimise criterion: {OPTIMISE_CRITERION}")
    print()
    
    # Run battle demonstration
    battle_demo = BattleExample()
    battle_demo.run_battle_demo()
    
    print("\n\n")
    
    # Run tower demonstration
    tower_demo = TowerBattleExample()
    tower_demo.run_tower_demo()
    
    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE!")
    print("Try changing the constants at the top of the file to see different modes.")


if __name__ == "__main__":
    main()
