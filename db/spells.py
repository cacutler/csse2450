import tinydb
def add_new_spell(db, spell_name, spell, spell_description):
    spells = db.table('spells')
    Spell = tinydb.Query()
    if spells.get(Spell.spell_name == spell_name):
        return None
    spell_record = {'spell_name':spell_name, 'spell':spell, 'spell_description':spell_description}
    return spells.insert(spell_record)
def get_spell(db, spell_name):
    spells = db.table("spells")
    Spell = tinydb.Query()
    return spells.get(Spell.spell_name == spell_name)