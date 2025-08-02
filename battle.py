from __future__ import annotations
from poke_team import Trainer, PokeTeam
from typing import Tuple
from battle_mode import BattleMode
from math import ceil
from pokemon import *
import random

class Battle:
    """
    Represents a battle between two teams of Pokemon with properties and methods common to all battles.
    Unless stated otherwise, all methods in this class are O(1) best/worst case.
    """
    def __init__(self, trainer_1: Trainer, trainer_2: Trainer, battle_mode: BattleMode, criterion = "health") -> None:
        """
        Initialises a new instance of Battle.

        Args:
            trainer_1: The first trainer of the battle
            trainer_2: The second trainer of the battle
            battle_mode: The battle mode of the battle
            criterion: A string representing the attribute team is ordered by in Optimised Mode

        Returns:
            None
        """
        self.trainer_1 = trainer_1
        self.trainer_2 = trainer_2
        self.battle_mode = battle_mode
        self.criterion = criterion

    def commence_battle(self) -> Trainer | None:
        """
        Calls the appropriate battle method from the 3 based on the battle mode set in the initialiser,
        then returns the winning trainer or None in the case when its a draw

        Returns:
            Winning trainer or None if battle ends in draw
        
        Complexity analysis for Set Mode and Rotating Mode:
            Best: O(p) 
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds. 
            Worst: O(p * h * n) 
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.

        Complexity analysis for Optimised Mode:
            Best: O(p * (k + (m + j * (getattr + log k)))
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds.  The trainers' teams are reassigned every round,
            where items need to be inserted at the start of the sorted list, causing all other elements in the list to be shifted.
            Worst: O(p * h * (k + n + m + j * (getattr + k)))
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.
            The trainers' teams are reassigned every round, where items need to be inserted at the start of the sorted list, causing all other 
            elements in the list to be shifted.
        
        In all cases p is the number of Pokemon in a team at the start of battle, h is the maximum health of a Pokemon, n is the number of elements in evolution_line,
        m is the current number of Pokemon in the team, j is the length of self.original_team and k is the number of elements in the ArraySortedList.
        """
        # Gotta return winning trainer or None if draw
        if self.battle_mode == BattleMode.SET:
            winning_team = self.set_battle()
        elif self.battle_mode == BattleMode.ROTATE:
            winning_team = self.rotate_battle()
        elif self.battle_mode == BattleMode.OPTIMISE:
            winning_team = self.optimise_battle()   
        if winning_team == self.trainer_1.get_team():
            return self.trainer_1
        elif winning_team == self.trainer_2.get_team():
            return self.trainer_2
        return None

    def _create_teams(self, method = 'Random') -> None: # Changed to None
        """
        Given the method in which pokemon are chosen, turns the PokeTeams from the two trainers into appropriate data structures.

        Args:
            method: 'Random' or 'Manual', determines how pokemon are chosen for team
        
        Returns:
            None
        
        Complexity analysis for Set Mode:
            Best: O(n) This occurs when method is 'Manual'.
            Worst: O(m * randint + n) This occurs when method is 'Random'. 
            where n is the number of Pokemon chosen for the team (len(self.original_team)) and m is the value of PokeTeam.TEAM_LIMIT

        Complexity analysis for Rotating Mode:
            Best: O(n) This occurs when method is 'Manual'.
            Worst: O(m * randint + n) This occurs when method is 'Random'.
            where n is the number of Pokemon chosen for the team (len(self.original_team)) and m is the value of PokeTeam.TEAM_LIMIT

        Complexity analysis for Optimised Mode:
            Best: O(n + c + n * (getattr + log k)) 
            This occurs when method is 'Manual' and assign_team is called, where items are inserted at end of the sorted list, so no elements in list are shifted.
            Worst: O(m * randint + n + c + n * (getattr + k)) 
            This occurs when method is 'Random' and assign_team is called, where items need to be inserted at the start of the sorted list, causing 
            all other elements in the list to be shifted.
            where n is the number of Pokemon chosen for the team (len(self.original_team)), m is the value of PokeTeam.TEAM_LIMIT, c is the current number of
            Pokemon in the team, k is is the number of elements in the ArraySortedList.
        """
        self.trainer_1.pick_team(method)
        self.trainer_2.pick_team(method)
        if self.battle_mode == BattleMode.OPTIMISE:
            self.trainer_1.get_team().assign_team(self.criterion)
            self.trainer_2.get_team().assign_team(self.criterion)
        else:
            self.trainer_1.get_team().assemble_team(self.battle_mode)
            self.trainer_2.get_team().assemble_team(self.battle_mode)

    def set_battle(self) -> PokeTeam | None:
        """
        Initiates a battle between two trainers' PokeTeams in Set Mode, and returns the winning trainer or None in the case when its a draw.

        Returns:
            Winning PokeTeam or None if battle ends in draw
        
        Complexity:
            Best: O(p) 
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds. 
            Worst: O(p * h * n) 
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.

            In both cases p is the number of Pokemon in a team at the start of battle, h is the maximum health of a Pokemon, 
            n is the number of elements in evolution_line.
           
        """
        return self.battle()
        
    def battle(self) -> PokeTeam | None:
        """
        Contains the main loop of a battle. Pokemon in trainers' teams battle until at least one of the teams is empty.

        Returns:
            Winning PokeTeam or None if battle ends in a draw
        
        Complexity analysis for Set Mode and Rotating Mode:
            Best: O(p) 
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds. 
            Worst: O(p * h * n) 
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.

        Complexity analysis for Optimised Mode:
            Best: O(p * (k + (m + j * (getattr + log k)))
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds.  The trainers' teams are reassigned every round,
            where items need to be inserted at the start of the sorted list, causing all other elements in the list to be shifted.
            Worst: O(p * h * (k + n + m + j * (getattr + k)))
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.
            The trainers' teams are reassigned every round, where items need to be inserted at the start of the sorted list, causing all other 
            elements in the list to be shifted.
        
        In all cases p is the number of Pokemon in a team at the start of battle, h is the maximum health of a Pokemon, n is the number of elements in evolution_line,
        m is the current number of Pokemon in the team, j is the length of self.original_team and k is the number of elements in the ArraySortedList.
        """
        while not self.trainer_1.get_team().team.is_empty() and not self.trainer_2.get_team().team.is_empty():
            if self.battle_mode == BattleMode.SET:
                pokemon_1 = self.trainer_1.get_team().team.pop() 
                pokemon_2 = self.trainer_2.get_team().team.pop() 
            elif self.battle_mode == BattleMode.ROTATE:
                pokemon_1 = self.trainer_1.get_team().team.serve() 
                pokemon_2 = self.trainer_2.get_team().team.serve() 
            elif self.battle_mode == BattleMode.OPTIMISE:
                pokemon_1 = self.trainer_1.get_team().team.delete_at_index(0).value 
                pokemon_2 = self.trainer_2.get_team().team.delete_at_index(0).value
            # trainers register opponent's pokemon at the start of battle
            self.trainer_1.register_pokemon(pokemon_2)
            self.trainer_2.register_pokemon(pokemon_1)
            self.pokemon_fight(pokemon_1, pokemon_2)
            self.after_fight(pokemon_1, pokemon_2)
        if not self.trainer_1.get_team().team.is_empty():
            return self.trainer_1.get_team()
        elif not self.trainer_2.get_team().team.is_empty():
            return self.trainer_2.get_team()
        else:
            # Battle ends in a draw
            return None
        
    def pokemon_fight(self, pokemon_1: Pokemon, pokemon_2: Pokemon) -> None:
        """
        Handles the battle logic of a fight between two Pokemon.
        If the speed of unit P1 is greater than that of P2, P1 attacks and P2 defends.
        If the speed of unit P2 is greater than that of P1, P2 attacks and P1 defends.
        If the defending pokemon survives the initial attack, they retort with their own attack.
        If the speeds of P1 and P2 are identical, then both attack and defend simultaneously.

        Args:
            pokemon_1: The Pokemon of trainer 1 that is currently battling
            pokemon_2: The Pokemon of trainer 2 that is currently battling

        Returns:
            None
        """
        if pokemon_1.speed > pokemon_2.speed:
                # Pokemon 1 attacks
                self.execute_attack(self.trainer_1, pokemon_1, self.trainer_2, pokemon_2)
                # Pokemon 2 strikes back if not fainted
                if pokemon_2.is_alive():
                    self.execute_attack(self.trainer_2, pokemon_2, self.trainer_1, pokemon_1)
        elif pokemon_1.speed < pokemon_2.speed:
            # Pokemon 2 attacks
            self.execute_attack(self.trainer_2, pokemon_2, self.trainer_1, pokemon_1)
            # Pokemon 1 strikes back if not fainted
            if pokemon_1.is_alive():
                self.execute_attack(self.trainer_1, pokemon_1, self.trainer_2, pokemon_2)
        else: # the case where speeds are equal
            # Both Pokemon attack and defend simultaneously
            self.execute_attack(self.trainer_1, pokemon_1, self.trainer_2, pokemon_2)
            self.execute_attack(self.trainer_2, pokemon_2, self.trainer_1, pokemon_1)

    def after_fight(self, pokemon_1: Pokemon, pokemon_2: Pokemon) -> None:
        """
        Handles the aftermath of two Pokemon attacking each other by calling the appropriate methods based on which
        Pokemon survive.
        If both Pokemon faint, they both do not go back to their team.

        Args:
            pokemon_1: The Pokemon of trainer 1 that is currently battling
            pokemon_2: The Pokemon of trainer 2 that is currently battling
        
        Returns:
            None
        
        Complexity analysis for Set Mode:
            Best: O(1) This occurs when both Pokemon survive the fight and the subsequent 1 HP loss.
            Worst: O(n) This occurs when both Pokemon survive but one Pokemon then faints from the 1 HP loss,
            and the other Pokemon levels up and evolves.

        Complexity analysis for Rotating Mode:
            Best: O(1) This occurs when both Pokemon survive the fight and the subsequent 1 HP loss.
            Worst: O(n) This occurs when both Pokemon survive but one Pokemon then faints from the 1 HP loss,
            and the other Pokemon levels up and evolves.

        Complexity analysis for Optimised Mode:
            Best: O(m + j * (getattr + log k)) 
            This occurs when both Pokemon survive the fight and the subsequent 1 HP loss. The trainers' teams
            are then reassigned, where items are inserted at end of the sorted list, so no elements in list are shifted.
            Worst: O(n + m + j * (getattr + k)) 
            This occurs when both Pokemon survive but one Pokemon then faints from the 1 HP loss,
            and the other Pokemon levels up and evolves. The trainers' teams are then reassigned, where items need to be 
            inserted at the start of the sorted list, causing all other elements in the list to be shifted.

        In all cases n is the number of elements in evolution_line, m is the current number of Pokemon in the team, 
        j is the length of self.original_team and k is the number of elements in the ArraySortedList.
        """
        if pokemon_1.is_alive() and pokemon_2.is_alive():
            self.both_survive(pokemon_1, pokemon_2)
        elif pokemon_1.is_alive() != pokemon_2.is_alive():
            self.one_survives(pokemon_1, pokemon_2)
        if self.battle_mode == BattleMode.OPTIMISE:
                self.trainer_1.get_team().assign_team(self.criterion)
                self.trainer_2.get_team().assign_team(self.criterion)

    def both_survive(self, pokemon_1: Pokemon, pokemon_2: Pokemon) -> None:
        """
        Handles the case where both Pokemon survive after attacking each other.
        If both Pokemon survive, they both lose 1 HP. If a Pokemon survives the 1 HP loss, they are added
        back to their team. If a Pokemon faints from the 1 HP loss while the other Pokemon lives, the other Pokemon levels up.

        Args:
            pokemon_1: The Pokemon of trainer 1 that is currently battling
            pokemon_2: The Pokemon of trainer 2 that is currently battling
        
        Returns:
            None
        
        Complexity analysis for Set Mode:
            Best: O(1) This occurs when both Pokemon survive the 1 HP loss.
            Worst: O(n) This occurs when only one Pokemon faints and other Pokemon levels up and evolves.

        Complexity analysis for Rotating Mode:
            Best: O(1) This occurs when both Pokemon survive the 1 HP loss.
            Worst: O(n) This occurs when only one Pokemon faints and other Pokemon levels up and evolves.

        Complexity analysis for Optimised Mode:
            Best: O(1) This occurs when both Pokemon survive the 1 HP loss.
            Worst: O(n) This occurs when only one Pokemon faints and other Pokemon levels up and evolves.
        
        In all cases n is the number of elements in evolution_line.
        """
        pokemon_1.health = pokemon_1.get_health() - 1
        pokemon_2.health = pokemon_2.get_health() - 1
        # One Pokemon faints from the 1 HP loss
        if pokemon_1.is_alive() != pokemon_2.is_alive():
            self.one_survives(pokemon_1, pokemon_2)  
        # Both Pokemon survive the 1 HP loss
        elif pokemon_1.is_alive() and pokemon_2.is_alive():
            if self.battle_mode == BattleMode.SET:
                self.trainer_1.get_team().team.push(pokemon_1)
                self.trainer_2.get_team().team.push(pokemon_2)
            elif self.battle_mode == BattleMode.ROTATE:
                self.trainer_1.get_team().team.append(pokemon_1)
                self.trainer_2.get_team().team.append(pokemon_2)

    def one_survives(self, pokemon_1: Pokemon, pokemon_2: Pokemon) -> None:
        """
        Handles the case where one Pokemon survives after the two Pokemon attack each other.
        If one of two Pokemon faints, the other Pokemon levels up and goes back to the team.

        Args:
            pokemon_1: The Pokemon of trainer 1 that is currently battling
            pokemon_2: The Pokemon of trainer 2 that is currently battling

        Returns:
            None
        
        Complexity analysis for Set Mode:
            Best: O(1) This occurs when the surviving Pokemon does not evolve.
            Worst: O(n) This occurs when the surviving Pokemon evolves.

        Complexity analysis for Rotating Mode:
            Best: O(1) This occurs when the surviving Pokemon does not evolve.
            Worst: O(n) This occurs when the surviving Pokemon evolves.

        Complexity analysis for Optimised Mode:
            Best: O(1) This occurs when the surviving Pokemon does not evolve.
            Worst: O(n) This occurs when the surviving Pokemon evolves.
        
        In all cases n is the number of elements in evolution_line.
        """
        if pokemon_1.is_alive() and not pokemon_2.is_alive():
            surviving_pokemon = pokemon_1
            trainer = self.trainer_1
        elif not pokemon_1.is_alive() and pokemon_2.is_alive():
            surviving_pokemon = pokemon_2
            trainer = self.trainer_2
        surviving_pokemon.level_up()
        if self.battle_mode == BattleMode.SET:
            trainer.get_team().team.push(surviving_pokemon)
        elif self.battle_mode == BattleMode.ROTATE:
            trainer.get_team().team.append(surviving_pokemon)

    def execute_attack(self, attacker_trainer: Trainer, attacker: Pokemon, defender_trainer: Trainer, defender: Pokemon) -> None:
        """
        Executes an attack of one Pokemon on another. Applies the trainer's Pokedex completion multiplier,
        a ratio between the attacking trainer's Pokedex completion vs the defending trainer's Pokedex completion, 
        and makes the defending Pokemon defend against the ceiling of the effective damage.

        Args:
            attacker_trainer: The trainer of the attacking Pokemon
            attacker: The attacking Pokemon
            defender_trainer: The trainer of the defending Pokemon
            defender: The defending Pokemon

        Returns:
            None
        """
        effective_damage = attacker.attack(defender)
        effective_damage = ceil(effective_damage * (attacker_trainer.get_pokedex_completion() / defender_trainer.get_pokedex_completion()))
        defender.defend(effective_damage)
            
    def rotate_battle(self) -> PokeTeam | None:
        """
        Initiates a battle between two trainers' PokeTeams in Rotate Mode, and returns the winning trainer or None in the case when its a draw.

        Returns:
            Winning PokeTeam or None if battle ends in draw
        
        Complexity:
            Best: O(p) 
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds. 
            Worst: O(p * h * n) 
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.

            In both cases p is the number of Pokemon in a team at the start of battle, h is the maximum health of a Pokemon, 
            n is the number of elements in evolution_line.
        """
        return self.battle()

    def optimise_battle(self) -> PokeTeam | None:
        """
        Initiates a battle between two trainers' PokeTeams in Optimised Mode, and returns the winning trainer or None in the case when its a draw.

        Returns:
            Winning PokeTeam or None if battle ends in draw
       
        Complexity:
            Best: O(p * (k + (m + j * (getattr + log k)))
            This occurs when a Pokemon in one team defeats a Pokemon from the other team each round of battle.
            The battle then lasts p number of rounds.  The trainers' teams are reassigned every round,
            where items need to be inserted at the start of the sorted list, causing all other elements in the list to be shifted.
            Worst: O(p * h * (k + n + m + j * (getattr + k)))
            This occurs when the two Pokemon fighting have a type effectiveness of 0 each round of battle and same health.
            The only way the two Pokemon lose health is by losing 1 HP every round.
            Each Pokemon would take h number of rounds to faint. Therefore with p number of Pokemon, the battle lasts p * h rounds.
            The trainers' teams are reassigned every round, where items need to be inserted at the start of the sorted list, causing all other 
            elements in the list to be shifted.
        
            In both cases p is the number of Pokemon in a team at the start of battle, h is the maximum health of a Pokemon, n is the number of elements in evolution_line,
            m is the current number of Pokemon in the team, j is the length of self.original_team and k is the number of elements in the ArraySortedList.
        """
        return self.battle()
    


if __name__ == '__main__':
    t1 = Trainer('Ash')
    t2 = Trainer('Gary')
    b = Battle(t1, t2, BattleMode.ROTATE)
    b._create_teams()
    winner = b.commence_battle()

    if winner is None:
        print("Its a draw")
    else:
        print(f"The winner is {winner.get_name()}")





    
