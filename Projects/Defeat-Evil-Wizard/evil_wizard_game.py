import random


# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.block_next_attack = False

    def attack(self, opponent):
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)
        opponent.health -= damage
        if opponent.health < 0:
            opponent.health = 0
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def heal(self):
        heal_amount = random.randint(15, 25)

        if self.health >= self.max_health:
            print(f"{self.name} is already at full health.")
        else:
            self.health += heal_amount

            if self.health > self.max_health:
                self.health = self.max_health

            print(f"{self.name} heals for {heal_amount} health.")
            print(f"Current health: {self.health}/{self.max_health}")

    def display_stats(self):
        print(f"\n{self.name}'s Stats")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Attack Power: {self.attack_power}")


# Warrior class
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)


# Mage class
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)


# Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)

    def quick_shot(self, opponent):
        damage = random.randint(35, 50)
        opponent.health -= damage
        if opponent.health < 0:
            opponent.health = 0

        print(f"{self.name} uses Quick Shot!")
        print(f"{opponent.name} takes {damage} damage!")

    def evade(self):
        self.block_next_attack = True
        print(f"{self.name} prepares to evade the next attack!")


# Paladin class
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=20)

    def holy_strike(self, opponent):
        damage = random.randint(30, 45)
        opponent.health -= damage
        if opponent.health < 0:
            opponent.health = 0

        print(f"{self.name} uses Holy Strike!")
        print(f"{opponent.name} takes {damage} damage!")

    def divine_shield(self):
        self.block_next_attack = True
        print(f"{self.name} activates Divine Shield!")


# Druid class
class Druid(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=22)

    def nature_strike(self, opponent):
        damage = random.randint(28, 42)
        opponent.health -= damage
        if opponent.health < 0:
            opponent.health = 0

        print(f"{self.name} uses Nature Strike!")
        print(f"{opponent.name} takes {damage} damage!")

    def healing_bloom(self):
        heal_amount = random.randint(25, 40)

        self.health += heal_amount

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} uses Healing Bloom!")
        print(f"{self.name} restores {heal_amount} health!")
        print(f"Current health: {self.health}/{self.max_health}")


# Evil Wizard class
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        if self.health < self.max_health:
            self.health += 5

            if self.health > self.max_health:
                self.health = self.max_health

            print(f"{self.name} regenerates 5 health.")
            print(f"Wizard health: {self.health}/{self.max_health}")
            
            
# Create character function
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")
    print("5. Druid")

    class_choice = input("Enter the number of your class choice: ")

    if class_choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. Defaulting to Warrior.")
        class_choice = "1"

    name = input("Enter your character's name: ")

    if class_choice == "1":
        return Warrior(name)

    elif class_choice == "2":
        return Mage(name)

    elif class_choice == "3":
        return Archer(name)

    elif class_choice == "4":
        return Paladin(name)

    elif class_choice == "5":
        return Druid(name)


# Special abilities function
def use_special_ability(player, wizard):

    if isinstance(player, Archer):

        print("\nArcher Abilities")
        print("1. Quick Shot")
        print("2. Evade")

        choice = input("Choose an ability: ")

        if choice == "1":
            player.quick_shot(wizard)

        elif choice == "2":
            player.evade()

        else:
            print("Invalid ability choice.")

    elif isinstance(player, Paladin):

        print("\nPaladin Abilities")
        print("1. Holy Strike")
        print("2. Divine Shield")

        choice = input("Choose an ability: ")

        if choice == "1":
            player.holy_strike(wizard)

        elif choice == "2":
            player.divine_shield()

        else:
            print("Invalid ability choice.")

    elif isinstance(player, Druid):

        print("\nDruid Abilities")
        print("1. Nature Strike")
        print("2. Healing Bloom")

        choice = input("Choose an ability: ")

        if choice == "1":
            player.nature_strike(wizard)

        elif choice == "2":
            player.healing_bloom()

        else:
            print("Invalid ability choice.")

    elif isinstance(player, Warrior):

        print(f"{player.name} uses Power Slash!")
        damage = random.randint(30, 45)
        wizard.health -= damage
        print(f"The wizard takes {damage} damage!")

    elif isinstance(player, Mage):

        print(f"{player.name} casts Fireball!")
        damage = random.randint(40, 55)
        wizard.health -= damage
        print(f"The wizard takes {damage} damage!")


# Wizard turn
def wizard_turn(player, wizard):

    if player.block_next_attack:
        print(f"{player.name} blocks the wizard's attack!")
        player.block_next_attack = False

    else:
        wizard_action = random.randint(1, 3)

        if wizard_action == 1:
            print(f"{wizard.name} casts Dark Lightning!")
            damage = random.randint(20, 35)
            player.health -= damage

            if player.health < 0:
                player.health = 0

            print(f"{player.name} takes {damage} dark magic damage!")

        else:
            wizard.attack(player)
            

# Battle function
def battle(player, wizard):

    while wizard.health > 0 and player.health > 0:

        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == "1":
            player.attack(wizard)

        elif choice == "2":
            use_special_ability(player, wizard)

        elif choice == "3":
            player.heal()

        elif choice == "4":
            player.display_stats()
            wizard.display_stats()

        else:
            print("Invalid choice. Try again.")
            continue

        if wizard.health > 0:

            wizard.regenerate()

            wizard_turn(player, wizard)

        if player.health <= 0:
            print(f"\n{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"\nVictory! {player.name} defeated {wizard.name}!")


# Main game function
def main():

    print("=== Defeat the Evil Wizard ===")

    player = create_character()

    wizard = EvilWizard("The Dark Wizard")

    battle(player, wizard)


if __name__ == "__main__":
    main()