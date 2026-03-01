"""
=============================================================================
LESSON 02: INHERITANCE - DEEP DIVE
=============================================================================

In C, you don't have built-in inheritance. You might fake it:
    typedef struct s_base {
        int     type;
        void    *data;
    } t_base;
    
    typedef struct s_player {
        t_base  base;  // "Inherit" by embedding
        char    *name;
    } t_player;

In Python, inheritance is built-in and powerful.
Let's understand HOW it works internally!

=============================================================================
"""

import sys


# =============================================================================
# BASIC INHERITANCE
# =============================================================================

def understand_basic_inheritance():
    """
    Child class inherits attributes and methods from parent.
    """
    
    print("=" * 70)
    print("BASIC INHERITANCE")
    print("=" * 70)
    
    class Entity:
        """Base class for all game entities."""
        
        def __init__(self, name, x=0, y=0):
            self.name = name
            self.x = x
            self.y = y
        
        def move(self, dx, dy):
            self.x += dx
            self.y += dy
            print(f"{self.name} moved to ({self.x}, {self.y})")
    
    class Player(Entity):
        """Player inherits from Entity."""
        
        def __init__(self, name, x=0, y=0, health=100):
            super().__init__(name, x, y)  # Call parent __init__
            self.health = health
        
        def attack(self, target):
            print(f"{self.name} attacks {target.name}!")
    
    class Enemy(Entity):
        """Enemy inherits from Entity."""
        
        def __init__(self, name, x=0, y=0, damage=10):
            super().__init__(name, x, y)
            self.damage = damage
    
    print(f"""
Inheritance creates an "is-a" relationship:
    Player IS-A Entity
    Enemy IS-A Entity

Memory layout (conceptually):

    Entity (class):                 Player (class):
        +------------------+            +------------------+
        | __name__         |            | __name__         |
        | __bases__        | -> ()      | __bases__        | -> (Entity,)
        | move             | <method>   | attack           | <method>
        | __init__         |            | __init__         |
        +------------------+            +------------------+
                ^                               |
                |_______________________________|
                        (inheritance link)
""")
    
    # Create instances
    hero = Player("Hero", health=100)
    goblin = Enemy("Goblin", damage=15)
    
    print("\nDemonstration:")
    print(f"  hero = Player('Hero')")
    print(f"  type(hero) = {type(hero)}")
    print(f"  isinstance(hero, Player) = {isinstance(hero, Player)}")
    print(f"  isinstance(hero, Entity) = {isinstance(hero, Entity)}")
    
    print(f"\n  hero.move(5, 3):  # Inherited from Entity")
    hero.move(5, 3)
    
    print(f"\n  hero.attack(goblin):  # Defined in Player")
    hero.attack(goblin)
    
    print(f"\n  Player.__bases__ = {Player.__bases__}")
    print(f"  Entity.__bases__ = {Entity.__bases__}")


# =============================================================================
# METHOD RESOLUTION ORDER (MRO)
# =============================================================================

def understand_mro():
    """
    MRO determines the order Python searches for methods.
    
    This is CRITICAL for understanding inheritance!
    """
    
    print("\n" + "=" * 70)
    print("METHOD RESOLUTION ORDER (MRO)")
    print("=" * 70)
    
    class A:
        def method(self):
            return "A"
    
    class B(A):
        def method(self):
            return "B"
    
    class C(A):
        def method(self):
            return "C"
    
    class D(B, C):  # Multiple inheritance!
        pass
    
    print(f"""
Diamond inheritance problem:

        A
       / \\
      B   C
       \\ /
        D

When you call d.method(), which one gets called?
    - A.method?
    - B.method?
    - C.method?

Python uses C3 LINEARIZATION to determine MRO:
    D.mro() = {[cls.__name__ for cls in D.__mro__]}

Search order: D -> B -> C -> A -> object

This ensures:
    1. Child before parent
    2. Order of bases is preserved
    3. No class appears before its parent
""")
    
    d = D()
    print(f"d.method() = {d.method()!r}  # B is first after D")
    
    print(f"\nDetailed MRO:")
    for i, cls in enumerate(D.__mro__):
        print(f"  {i}. {cls.__name__}")
        if hasattr(cls, 'method') and 'method' in cls.__dict__:
            print(f"      method() defined here")


# =============================================================================
# super() EXPLAINED
# =============================================================================

def understand_super():
    """
    super() returns a proxy object that delegates to parent classes.
    
    In C, you'd call the parent function explicitly:
        void player_init(t_player *p, char *name) {
            entity_init((t_entity*)p, name);  // Call parent
            p->health = 100;
        }
        
    In Python:
        def __init__(self, name):
            super().__init__(name)  # Call parent
            self.health = 100
    """
    
    print("\n" + "=" * 70)
    print("super() EXPLAINED")
    print("=" * 70)
    
    class Entity:
        def __init__(self, name):
            print(f"    Entity.__init__({name})")
            self.name = name
    
    class Player(Entity):
        def __init__(self, name, health=100):
            print(f"    Player.__init__({name}, {health})")
            super().__init__(name)  # Calls Entity.__init__
            self.health = health
    
    print("Creating Player('Hero'):\n")
    player = Player("Hero")
    
    print(f"""
super() doesn't just call the parent class!
It follows the MRO (Method Resolution Order).

This matters with multiple inheritance:
""")
    
    class A:
        def __init__(self):
            print("      A.__init__")
    
    class B(A):
        def __init__(self):
            print("      B.__init__")
            super().__init__()
    
    class C(A):
        def __init__(self):
            print("      C.__init__")
            super().__init__()
    
    class D(B, C):
        def __init__(self):
            print("      D.__init__")
            super().__init__()
    
    print(f"D's MRO: {[c.__name__ for c in D.__mro__]}")
    print("\nCreating D():\n")
    d = D()
    
    print(f"""
Notice: Each __init__ is called ONCE!
super() follows MRO, ensuring cooperative inheritance.

Without super() (calling parent directly):
    class B(A):
        def __init__(self):
            A.__init__(self)  # WRONG with multiple inheritance!
            
This would call A.__init__ multiple times in diamond!
""")


# =============================================================================
# METHOD OVERRIDING
# =============================================================================

def understand_overriding():
    """
    Child classes can override parent methods.
    """
    
    print("\n" + "=" * 70)
    print("METHOD OVERRIDING")
    print("=" * 70)
    
    class Entity:
        def __init__(self, name):
            self.name = name
        
        def describe(self):
            return f"Entity: {self.name}"
        
        def attack(self, target):
            print(f"{self.name} attacks {target.name}")
    
    class Player(Entity):
        def __init__(self, name, weapon="Sword"):
            super().__init__(name)
            self.weapon = weapon
        
        # Override parent method
        def describe(self):
            return f"Player: {self.name} with {self.weapon}"
        
        # Override and extend
        def attack(self, target):
            super().attack(target)  # Call parent
            print(f"  Using {self.weapon}!")  # Add behavior
    
    class Mage(Player):
        def __init__(self, name):
            super().__init__(name, weapon="Staff")
            self.mana = 100
        
        # Override with completely different behavior
        def attack(self, target):
            if self.mana >= 10:
                print(f"{self.name} casts Fireball at {target.name}!")
                self.mana -= 10
            else:
                super().attack(target)  # Fall back to melee
    
    class Enemy:
        def __init__(self, name):
            self.name = name
    
    print("Method resolution examples:\n")
    
    entity = Entity("Rock")
    player = Player("Warrior")
    mage = Mage("Gandalf")
    goblin = Enemy("Goblin")
    
    print(f"entity.describe(): {entity.describe()}")
    print(f"player.describe(): {player.describe()}")
    print(f"mage.describe(): {mage.describe()}")
    
    print(f"\nplayer.attack(goblin):")
    player.attack(goblin)
    
    print(f"\nmage.attack(goblin):")
    mage.attack(goblin)
    
    print(f"""
Overriding rules:
    1. Child method replaces parent method
    2. Use super() to call parent version
    3. Can extend (call parent + add) or replace entirely
    4. Same method name, different behavior = POLYMORPHISM
""")


# =============================================================================
# POLYMORPHISM
# =============================================================================

def understand_polymorphism():
    """
    Polymorphism: Same interface, different behavior.
    
    In C, you'd use function pointers:
        typedef struct s_entity {
            void (*attack)(struct s_entity*, struct s_entity*);
        } t_entity;
        
    In Python, it's automatic through method overriding.
    """
    
    print("\n" + "=" * 70)
    print("POLYMORPHISM")
    print("=" * 70)
    
    class Entity:
        def __init__(self, name):
            self.name = name
        
        def make_sound(self):
            raise NotImplementedError("Subclass must implement")
    
    class Dog(Entity):
        def make_sound(self):
            return "Woof!"
    
    class Cat(Entity):
        def make_sound(self):
            return "Meow!"
    
    class Duck(Entity):
        def make_sound(self):
            return "Quack!"
    
    # Polymorphism in action
    animals = [Dog("Buddy"), Cat("Whiskers"), Duck("Donald")]
    
    print("Polymorphism in action:")
    for animal in animals:
        print(f"  {animal.name} says: {animal.make_sound()}")
    
    print(f"""
Same code, different behavior!
The loop doesn't care what type of animal - it just calls make_sound().

This is "duck typing":
    "If it walks like a duck and quacks like a duck, it's a duck."
    
Python doesn't require a common base class for polymorphism:
""")
    
    # Duck typing - no inheritance needed!
    class Robot:
        def __init__(self, name):
            self.name = name
        
        def make_sound(self):
            return "Beep boop!"
    
    # Works with anything that has make_sound()!
    things = [Dog("Rex"), Cat("Felix"), Robot("R2D2")]
    
    print("Duck typing (no inheritance):")
    for thing in things:
        print(f"  {thing.name} says: {thing.make_sound()}")


# =============================================================================
# ABSTRACT BASE CLASSES
# =============================================================================

def understand_abc():
    """
    Abstract Base Classes define interfaces that must be implemented.
    
    In C, you might use function pointers set to NULL:
        t_entity entity = {
            .attack = NULL,  // Must set before use!
        };
        
    In Python, use ABC to enforce interface.
    """
    
    print("\n" + "=" * 70)
    print("ABSTRACT BASE CLASSES")
    print("=" * 70)
    
    from abc import ABC, abstractmethod
    
    class Entity(ABC):
        """Abstract base class - cannot be instantiated!"""
        
        def __init__(self, name):
            self.name = name
        
        @abstractmethod
        def attack(self, target):
            """Subclasses MUST implement this."""
            pass
        
        @abstractmethod
        def defend(self):
            """Subclasses MUST implement this."""
            pass
        
        def describe(self):
            """Concrete method - inherited as-is."""
            return f"Entity: {self.name}"
    
    class Player(Entity):
        def attack(self, target):
            print(f"{self.name} attacks {target}!")
        
        def defend(self):
            print(f"{self.name} raises shield!")
    
    print("Trying to instantiate abstract class:")
    try:
        entity = Entity("Abstract")
    except TypeError as e:
        print(f"  TypeError: {e}")
    
    print("\nPartially implemented subclass:")
    
    # This will fail at class definition time
    code = '''
class IncompletePlayer(Entity):
    def attack(self, target):
        pass
    # Missing defend()!
'''
    print(f"  {code}")
    print("  Would raise TypeError when trying to instantiate")
    
    print("\nProperly implemented subclass:")
    player = Player("Hero")
    player.attack("Goblin")
    player.defend()
    
    print(f"""
ABC advantages:
    1. Documents the interface
    2. Catches missing methods at instantiation (not at call time)
    3. Can have concrete methods too
    4. Works with isinstance() and issubclass()
""")


# =============================================================================
# COMPOSITION vs INHERITANCE
# =============================================================================

def understand_composition():
    """
    Composition: "has-a" relationship
    Inheritance: "is-a" relationship
    
    Often composition is better than inheritance!
    """
    
    print("\n" + "=" * 70)
    print("COMPOSITION vs INHERITANCE")
    print("=" * 70)
    
    print("""
INHERITANCE: "is-a" relationship
    Player IS-A Entity
    
    class Entity:
        def move(self): ...
    
    class Player(Entity):
        pass  # Inherits move()

COMPOSITION: "has-a" relationship
    Player HAS-A Weapon
    Player HAS-A Inventory
    
    class Weapon:
        def attack(self): ...
    
    class Player:
        def __init__(self):
            self.weapon = Weapon()  # Composition!
        
        def attack(self, target):
            self.weapon.attack(target)

When to use which?
    - Inheritance: Strong "is-a" relationship, shared behavior
    - Composition: "has-a" relationship, flexibility, avoid deep hierarchies
""")
    
    # Composition example
    class Weapon:
        def __init__(self, name, damage):
            self.name = name
            self.damage = damage
        
        def attack(self, user, target):
            print(f"{user.name} attacks {target} with {self.name} for {self.damage} damage!")
    
    class Armor:
        def __init__(self, name, defense):
            self.name = name
            self.defense = defense
        
        def block(self, damage):
            blocked = min(damage, self.defense)
            return damage - blocked
    
    class Player:
        def __init__(self, name):
            self.name = name
            self.weapon = None  # Composition
            self.armor = None   # Composition
        
        def equip_weapon(self, weapon):
            self.weapon = weapon
        
        def equip_armor(self, armor):
            self.armor = armor
        
        def attack(self, target):
            if self.weapon:
                self.weapon.attack(self, target)
            else:
                print(f"{self.name} punches {target}!")
    
    print("Composition example:\n")
    
    player = Player("Hero")
    sword = Weapon("Iron Sword", 25)
    plate = Armor("Plate Armor", 10)
    
    player.attack("Goblin")  # No weapon
    
    player.equip_weapon(sword)
    player.attack("Goblin")  # With sword
    
    print(f"""
Benefits of composition:
    1. Can change weapon at runtime
    2. Weapon logic is separate from Player logic
    3. Can reuse Weapon with any character type
    4. Easier to test in isolation
    
The saying: "Favor composition over inheritance"
""")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_basic_inheritance()
    understand_mro()
    understand_super()
    understand_overriding()
    understand_polymorphism()
    understand_abc()
    understand_composition()
    
    print("\n" + "=" * 70)
    print("SUMMARY: INHERITANCE")
    print("=" * 70)
    print("""
    Concept                     How it works
    ─────────────────────────────────────────────────────────────
    Basic inheritance           class Child(Parent): ...
    Multiple inheritance        class D(B, C): ... (follows MRO)
    MRO                         Method Resolution Order (C3 linearization)
    super()                     Follows MRO, enables cooperative inheritance
    Overriding                  Child method replaces parent method
    Polymorphism                Same interface, different behavior
    Abstract classes            ABC with @abstractmethod
    Composition                 "has-a" vs "is-a"
    
C vs Python:
    - C: No built-in inheritance, must embed structs
    - Python: Full inheritance with automatic MRO
    - C: Function pointers for polymorphism
    - Python: Method overriding handles it
    
Best practices:
    1. Keep inheritance hierarchies shallow
    2. Favor composition over inheritance
    3. Use ABC for interfaces
    4. Always use super() for cooperative inheritance
    5. Understand MRO before using multiple inheritance
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Design a game entity hierarchy:
   - Entity (base): name, position
   - Character (Entity): health, take_damage()
   - Player (Character): inventory, experience
   - Enemy (Character): damage, attack_pattern
   - NPC (Character): dialogue

2. Implement a shape hierarchy:
   - Shape (ABC): area(), perimeter() abstract
   - Circle, Rectangle, Triangle implementations
   - Verify ABC prevents instantiation of Shape

3. Explore MRO with complex diamond:
   - Create A, B(A), C(A), D(A), E(B, C), F(D, E)
   - Print MRO for F
   - Add method to each, trace which is called

4. Convert inheritance to composition:
   - Start with Player(Entity) inheritance
   - Refactor to Player with Position, Health components
   - Compare flexibility

5. Implement mixin classes:
   - LoggingMixin: adds logging to methods
   - TimingMixin: adds timing to methods
   - class Player(LoggingMixin, TimingMixin, Entity)

6. Create a plugin system:
   - Base Plugin class with ABC
   - Discover and load plugins dynamically
   - Use __subclasses__() to find all plugins

7. Implement __init_subclass__:
   - Track all subclasses automatically
   - Validate subclass attributes
"""
