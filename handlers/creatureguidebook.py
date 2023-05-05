class CG_Page:
    def __init__(self,name,c_type,description):
        self.name = name
        self.c_type = c_type
        self.description = description
        
class MagicalCreatureGuide(CG_Page):
    
    def __init__(self):
        self.guide = {}

    def create_creature(self):
        name = input("Creature name: ")
        c_type = input("Creature type: ")
        description = input("Creature description: ")
        self.guide[str(name)] = "Name: " + name + "   Type: " + c_type + "   Description: " + description
        return print(str(name) + " created and added to the Magical Creature Guide!")

    def add_creature(self,creature):
        self.guide[str(creature.name)] = "Name: " + creature.name + "   Type: " + creature.c_type + "   Description: " + creature.description
        return print(str(creature.name) + " added to the Magical Creature Guide!")
        
    def remove_creature(self,name):
        if self.guide.pop(name):
            print("Creature removed from the Magical Creature Guide")
        else:
            print("Creature not found in guide")

    def display_creatures(self):
        return (self.guide)
    
Guide = MagicalCreatureGuide()

Niffler = CG_Page("Niffler","Land Mammal","The Niffler is a small, furry, and michievous beast that causes mayhem in its pursuit of shiny objects.")
Puffskein = CG_Page("Puffskein", "Land Mammal", "Puffskeins are round and fluffy beasts, soft enough to cuddle but tough enough to be thrown around")
Hippogriff = CG_Page("Hippogriff", "Sky Hybrid", "The Hippogriff is a majestic beast with the front half of an eagle and the back half of a horse.")


Guide.add_creature(Niffler)

Guide.display_creatures()

Guide.add_creature(Puffskein)

Guide.display_creatures()

Guide.add_creature(Hippogriff)

Guide.display_creatures()

Guide.remove_creature("Niffler")

Guide.display_creatures()