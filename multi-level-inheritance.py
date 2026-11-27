class Paladin:
    def __init__(self, username):
        self.username = username

    def walk(self):
        print(f"{self.username} is moving forward.")

    def attack(self):
        print(f"{self.username} swings a heavy sword!")

    def heal(self):
        print(f"{self.username} uses divine light to heal the party!")


hero = Paladin("suresh_hero")

hero.walk()
hero.attack()
hero.heal()