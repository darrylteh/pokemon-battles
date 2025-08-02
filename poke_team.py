"""
This module contains PokeTeam and Trainer classes
"""
from pokemon import *
import random
from typing import List
from data_structures.bset import BSet
from data_structures.stack_adt import ArrayStack
from data_structures.queue_adt import CircularQueue
from data_structures.array_sorted_list import ArraySortedList
from data_structures.sorted_list_adt import *
from battle_mode import BattleMode

class PokeTeam:
    """
    Represents a team of Pokemon with properties and methods common to all teams.
    Unless stated otherwise, all methods in this class are O(1) best/worst case.
    """
    TEAM_LIMIT = 6
    POKE_LIST = get_all_pokemon_types()
    CRITERION_LIST = ["health", "defence", "battle_power", "speed", "level"] # NEW ADDITION

    def __init__(self) -> None:
        """
        Initialises a new instance of PokeTeam.

        Returns:
            None

        Complexity:
            Best/Worst: O(n) 
            where n is the value of TEAM_LIMIT.
        """
        self.team = ArrayR(PokeTeam.TEAM_LIMIT)
        self.original_team = None
        self.is_special = False
        self.maintain_special = False
        self.criterion = None
        self.team_count = 0
  

    def assemble_team(self, battle_mode: BattleMode) -> None:
        """
        Given the battle mode, places Pokemon chosen in the appropriate ADT for Set and Rotating modes.

        Args:
            battle_mode: The battle mode that determines what ADT Pokemon are placed in

        Returns:
            None

        Complexity analysis for Set Mode:
            Best/Worst: O(n) 

        Complexity analysis for Rotating Mode:
            Best/Worst: O(n) 
        
        In all cases n is the number of Pokemon chosen for the team (len(self.original_team))
        """
        if self.original_team is None:
            self.original_team = self.team
        if battle_mode == BattleMode.SET:
            self.team = ArrayStack(len(self.original_team)) 
            for index in range(len(self.original_team)):
                self.team.push(self.original_team[index])

        elif battle_mode == BattleMode.ROTATE:
            self.team = CircularQueue(len(self.original_team))
            for index in range(len(self.original_team)):
                self.team.append(self.original_team[index])

        else:
            raise ValueError("battle_mode can only be BattleMode.SET or BattleMode.ROTATE")
        
        if self.is_special:
            self.special(battle_mode)
            
    def assign_team(self, criterion: str) -> None:
        """
        Given the criterion, assigns the order of the Pokemon in the team based on the chosen attribute for Optimised mode.

        Args:
            criterion: A string representing the attribute team is ordered by in Optimised mode
        
        Returns:
            None

        Complexity:
            Best: O(m + n * (getattr + log k)) This occurs when items are inserted at end of the sorted list, so no elements in list are shifted.
            Worst: O(m + n * (getattr + k)) This occurs when items need to be inserted at the start of the sorted list, causing all other elements
            in the list to be shifted.
            In both cases m is the current number of Pokemon in the team, n is the the number of Pokemon chosen for the team (len(self.original_team)),
            and k is the number of elements in the ArraySortedList.
        """
        if self.original_team is None:
            self.original_team = self.team
        # Stores the criterion used (for special)
        self.criterion = criterion
        optimised_team = ArraySortedList(len(self.team))
        for index in range(len(self.original_team)):
            if not self.original_team[index].is_alive():
                continue
            attribute = getattr(self.original_team[index], criterion)
            # Reverses the order if is_descending
            if self.is_special:
                attribute *= -1
            # Creates new ListItem object
            item = ListItem(self.original_team[index], attribute)
            optimised_team.add(item)
        self.team = optimised_team

    def special(self, battle_mode: BattleMode) -> None:
        """
        Given the battle mode, the following occurs:
        Reverses the first half of the team in Set Mode.
        Reverses the bottom half of the team in Rotate Mode.
        Toggles the sorting order (from ascending to descending and vice-versa) in Optimised Mode.

        Args:
            battle_mode: The battle mode that determines what special occurs

        Returns:
            None

        Complexity analysis for Set Mode:
            Best/Worst: O(n) 
            where n is the current number of Pokemon in the team.

        Complexity analysis for Rotating Mode:
            Best/Worst: O(n) 
            where n is the current number of Pokemon in the team.

        Complexity analysis for Optimised Mode:
            Best: O(m + n * (getattr + log k)) This occurs when items are inserted at end of the sorted list, so no elements in list are shifted.
            Worst: O(m + n * (getattr + k)) This occurs when items need to be inserted at the start of the sorted list, causing all other elements
            in the list to be shifted.
            In both cases m is the current number of Pokemon in the team, n is the the number of Pokemon chosen for the team (len(self.original_team))
            and k is the number of elements in the ArraySortedList.
        """
        if self.maintain_special:
            self.maintain_special = False
        else:
            self.is_special = not self.is_special

        # Reverses the first half of the team
        if battle_mode == BattleMode.SET:
            first_half_size = len(self.team) // 2
            queue = CircularQueue(first_half_size)
            # Moves first half into queue
            for _ in range(first_half_size): 
                queue.append(self.team.pop())

            # Brings first half back to stack from queue, reversing
            for _ in range(first_half_size): 
                self.team.push(queue.serve())

        # Reverses the bottom half of the team
        elif battle_mode == BattleMode.ROTATE:
            first_half_size = len(self.team) // 2
            bottom_half_size = len(self.team) - len(self.team) // 2
            stack = ArrayStack(bottom_half_size) 
            # Bring the back half of the queue to the front
            for _ in range(first_half_size): 
                self.team.append(self.team.serve())
            # Place the back half into a stack
            for _ in range(bottom_half_size): 
                stack.push(self.team.serve())
            # Place the reverse bottom half back in queue
            while not stack.is_empty(): 
                self.team.append(stack.pop())

        elif battle_mode == BattleMode.OPTIMISE:
            self.assign_team(self.criterion)


    def choose_manually(self) -> None:
        """
        Lets the user manually choose Pokemon for the team up to the TEAM_LIMIT.

        Returns:
            None

        Complexity:
            Best/Worst: O(n)
            where n is the number of Pokemon chosen for the team.
        """
        while True:
            number_of_pokemon = input(f"How many Pokemon in the team? (1-{PokeTeam.TEAM_LIMIT})\n")
            if number_of_pokemon.isdigit():
                number_of_pokemon = int(number_of_pokemon)
                if number_of_pokemon >= 1 and number_of_pokemon <= PokeTeam.TEAM_LIMIT:
                    break
            print("Please input a valid number of Pokemon!")
        self.team = ArrayR(number_of_pokemon)
        pokemon_added = 0
        while pokemon_added < number_of_pokemon:
            pokemon_number = input("Please input number of Pokemon to be added:\n")
            try:
                pokemon_object = PokeTeam.POKE_LIST[int(pokemon_number)]()
                confirmation = input(f"Adding {pokemon_object.get_name()}. Input y to confirm choice.\n")
                if confirmation.lower() == 'y':
                    self.team[pokemon_added] = pokemon_object
                    pokemon_added += 1
                    self.team_count += 1 
                else:
                    print("Pokemon not added. Please choose again.")
            except IndexError:
                print(f"No Pokemon with number {pokemon_number}. Please try again!")
            except ValueError:
                print("Please input a valid integer!")
                
    def choose_randomly(self) -> None:
        """
        Generates a team of randomly chosen Pokemon of size equal to the TEAM_LIMIT.

        Returns:
            None

        Complexity:
            Best/Worst: O(n * randint) 
            where n is the value of TEAM_LIMIT.
        """
        all_pokemon = get_all_pokemon_types()
        self.team_count = 0
        for i in range(self.TEAM_LIMIT):
            rand_int = random.randint(0, len(all_pokemon)-1)
            self.team[i] = all_pokemon[rand_int]()
            self.team_count += 1
        
    def regenerate_team(self, battle_mode: BattleMode, criterion: str = None) -> None:
        """
        Given the battle mode and criterion (if battle mode is Optimised mode), heals all
        Pokemon in the team to their original HP while preserving their level and evolution.
        The team is then assembled according to the battle mode.
        
        Args:
            battle_mode: The battle mode that determines what ADT pokemon are placed in
            criterion: A string representing the attribute team is ordered by in Optimised mode
        
        Returns:
            None

        Complexity analysis for Set Mode:
            Best/Worst: O(n) 
            where n is the number of Pokemon chosen for the team (len(self.original_team))

        Complexity analysis for Rotating Mode:
            Best/Worst: O(n) 
            where n is the number of Pokemon chosen for the team (len(self.original_team))

        Complexity analysis for Optimised Mode:
            Best: O(n + m + n * (getattr + log k)) 
            This occurs when assign_team is called and items are inserted at end of the sorted list, so no elements in list are shifted.
            Worst: O(n + m + n * (getattr + k)) 
            This occurs when assign_team is called and items need to be inserted at the start of the sorted list, causing all other elements
            in the list to be shifted.
            In both cases m is the current size of the team, n is the number of Pokemon chosen for the team (len(self.original_team)) 
            and k is the number of elements in the ArraySortedList.
        """
        for team_index in range(len(self.original_team)):
            pokemon = self.original_team[team_index]
            # Creates a new Pokemon object of the same type
            base_pokemon = type(pokemon)()
            # Regenerates Pokemon health to base unevolved health
            pokemon.health = base_pokemon.get_health()
        # assembles the team according to the battle mode
        if battle_mode == BattleMode.OPTIMISE:
            self.assign_team(criterion)
        else:
            if self.is_special is True:
                self.maintain_special = True
            self.assemble_team(battle_mode)
            

    def __getitem__(self, index: int) -> Pokemon:
        """
        Given the int index, retrieves a Pokemon at a specific index of the team.
        
        Args:
            index: The index of the Pokemon of the team to be retrieved

        Returns:
            The Pokemon at the given index in the team.

        Complexity analysis for before assembling or assigning team:
            Best/Worst: O(1)

        Complexity analysis for Set Mode:
            Best: O(1) This occurs when index is at the top of the stack 
            Worst: O(n) This occurs when index is at the bottom of the stack 

        Complexity analysis for Rotating Mode:
            Best/Worst: O(n)

        Complexity analysis for Optimised Mode:
            Best/Worst: O(1)

        In all cases n is the number of Pokemon in the team.
        """
        # Before assemble_team or assign_team
        if isinstance(self.team, ArrayR):
            value = self.team[index] 
        # Set Mode
        elif isinstance(self.team, ArrayStack):
            if index == 0:
                value = self.team.peek()
            else:
                temp_stack = ArrayStack(len(self.team))
                current_index = 0
                while current_index < index:
                    temp_stack.push(self.team.pop())
                    current_index += 1
                value = self.team.peek() 
                while not temp_stack.is_empty():
                    self.team.push(temp_stack.pop())
        # Rotate Mode
        elif isinstance(self.team, CircularQueue):
            for i in range(len(self.team)):
                pokemon = self.team.serve()
                self.team.append(pokemon)
                if i == index:
                    value = pokemon
        # Optimised Mode
        elif isinstance(self.team, ArraySortedList):
            value = self.team[index].value
        return value


    def __len__(self) -> int:
        """
        Returns the current length of the team.
        
        Returns:
            The number of pokemon in the team
        """
        # Before assemble_team or assign_team
        if isinstance(self.team, ArrayR):
            return self.team_count
        # After assemble_team
        else:
            return len(self.team)

    def __str__(self) -> str:
        """
        Returns a string with the current members of the team with each member on a new line.
        
        Returns:
            A string representation of the team with each member

        Complexity analysis for before assemble_team:
            Best/Worst: O(n)

        Complexity analysis for Set Mode:
            Best: O(n) This occurs when Pokemon is at the top of the stack
            Worst: O(n^2) This occurs when Pokemon is at the bottom of the stack 

        Complexity analysis for Rotating Mode:
            Best/Worst: O(n^2)
        
        Complexity analysis for Optimised Mode:
            Best/Worst: O(n)
        
        In all cases n is the current size of the team (len(self.team))
        """
        output_str = "TEAM MEMBERS\n"
        for index in range(len(self)): 
            output_str += f"{index + 1}. {self[index]}\n"
        return output_str

class Trainer:
    """
    Represents a Trainer with properties and methods common to all trainers.
    Unless stated otherwise, all methods in this class are O(1) best/worst case. 
    """
    def __init__(self, name: str) -> None:
        """
        Initialises a new instance of Trainer.

        Args:
            name: The name of the trainer

        Returns:
            None
        
        Complexity:
            Best/Worst: O(n) 
            where n is the value of TEAM_LIMIT
        """
        self.name = name
        self.poketeam = PokeTeam() 
        self.pokedex = BSet() 

    def pick_team(self, method: str) -> None:
        """
        Given a string method, picks a team for the trainer manually or randomly.

        Args:
            method: 'Random' or 'Manual', determines how pokemon are chosen for team
        
        Returns:
            None

        Complexity:
            Best: O(n) This occurs when method is 'Manual'
            where n is the number of Pokemon chosen for the team.
            Worst: O(m * randint + n) This occurs when method is 'Random'
            where m is the value of TEAM_LIMIT and n is the number of Pokemon chosen for the team.
        """
        if method == "Manual":
            self.poketeam.choose_manually()
        elif method == "Random":
            self.poketeam.choose_randomly()
        else:
            raise ValueError("method can only have the values 'Random' or 'Manual'")
        # Registering pokemon
        for index in range(len(self.get_team())):
            self.register_pokemon(self.get_team().team[index])

    def get_team(self) -> PokeTeam:
        """
        Returns the trainer's current PokeTeam.

        Returns:
            Trainer's Poketeam
        """
        return self.poketeam

    def get_name(self) -> str:
        """
        Returns the trainer's name.

        Returns:
            Trainer's name
        """
        return self.name

    def register_pokemon(self, pokemon: Pokemon) -> None:
        """
        Given a pokemon, registers the pokemon (by its PokeType) as seen on the trainer's Pokedex.

        Args:
            pokemon: Pokemon object whose PokeType is to be registered

        Returns:
            None
        """
        self.pokedex.add(pokemon.get_poketype().value + 1)

    def get_pokedex_completion(self) -> float:
        """
        Returns a rounded float ratio of the number of different TYPES of pokemon seen vs 
        the total number of TYPES of pokemon available rounded to 2 decimal points.

        Returns:
            Trainer's Pokedex completion
        """
        seen_types = len(self.pokedex)
        total_types = len(PokeType)
        return round(seen_types / total_types, 2)
        
    def __str__(self) -> str:
        """
        Returns a string representation of the trainer, with their name and Pokedex completion percentage.

        Returns:
            String of the following format: Trainer <trainer_name> Pokedex Completion: <completion>%
        """
        return f"Trainer {self.get_name()} Pokedex Completion: {int(self.get_pokedex_completion() * 100)}%"


if __name__ == '__main__':
    t = Trainer('Ash')
    print(t)
    t.pick_team("Random")
    print(t)
    print(t.get_team())

