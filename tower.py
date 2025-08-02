from poke_team import Trainer, PokeTeam
from enum import Enum
from data_structures.stack_adt import ArrayStack
from data_structures.queue_adt import CircularQueue
from data_structures.array_sorted_list import ArraySortedList
from data_structures.sorted_list_adt import ListItem
from typing import Tuple
from random import randint, seed
from battle import Battle
from battle_mode import BattleMode

class BattleTower:
    """
    Represents a battle tower where the player with a team of Pokemon, faces a gauntlet of teams of Pokemon to battle, 
    with properties and methods common to all battle towers.
    Unless stated otherwise, all methods in this class are O(1) best/worst case.
    """
    MIN_LIVES = 1
    MAX_LIVES = 3

    def __init__(self) -> None:
        """
        Initialises a new instance of BattleTower.

        Returns:
            None
        """
        self.player_trainer = None
        self.player_lives = None
        self.enemy_trainers = None
        self.enemies_defeated_count = 0
    
    # Hint: use random.randint() for randomisation
    def set_my_trainer(self, trainer: Trainer) -> None:
        """
        Sets the player team for the battle tower, and generates between MIN_LIVES and MAX_LIVES lives
        for the player.

        Args:
            trainer: The player trainer who battles in the battle tower

        Returns:
            None
        
        Complexity:
            Best/Worst: O(randint)
        """
        self.player_trainer = trainer
        self.player_lives = randint(BattleTower.MIN_LIVES, BattleTower.MAX_LIVES)

    def generate_enemy_trainers(self, num_teams: int) -> None:
        """
        Given an int num_teams, randomly generates num_teams number of enemy teams,
        where all enemy teams pick their Pokemon randomly and battle in Rotate Mode.
        Also generates a number of lives between MIN_LIVES and MAX_LIVES for each enemy team,
        after each team is generated but before the next team is generated.

        Args:
            num_teams: The number of enemy teams to generate

        Returns:
            None
        
        Complexity:
            Best/Worst: O(p + p * (m + m * randint + n + randint))
            where p is the value of num_teams, m is the value of PokeTeam.TEAM_LIMIT,
            n is the number of Pokemon chosen for the team.
        """
        self.enemy_trainers = CircularQueue(num_teams)
        teams_generated = 0
        while teams_generated < num_teams:
            teams_generated += 1
            # Creates new enemy trainer and generates random number of lives
            enemy_trainer = Trainer(f"Enemy {teams_generated}")
            enemy_trainer.pick_team("Random")
            enemy_trainer.get_team().assemble_team(BattleMode.ROTATE)
            enemy_lives = randint(BattleTower.MIN_LIVES, BattleTower.MAX_LIVES)
            # Appends tuple with enemy trainer and it's lives
            self.enemy_trainers.append((enemy_trainer, enemy_lives))
            
            
    def battles_remaining(self) -> bool:
        """
        Returns True if there are more battles to be had,
        and False if either the player or all enemy teams have ran out of lives.

        Returns:
            True if there are more battles to be had, False otherwise
        """
        return self.player_lives > 0 and not self.enemy_trainers.is_empty() 

    def next_battle(self) -> Tuple[Trainer, Trainer, Trainer, int, int]:
        """
        Simulates one battle in the tower, between the player team and the next enemy team. 
        After the battle, returns the winner of the battle, the player trainer, the enemy trainer, 
        the player lives remaining after the battle, and the enemy lives remaining after the battle.

        Returns:
            the winner of the battle, the player trainer, the enemy trainer, the player lives remaining after 
            the battle, and the enemy lives remaining after the battle
        
        Complexity:
            Best: O(m + p) 
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds. 
            Worst: O(m + p * h * n) 
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.

            In both cases m is the number of Pokemon chosen for the team, p is the number of Pokemon in a team at the start of battle,
            h is the maximum health of a Pokemon, n is the number of elements in evolution_line.
        """
        enemy_trainer, enemy_lives = self.enemy_trainers.serve()
        # Heals both teams and revives fainted monsters
        self.player_trainer.get_team().regenerate_team(BattleMode.ROTATE)
        enemy_trainer.get_team().regenerate_team(BattleMode.ROTATE)
        battle = Battle(self.player_trainer, enemy_trainer, BattleMode.ROTATE)
        winning_trainer = battle.commence_battle()
        # Player team wins
        if winning_trainer == self.player_trainer:
            self.enemies_defeated_count += 1
            # Decreases enemy trainer's remaining lives by 1
            enemy_lives -= 1
        # An enemy team wins
        elif winning_trainer == enemy_trainer:
            self.player_lives -= 1
        # Battle ends in draw
        else:
            self.player_lives -= 1
            enemy_lives -= 1
        # If enemy still has lives, append it back to queue
        if enemy_lives > 0:
            self.enemy_trainers.append((enemy_trainer, enemy_lives))
        return winning_trainer, self.player_trainer, enemy_trainer, self.player_lives, enemy_lives

    def enemies_defeated(self) -> int:
        """
        Returns the number of enemy lives taken by the player.

        Returns:
            the int number of enemy lives taken by the player
        """
        return self.enemies_defeated_count
    
