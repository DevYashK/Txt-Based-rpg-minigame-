# | Imports
from game.items import *
from game.dialogue_functions import *

# | Map Locations
place_city = {
    "name": "City",

    "description":
        """This is the main city!""",

    "exits": {"uphill pathway": "Cave", "boulevard": "House 1", "side street": "House 2",
              "small alley": "House 3", "downhill": "House 4", "south east": "Dock 1",
              "east": "Tavern"},

    "items": [],

    "talk_to": {}
}

place_cave = {
    "name": "Cave",

    "description":
        """This is a huge, dark, mysterious cave. This is where the wizard brought you 
when you were drunk to save you.""",

    "exits": {"south pathway": "City"},

    "items": [item_hat, item_basic_wand],

    "talk_to": {"wizard": wizard_cave}
}

place_house1 = {
    "name": "House 1",

    "description":
        """This is House 1. An elderly woman answers the door. She introduces herself as Anna, the local mage. You ask 
if she's heard about the missing beer shipment. She denies hearing about it. She warns that she's heard about a loch 
ness monster that lives in the river between the two docks incase we go there to find the missing shipment. Anna also 
talks about how the King is known to offer high rewards for those that save the city from danger.""",

    "exits": {"main door": "City"},

    "items": [],

    "talk_to": {}
}

place_house2 = {
    "name": "House 2",

    "description":
        """This is House 2. A man answers the door with a cigarette in his mouth. He reeks of alcohol and gives you a 
dirty look. You ask about the missing beer shipment and he invites you in... He asks you where you heard about the issue 
and why you're looking for it. His tone is full of suspicion and you get a hunch he knows something about it. FIGHT SLIMES TO EARN COINS!""",

    "exits": {"main door": "City"},

    "items": [],

    "talk_to": {}
}

place_house3 = {
    "name": "House 3",

    "description":
        """This is House 3. There's a man starting the engine to his four wheel drive. You ask if he's seen anything 
suspicious lately. He explains that he works at the docks and a group of men were seen loitering the one of the 
warehouses close to closing time. He recognised one of the men to be his good mate, Jason and assumed it was 
authorised work. He hurries into his four wheel drive and wishes you good luck.""",

    "exits": {"main door": "City"},

    "items": [],

    "talk_to": {}
}

place_house4 = {
    "name": "House 4",

    "description":
        """This is House 4. You call for Jason. You disguise yourself as a customer interested in buying illegal goods. 
Jason buys the act and tells you who to meet and where. It's in Warehouse 2 at the docks at the southeast of the city.""",

    "exits": {"main door": "City"},

    "items": [],

    "talk_to": {}
}

place_tavern = {
    "name": "Tavern",

    "description":
        """This is the Tavern. Talk to the tavern keeper to see what he has to say.""",

    "exits": {"entrance door": "City"},

    "items": [],

    "talk_to": {"tavern keeper": tavern_1, "drunkard": drunkard_dialog}
}

place_docks1 = {
    "name": "Dock 1",

    "description":
        """This is the Dock 1. Is this where the missing beer shipment is?""",

    "exits": {"entrance": "City", "boat": "Lake"},

    "items": [],

    "talk_to": {}
}

place_tavern2 = {
    "name": "Tavern 2",

    "description":
    """This is the Tavern. You can save progress.""",

    "exits": {"north east": "Capital City"},

    "items": [],

    "talk_to": {"drunkard": drunkard_2}
}

place_lake = {
    "name": "Lake",

    "description":
        """This is the lake. Seems like there isn't a lochness monster in the water of this lake.""",

    "exits": {"rear end": "Dock 1", "front end": "Dock 2"},

    "items": [],

    "talk_to": {}

}

place_docks2 = {
    "name": "Dock 2",

    "description":
        """This is the Dock 2. There is nothing here however you see a pathway leading you 
to a dark forest. There is a signboard at the entrance of the pathway that says, 
'Mystical Forest'.""",

    "exits": {"trail way": "Mystical Forest", "boat": "Lake"},

    "items": [],

    "talk_to": {}
}

place_forest = {
    "name": "Mystical Forest",

    "description":
        """This is the Mystical Forest. There should be mobs here but it's earily quiet..""",

    "exits": {"trail way": "Capital City", "rear trail": "Dock 2"},

    "items": [],

    "talk_to": {}
}

place_capital_city = {
    "name": "Capital City",

    "description":
        """This is the Capital City! There is a tavern nearby.""",

    "exits": {"trail way": "Mystical Forest", "north": "Tavern 2", "portcullis": "Castle",
              "downtown": "Sewer"},

    "items": [],

    "talk_to": {}
}

place_tavern3 = {
    "name": "Tavern 3",

    "description":
        """This is the Tavern.""",

    "exits": {"doorway": "Capital City"},

    "items": [],

    "talk_to": {"tavern keeper": tavern_2, "drunkard": drunkard_3}
}

place_castle = {
    "name": "Castle",

    "description":
        """Congratulations! You've made it into the Castle, the Home of the King!""",

    "exits": {"narrow alley": "Sewer", "basement": "Dungeons", "upstairs": "Master Bedroom",
              "throne room": "Wizard Tower"},

    "items": [],

    "talk_to": {}
}

place_tower = {
    "name": "Wizard Tower",

    "description":
        """This is the Wizard Tower. The King is Here!!""",

    "exits": {"doorway": "Castle"},

    "items": [],

    "talk_to": {"king wizard": king_wizard_dialogue}
}

place_dungeons = {
    "name": "Dungeons",

    "description":
        """These are the Dungeons. The King is not here. Oh no, the royal guards might find you.""",

    "exits": {"upstairs": "Castle"},

    "items": [],

    "talk_to": {}
}

place_bedroom = {
    "name": "Master Bedroom",

    "description":
        """This is the Master Bedroom. The King isn't here as well. There is a large stack of newspapers, the latest issue on the top.""",

    "exits": {"door": "Castle"},

    "items": [],

    "talk_to": {}
}

place_sewer = {
    "name": "Sewer",

    "description":
        """You discover the sewer. You remember the drunkards words about a secret passage. If the King doesn't die by your assassination he will surely die from the stench you are developing. Try entering the door into the Castle.""",

    "exits": {"front exit": "Capital City", "back exit": "Castle"},

    "items": [],

    "talk_to": {}
}

place_library = {
    "name": "Library",

    "description":
        """You enter the Library hoping to find more clues on the secret passage. You briefly skim through a few books in the 'History' section. In one of the books you find something rather interesting...SACRIFICE A LIFE, AND HIS POWER SHALL BE YOURS.""",

    "exits": {"entrance": "Castle"},

    "items": [],

    "talk_to": {}
}

places = {
    "City": place_city,
    "Cave": place_cave,
    "House 1": place_house1,
    "House 2": place_house2,
    "House 3": place_house3,
    "House 4": place_house4,
    "Tavern": place_tavern,
    "Tavern 2": place_tavern2,
    "Tavern 3": place_tavern3,
    "Dock 1": place_docks1,
    "Dock 2": place_docks2,
    "Lake": place_lake,
    "Mystical Forest": place_forest,
    "Capital City": place_capital_city,
    "Castle": place_castle,
    "Wizard Tower": place_tower,
    "Dungeons": place_dungeons,
    "Master Bedroom": place_bedroom,
    "Sewer": place_sewer
}
