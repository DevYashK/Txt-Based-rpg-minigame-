# | Imports
import pygame # Required for delay timers and setting tickrates
import os # Useful for os.system("cls") which clears terminal
from colorama import Fore, init
from game.battle_system import battle, init_battle
from game.enemies import mobs
from game.player import *

# | Variables & Initialisation
clock = pygame.time.Clock() # Creates clock thats locked at given tick rate
pygame.init() # Initialise pygame library

tavern_1_complete = False

init(autoreset=True)

# | Dialogue Function
def dialogue(character, text):
    text = text.replace("\n", " ")
    print(f"{Fore.CYAN}{character}: {Fore.RESET} {text}")
    input()

def fight(mob):
    init_battle()
    player["is_battling"] = True
    while player["is_battling"]:
        clock.tick(60) # Lock this loop at 60 ticks per second
        battle(mob, 0, 100) # This should take a parameter of a dictionary of the enemy currently being fought. For now it is a test enemy
    os.system("cls") # This clears the terminal

# | Speech Functions
def wizard_cave():
    user_name = input("Enter your name: ")

    dialogue("Wizard", f"""You finally woke up {user_name}... You must be confused as to what is happening. 
Let me explain...""")

    dialogue("Wizard", """You had too much to drink last night and nearly got yourself in trouble and I 
saved you just in time before you died.""")

    dialogue("You", "Thank you... but... why?")

    dialogue(
        "Wizard", """I saw a lot of myself in you. I too was once a helpless peasant.. and I'm positive I 
can turn you into something greater. A wizard perhaps..?""")

    dialogue("You", "A wizard??!! Am I in hell??")

    dialogue("Wizard", """Over here, you are to become a wizard and do as I tell you to. Consider it payment 
for saving your life! You will return home once you have done what I need you to do.""")

    dialogue("You", "Where do I begin?")

    dialogue("Wizard", """The King is an evil fellow. He may look like the ideal leader a place needs but 
he is up to no good. He plans to grow the population to commit a terrible thing. The reason as to why he would do such 
a thing is unknown and up to you to uncover it. However, that is not your main mission.""")

    dialogue("Wizard", "Your main mission is to kill the King.")

    dialogue("Wizard", "Let me teach you how to attack and defend yourself.")

    fight(mobs["Tutorial Mobs"])
    
    dialogue("Wizard", """Well done. You have mastered the way to attack your enemies and defend yourself
from them! You are ready to be a wizard. Here.. take my wand and hat.""")

    # add wand and hat to inventory

    dialogue(
        "Wizard", """Remember.. you will be the SAVIOUR of this land once you kill the King. The people
will remember your name and celebrate you for years to come. Be our hero and do what nobody has ever dared to.""")

    dialogue("Wizard", """Make your way into the city and find your way into the castle. Make sure to take
the WIZARD HAT and WIZARD WAND to adventure! Until we meet again!""")
    
    print(f"{Fore.YELLOW}HINT:{Fore.RESET} The tavern keeper in the city wants to speak to you")
    input()

def tavern_1_reward():
    global tavern_1_complete

    dialogue("Tavern Owner", "Any luck?")

    dialogue("You", "It's at the docks in Warehouse 2.")

    dialogue("Tavern Owner", "Impressive work. As promised.. here's your reward! You should head to the castle, I heard you have to go through the docks!")

    tavern_1_complete = True

def tavern_1_active():
    dialogue("Tavern Owner", "Keep looking! Ask around the neighbourhood!")

def tavern_1_completed():
    dialogue("Tavern Owner", "Oh it's you lurking around again...")

def tavern_1(inventory, shipment_quest_active):
    beer_exists = any(item["name"] == "Stolen Beer Shipment" for item in inventory)

    if beer_exists and shipment_quest_active:
        tavern_1_reward()
        return True
    elif tavern_1_complete:
        tavern_1_completed()
        return
    elif shipment_quest_active:
        tavern_1_active()
        return

    dialogue("Tavern Keeper", """Don't think I've seen you around. You're looking rough.. What brings you here?""")

    dialogue("You", "Need a beer.")

    dialogue("Tavern Keeper", "Sorry man.. we just ran out.")

    dialogue("You", "What kind of tavern doesn't have beer??")

    dialogue("Tavern Keeper", """A large shipment of beer was supposed to come by yesterday but delivery 
never came... Didn't help that my supplier couldn't be bothered to sort it out.""")
    
    dialogue("You", "No luck finding it?")

    dialogue("Tavern Keeper", """I'd pay a good amount for someone to track it down for me since I've got 
too much on my hands.""")

    dialogue("You", "Got a reward?")

    dialogue("Tavern Keeper", "500 gold coins good enough for you?")

    dialogue("You", "On it.")

    dialogue("Tavern Keeper", "Try asking around in the neighbourhood nearby. They might know a thing or two.")

def drunkard_dialog():
    dialogue("Drunkard", "The King is mad! Don't trust a word out his mouth! We are all done for!")

def docks_dialogue():
    dialogue("Officer", """Welcome to the docks! Please pay 1000 gold coins if you wish to cross the river! "
Cross at your own risk!""")

def ship_dialogue():
    print("The ship starts to rumble. The waves become choppy and everyone begins to panic...")

def defeat_monster():
    print("""You slayed the loch ness monster! The passengers on the ship are impressed and clap for you! Some call you 
the hero of the land and you enjoy the praise! Well done!""")

def tavern_2():
    dialogue("Tavern Keeper", "What can I get the righteous slayer?")

    dialogue("You", "Hahaaa please don't call me that.")

    dialogue("Tavern Keeper", "Here.. a beer! On the house!")

    dialogue("You", "Do you know how I can get to the castle from here?")

    dialogue("Tavern Keeper", "Did the King already hear about what you did..?")

    dialogue("You", "Uh.... Just wanted to do a bit of sightseeing.")

    dialogue(
        "Tavern Keeper", """Oh... alright then.. first make your way through the Mystical Forest. You'll 
end up at the Capital City and finding the castle should be easy from that point on.""")

    dialogue("You", "Got it.")

def drunkard_2():
    dialogue("Drunkard", "DO NOT TURN YOUR BACK ON OUR GENEROUS KING! FOR HE HAS GIVEN US EVERYTHING WE NEED!")

def tavern_3():
    dialogue("Tavern Keeper", "Anything for you?")

    dialogue("You", "A beer would do.")

    dialogue("Tavern Keeper", """Here ya go.. I heard you're quite the fighter. 
You could even kill the King at this point.""")
    
    dialogue("You", "Kill the King..?")

    dialogue("Tavern Keeper", "Oh... wrong crowd. My bad..")

    dialogue("You", "I can be convinced.. go on..")

    dialogue("Tavern Keeper", """He can't be trusted is all I would say. But to be fair, you shouldn't trust
anyone that has power here. Mages, wizards and royals.. they're all full of deceit.""")

def drunkard_3():
    dialogue("Drunkard", "SECRET PASSAGES UNDERGROUND AND ABOVE GROUND MAKE THE CITY! FIND YOURSELF IN THE SEWERS OR IN CAVES!!!!!!!")

def guard_dialogue():
    dialogue("Castle Guard", "Greetings! Word has spread that you are the one that killed the loch ness monster!")

    dialogue("Castle Guard", """The King invites you to the Castle to thank you personally! We shall escort 
you to the Royal Castle.""")

def king_dialogue():
    dialogue("The King", "What is all this!")

    dialogue("You", "I know what you're planning! I am here to save the kingdom from you!")

    dialogue("The King", "From me??!! I have done nothing but serve them well!")

def kill_king():
    fight(mobs["king"])

    dialogue("You", "I will be the saviour of the Kingdom.")
    dialogue("The King", "No.... you've been lied to....")

    print(f"{Fore.CYAN}=============================================")
    print(f"{Fore.RED}YOU KILLED THE KING.")
    print("The Wizard lied to you.... the King never planned a mass genocide.")
    print("The Kingdom has lost their beloved King.")
    print("The evil Wizard has now gained the King's powers.")
    print(f"{Fore.CYAN}=============================================")
    print("GAME OVER")
    print(f"{Fore.CYAN}=============================================")
    input()

def kill_wizard():
    fight(mobs["wizard"])

    dialogue("You", "How dare you! You lied and manipulated me. Did you even save me??")
    dialogue("The Wizard", "HHAHAHAAHAHHAHA I saved you.. for my own need. You peasant!")
    dialogue("You", "I've heard enough from you.")

    print(f"{Fore.CYAN}=============================================")
    print(f"{Fore.RED}YOU KILLED THE EVIL WIZARD.")
    print("The Wizard lied to you.... the King never planned a mass genocide.")
    print("He only wanted the King's powers.")
    print(f"{Fore.CYAN}=============================================")
    print("GAME OVER")
    print(f"{Fore.CYAN}=============================================")
    input()

def choice_loop():
    print(f"{Fore.YELLOW}The choice is yours\n1) Kill the king\n2) Kill the wizard ")
    choice = input("> ")

    if choice in ["1", "2"]:
        if choice == "1":
            kill_king()
        else:
            kill_wizard()
    else:
        choice_loop()

def king_wizard_dialogue():
    dialogue("The King", "What is all this!")

    dialogue("You", "I know what you're planning! I am here to save the kingdom from you!")

    dialogue("The King", "From me??!! I have done nothing but serve them well!")

    print("\nSuddenly there is a loud crack of lightning outside the Tower.")
    print("BOOM")
    print("The Wizard enters the Tower with a smug look on his face.")

    dialogue("The King", "Brother?? I have not seen you in ages!")

    dialogue("You", "Brother!?")

    dialogue("The Wizard", "It's time I get what I deserve.")

    dialogue("The King", "No.. you cannot do this. Too much power will kill you.")

    dialogue("The Wizard", "Come on peasant.. do what I've asked you to do.....")

    choice_loop()
