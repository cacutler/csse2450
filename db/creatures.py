import tinydb
def add_new_creature(db, creature_name, creature_type, creature_description):
    creatures_guide = db.table("creatures")
    Creature = tinydb.Query()
    if creatures_guide.get(Creature.creature_name == creature_name):
        return None
    creature_record = {"creature_name":creature_name, "creature_type":creature_type, "creature_description":creature_description}
    return creatures_guide.insert(creature_record)
def get_creature(db, creature_name):
    creatures_guide = db.table("creatures")
    Creature = tinydb.Query()
    return creatures_guide.get(Creature.creature_name == creature_name)