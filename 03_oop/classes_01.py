"""
=============================================================================
LESSON 01: CLASSES AND OBJECTS - DEEP DIVE
=============================================================================

In C, you use structs to group data:
    typedef struct s_player {
        char    *name;
        int     health;
        int     level;
    } t_player;

In Python, classes are OBJECTS that create other OBJECTS.
Let's understand what's really happening!

=============================================================================
"""

import sys


# =============================================================================
# WHAT IS A CLASS REALLY?
# =============================================================================

def understand_class_as_object():
    """
    In Python, a class is itself an object!
    
    In C, a struct is just a memory layout template.
    In Python, a class is a LIVE OBJECT that can:
        - Store attributes
        - Have methods
        - Be passed around like any other object
    """
    
    print("=" * 70)
    print("CLASSES ARE OBJECTS")
    print("=" * 70)
    
    class Player:
        """A simple player class."""
        max_health = 100  # Class attribute
        
        def __init__(self, name):
            self.name = name
            self.health = Player.max_health
    
    print(f"""
When you write 'class Player:', Python creates an OBJECT called Player.

    Player is an object:
        type(Player) = {type(Player)}
        id(Player) = {id(Player)} (memory address!)
    
The 'type' type is like a factory that creates class objects.
It's called a METACLASS.

    type('int') = {type(int)}
    type('str') = {type(str)}
    type('list') = {type(list)}
    type('Player') = {type(Player)}
    
All classes are instances of 'type'!
""")
    
    # Class has its own __dict__
    print("Player class has its own __dict__:")
    for key, value in Player.__dict__.items():
        if not key.startswith('__'):
            print(f"    {key}: {value}")
    
    print(f"""
Memory layout (conceptually):

    Player (class object):
        +------------------+
        | ob_refcnt        |
        | ob_type          | -> type
        | __name__         | -> 'Player'
        | __dict__         | -> {{'max_health': 100, '__init__': <func>}}
        | ...              |
        +------------------+
        
Compare to C:
    In C, a struct definition exists only at compile time.
    In Python, the class object exists at RUNTIME!
    You can modify it, inspect it, even create it dynamically!
""")


# =============================================================================
# WHAT IS AN INSTANCE?
# =============================================================================

def understand_instance():
    """
    An instance is an object created from a class.
    
    In C:
        t_player *player = malloc(sizeof(t_player));
        player->name = "Alice";
        player->health = 100;
        
    In Python:
        player = Player("Alice")
    """
    
    print("\n" + "=" * 70)
    print("INSTANCES (OBJECTS)")
    print("=" * 70)
    
    class Player:
        species = "Human"  # Class attribute (shared!)
        
        def __init__(self, name, health=100):
            self.name = name      # Instance attribute
            self.health = health  # Instance attribute
    
    # Create instances
    alice = Player("Alice")
    bob = Player("Bob", 80)
    
    print(f"""
Creating instances:
    alice = Player("Alice")
    bob = Player("Bob", 80)
    
What happens when you call Player("Alice"):
    1. Python allocates memory for a new object
    2. Sets ob_type to point to Player class
    3. Creates empty __dict__ for instance
    4. Calls Player.__init__(new_object, "Alice")
    5. __init__ adds 'name' and 'health' to __dict__
    
Memory layout:

    alice:                          Player (class):
        +------------------+           +------------------+
        | ob_refcnt        |           | species: "Human" |
        | ob_type          | --------> | __init__: <func> |
        | __dict__         |           +------------------+
        +------------------+
              |
              v
        {{"name": "Alice", "health": 100}}
        
    bob:
        +------------------+
        | ob_refcnt        |
        | ob_type          | --------> (same Player class)
        | __dict__         |
        +------------------+
              |
              v
        {{"name": "Bob", "health": 80}}
""")
    
    # Demonstrate
    print(f"alice.__dict__ = {alice.__dict__}")
    print(f"bob.__dict__ = {bob.__dict__}")
    print(f"Player.__dict__['species'] = {Player.__dict__['species']}")
    
    print(f"\nid(alice) = {id(alice)}")
    print(f"id(bob) = {id(bob)}")
    print(f"id(type(alice)) = {id(type(alice))} (same as id(Player))")
    print(f"id(Player) = {id(Player)}")


# =============================================================================
# ATTRIBUTE LOOKUP
# =============================================================================

def understand_attribute_lookup():
    """
    When you access obj.attr, Python searches:
        1. Instance __dict__
        2. Class __dict__
        3. Parent classes (MRO)
    """
    
    print("\n" + "=" * 70)
    print("ATTRIBUTE LOOKUP")
    print("=" * 70)
    
    class Player:
        species = "Human"  # In class __dict__
        
        def __init__(self, name):
            self.name = name  # In instance __dict__
        
        def greet(self):  # In class __dict__
            return f"I am {self.name}"
    
    alice = Player("Alice")
    
    print(f"""
When you access alice.name:
    1. Check alice.__dict__ -> Found! 'name' = 'Alice'
    
When you access alice.species:
    1. Check alice.__dict__ -> Not found
    2. Check Player.__dict__ -> Found! 'species' = 'Human'
    
When you access alice.greet:
    1. Check alice.__dict__ -> Not found
    2. Check Player.__dict__ -> Found! 'greet' = <function>
    3. Python wraps it as a BOUND METHOD (more on this later)
""")
    
    # Prove it
    print("Demonstration:")
    print(f"    'name' in alice.__dict__: {'name' in alice.__dict__}")
    print(f"    'species' in alice.__dict__: {'species' in alice.__dict__}")
    print(f"    'species' in Player.__dict__: {'species' in Player.__dict__}")
    
    # Class attribute is SHARED
    bob = Player("Bob")
    
    print(f"""
Class attributes are SHARED between instances:
    id(alice.species) = {id(alice.species)}
    id(bob.species) = {id(bob.species)}
    Same object!
    
But if you ASSIGN to instance, it shadows the class attribute:
""")
    
    alice.species = "Elf"  # Creates in alice.__dict__!
    print(f"    alice.species = 'Elf'")
    print(f"    alice.__dict__ = {alice.__dict__}")
    print(f"    bob.species = {bob.species} (still 'Human')")
    print(f"    Player.species = {Player.species} (unchanged)")


# =============================================================================
# METHODS AND self
# =============================================================================

def understand_methods():
    """
    Methods are just functions that take self as first argument.
    
    In C:
        void player_attack(t_player *self, t_enemy *target) {
            // 'self' is explicit pointer to struct
        }
        
        player_attack(&player, &enemy);
        
    In Python:
        def attack(self, target):
            # 'self' is automatically passed
            
        player.attack(enemy)  # 'self' is 'player'
    """
    
    print("\n" + "=" * 70)
    print("METHODS AND 'self'")
    print("=" * 70)
    
    class Player:
        def __init__(self, name, damage=10):
            self.name = name
            self.damage = damage
        
        def attack(self, target):
            """Attack a target."""
            print(f"{self.name} attacks {target.name}!")
            target.health -= self.damage
    
    class Enemy:
        def __init__(self, name, health=50):
            self.name = name
            self.health = health
    
    player = Player("Hero", damage=15)
    goblin = Enemy("Goblin")
    
    print(f"""
When you call player.attack(goblin):

    1. Python looks up 'attack' on Player class
    2. Finds a function object
    3. Wraps it as a BOUND METHOD: 
       <bound method Player.attack of <Player object>>
    4. When called, automatically passes 'player' as 'self'
    
So these are EQUIVALENT:
    player.attack(goblin)     # Method syntax
    Player.attack(player, goblin)  # Function syntax
""")
    
    # Demonstrate equivalence
    print("Demonstration:")
    print(f"  player.attack: {player.attack}")
    print(f"  Player.attack: {Player.attack}")
    
    print(f"\n  Calling player.attack(goblin):")
    player.attack(goblin)
    print(f"  goblin.health = {goblin.health}")
    
    goblin.health = 50  # Reset
    
    print(f"\n  Calling Player.attack(player, goblin):")
    Player.attack(player, goblin)
    print(f"  goblin.health = {goblin.health}")
    
    print(f"\nBoth do exactly the same thing!")


# =============================================================================
# __init__ IS NOT A CONSTRUCTOR
# =============================================================================

def understand_init_vs_new():
    """
    __init__ is an INITIALIZER, not a constructor!
    The real constructor is __new__.
    
    In C:
        t_player *player = malloc(sizeof(t_player));  // Allocation
        player->name = name;  // Initialization
        
    In Python:
        __new__ = allocation (rarely overridden)
        __init__ = initialization (commonly used)
    """
    
    print("\n" + "=" * 70)
    print("__init__ vs __new__")
    print("=" * 70)
    
    class Player:
        def __new__(cls, name):
            """Called FIRST - allocates the object."""
            print(f"  __new__ called with cls={cls.__name__}")
            instance = super().__new__(cls)  # Allocate
            print(f"  __new__ created object at {id(instance)}")
            return instance
        
        def __init__(self, name):
            """Called SECOND - initializes the object."""
            print(f"  __init__ called with self at {id(self)}")
            self.name = name
            print(f"  __init__ set self.name = {name}")
    
    print("Creating Player('Alice'):\n")
    player = Player("Alice")
    
    print(f"""
Flow when you call Player('Alice'):
    1. Player.__new__(Player, 'Alice')
       - Allocates memory for new object
       - Returns the new object
    2. Player.__init__(new_object, 'Alice')
       - Initializes the object
       - Sets attributes
       
You almost never need to override __new__.
Only use it for immutable types or singletons.
""")


# =============================================================================
# CLASS ATTRIBUTES vs INSTANCE ATTRIBUTES
# =============================================================================

def understand_class_vs_instance_attrs():
    """
    Class attributes: Defined on the class, shared by all instances.
    Instance attributes: Defined on each instance, unique to each.
    """
    
    print("\n" + "=" * 70)
    print("CLASS vs INSTANCE ATTRIBUTES")
    print("=" * 70)
    
    class Player:
        # Class attributes - SHARED!
        player_count = 0
        all_players = []  # Danger! Mutable!
        
        def __init__(self, name):
            # Instance attributes - UNIQUE!
            self.name = name
            
            # Modify class attributes
            Player.player_count += 1
            Player.all_players.append(self)
    
    print("Creating players:")
    p1 = Player("Alice")
    print(f"  After Alice: player_count = {Player.player_count}")
    
    p2 = Player("Bob")
    print(f"  After Bob: player_count = {Player.player_count}")
    
    p3 = Player("Charlie")
    print(f"  After Charlie: player_count = {Player.player_count}")
    
    print(f"\nPlayer.all_players = {[p.name for p in Player.all_players]}")
    
    print(f"""
DANGER with mutable class attributes!

    class Player:
        inventory = []  # Shared list!
        
        def add_item(self, item):
            self.inventory.append(item)
    
    p1 = Player()
    p2 = Player()
    p1.add_item("Sword")
    print(p2.inventory)  # ['Sword'] ← Both share the same list!
    
SOLUTION: Initialize mutable attributes in __init__:

    class Player:
        def __init__(self):
            self.inventory = []  # Each instance gets own list
""")


# =============================================================================
# PROPERTIES
# =============================================================================

def understand_properties():
    """
    Properties let you add getters/setters without changing interface.
    
    In C, you'd always use functions:
        int player_get_health(t_player *p);
        void player_set_health(t_player *p, int h);
        
    In Python, you can use attributes directly but add logic:
        player.health  # Calls getter
        player.health = 50  # Calls setter
    """
    
    print("\n" + "=" * 70)
    print("PROPERTIES")
    print("=" * 70)
    
    class Player:
        def __init__(self, name, health=100):
            self.name = name
            self._health = health  # "Private" (by convention)
            self._max_health = 100
        
        @property
        def health(self):
            """Getter for health."""
            return self._health
        
        @health.setter
        def health(self, value):
            """Setter for health with validation."""
            if value < 0:
                self._health = 0
            elif value > self._max_health:
                self._health = self._max_health
            else:
                self._health = value
        
        @property
        def is_alive(self):
            """Read-only property."""
            return self._health > 0
    
    player = Player("Hero")
    
    print(f"""
Properties look like attributes but call methods:

    player.health      # Calls health getter
    player.health = 50 # Calls health setter
    player.is_alive    # Calls is_alive getter (read-only)
    
This is the DESCRIPTOR PROTOCOL in action!
""")
    
    print("Demonstration:")
    print(f"  player.health = {player.health}")
    
    print("\n  player.health = 150 (setter validates!):")
    player.health = 150
    print(f"  player.health = {player.health} (capped at max)")
    
    print("\n  player.health = -10:")
    player.health = -10
    print(f"  player.health = {player.health} (capped at 0)")
    print(f"  player.is_alive = {player.is_alive}")
    
    print("\n  Trying to set read-only property:")
    try:
        player.is_alive = True
    except AttributeError as e:
        print(f"  AttributeError: {e}")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_class_as_object()
    understand_instance()
    understand_attribute_lookup()
    understand_methods()
    understand_init_vs_new()
    understand_class_vs_instance_attrs()
    understand_properties()
    
    print("\n" + "=" * 70)
    print("SUMMARY: CLASSES IN PYTHON vs C STRUCTS")
    print("=" * 70)
    print("""
    C Struct                        Python Class
    ─────────────────────────────────────────────────────────────
    Compile-time template           Runtime object
    Just data layout                Data + methods + behavior
    malloc(sizeof(t_x))             ClassName()
    struct->member                  obj.attribute
    No inheritance                  Full inheritance
    Manual memory management        Automatic (reference counting)
    
Key insights:
    1. Classes are OBJECTS of type 'type'
    2. Instances have __dict__ for attributes
    3. Attribute lookup: instance -> class -> parents
    4. Methods are just functions that receive 'self'
    5. __new__ allocates, __init__ initializes
    6. Class attributes are shared, instance attributes are unique
    7. Properties add getters/setters transparently
    
Understanding these internals helps you:
    - Debug attribute errors
    - Design better classes
    - Use advanced features (metaclasses, descriptors)
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement a 't_player' equivalent:
   - name, health, position (x, y), inventory
   - Methods: move(), attack(), take_damage(), pick_up()
   - Properties: is_alive, inventory_weight

2. Implement a Singleton class:
   - Only one instance can exist
   - Override __new__ to return existing instance
   - Test that id(s1) == id(s2)

3. Implement a Counter class that tracks instances:
   - Class attribute counts total instances
   - Each instance has unique ID
   - __del__ decrements count when instance is deleted

4. Explore attribute lookup:
   - Create a class with __getattribute__ override
   - Print every attribute access
   - Understand descriptor protocol

5. Implement a lazy property:
   - Computed once on first access
   - Cached for subsequent accesses
   - Use __get__ descriptor or property

6. Compare memory usage:
   - Class with __dict__ vs class with __slots__
   - Create 100,000 instances of each
   - Measure total memory usage

7. Create a dynamic class using type():
   - type(name, bases, dict) creates a class
   - Create Player class without 'class' keyword
"""
