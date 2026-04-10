import random

class Character:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack = attack
        self.defense = defense
        self.level = 1
        self.weapon = None

    def is_alive(self):
        return self.health > 0
    
    def take_damage(self, damage):
        actual_damage = max(0, damage - self.defense)
        self.health = max(0, self.health - actual_damage)
        return actual_damage
    
    def attack_target(self, target):
        damage = random.randint(self.attack - 3, self.attack + 5)
        if self.weapon:
            damage += self.weapon.damage
        return target.take_damage(damage)
        
class Player(Character):
    def __init__(self, name):
        super().__init__(name, health = 100, attack = 15, defense = 5)
        self.xp = 0
        self.xp_to_level = 100

    def gain_xp(self, amount):
        self.xp += amount
        print(f"    {self.name} gains {amount} XP - total: {self.xp}")
        if self.xp >= self.xp_to_level:
            self.level_up()

    def level_up(self):
        self.level += 1
        self.max_health += 20
        self.health = self.max_health
        self.attack += 5
        self.defense += 2
        self.xp = 0
        self.xp_to_level = int(self.xp_to_level * 1.5)
        print(f"    LEVEL UP - {self.name} is now level {self.level}")
        print(f"    Health: {self.max_health} | Attack: {self.attack} | Defense: {self.defense}")

    def equip(self, weapon):
        self.weapon = weapon
        print(f"    {self.name} equips {weapon.name}")

class Enemy(Character):
    def __init__(self, name, health, attack, defense, xp_reward):
        super().__init__(name, health, attack, defense)
        self.xp_reward = xp_reward

    def get_move(self):
        if random.random() < 0.75:
            return "attack"
        return "defend"
        
class Weapon:
    def __init__(self, name, damage, weapon_type):
        self.name = name
        self.damage = damage
        self.weapon_type = weapon_type

    def __str__(self):
        return f"{self.name} (+{self.damage} damage, {self.weapon_type})"
    
class Battle:
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy
        self.round = 1

    def run(self):
        print(f"\n  {self.player.name} vs {self.enemy.name} - BATTLE BEGIIIIN")
        print(" " + "-" * 40)

        while self.player.is_alive() and self.enemy.is_alive():
            print(f"\n  Round {self.round}")

            damage = self.player.attack_target(self.enemy)
            print(f"    {self.player.name} attacks for {damage} damage - "
                  f"{self.enemy.name}: {self.enemy.health} HP")
            
            if self.enemy.is_alive():
                move = self.enemy.get_move()
                if move == "attack":
                    damage = self.enemy.attack_target(self.player)
                    print(f"    {self.enemy.name} attacks for {damage} damage - "
                          f"{self.player.name}: {self.player.health} HP")
                else:
                    print(f"    {self.enemy.name} defends")

            self.round += 1
        
        print("\n   " + "-" * 40)
        if self.player.is_alive():
            print(f" {self.player.name} wins!")
            self.player.gain_xp(self.enemy.xp_reward)
        else:
            print(f"    {self.enemy.name} wins!")

def run_game():
    print("\n" + "=" * 45)
    print("             CHARACTER ENGINE")
    print("=" * 45)

    hero = Player("Hero")
    sword = Weapon("Iron Sword", damage = 10, weapon_type = "melee")
    hero.equip(sword)

    enemies = [
        Enemy("Goblin", health=40, attack= 12, defense=2, xp_reward=45),
        Enemy("Orc", health=70, attack=18, defense=6, xp_reward=80),
        Enemy("DRAGON", health = 120, attack=25, defense=10, xp_reward=150),

    ]
    for enemy in enemies:
        if hero.is_alive():
            battle = Battle(hero,enemy)
            battle.run()
        else:
            break

    print("\n" + "=" *45)
    print(f"    GAME OVER")
    print(f"    {hero.name} - Level {hero.level}")
    print(f"    Health: {hero.health}/{hero.max_health}")
    print(f"    XP: {hero.xp}")
    print("=" *45 + "\n")

run_game()