class Superhero:
    """A base class for creating a superhero."""
    def __init__(self, name, secret_identity, superpower):
        self.name = name
        self.secret_identity = secret_identity
        self.superpower = superpower
        self.health = 100

    def use_power(self):
        """Prints a message about using the hero's superpower."""
        print(f"{self.name} uses their superpower: {self.superpower}!")

class TechHero(Superhero):
    """A subclass for a technology-based superhero."""
    def __init__(self, name, secret_identity, superpower, gadgets, suit_tech):
        super().__init__(name, secret_identity, superpower)
        self.gadgets = gadgets
        self.suit_tech = suit_tech

    def recharge_suit(self, amount):
        """Recharges the hero's suit and increases health."""
        if self.health < 100:
            self.health += amount
            if self.health > 100:
                self.health = 100
            print(f"{self.name}'s suit is recharging. Health is now {self.health}.")
        else:
            print(f"{self.name}'s health is already full.")

# Create an instance of each class
hero1 = Superhero("Captain Courage", "Leo", "Super Strength")
hero2 = TechHero("Ironman", "Tony Stark", "Genius-level Intellect", "Repulsors, Arc Reactor", "Mark 85 Armor")

# Using the methods
hero1.use_power()
hero2.use_power()
hero2.recharge_suit(20)
print(f"Gadgets for {hero2.name}: {hero2.gadgets}")