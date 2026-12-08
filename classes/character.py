class Character:
    def __init__(self, char_name, str_score, def_score):
        self.health = 100
        self.name = char_name
        self.strength = str_score
        self.defense = def_score

    def introduce(self):
        print("Hi, my name is " + self.name)

    def attack(self, c2):
        print(f"Character2 heath initially: {c2.health}")
        damage = self.strength - c2.defense
        if damage > 0:
            c2.health -= damage
        print(f"Character2 heath after attack: {c2.health}")

def attack(c1: Character, c2: Character):
    print(f"Character2 heath initially: {c2.health}")
    damage = c1.strength - c2.defense
    if damage > 0:
        c2.health -= damage
    print(f"Character2 heath after attack: {c2.health}")

character1 = Character("Mario", 12, 3)
character2 = Character("Bowser", 8, 8)
# attack(character1, character2)
character1.attack(character2)