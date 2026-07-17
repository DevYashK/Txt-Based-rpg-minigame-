# | Imports
import pygame
import random
import time
import os
from game.player import *

# | Variables & Initialisation
turn = "deciding_first_attacker"
timer = 0 # Used to count how many ticks pass in given timeframe
player_clicks = 0 # Counts number of clicks performed by player

pygame.init()
pygame.display.init()

enemy = {
    "name" : "Test_Enemy", # DISPLAY NAME
    "health" : 4, # HEALTH POINTS
    "damage" : 4, # DAMAGE POINTS
    "crit_chance" : 30, # PERCENTAGE
    "critical_multiplier" : 2,# DAMAGE MULTIPLIER 
    "click_range" : [20, 30], # NUMBER OF CLICKS REQUIRED WHEN ATTACKING
    "tick_range" : [5*60, 7*60], # NUMBER OF TICKS GIVEN TO ATTACK
    "gold_range" : [100, 200] # GOLD REWARD WHEN ENEMY IS KILLED
    }
    # FOR THE RANGE ATTRIBUTES, A RANDOM NUMBER WITHIN THE RANGE IS TAKEN

TPS = 60 # This will be the tick rate for program (60 ticks per second)
SCRN_WIDTH = 200 # Width of attack screen
SCRN_HEIGHT = 200 # Height of attack screen

# | Functions
def init_battle():
    global turn, timer, player_clicks
    turn = "deciding_first_attacker"
    timer = 0
    player_clicks = 0

def battle(enemy, gold, health):
    global turn, timer, player_clicks, num_ticks, num_clicks

    player["hp"] = health
    
    if turn == "deciding_first_attacker":
        turn = decide_first_attacker()

    elif turn == "attacking":
        attack_scrn = pygame.display.set_mode((SCRN_WIDTH,SCRN_HEIGHT))
        pygame.display.set_caption(enemy["name"]) #Sets the title of the screen to the name of the enemy
        click(num_ticks)
            
    elif turn == "attack_dialogue":
        num_ticks = random.randint(enemy["tick_range"][0], enemy["tick_range"][1]) #Gets a random value between the range of ticks and clicks
        num_clicks = random.randint(enemy["click_range"][0], enemy["click_range"][1])
        attack_dialogue(num_ticks, num_clicks)
        timer = 0
        player_clicks = 0
        turn = "attacking"
                    
    elif turn == "defending":
        defend(enemy)

    elif turn == "calculating_dmg":
        return calculate_dmg(enemy, num_clicks, gold)

def defend(enemy):
    global turn
    os.system("cls")
    print("---------------------------------------------------")
    print(f"{enemy['name'].upper()} IS ATTACKING...")
    print("---------------------------------------------------")
    time.sleep(2)
    os.system("cls")
    
    random_int = random.randint(1, 100)
    if random_int <= enemy["crit_chance"]: #If critical chance occurs
        print("YOU HAVE BEEN CRITICALLY HIT!")
        time.sleep(2)
        dmg = enemy['damage'] * enemy['critical_multiplier']
        print("---------------------------------------------------")
        print(f"{enemy['name'].upper()} DEALT {dmg} DAMAGE")
        print("---------------------------------------------------")
    else: #If not critical chance occurs
        dmg = enemy['damage']
        print("---------------------------------------------------")
        print(f"{enemy['name'].upper()} DEALT {dmg} DAMAGE")
        print("---------------------------------------------------")
    
    time.sleep(2)
    print(f"YOUR HEALTH: {player['hp']} -> {player['hp'] - dmg}")
    print(f"ENEMY HEALTH: {enemy['health']}")
    print("---------------------------------------------------")
    player["hp"] -= dmg

    if player["hp"] <= 0:
        player_death()
    else:
        time.sleep(2)
        input("[PRESS ENTER TO CONTINUE]")
        turn = "attack_dialogue"
    
def decide_first_attacker(): #Using the player's luck attribute, determines if the player or opponent attack first
    random_int = random.randint(1, 100)
    if random_int <= player["luck"]:
        turn = "attack_dialogue"
    else:
        turn = "defending"
        
    return turn
    
def attack_dialogue(num_ticks, num_clicks):
    global turn
    seconds = round(num_ticks/60) #Converts from ticks to seconds
    
    os.system("cls") #Clear the terminal
    print("YOUR TURN TO ATTACK")
    time.sleep(2)#Delay of x seconds
    os.system("cls")
    print(f"---------------------------------------------------\nGET READY TO CLICK THE BOX {num_clicks} TIMES IN {seconds} SECONDS\n---------------------------------------------------")
    time.sleep(1)
    
    string = "[READY]       [STEADY]        [GO]"
    for char in string:
        print(char, end="")
        time.sleep(0.1)
    print("") #New line
    
def click(num_ticks): #num_ticks -> time allowed to spam button; num_clicks -> number of button presses 
    global turn, timer, player_clicks
    
    if timer <= num_ticks: #If the elapsed ticks have not yet exceeded the number of ticks allowed for spamming
        timer += 1 #Increment elapsed ticks by 1
        
        for event in pygame.event.get(): #For every input passed in by the player
            if event.type == pygame.MOUSEBUTTONDOWN:#If the input is a key press and is the spacebar
                player_clicks += 1 #Increment the click counter by 1
        
        print(int(num_ticks/60) - int(timer/60))
        pygame.display.update() #Update the screen at every tick
       
    else: #If the elapsed ticks have exceeded the number of ticks allowed for spamming
        pygame.display.quit() #Close the screen
        turn = "calculating_dmg"
    
def calculate_dmg(enemy, num_clicks, gold):    
    global turn
    offset = 20 #This value reflects the leniency of the offset multiplier
    offset_multiplier = round(((-1/offset)*((player_clicks - num_clicks) ** 2) + 1), 2) #If the clicks are different to what is required, a reduction on the damage output is calculated
    if offset_multiplier < 0:#If offset multiplier is negative then the enemy will gain health rather than losing health which would break the game
        offset_multiplier = 0 #therefore offset multiplier set to 0 and so no damage is dealt 
        is_crit = False #If offset multiplier is 0 then no critical strike chance will be applied    
        #final_multiplier = offset_multiplier #no crit multiplier applied
    else: #If offset multiplier is positive 
        random_int = random.randint(1, 100) #Using the player's crit_chance attribute, determine whether the critical_multiplier will be applied
        if random_int <= player["critical_chance"]: #If critical chance occurs
            is_crit = True
        else:
            is_crit = False
    
    final_multiplier = offset_multiplier * player["critical_multiplier"] ** is_crit
    
    os.system("cls")
    print("---------------------------------------")
    print(f"YOUR CLICKS     :    {player_clicks}\nREQUIRED CLICKS :    {num_clicks}\nCRITICAL HIT    :    {is_crit}\nMULTIPLIER      :    {offset_multiplier} x {player['critical_multiplier'] ** is_crit} = {final_multiplier}\nDAMAGE          :    {player['damage']} x {final_multiplier} = {player['damage']*final_multiplier}")
    print("---------------------------------------")
    time.sleep(2)
    print(f"YOUR HEALTH     :    {player['hp']}")
    print(f"ENEMY HEALTH    :    {enemy['health']} -> {max(0, enemy['health'] - player['damage'] * final_multiplier)}")
    print("---------------------------------------")
    
    enemy["health"] -= player['damage'] * final_multiplier #Reduce the opponent's health by the calculated amount
    
    time.sleep(2)
    if enemy["health"] <= 0:
        input("[PRESS ENTER TO CONTINUE]")
        os.system("cls")
        return enemy_death(enemy, gold)
    else:
        input("[PRESS ENTER TO CONTINUE]")
        os.system("cls")
        turn = "defending"

def player_death(): 
    print("YOU DIED")

def enemy_death(enemy, gold):
    os.system("cls")
    print("---------------------------------------------------")
    print(f"{enemy['name']} HAS BEEN SLAIN")
    print("---------------------------------------------------")
    time.sleep(2)
    
    gold_gained = random.randint(enemy['gold_range'][0], enemy['gold_range'][1]) #Takes a random value from the range supplied by 'gold' in the enemy dict
    print(f"{gold_gained} GOLD GAINED")
    print(f"YOUR GOLD: {gold} -> {gold + gold_gained}")
    print("---------------------------------------------------")
    time.sleep(2)
    player["is_battling"] = False # Player is no longer battling since the enemy has been defeated 
    input("[PRESS ENTER TO CONTINUE]")
    enemy["health"] = 2 # hacky fix, sue me

    return [player["hp"], gold_gained]
