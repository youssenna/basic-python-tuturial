"""
=============================================================================
CHAPTER 05: OBJECTS IN PYTHON - EVERYTHING IS AN OBJECT!
=============================================================================

You asked about objects - this is FUNDAMENTAL to Python!

In C:
    int x = 42;      // x is a memory location containing the value 42
    int *p = &x;     // p points to x's memory address
    
In Python:
    x = 42           // x is a NAME that REFERENCES an integer OBJECT
    
EVERYTHING in Python is an object:
    - Numbers (42, 3.14)
    - Strings ("hello")
    - Lists, dicts, tuples
    - Functions
    - Classes
    - Modules
    - Even types themselves!

Let's understand this deeply.

=============================================================================
WHAT IS AN OBJECT?
=============================================================================

An object has three things:
    1. IDENTITY   - Unique ID (memory address) - never changes
    2. TYPE       - What kind of object it is - never changes
    3. VALUE      - The actual data - may or may not change

In C terms, every Python object is like:
    
    struct PyObject {
        size_t      ob_refcnt;   // Reference count
        PyTypeObject *ob_type;   // Pointer to type object
        // ... actual data follows
    };
"""

import sys
import types


def understand_object_identity():
    """Every object has a unique identity (id)."""
    
    print("=" * 70)
    print("OBJECT IDENTITY")
    print("=" * 70)
    
    print("""
In C:
    int x = 42;
    printf("Address of x: %p\\n", &x);  // Memory address
    
In Python:
    x = 42
    print(id(x))  # Returns unique identifier (memory address in CPython)
""")
    
    x = 42
    y = "hello"
    z = [1, 2, 3]
    
    print(f"x = 42")
    print(f"  id(x) = {id(x)}")
    print(f"  hex(id(x)) = {hex(id(x))}  (memory address!)")
    
    print(f"\ny = 'hello'")
    print(f"  id(y) = {id(y)}")
    
    print(f"\nz = [1, 2, 3]")
    print(f"  id(z) = {id(z)}")
    
    # Identity comparison with 'is'
    print("\n--- Identity vs Equality ---")
    
    a = [1, 2, 3]
    b = [1, 2, 3]
    c = a
    
    print(f"a = [1, 2, 3]  # id = {id(a)}")
    print(f"b = [1, 2, 3]  # id = {id(b)}")
    print(f"c = a          # id = {id(c)}")
    
    print(f"\na == b: {a == b}  (same VALUE)")
    print(f"a is b: {a is b}  (same IDENTITY? NO - different objects)")
    print(f"a is c: {a is c}  (same IDENTITY? YES - same object)")
    
    print("""
The 'is' operator checks if two names refer to the SAME object.
The '==' operator checks if two objects have the SAME value.

In C terms:
    a == b  checks if values are equal
    a is b  checks if &a == &b (same memory address)
""")


def understand_object_type():
    """Every object has a type."""
    
    print("\n" + "=" * 70)
    print("OBJECT TYPE")
    print("=" * 70)
    
    print("""
Every object has a type that determines:
    - What operations are allowed
    - How much memory it uses
    - How it behaves
    
In C, types are compile-time only. At runtime, int is just 4 bytes.
In Python, types exist AT RUNTIME as objects themselves!
""")
    
    objects = [
        42,
        3.14,
        "hello",
        [1, 2, 3],
        (1, 2, 3),
        {"a": 1},
        {1, 2, 3},
        lambda x: x,
        print,
        type,
    ]
    
    print("Type of various objects:")
    for obj in objects:
        obj_repr = repr(obj)
        if len(obj_repr) > 20:
            obj_repr = obj_repr[:20] + "..."
        print(f"  {obj_repr:25} -> {type(obj)}")
    
    # Types are objects too!
    print("\n--- Types are Objects! ---")
    print(f"type(42) = {type(42)}")
    print(f"type(int) = {type(int)}")
    print(f"type(type) = {type(type)}")
    print(f"type(type) is type: {type(type) is type}")
    
    print("""
The type hierarchy:
    
    42 is an instance of int
    int is an instance of type
    type is an instance of type (it's its own type!)
    
    object is the base class of everything:
    int.__bases__ = (<class 'object'>,)
    type.__bases__ = (<class 'object'>,)
""")
    
    print(f"\nint.__bases__ = {int.__bases__}")
    print(f"type.__bases__ = {type.__bases__}")
    print(f"object.__bases__ = {object.__bases__}")


def understand_object_value():
    """Objects have values - some mutable, some not."""
    
    print("\n" + "=" * 70)
    print("OBJECT VALUE (Mutable vs Immutable)")
    print("=" * 70)
    
    print("""
IMMUTABLE objects: Value cannot change after creation
    - int, float, bool
    - str
    - tuple
    - frozenset
    
MUTABLE objects: Value can change
    - list
    - dict
    - set
    - Most custom classes

This is CRUCIAL to understand!
""")
    
    # Immutable example
    print("--- Immutable (int) ---")
    x = 42
    print(f"x = 42")
    print(f"id(x) = {id(x)}")
    
    x = x + 1
    print(f"x = x + 1")
    print(f"id(x) = {id(x)}  <- DIFFERENT! New object created!")
    print("The integer 42 didn't change - we created a NEW integer 43!")
    
    # Mutable example
    print("\n--- Mutable (list) ---")
    lst = [1, 2, 3]
    print(f"lst = [1, 2, 3]")
    print(f"id(lst) = {id(lst)}")
    
    lst.append(4)
    print(f"lst.append(4)")
    print(f"id(lst) = {id(lst)}  <- SAME! Object modified in place!")
    print(f"lst = {lst}")
    
    # The gotcha!
    print("\n--- THE GOTCHA ---")
    print("""
In C:
    void modify(int x) {
        x = 100;  // Modifies local copy, original unchanged
    }
    
    void modify_ptr(int *p) {
        *p = 100;  // Modifies original through pointer
    }

In Python:
    def modify(x):
        x = 100  # Rebinds local name, original object unchanged
    
    def modify_list(lst):
        lst.append(100)  # Modifies the list object itself!
""")
    
    def try_modify_int(n):
        print(f"    Inside function: n = {n}, id = {id(n)}")
        n = n + 1
        print(f"    After n = n + 1: n = {n}, id = {id(n)}")
    
    num = 42
    print(f"num = 42, id = {id(num)}")
    try_modify_int(num)
    print(f"After function: num = {num}, id = {id(num)}")
    print("(num unchanged - integers are immutable)")
    
    def try_modify_list(lst):
        print(f"    Inside function: lst = {lst}, id = {id(lst)}")
        lst.append(999)
        print(f"    After append: lst = {lst}, id = {id(lst)}")
    
    print()
    my_list = [1, 2, 3]
    print(f"my_list = {my_list}, id = {id(my_list)}")
    try_modify_list(my_list)
    print(f"After function: my_list = {my_list}, id = {id(my_list)}")
    print("(my_list CHANGED - lists are mutable)")


def understand_names_vs_objects():
    """Names are not variables - they're references!"""
    
    print("\n" + "=" * 70)
    print("NAMES vs OBJECTS (No Variables in Python!)")
    print("=" * 70)
    
    print("""
In C, a variable IS a memory location:
    
    int x = 42;
    // x IS the 4 bytes at some address containing 42
    // &x gives you that address
    
In Python, a name is a REFERENCE to an object:
    
    x = 42
    // 1. Create an int object with value 42
    // 2. Bind the name 'x' to that object
    // 'x' is like a label on the object
    
Think of it like:
    C:      x is a box containing 42
    Python: x is a label pointing to a 42 object
""")
    
    # Visual demonstration
    print("\n--- Assignment Creates References ---")
    
    a = [1, 2, 3]
    print(f"a = [1, 2, 3]")
    print(f"  a -> {id(a)}")
    
    b = a
    print(f"b = a")
    print(f"  a -> {id(a)}")
    print(f"  b -> {id(b)}  (same object!)")
    
    a.append(4)
    print(f"a.append(4)")
    print(f"  a = {a}")
    print(f"  b = {b}  (b sees the change too!)")
    
    print("""
    Memory:
    
    a ─────┐
           ├──> [1, 2, 3, 4]
    b ─────┘
    
    Both 'a' and 'b' point to the SAME list object!
""")
    
    # Rebinding vs Mutating
    print("--- Rebinding vs Mutating ---")
    
    x = [1, 2, 3]
    y = x
    print(f"x = [1, 2, 3], y = x")
    print(f"  id(x) = {id(x)}, id(y) = {id(y)}")
    
    x = [4, 5, 6]  # Rebinding - creating new object
    print(f"x = [4, 5, 6]  # REBINDING x to new object")
    print(f"  id(x) = {id(x)}, id(y) = {id(y)}")
    print(f"  x = {x}")
    print(f"  y = {y}  # y still points to original!")
    
    print("""
Rebinding (x = new_value):
    Creates a new object and points x to it
    Other references are unaffected
    
Mutating (x.append(...)):
    Modifies the existing object
    All references see the change
""")


def understand_object_internals():
    """Look inside Python objects."""
    
    print("\n" + "=" * 70)
    print("INSIDE PYTHON OBJECTS")
    print("=" * 70)
    
    print("""
Every object has attributes you can inspect:
    - __class__: The type/class
    - __dict__: Attribute dictionary (for most objects)
    - __doc__: Documentation string
    - __sizeof__(): Size in bytes
""")
    
    class Person:
        """A simple Person class."""
        def __init__(self, name, age):
            self.name = name
            self.age = age
    
    p = Person("Alice", 30)
    
    print("Inspecting a Person object:")
    print(f"  p.__class__ = {p.__class__}")
    print(f"  p.__dict__ = {p.__dict__}")
    print(f"  p.__doc__ = '{p.__doc__}'")
    print(f"  p.__sizeof__() = {p.__sizeof__()} bytes")
    
    print("\nInspecting an int:")
    n = 42
    print(f"  n.__class__ = {n.__class__}")
    print(f"  n.__sizeof__() = {n.__sizeof__()} bytes")
    print(f"  (int has no __dict__ - it's a built-in type)")
    
    # dir() shows all attributes
    print("\nAll attributes of an int (dir(42)):")
    print(f"  {[x for x in dir(42) if not x.startswith('_')]}")
    
    print("""
Functions are objects too!
""")
    
    def greet(name):
        '''Say hello to someone.'''
        return f"Hello, {name}!"
    
    print(f"Function greet:")
    print(f"  greet.__name__ = '{greet.__name__}'")
    print(f"  greet.__doc__ = '{greet.__doc__}'")
    print(f"  greet.__code__ = {greet.__code__}")
    print(f"  greet.__code__.co_varnames = {greet.__code__.co_varnames}")


def understand_object_model():
    """The complete Python object model."""
    
    print("\n" + "=" * 70)
    print("THE PYTHON OBJECT MODEL")
    print("=" * 70)
    
    print("""
Everything in Python is an object. Here's the hierarchy:

    object  <-- The root of all classes
       |
       +-- int, float, bool (numbers)
       +-- str, bytes (sequences)
       +-- list, tuple (sequences)
       +-- dict, set (containers)
       +-- function (yes, functions!)
       +-- type (metaclass)
       +-- module (imported modules)
       +-- NoneType (None)
       +-- ... and your own classes!

The special relationship:
    - Everything is an instance of some class
    - Every class is an instance of 'type'
    - 'type' is an instance of itself
    - Everything inherits from 'object'
""")
    
    # Show the relationships
    print("Examples:")
    
    things = [
        (42, "42 (int)"),
        ("hello", "'hello' (str)"),
        ([1,2,3], "[1,2,3] (list)"),
        (int, "int (class)"),
        (type, "type (metaclass)"),
        (object, "object (base class)"),
    ]
    
    for thing, desc in things:
        print(f"\n  {desc}:")
        print(f"    type({desc.split()[0]}) = {type(thing)}")
        print(f"    isinstance of object: {isinstance(thing, object)}")
    
    print("""
Key insight: In Python, there's no distinction between
"primitive types" and "objects" like in some languages.
Even 1 + 1 involves method calls on objects!

    1 + 1
    
    Is actually:
    
    (1).__add__(1)
    
    Which returns a new int object: 2
""")
    
    # Prove it
    print("\nProving 1 + 1 is a method call:")
    result = (1).__add__(1)
    print(f"  (1).__add__(1) = {result}")
    print(f"  1 + 1 = {1 + 1}")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_object_identity()
    understand_object_type()
    understand_object_value()
    understand_names_vs_objects()
    understand_object_internals()
    understand_object_model()
    
    print("\n" + "=" * 70)
    print("SUMMARY: OBJECTS IN PYTHON")
    print("=" * 70)
    print("""
1. EVERYTHING is an object - numbers, strings, functions, classes, modules

2. Variables are NAMES bound to objects, not memory locations

3. Every object has:
   - id()   : Unique identity (memory address)
   - type() : What kind of object it is
   - value  : The actual data

4. Objects are either:
   - Immutable (int, str, tuple): Can't change value
   - Mutable (list, dict, set): Can change value

5. Assignment creates REFERENCES, not copies:
   a = [1,2,3]; b = a  # Both point to same list!

6. Use 'is' to check identity, '==' to check equality

7. Types are objects too! 'type' is an instance of itself.

8. Python's object model is implemented in C (PyObject struct)

Understanding this is CRUCIAL for Python mastery!
""")
