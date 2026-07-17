# | Imports
import os
import pygame
from colorama import Fore, init
from game.plr_map import places
from game.parse_input import normalise_input
from game.player import player
from game.enemies import mobs
from game.battle_system import battle, init_battle
import game.items as items

init(autoreset=True)
clock = pygame.time.Clock()
pygame.init()

# | Variables
current_room = places["Cave"]
inventory = []

UNDERLINE = '\033[4m'
RESET = '\033[0m'

# | Story Compatibility
intro_complete = False
shipment_quest_active = False
initial_gear = False
game_ended = False

def wizard_gear_check():
    global initial_gear

    if initial_gear:
        return

    has_wand = any(item["name"] == "Wizard Wand" for item in inventory)
    has_hat = any(item["name"] == "Wizard Hat" for item in inventory)

    initial_gear = (has_wand and has_hat)

def shipment_add_check():
    global shipment_location

    if current_room["name"] == "House 4" and shipment_quest_active:
        beer_exists = any(item["name"] == "Stolen Beer Shipment" for item in places["Dock 1"]["items"])
        if not beer_exists:
            print(f"\n{Fore.YELLOW}Unlocked beer shipment location!")
            places["Dock 1"]["items"].append(items.item_shipment)

def sewer_key_check():
    key_exists = any(item["name"] == "Key" for item in places["Mystical Forest"]["items"])
    has_key = any(item["name"] == "Key" for item in inventory)
    
    if not key_exists and not has_key:
        places["Mystical Forest"]["items"].append(items.item_key)

    return has_key

def boat_cost_check(goto):
    global current_room

    if current_room == places["Dock 1"] or current_room == places["Dock 2"]:
        if goto == places["Lake"]:
            print(f"{Fore.RED}YARRR! To cross over you must give me 1000 gold! Do you accept? (y/n)")
            ans = input("> ")

            if ans.lower() == "y":
                if player["gold"] >= 1000:
                    player["gold"] -= 1000
                    current_room = places["Lake"]
                    print(f"{Fore.GREEN}Pleasure doing business!")
                    input()
                    return True
                else:
                    print(f"{Fore.RED}OI! YOU ONLY HAVE {player['gold']} GOLD! I heard there are mobs in house 2...")

            print(f"{Fore.RED}Quit wasting my time!")
            input()

# | Options
def list_of_items(items):
    item_names = [f'{Fore.CYAN}{item["name"]}{Fore.RESET}' for item in items]
    if len(items) > 1:
        return f', a '.join(item_names[:-1]) + f', and a {Fore.CYAN}{item_names[-1]}'
    else:
        return f', a '.join(item_names)

def current_room_info():
    print(f"\n{Fore.CYAN}=================")
    print(f"{current_room['name'].upper()}")
    print(f"{Fore.CYAN}=================")
    print(f"\n{current_room['description'].upper()}\n")

    if len(current_room["items"]) > 0:
        print(f"In this room there's a {list_of_items(current_room['items'])}\n")

def print_inventory_items():
    inventory_items = list_of_items(inventory)
    if len(inventory_items) > 0:
        print(f"You have a {list_of_items(inventory)}\n")

def print_options():
    print(f"{Fore.CYAN}=================")
    print("YOUR OPTIONS")
    print(f"{Fore.CYAN}=================\n")

    if intro_complete:
        for i in current_room["items"]:
            if i not in inventory:
                print(f"{Fore.CYAN}TAKE{Fore.RESET} {i['id'].upper()}")

        for i in inventory:
            print(f"{Fore.CYAN}DROP{Fore.RESET} {i['id'].upper()}")

        if initial_gear:
            for direction, exit_name in current_room["exits"].items():
                print(f"{Fore.CYAN}GO{Fore.RESET} {UNDERLINE}{direction.upper()}{RESET} to {exit_name}")

        if current_room == places["House 2"]:
            print(f"{Fore.CYAN}FIGHT{Fore.RESET} slimes")

    for person in current_room["talk_to"]:
        print(f"{Fore.CYAN}TALK{Fore.RESET} {person.upper()}")

# | Execution
def do_go(direction):
    global current_room

    if direction in current_room["exits"]:
        if direction == "boat":
            boat_cost_check(places[current_room["exits"][direction]])
            return
        elif current_room == places["Capital City"] and direction == "portcullis":
            print(f"{Fore.RED}OI! You don't have permission to access the castle!")
            input()
            return
        elif current_room == places["Sewer"] and direction == "back exit":
            has_key = sewer_key_check()
            if not has_key:
                print(f"{Fore.RED}You need a key to access here!")
                print(f"{Fore.YELLOW}HINT: Someone may have dropped a key in the mystical forest!")
                input()
                return

        current_room = places[current_room["exits"][direction]]
        shipment_add_check()
    else: 
        print("HEY! You can't go there!")

def do_take(item_id):
    item_ids = [item["id"] for item in current_room["items"]]

    if item_id in item_ids:
        for obj in current_room["items"]:
            if obj["id"] == item_id:
                inventory.append(obj)
                current_room["items"].remove(obj)   
    
    wizard_gear_check()

def do_drop(item_id):
    item_ids = [item["id"] for item in inventory]

    if item_id in item_ids:
        for obj in inventory:
            if obj["id"] == item_id:
                current_room["items"].append(obj)
                inventory.remove(obj)

def do_talk(person):
    global intro_complete, shipment_quest_active, game_ended

    if person in current_room["talk_to"]:
        if person == "wizard":
            intro_complete = True
            player["gold"] = 300
        elif person == "tavern keeper":
            status = current_room["talk_to"][person](inventory, shipment_quest_active)
            shipment_quest_active = True

            if status:
                player["gold"] += 500
                inventory.remove(items.item_shipment)

            return
        elif person == "king wizard":
            current_room["talk_to"][person]()
            game_ended = True
            return

        current_room["talk_to"][person]()

def do_fight(enemy):
    init_battle()
    player["is_battling"] = True
    while player["is_battling"]:
        clock.tick(60)
        battle(mobs[enemy], player["gold"], player["hp"])
    os.system("cls")

    player["gold"] += 100

def do_action(user_input):
    if len(user_input) < 1:
        return
    
    command = user_input[0]
    
    if command in do_functions:
        if len(user_input) > 1:
            argument = ' '.join(user_input[1:])
            do_functions[command](argument)
        else:
            print(f"{command.capitalize()} ___?")

do_functions = {
    "go": do_go,
    "take": do_take,
    "drop": do_drop,
    "talk": do_talk,
    "fight": do_fight
}

# | Main
def main():
    while not game_ended:
        # Options
        current_room_info()
        print_inventory_items()
        print_options()

        # Execution
        user_input = input("> ")
        normalised_input = normalise_input(user_input)
        do_action(normalised_input)


if __name__ == "__main__":
    main()
