from BaseClasses import MultiWorld
from ..generic.Rules import set_rule
from .Options import CCCharlesOptions

def set_rules(multiworld: MultiWorld, options: CCCharlesOptions, player: int) -> None:
    ## Main variables initializations
    fogbane_relic_pack = "Fogbane Relic Pack"
    can_open_chests = lambda state: state.has("Lockpicks", player)
    can_open_mine_shaft_chest = can_open_chests # See "Fall and OHKO conditions"
    can_end_lizebeth_murkwater_mission = lambda state: state.has("Dead Fish", player)
    can_end_darly_mission = lambda state: state.has("Ancient Tablet", player)
    can_end_theodore_mission = lambda state: state.has("Blue Box", player)
    can_end_sasha_mission = lambda state: state.has("Page Drawing", player, 8)
    can_end_santiago_mission = lambda state: state.has("Journal", player)
    can_end_john_smith_mission = lambda state: state.has("Box of Rockets", player)
    can_end_claire_mission = lambda state: state.has("Breaker", player, 4)
    can_end_paul_mission = lambda state: state.has("Remote Explosive x8", player)
    can_end_ronny_mission = lambda state: state.has("Employment Contracts", player)
    can_end_pickle_lady_mission = lambda state: state.has("Jar of Pickles", player)

    ## Rules related to options ##
    # The Cursed Fogs
    if options.cursed_fogs != "no":
        # Special case for the Wooden Bridge
        can_interact_on_wooden_bridge = lambda state: state.has_any(
            (fogbane_relic_pack, "Fogbane Relic - Wooden Bridge"), player)
        can_end_paul_mission = can_end_paul_mission and can_interact_on_wooden_bridge

        # Entrances related to the Cursed Fogs
        set_rule(multiworld.get_entrance("Mine Shaft Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Mine Shaft"), player))
        set_rule(multiworld.get_entrance("Junkyard Area Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Junkyard Area"), player))
        set_rule(multiworld.get_entrance("Junkyard Shed Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Junkyard Shed"), player))
        set_rule(multiworld.get_entrance("South House Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - South House"), player))
        set_rule(multiworld.get_entrance("Military Base Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Military Base"), player))
        set_rule(multiworld.get_entrance("South Mine Outside Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - South Mine Outside"), player))
        set_rule(multiworld.get_entrance("Middle Station Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Middle Station"), player))
        set_rule(multiworld.get_entrance("Canyon Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Canyon"), player))
        set_rule(multiworld.get_entrance("Watchtower Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Watchtower"), player))
        set_rule(multiworld.get_entrance("Haunted House Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Haunted House"), player))
        set_rule(multiworld.get_entrance("Santiago's House Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Santiago's House"), player))
        set_rule(multiworld.get_entrance("Port Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Port"), player))
        set_rule(multiworld.get_entrance("Doll Woods Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Doll Woods"), player))
        set_rule(multiworld.get_entrance("Cliff House Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Cliff House"), player))
        set_rule(multiworld.get_entrance("Rocket Grounds Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Rocket Grounds"), player))
        set_rule(multiworld.get_entrance("Workshop Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Workshop"), player))
        set_rule(multiworld.get_entrance("Tower Near Workshop Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Tower Near Workshop"), player))
        set_rule(multiworld.get_entrance("Lighthouse Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Lighthouse"), player))
        set_rule(multiworld.get_entrance("North Mine Outside Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - North Mine Outside"), player))
        set_rule(multiworld.get_entrance("Wooden Bridge Fogless", player),
            can_interact_on_wooden_bridge)
        set_rule(multiworld.get_entrance("Museum Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Museum"), player))
        set_rule(multiworld.get_entrance("Barbed Shelter Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Barbed Shelter"), player))
        set_rule(multiworld.get_entrance("West Beach Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - West Beach"), player))
        set_rule(multiworld.get_entrance("Church Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Church"), player))
        set_rule(multiworld.get_entrance("West Cottage Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - West Cottage"), player))
        set_rule(multiworld.get_entrance("Trailer Cabin Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Trailer Cabin"), player))
        set_rule(multiworld.get_entrance("Tall Towers Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Tall Towers"), player))
        set_rule(multiworld.get_entrance("North Beach Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - North Beach"), player))
        set_rule(multiworld.get_entrance("Mob Camp Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Mob Camp"), player))
        set_rule(multiworld.get_entrance("Mine Elevator Exit Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Mine Elevator Exit"), player))
        set_rule(multiworld.get_entrance("Mountain Ruin Outside Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Mountain Ruin Outside"), player))
        set_rule(multiworld.get_entrance("Temple Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Temple"), player))
        set_rule(multiworld.get_entrance("Pickle Valley Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Pickle Valley"), player))
        set_rule(multiworld.get_entrance("Morse Bunker Fogless", player),
            lambda state: state.has_any((fogbane_relic_pack, "Fogbane Relic - Morse Bunker"), player))

    # Talk condition
    if options.teal_paint_can_rule == "talk":
        # Update main variables related to the Talk ability
        can_talk = lambda state: state.has("Teal Paint Can", player)
        can_end_lizebeth_murkwater_mission = can_end_lizebeth_murkwater_mission and can_talk
        can_end_darly_mission = can_end_darly_mission and can_talk
        can_end_theodore_mission = can_end_theodore_mission and can_talk
        can_end_sasha_mission = can_end_sasha_mission and can_talk
        can_end_santiago_mission = can_end_santiago_mission and can_talk
        can_end_john_smith_mission = can_end_john_smith_mission and can_talk
        can_end_claire_mission = can_end_claire_mission and can_talk
        can_end_paul_mission = can_end_paul_mission and can_talk
        can_end_ronny_mission = can_end_ronny_mission and can_talk
        can_end_pickle_lady_mission = can_end_pickle_lady_mission and can_talk

        # Mission states only requiring the Talk ability
        set_rule(multiworld.get_location("Barn - Tony Tiddle: Mission Start", player),
            can_talk)
        set_rule(multiworld.get_location("Candice's House - Candice: Mission Start", player),
            can_talk)
        set_rule(multiworld.get_location("Junkyard Area - Daryl: Mission Start", player),
            can_talk)
        set_rule(multiworld.get_location("Junkyard Shed - Helen: Mission Start", player),
            can_talk)
        set_rule(multiworld.get_location("Military Base - Sgt. Flint: Mission End", player),
            can_talk)
        set_rule(multiworld.get_location("Tower Near Workshop - Greg: Mission Start", player),
            can_talk)
        set_rule(multiworld.get_location("Museum - Paul: Mission Start", player),
            can_talk)
        set_rule(multiworld.get_location("Barbed Shelter - Gertrude: Mission Start", player),
            can_talk)
        set_rule(multiworld.get_location("West Cottage - Gale: Mission Start", player),
            can_talk)

    # Swim condition
    if options.blue_paint_can_rule == "swim":
        set_rule(multiworld.get_entrance("Barry's Trial", player),
            lambda state: state.has("Blue Paint Can", player))

    # Jump condition
    if options.pink_paint_can_rule == "jump":
        can_jump = lambda state: state.has("Pink Paint Can", player)

        set_rule(multiworld.get_location("Tall Towers - Scraps: Locked Tower, Floor 2", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Locked Tower, Floor 1", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Locked Tower, Floor 3, On Table", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Locked Tower, Floor 4, Front", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Locked Tower, Floor 4, Back", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Ruined Tower, Floor 3, Near Barrier", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Ruined Tower, Floor 3, On Broken Stairs", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Ruined Tower, Floor 4, Near Stairs", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Scraps: Ruined Tower, Floor 4, Near Minecart", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Lime Paint Can", player),
            can_jump)
        set_rule(multiworld.get_location("Tall Towers - Employment Contracts", player),
            can_jump)

    # Fall and OHKO conditions
    if options.red_paint_can_rule == "fall" or options.red_paint_can_rule == "ohko":
        # Update main variables related to the Fall ability and the normal health
        can_fall = lambda state: state.has("Red Paint Can", player)
        can_open_mine_shaft_chest = can_open_mine_shaft_chest and can_fall

        # Set rule to the locations implying fall damages
        set_rule(multiworld.get_location("Mine Shaft - Scraps: Inside, Topmost", player),
            can_fall)
        set_rule(multiworld.get_location("Mine Shaft - Scraps: Inside, After Freefall", player),
            can_fall)
        set_rule(multiworld.get_location("Mine Shaft - Scraps: Inside, Near Table", player),
            can_fall)
        set_rule(multiworld.get_location("Mine Shaft - Scraps: Inside, Near Chest", player),
            can_fall)

    ## Built conditions ##
    # Tony Tiddle
    set_rule(multiworld.get_entrance("Barn Door", player),
        lambda state: state.has("Barn Key", player))

    # Candice
    set_rule(multiworld.get_entrance("Candice's House Door", player),
        lambda state: state.has("Candice's Key", player))

    # Lizbeth Murkwater
    set_rule(multiworld.get_location("Swamp - Lizbeth Murkwater: Mission End", player),
        can_end_lizebeth_murkwater_mission)

    # Daryl
    set_rule(multiworld.get_location("Junkyard Area - Chest: Ancient Tablet", player),
        can_open_chests)
    set_rule(multiworld.get_location("Junkyard Area - Daryl: Mission End", player),
        can_end_darly_mission)

    # South House
    set_rule(multiworld.get_location("South House - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("South House - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("South House - Chest Scraps: 3", player),
        can_open_chests)
    set_rule(multiworld.get_location("South House - Chest Scraps: 4", player),
        can_open_chests)
    set_rule(multiworld.get_location("South House - Chest Scraps: 5", player),
        can_open_chests)
    set_rule(multiworld.get_location("South House - Chest Scraps: 6", player),
        can_open_chests)

    # South Mine
    set_rule(multiworld.get_entrance("South Mine Gate", player),
        lambda state: state.has("South Mine Key", player))

    set_rule(multiworld.get_location("South Mine (Inside) - Green Paint Can", player),
        can_open_chests)

    # Theodore
    set_rule(multiworld.get_location("Middle Station - Theodore: Mission End", player),
        can_end_theodore_mission)

    # Watchtower
    set_rule(multiworld.get_location("Watchtower - Pink Paint Can", player),
        can_open_chests)

    # Sasha
    set_rule(multiworld.get_location("Haunted House - Sasha: Mission End", player),
        can_end_sasha_mission)

    # Santiago
    set_rule(multiworld.get_location("Port - Santiago: Mission End", player),
        can_end_santiago_mission)

    # Trench House
    set_rule(multiworld.get_location("Trench House - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("Trench House - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("Trench House - Chest Scraps: 3", player),
        can_open_chests)
    set_rule(multiworld.get_location("Trench House - Chest Scraps: 4", player),
        can_open_chests)
    set_rule(multiworld.get_location("Trench House - Chest Scraps: 5", player),
        can_open_chests)
    set_rule(multiworld.get_location("Trench House - Chest Scraps: 6", player),
        can_open_chests)

    # Cliff House
    set_rule(multiworld.get_location("Cliff House - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("Cliff House - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("Cliff House - Chest Scraps: 3", player),
        can_open_chests)
    set_rule(multiworld.get_location("Cliff House - Chest Scraps: 4", player),
        can_open_chests)
    set_rule(multiworld.get_location("Cliff House - Chest Scraps: 5", player),
        can_open_chests)

    # Rocket Bunker
    set_rule(multiworld.get_entrance("Stuck Bunker Door", player),
        lambda state: state.has("Timed Dynamite", player))

    # John Smith
    set_rule(multiworld.get_location("Workshop - John Smith: Mission End", player),
        can_end_john_smith_mission)

    # Claire
    set_rule(multiworld.get_location("Lighthouse - Claire: Mission End", player),
        can_end_claire_mission)

    # North Mine
    set_rule(multiworld.get_entrance("North Mine Gate", player),
        lambda state: state.has("North Mine Key", player))

    set_rule(multiworld.get_location("North Mine (Inside) - Blue Paint Can", player),
        can_open_chests)

    # Paul
    set_rule(multiworld.get_location("Museum - Paul: Mission End", player),
        can_end_paul_mission)
        # lambda state: state.has("Remote Explosive", player, 8)) # TODO: Add an option to split remote explosives

    # West Beach
    set_rule(multiworld.get_location("West Beach - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("West Beach - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("West Beach - Chest Scraps: 3", player),
        can_open_chests)
    set_rule(multiworld.get_location("West Beach - Chest Scraps: 4", player),
        can_open_chests)
    set_rule(multiworld.get_location("West Beach - Chest Scraps: 5", player),
        can_open_chests)
    set_rule(multiworld.get_location("West Beach - Chest Scraps: 6", player),
        can_open_chests)

    # Caravan
    set_rule(multiworld.get_location("Caravan - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("Caravan - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("Caravan - Chest Scraps: 3", player),
        can_open_chests)
    set_rule(multiworld.get_location("Caravan - Chest Scraps: 4", player),
        can_open_chests)
    set_rule(multiworld.get_location("Caravan - Chest Scraps: 5", player),
        can_open_chests)

    # Ronny
    set_rule(multiworld.get_location("Tall Towers - Ronny: Mission End", player),
        can_end_ronny_mission)

    # North Beach
    set_rule(multiworld.get_location("North Beach - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("North Beach - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("North Beach - Chest Scraps: 3", player),
        can_open_chests)
    set_rule(multiworld.get_location("North Beach - Chest Scraps: 4", player),
        can_open_chests)

    # Mine Shaft
    set_rule(multiworld.get_location("Mine Shaft - Chest Scraps: 1", player),
        can_open_mine_shaft_chest)
    set_rule(multiworld.get_location("Mine Shaft - Chest Scraps: 2", player),
        can_open_mine_shaft_chest)
    set_rule(multiworld.get_location("Mine Shaft - Chest Scraps: 3", player),
        can_open_mine_shaft_chest)
    set_rule(multiworld.get_location("Mine Shaft - Chest Scraps: 4", player),
        can_open_mine_shaft_chest)
    set_rule(multiworld.get_location("Mine Shaft - Chest Scraps: 5", player),
        can_open_mine_shaft_chest)
    set_rule(multiworld.get_location("Mine Shaft - Chest Scraps: 6", player),
        can_open_mine_shaft_chest)
    set_rule(multiworld.get_location("Mine Shaft - Chest Scraps: 7", player),
        can_open_mine_shaft_chest)

    # Mob Camp
    set_rule(multiworld.get_entrance("Mob Camp Locked Door", player),
        lambda state: state.has("Mob Camp Key", player))

    set_rule(multiworld.get_location("Mob Camp (Locked Room) - Stolen Bob", player),
        lambda state: state.has("Broken Bob", player))

    # Mountain Ruin
    set_rule(multiworld.get_entrance("Mountain Ruin Gate", player),
        lambda state: state.has("Mountain Ruin Key", player))

    set_rule(multiworld.get_location("Mountain Ruin (Inside) - Red Paint Can", player),
        can_open_chests)

    # Temple
    set_rule(multiworld.get_location("Temple - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("Temple - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("Temple - Chest Scraps: 3", player),
        can_open_chests)

    # Pickle Lady
    set_rule(multiworld.get_location("Pickle Valley - Jar of Pickles", player),
        can_open_chests)
    set_rule(multiworld.get_location("Pickle Valley - Pickle Lady: Mission End", player),
        can_end_pickle_lady_mission)

    # Morse Bunker
    set_rule(multiworld.get_location("Morse Bunker - Chest Scraps: 1", player),
        can_open_chests)
    set_rule(multiworld.get_location("Morse Bunker - Chest Scraps: 2", player),
        can_open_chests)
    set_rule(multiworld.get_location("Morse Bunker - Chest Scraps: 3", player),
        can_open_chests)
    set_rule(multiworld.get_location("Morse Bunker - Chest Scraps: 4", player),
        can_open_chests)
    set_rule(multiworld.get_location("Morse Bunker - Chest Scraps: 5", player),
        can_open_chests)

    ## Add rules to reach the "Go mode" ##
    # Required:
    # -> Temple Key + Green Egg + Blue Egg + Red Egg
    # Optional:
    # -> Remote Explosive x8 (ignored by the base game)
    # -> Bug Spray (for Nightmare mode if not enough scraps)
    # Additional cases:
    # -> Green Paint Can (as Forward ability if option enabled)
    # -> Purple Paint Can (as Shoot ability if option enabled)
    # -> Fogbane Relic - Temple (or Pack)
    required_victory_items = ["Temple Key", "Green Egg", "Blue Egg", "Red Egg"]
    if options.green_paint_can_rule == "forward":
        required_victory_items.append("Green Paint Can")
    if options.purple_paint_can_rule == "shoot":
        required_victory_items.append("Purple Paint Can")
    if options.cursed_fogs == "once":
        required_victory_items.append(fogbane_relic_pack)
    elif options.cursed_fogs == "all":
        required_victory_items.append("Fogbane Relic - Temple")

    set_rule(multiworld.get_location("Final Boss", player),
        lambda state: state.has_all(required_victory_items, player))
    multiworld.completion_condition[player] = lambda state: state.has("Victory", player)
