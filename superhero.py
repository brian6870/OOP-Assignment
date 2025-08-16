class Superhero:
    """Base class representing a superhero"""
    
    def __init__(self, name, secret_identity, powers, origin_story):
        """
        Initialize a superhero with:
        - name: Hero name (e.g., "Captain Marvel")
        - secret_identity: Civilian identity (e.g., "Carol Danvers")
        - powers: List of superpowers (e.g., ["flight", "super strength"])
        - origin_story: How they got their powers
        """
        self.name = name
        self._secret_identity = secret_identity  # Encapsulated attribute
        self.powers = powers
        self.origin_story = origin_story
        self._health = 100  # Private attribute
    
    def introduce(self):
        """Introduce the superhero"""
        print(f"I am {self.name}! {self.get_catchphrase()}")
    
    def get_catchphrase(self):
        """Default catchphrase - can be overridden by subclasses"""
        return "Justice will prevail!"
    
    def use_power(self, power):
        """Use one of the hero's powers"""
        if power in self.powers:
            print(f"{self.name} uses {power}!")
        else:
            print(f"{self.name} doesn't have the {power} power.")
    
    def take_damage(self, amount):
        """Reduce health by amount (encapsulation example)"""
        if amount > 0:
            self._health = max(0, self._health - amount)
            print(f"{self.name} takes {amount} damage! Health: {self._health}")
    
    def heal(self, amount):
        """Restore health (encapsulation example)"""
        if amount > 0:
            self._health = min(100, self._health + amount)
            print(f"{self.name} heals {amount} points. Health: {self._health}")
    
    def reveal_secret_identity(self):
        """Reveal the secret identity"""
        print(f"{self.name}'s secret identity is {self._secret_identity}.")
    
    @property
    def secret_identity(self):
        """Getter for secret identity (encapsulation)"""
        return self._secret_identity
    
    @secret_identity.setter
    def secret_identity(self, new_identity):
        """Setter for secret identity (encapsulation)"""
        print(f"Changing {self.name}'s secret identity...")
        self._secret_identity = new_identity


class Mutant(Superhero):
    """Subclass representing mutant superheroes (inheritance)"""
    
    def __init__(self, name, secret_identity, powers, origin_story, mutation_level):
        """Initialize a mutant with mutation level"""
        super().__init__(name, secret_identity, powers, origin_story)
        self.mutation_level = mutation_level
    
    def get_catchphrase(self):
        """Override the default catchphrase (polymorphism)"""
        return "For the future of mutantkind!"
    
    def use_x_gene(self):
        """Special method only for mutants"""
        print(f"{self.name} activates their X-Gene at level {self.mutation_level}!")


class TechHero(Superhero):
    """Subclass representing tech-based superheroes (inheritance)"""
    
    def __init__(self, name, secret_identity, powers, origin_story, gadgets):
        """Initialize a tech hero with gadgets"""
        super().__init__(name, secret_identity, powers, origin_story)
        self.gadgets = gadgets
    
    def get_catchphrase(self):
        """Override the default catchphrase (polymorphism)"""
        return "Technology will save the day!"
    
    def use_gadget(self, gadget):
        """Special method only for tech heroes"""
        if gadget in self.gadgets:
            print(f"{self.name} uses their {gadget}!")
        else:
            print(f"{self.name} doesn't have a {gadget}.")


# Example usage
if __name__ == "__main__":
    print("=== Creating superheroes ===")
    
    # Create a generic superhero
    captain_marvel = Superhero(
        name="Captain Marvel",
        secret_identity="Carol Danvers",
        powers=["flight", "super strength", "energy blasts"],
        origin_story="Exposed to Tesseract energy"
    )
    
    # Create a mutant superhero
    storm = Mutant(
        name="Storm",
        secret_identity="Ororo Munroe",
        powers=["weather control", "flight"],
        origin_story="Born with mutant powers",
        mutation_level=10
    )
    
    # Create a tech hero
    iron_man = TechHero(
        name="Iron Man",
        secret_identity="Tony Stark",
        powers=["flight", "repulsor beams"],
        origin_story="Built armor to escape captivity",
        gadgets=["repulsor beams", "arc reactor", "AI assistant"]
    )
    
    # Demonstrate functionality
    captain_marvel.introduce()
    captain_marvel.use_power("flight")
    captain_marvel.take_damage(25)
    
    print("\n=== Mutant hero ===")
    storm.introduce()
    storm.use_x_gene()
    storm.reveal_secret_identity()
    
    print("\n=== Tech hero ===")
    iron_man.introduce()
    iron_man.use_gadget("arc reactor")
    iron_man.secret_identity = "Anthony Stark"  # Using setter
    print(f"Iron Man's real name is now {iron_man.secret_identity}")