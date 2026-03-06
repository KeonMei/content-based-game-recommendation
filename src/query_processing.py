def normalize_query(query):
    """
    Нормализация запроса пользователя.
    Добавляем большое количество игровых синонимов
    для улучшения рекомендаций.
    """

    query = query.lower()

    synonyms = {

        # shooter
        "shooter": "fps shooter gun shooting multiplayer combat counter strike call of duty battlefield",
        "fps": "first person shooter gun shooting multiplayer counter strike valorant",
        "tps": "third person shooter action shooting cover system",

        # battle royale
        "battle royal": "battle royale survival shooter last man standing",
        "battle royale": "battle royale survival shooter pubg apex fortnite warzone",

        # rpg
        "rpg": "role playing game rpg fantasy leveling quests open world",
        "jrpg": "japanese rpg anime story turn based",

        # survival
        "survival": "survival crafting open world resource management base building",
        "hardcore survival": "hardcore survival realism crafting hunger thirst",

        # zombies
        "zombie": "zombie survival horror apocalypse undead infection",

        # strategy
        "strategy": "strategy tactics planning base building army management",
        "rts": "real time strategy base building army management",
        "turn based strategy": "turn based strategy tactics planning",

        # tower defense
        "tower defense": "tower defense base defense waves enemies strategy",

        # sandbox
        "sandbox": "sandbox open world freedom exploration building",

        # horror
        "horror": "horror survival horror scary dark atmosphere psychological horror",

        # simulation
        "simulator": "simulation realistic simulator management building",
        "simulation": "simulation realistic simulator management building",

        # racing
        "racing": "racing driving cars speed motorsport racing game",
        "driving": "driving cars vehicles racing simulator",

        # sports
        "sports": "sports football soccer basketball competition multiplayer",

        # mmo
        "mmo": "massively multiplayer online rpg world persistent players",

        # coop
        "coop": "cooperative multiplayer teamwork coop online",

        # open world
        "open world": "open world exploration sandbox adventure",

        # crafting
        "crafting": "crafting building survival resource gathering",

        # fantasy
        "fantasy": "fantasy magic dragons medieval world rpg",

        # sci-fi
        "sci fi": "science fiction futuristic space cyberpunk",
        "scifi": "science fiction futuristic space cyberpunk",

        # stealth
        "stealth": "stealth sneaking infiltration assassin silent gameplay",

        # fighting
        "fighting": "fighting combat martial arts arena fighting game",

        # platformer
        "platformer": "platform jumping action platformer side scrolling",

        # puzzle
        "puzzle": "puzzle logic brain teaser problem solving",

        # roguelike
        "roguelike": "roguelike dungeon permadeath procedural",

        # roguelite
        "roguelite": "roguelite dungeon progression procedural",

        # deckbuilder
        "deckbuilder": "card deck building strategy cards",

        # card game
        "card game": "cards deck strategy card battle",

        # city builder
        "city builder": "city building management economy building",

        # management
        "management": "management tycoon economy building simulation",

        # tycoon
        "tycoon": "tycoon management economy building business",

        # farming
        "farming": "farming agriculture crops farming simulator",

        # space
        "space": "space exploration galaxy universe sci fi",

        # exploration
        "exploration": "exploration discovery open world adventure",

        # adventure
        "adventure": "adventure exploration story quests",

        # story
        "story": "story rich narrative cinematic story driven",

        # detective
        "detective": "detective mystery investigation crime",

        # medieval
        "medieval": "medieval knights castles swords fantasy",

        # war
        "war": "war military combat battlefield soldiers",

        # military
        "military": "military warfare combat soldiers tactical",

        # tactical
        "tactical": "tactical strategy planning combat squad",

        # parkour
        "parkour": "parkour movement freerunning agility",

        # indie
        "indie": "indie experimental creative unique",

        # anime
        "anime": "anime japanese style jrpg",

        # pixel
        "pixel": "pixel art retro pixel graphics",

        # retro
        "retro": "retro classic old school pixel",

        # multiplayer
        "multiplayer": "multiplayer online players competitive coop",

        # singleplayer
        "singleplayer": "single player story campaign solo"
    }

    for key in synonyms:
        if key in query:
            query = query + " " + synonyms[key]

    return query