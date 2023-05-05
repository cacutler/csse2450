import unittest
from creatureguidebook import MagicalCreatureGuide,CG_Page

class TestCreatureGuide(unittest.TestCase):

    def test_add(self):
        guide = MagicalCreatureGuide()
        Niffler = CG_Page("Niffler","Land Mammal","The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.")
        Puffskein = CG_Page("Puffskein", "Land Mammal", "Puffskeins are round and fluffy beasts, soft enough to cuddle but tough enough to be thrown around")
        Hippogriff = CG_Page("Hippogriff", "Sky Hybrid", "The Hippogriff is a majestic beast with the front half of an eagle and the back half of a horse.")
        guide.add_creature(Niffler)
        result = guide.display_creatures()
        self.assertEqual(result,{'Niffler': 'Name: Niffler   Type: Land Mammal   Description: The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.'})
        guide.add_creature(Puffskein)
        result = guide.display_creatures()
        self.assertEqual(result,{'Niffler': 'Name: Niffler   Type: Land Mammal   Description: The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.', 'Puffskein': 'Name: Puffskein   Type: Land Mammal   Description: Puffskeins are round and fluffy beasts, soft enough to cuddle but tough enough to be thrown around'})
        guide.add_creature(Hippogriff)
        result = guide.display_creatures()
        self.assertEqual(result,{'Niffler': 'Name: Niffler   Type: Land Mammal   Description: The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.', 'Puffskein': 'Name: Puffskein   Type: Land Mammal   Description: Puffskeins are round and fluffy beasts, soft enough to cuddle but tough enough to be thrown around', 'Hippogriff': 'Name: Hippogriff   Type: Sky Hybrid   Description: The Hippogriff is a majestic beast with the front half of an eagle and the back half of a horse.'})
        
    def test_remove(self):
        guide = MagicalCreatureGuide()
        Niffler = CG_Page("Niffler","Land Mammal","The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.")
        Puffskein = CG_Page("Puffskein", "Land Mammal", "Puffskeins are round and fluffy beasts, soft enough to cuddle but tough enough to be thrown around")
        Hippogriff = CG_Page("Hippogriff", "Sky Hybrid", "The Hippogriff is a majestic beast with the front half of an eagle and the back half of a horse.")
        guide.add_creature(Niffler)
        guide.add_creature(Puffskein)
        guide.add_creature(Hippogriff)
        result = guide.display_creatures()
        self.assertEqual(result,{'Niffler': 'Name: Niffler   Type: Land Mammal   Description: The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.', 'Puffskein': 'Name: Puffskein   Type: Land Mammal   Description: Puffskeins are round and fluffy beasts, soft enough to cuddle but tough enough to be thrown around', 'Hippogriff': 'Name: Hippogriff   Type: Sky Hybrid   Description: The Hippogriff is a majestic beast with the front half of an eagle and the back half of a horse.'})
        guide.remove_creature("Hippogriff")
        result = guide.display_creatures()
        self.assertEqual(result,{'Niffler': 'Name: Niffler   Type: Land Mammal   Description: The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.', 'Puffskein': 'Name: Puffskein   Type: Land Mammal   Description: Puffskeins are round and fluffy beasts, soft enough to cuddle but tough enough to be thrown around'})
        guide.remove_creature("Puffskein")
        result = guide.display_creatures()
        self.assertEqual(result,{'Niffler': 'Name: Niffler   Type: Land Mammal   Description: The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.'})
        
    def test_create(self):
        guide = MagicalCreatureGuide()
        Niffler = CG_Page("Niffler","Land Mammal","The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.")
        self.assertEqual(Niffler.name,"Niffler")
        self.assertEqual(Niffler.c_type,"Land Mammal")
        self.assertEqual(Niffler.description,"The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.")

if __name__ == '__main__':
    unittest.main()
