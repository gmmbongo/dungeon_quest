import random

def main():
    def setup_player():
        """
        Prompts the user to create their player profile.

        Returns:
            dict: A dictionary containing player stats with the following keys:
                - "name" (str): Player's name (entered by user)
                - "health" (int): Starting health, set to 10
                - "inventory" (list): Starts as an empty list
        Example:
            >>> setup_player()
            Enter your name: Ailene
            {'name': 'Ailene', 'health': 10, 'inventory': []}
        """
        name = input("Enter your name: ")
        player = {
            "name": name,
            "health": 10,
            "inventory": []
        }
        return player

    def create_treasures():
        """
        Creates a dictionary of treasures, where each treasure has a value.

        Returns:
            dict: Example:
                {
                    "gold coin": 5,
                    "ruby": 10,
                    "ancient scroll": 7,
                    "emerald": 9,
                    "silver ring": 4
                }
        """
        treasures = {
            "Golden Crown": 100,
            "Jeweled Dagger": 75,
            "Ancient Coin": 50,
            "Emerald Amulet": 120,
            "Silver Chalice": 60
        }
        return treasures

    def display_options(room_number):
        """
        Displays available options for the player in the current room.
        """
        print(f"\nYou are in room {room_number}.")
        print("What would you like to do?")
        print("1. Search for treasure")
        print("2. Move to next room")
        print("3. Check health and inventory")
        print("4. Quit the game")

    def search_room(player, treasures):
        """
        Simulates searching the current room.
        Outcome is randomly treasure or trap.
        """
        outcome = random.choice(["treasure", "trap"])

        if outcome == "treasure":
            item = random.choice(list(treasures.keys()))
            player["inventory"].append(item)
            print(f"  You found a {item}!")
        else:
            player["health"] -= 2
            print("  Oh no! You triggered a trap! You lost 2 health.")

    def check_status(player):
        """
        Displays the player's current health and inventory.
        """
        print(f"\nHealth: {player['health']}")
        if player["inventory"]:
            print(f"Inventory: {', '.join(player['inventory'])}")
        else:
            print("Inventory: You have no items yet.")

    def end_game(player, treasures):
        """
        Ends the game and displays a summary.
        """
        total = sum(treasures[item] for item in player["inventory"])
        print("\n--- GAME OVER ---")
        print(f"Final health: {player['health']}")
        if player["inventory"]:
            print(f"Items collected: {', '.join(player['inventory'])}")
        else:
            print("Items collected: none")
        print(f"Total treasure value: {total} gold")
        print("Thanks for playing!")

    def run_game_loop(player, treasures):
        """
        Main game loop — 5 rooms, player picks an action each room.
        """
        for room_number in range(1, 6):
            display_options(room_number)

            while True:
                choice = input("Enter your choice (1-4): ")

                if choice == "1":
                    search_room(player, treasures)
                    break
                elif choice == "2":
                    print("  You move to the next room...")
                    break
                elif choice == "3":
                    check_status(player)
                elif choice == "4":
                    print("  You quit the dungeon.")
                    end_game(player, treasures)
                    return
                else:
                    print("  Invalid choice. Please enter 1, 2, 3, or 4.")

            if player["health"] < 1:
                print("  You ran out of health!")
                end_game(player, treasures)
                return

        end_game(player, treasures)

    # -----------------------------------------------------
    # GAME ENTRY POINT (Leave this section unchanged)
    # -----------------------------------------------------
    player = setup_player()
    treasures = create_treasures()
    run_game_loop(player, treasures)

if __name__ == "__main__":
    main()