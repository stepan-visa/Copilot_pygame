class Enemy:
    def __init__(self, position, health, attack_power):
        self.position = position
        self.health = health
        self.attack_power = attack_power

    def move(self, new_position):
        self.position = new_position

    def attack(self, target):
        target.take_damage(self.attack_power)

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.die()

    def die(self):
        # Logic for enemy death (e.g., remove from game, play death animation)
        pass