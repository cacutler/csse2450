import os
import time
import unittest
import unittest.mock
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
import tinydb
from db import helpers
YOUFACE_URL = "http://localhost:5000"
def create_test_spell(db, spell_name, spell, spell_description):
    spells = db.table('spells')
    Spell = tinydb.Query()
    if spells.get(Spell.spell_name == spell_name):
        return None
    spell_record = {'spell_name':spell_name, 'spell':spell, 'spell_description':spell_description}
    return spells.insert(spell_record)
class TestSpellGuide(unittest.TestCase):
    def setUp(self):
        self.filename = '/tmp.youfacetestdb'+str(time.time())
        self.patcher = unittest.mock.patch('db.helpers.load_db', return_value=tinydb.TinyDB(self.filename, sort_keys=True, indent=4, separators=(',', ': ')))
        self.patcher.start()
        self.db = helpers.load_db()
        self.spell_name1 = "Killing Curse"
        self.spell1 = "Avada Kedavra"
        self.spell_description1 = "One of the three Unforgivable Curses used to instantly kill a living person.  Only one person ever survived it, Harry Potter, due to the Sacrificial Protection given by his mother, Lily Potter."
        self.spell_name2 = "Cruciatus Curse"
        self.spell2 = "Crucio"
        self.spell_description2 = "One of the three Unforgivable Curses used to torture on the victim."
        self.spell_name3 = "Imperius Curse"
        self.spell3 = "Imperio"
        self.spell_description3 = "One of the three Unforgivable Curses used to make the victim be under the caster's complete control."
    def tearDown(self):
        self.patcher.stop()
        os.remove(self.filename)
    def test_add_spell(self):
        create_test_spell(self.db, self.spell_name1, self.spell1, self.spell_description1)
        if self.spell_name1 not in self.db:
            self.fail("Spell 1 didn't get added to the spell guide.")
        create_test_spell(self.db, self.spell_name2, self.spell2, self.spell_description2)
        if self.spell_name2 not in self.db:
            self.fail("Spell 2 didn't get added to the spell guide.")
        create_test_spell(self.db, self.spell_name2, self.spell3, self.spell_description3)
        if self.spell_name3 not in self.db:
            self.fail("Spell 3 didn't get added to the spell guide.")
    def test_view_spell(self):
        if self.spell_name1 not in self.db:
            self.fail("Spell 1 isn't in the spell guide.")
        if self.spell_name2 not in self.db:
            self.fail("Spell 2 isn't in the spell guide.")
        if self.spell_name3 not in self.db:
            self.fail("Spell 3 isn't in the spell guide.")
    def test_view_all_spells(self):
        if len() != 0:
            self.fail("Newly created spell guide has spells in it where it shouldn't have any spells in it.")
        if len() != 1:
            self.fail("Spell guide is showing multiple spells or no spells at all where it should only show one spell.")
        if len() != 2:
            self.fail("Spell guide isn't showing only 2 spells.")
if __name__ == "__main__":
    unittest.main()