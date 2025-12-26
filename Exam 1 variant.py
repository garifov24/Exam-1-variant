import random
class Fighter:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.alive = True

    def attack_enemy(self, enemy):
        damage = self.attack - enemy.defense
        if damage < 1:
            damage = 1

        print(f"{self.name} attacks {enemy.name}")
        enemy.take_damage(damage)

    def take_damage(self, damage):
       
        self.health -= damage
        if self.health < 0:
            self.health = 0

        print(f"{self.name} takes {damage} damage. Health: {self.health}")

        if self.health <= 0 and self.alive:
            self.alive = False
            print(f"{self.name} has died")

    def is_alive(self):
        return self.alive

    def show_stats(self):
        print(f"{self.name} — HP: {self.health}, ATK: {self.attack}, DEF: {self.defense}, Alive: {self.alive}")


class BattleArena:
    def __init__(self):
        self.fighters = []

    def add_fighter(self, fighter):
        self.fighters.append(fighter)

    def get_alive_fighters(self):
        return [f for f in self.fighters if f.is_alive()]

    def start_battle(self):
        print("\nBattle started!\n")

        while len(self.get_alive_fighters()) > 1:

            alive = self.get_alive_fighters()

            f1, f2 = random.sample(alive, 2)

            f1.attack_enemy(f2)

            if f2.is_alive():
                f2.attack_enemy(f1)

            print("\nCurrent stats:")
            for f in self.fighters:
                f.show_stats()
            print("\n" + "="*40 + "\n")

    def show_winner(self):
        alive = self.get_alive_fighters()
        if len(alive) == 1:
            print(f"Winner: {alive[0].name}")
        else:
            print("No winner — all fighters died.")

f1 = Fighter("Knight", 50, 20, 10)
f2 = Fighter("Orc", 60, 18, 8)
f3 = Fighter("Mage", 40, 25, 5)

arena = BattleArena()
arena.add_fighter(f1)
arena.add_fighter(f2)
arena.add_fighter(f3)

arena.start_battle()
arena.show_winner()