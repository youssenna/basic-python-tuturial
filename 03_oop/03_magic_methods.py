"""
=============================================================================
LESSON 03: MAGIC METHODS (DUNDER METHODS) - DEEP DIVE
=============================================================================

Magic methods (also called "dunder" methods for double underscore)
let you define how objects behave with Python operators and built-ins.

In C, you'd write:
    int compare(t_fraction *a, t_fraction *b);
    t_fraction *add(t_fraction *a, t_fraction *b);
    void print_fraction(t_fraction *f);

In Python, you can make your objects work with ==, +, print():
    fraction1 == fraction2   # Calls __eq__
    fraction1 + fraction2    # Calls __add__
    print(fraction1)         # Calls __str__

=============================================================================
"""

import sys


# =============================================================================
# STRING REPRESENTATION
# =============================================================================

def understand_repr_str():
    """
    __repr__ and __str__ control how objects are displayed.
    """
    
    print("=" * 70)
    print("__repr__ AND __str__")
    print("=" * 70)
    
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y
    
    class PointWithRepr:
        def __init__(self, x, y):
            self.x = x
            self.y = y
        
        def __repr__(self):
            """
            For developers. Should be unambiguous.
            Ideally: eval(repr(obj)) recreates the object.
            
            C equivalent: You'd write a debug print function.
            """
            return f"PointWithRepr({self.x}, {self.y})"
    
    class PointWithBoth:
        def __init__(self, x, y):
            self.x = x
            self.y = y
        
        def __repr__(self):
            return f"PointWithBoth({self.x}, {self.y})"
        
        def __str__(self):
            """
            For users. Should be readable.
            """
            return f"({self.x}, {self.y})"
    
    p1 = Point(3, 4)
    p2 = PointWithRepr(3, 4)
    p3 = PointWithBoth(3, 4)
    
    print(f"""
Without any:
    print(p1): {p1}
    repr(p1): {repr(p1)}
    (Shows default: <ClassName object at address>)
    
With __repr__:
    print(p2): {p2}
    repr(p2): {repr(p2)}
    (print uses __repr__ as fallback)
    
With both:
    print(p3): {p3}
    repr(p3): {repr(p3)}
    (print uses __str__, repr uses __repr__)
    
Rule of thumb:
    __repr__ = for debugging, be precise
    __str__ = for users, be readable
    Always implement __repr__ at minimum!
""")


# =============================================================================
# COMPARISON OPERATORS
# =============================================================================

def understand_comparison():
    """
    __eq__, __lt__, __le__, __gt__, __ge__, __ne__
    """
    
    print("\n" + "=" * 70)
    print("COMPARISON OPERATORS")
    print("=" * 70)
    
    class Fraction:
        def __init__(self, numerator, denominator):
            self.num = numerator
            self.den = denominator
        
        def __repr__(self):
            return f"Fraction({self.num}, {self.den})"
        
        def __str__(self):
            return f"{self.num}/{self.den}"
        
        def __eq__(self, other):
            """
            Called for: self == other
            
            C equivalent:
                int fraction_eq(t_fraction *a, t_fraction *b) {
                    return a->num * b->den == b->num * a->den;
                }
            """
            if not isinstance(other, Fraction):
                return NotImplemented  # Let Python try other.__eq__(self)
            return self.num * other.den == other.num * self.den
        
        def __lt__(self, other):
            """Called for: self < other"""
            if not isinstance(other, Fraction):
                return NotImplemented
            return self.num * other.den < other.num * self.den
        
        def __le__(self, other):
            """Called for: self <= other"""
            return self == other or self < other
        
        def __gt__(self, other):
            """Called for: self > other"""
            if not isinstance(other, Fraction):
                return NotImplemented
            return self.num * other.den > other.num * self.den
        
        def __ge__(self, other):
            """Called for: self >= other"""
            return self == other or self > other
        
        def __hash__(self):
            """
            Required if __eq__ is defined and you want to use in sets/dicts.
            Must return same hash for equal objects!
            """
            # Reduce to lowest terms for consistent hashing
            from math import gcd
            g = gcd(self.num, self.den)
            return hash((self.num // g, self.den // g))
    
    f1 = Fraction(1, 2)
    f2 = Fraction(2, 4)
    f3 = Fraction(3, 4)
    
    print(f"f1 = {f1}")
    print(f"f2 = {f2}")
    print(f"f3 = {f3}")
    
    print(f"\nf1 == f2: {f1 == f2}  (1/2 == 2/4)")
    print(f"f1 == f3: {f1 == f3}")
    print(f"f1 < f3: {f1 < f3}   (1/2 < 3/4)")
    print(f"f3 > f1: {f3 > f1}")
    
    print(f"\nUsing functools.total_ordering (shortcut):")
    print("""
    from functools import total_ordering
    
    @total_ordering
    class Fraction:
        def __eq__(self, other): ...
        def __lt__(self, other): ...
        # Other comparisons are generated automatically!
""")


# =============================================================================
# ARITHMETIC OPERATORS
# =============================================================================

def understand_arithmetic():
    """
    __add__, __sub__, __mul__, __truediv__, __floordiv__, __mod__, etc.
    """
    
    print("\n" + "=" * 70)
    print("ARITHMETIC OPERATORS")
    print("=" * 70)
    
    class Vector:
        def __init__(self, x, y):
            self.x = x
            self.y = y
        
        def __repr__(self):
            return f"Vector({self.x}, {self.y})"
        
        def __add__(self, other):
            """
            Called for: self + other
            
            C equivalent:
                t_vector vector_add(t_vector a, t_vector b) {
                    return (t_vector){a.x + b.x, a.y + b.y};
                }
            """
            if isinstance(other, Vector):
                return Vector(self.x + other.x, self.y + other.y)
            return NotImplemented
        
        def __sub__(self, other):
            """Called for: self - other"""
            if isinstance(other, Vector):
                return Vector(self.x - other.x, self.y - other.y)
            return NotImplemented
        
        def __mul__(self, scalar):
            """
            Called for: self * scalar (scalar multiplication)
            """
            if isinstance(scalar, (int, float)):
                return Vector(self.x * scalar, self.y * scalar)
            return NotImplemented
        
        def __rmul__(self, scalar):
            """
            Called for: scalar * self
            When other.__mul__(self) returns NotImplemented,
            Python tries self.__rmul__(other)
            """
            return self * scalar
        
        def __truediv__(self, scalar):
            """Called for: self / scalar"""
            if isinstance(scalar, (int, float)):
                return Vector(self.x / scalar, self.y / scalar)
            return NotImplemented
        
        def __neg__(self):
            """Called for: -self"""
            return Vector(-self.x, -self.y)
        
        def __abs__(self):
            """Called for: abs(self) - returns magnitude"""
            return (self.x ** 2 + self.y ** 2) ** 0.5
    
    v1 = Vector(3, 4)
    v2 = Vector(1, 2)
    
    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    
    print(f"\nv1 + v2 = {v1 + v2}")
    print(f"v1 - v2 = {v1 - v2}")
    print(f"v1 * 2 = {v1 * 2}")
    print(f"3 * v2 = {3 * v2}  (uses __rmul__)")
    print(f"-v1 = {-v1}")
    print(f"abs(v1) = {abs(v1)}  (magnitude)")
    
    print(f"""
Operator method pairs:
    __add__, __radd__    for +
    __sub__, __rsub__    for -
    __mul__, __rmul__    for *
    __truediv__, __rtruediv__  for /
    
The 'r' versions handle reversed operands:
    3 * vector  -> vector.__rmul__(3)
""")


# =============================================================================
# IN-PLACE OPERATORS
# =============================================================================

def understand_inplace():
    """
    __iadd__, __isub__, __imul__, etc.
    """
    
    print("\n" + "=" * 70)
    print("IN-PLACE OPERATORS (+=, -=, etc.)")
    print("=" * 70)
    
    class Counter:
        def __init__(self, value=0):
            self.value = value
        
        def __repr__(self):
            return f"Counter({self.value})"
        
        def __add__(self, other):
            """Returns NEW object."""
            return Counter(self.value + other)
        
        def __iadd__(self, other):
            """
            Modifies self IN-PLACE, returns self.
            
            Called for: self += other
            
            If not defined, Python uses __add__ and rebinds.
            """
            self.value += other
            return self  # Must return self!
    
    c = Counter(10)
    print(f"c = {c}")
    print(f"id(c) = {id(c)}")
    
    c2 = c + 5  # Uses __add__, creates new object
    print(f"\nc2 = c + 5: {c2}")
    print(f"c unchanged: {c}")
    
    print(f"\nc += 5:")
    old_id = id(c)
    c += 5  # Uses __iadd__, modifies in place
    print(f"c = {c}")
    print(f"Same object? {id(c) == old_id}")
    
    print(f"""
Without __iadd__:
    c += 5  is equivalent to  c = c + 5
    (Creates new object and rebinds name)
    
With __iadd__:
    c += 5  modifies c in place
    (More efficient, same object)
""")


# =============================================================================
# CONTAINER METHODS
# =============================================================================

def understand_container():
    """
    __len__, __getitem__, __setitem__, __delitem__, __iter__, __contains__
    """
    
    print("\n" + "=" * 70)
    print("CONTAINER METHODS")
    print("=" * 70)
    
    class Inventory:
        """A container that behaves like a list/dict hybrid."""
        
        def __init__(self):
            self._items = {}  # slot -> item
        
        def __repr__(self):
            return f"Inventory({dict(self._items)})"
        
        def __len__(self):
            """
            Called for: len(inventory)
            
            C equivalent: size_t inventory_size(t_inventory *inv);
            """
            return len(self._items)
        
        def __getitem__(self, slot):
            """
            Called for: inventory[slot]
            
            C equivalent: inventory->slots[slot]
            """
            if slot not in self._items:
                raise KeyError(f"Nothing in slot {slot}")
            return self._items[slot]
        
        def __setitem__(self, slot, item):
            """
            Called for: inventory[slot] = item
            """
            self._items[slot] = item
        
        def __delitem__(self, slot):
            """
            Called for: del inventory[slot]
            """
            if slot not in self._items:
                raise KeyError(f"Nothing in slot {slot}")
            del self._items[slot]
        
        def __contains__(self, item):
            """
            Called for: item in inventory
            """
            return item in self._items.values()
        
        def __iter__(self):
            """
            Called for: for item in inventory
            """
            return iter(self._items.values())
    
    inv = Inventory()
    
    print("Container operations:\n")
    
    # __setitem__
    inv[0] = "Sword"
    inv[1] = "Shield"
    inv[2] = "Potion"
    print(f"After adding items: {inv}")
    
    # __len__
    print(f"len(inv) = {len(inv)}")
    
    # __getitem__
    print(f"inv[0] = {inv[0]!r}")
    
    # __contains__
    print(f"'Sword' in inv: {'Sword' in inv}")
    print(f"'Bow' in inv: {'Bow' in inv}")
    
    # __iter__
    print("Iterating:")
    for item in inv:
        print(f"  {item}")
    
    # __delitem__
    del inv[1]
    print(f"After del inv[1]: {inv}")


# =============================================================================
# CALLABLE OBJECTS
# =============================================================================

def understand_callable():
    """
    __call__ makes objects callable like functions.
    """
    
    print("\n" + "=" * 70)
    print("__call__ - CALLABLE OBJECTS")
    print("=" * 70)
    
    class Multiplier:
        """A callable that multiplies by a factor."""
        
        def __init__(self, factor):
            self.factor = factor
        
        def __call__(self, value):
            """
            Called when you use the object as a function.
            
            This is like a function pointer in C!
            """
            return value * self.factor
    
    double = Multiplier(2)
    triple = Multiplier(3)
    
    print(f"double = Multiplier(2)")
    print(f"triple = Multiplier(3)")
    
    print(f"\ndouble(5) = {double(5)}")
    print(f"triple(5) = {triple(5)}")
    
    print(f"\ncallable(double) = {callable(double)}")
    
    # Practical example: function with state
    print(f"""
Practical use case - Counter:
""")
    
    class Counter:
        def __init__(self):
            self.count = 0
        
        def __call__(self):
            self.count += 1
            return self.count
    
    counter = Counter()
    print(f"counter() = {counter()}")
    print(f"counter() = {counter()}")
    print(f"counter() = {counter()}")
    print(f"counter.count = {counter.count}")
    
    print(f"""
This is like a closure in C:
    int make_counter() {{
        static int count = 0;
        return ++count;
    }}
    
But __call__ is more flexible - you can have multiple counters!
""")


# =============================================================================
# CONTEXT MANAGERS
# =============================================================================

def understand_context_manager():
    """
    __enter__ and __exit__ enable 'with' statement.
    """
    
    print("\n" + "=" * 70)
    print("CONTEXT MANAGERS (__enter__, __exit__)")
    print("=" * 70)
    
    class FileHandler:
        """A file handler with automatic cleanup."""
        
        def __init__(self, filename, mode):
            self.filename = filename
            self.mode = mode
            self.file = None
        
        def __enter__(self):
            """
            Called when entering 'with' block.
            Returns what gets assigned to 'as' variable.
            """
            print(f"  Opening {self.filename}")
            self.file = open(self.filename, self.mode)
            return self.file
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            """
            Called when leaving 'with' block.
            Always called, even on exception!
            
            Args:
                exc_type: Exception class (or None)
                exc_val: Exception instance (or None)
                exc_tb: Traceback (or None)
            
            Returns:
                True to suppress exception
                False/None to propagate
            """
            print(f"  Closing {self.filename}")
            if self.file:
                self.file.close()
            
            if exc_type:
                print(f"  Exception occurred: {exc_val}")
            
            return False  # Don't suppress exception
    
    print("Using context manager:\n")
    
    with FileHandler("/tmp/test_cm.txt", "w") as f:
        f.write("Hello from context manager!\n")
        print("  Inside 'with' block")
    
    print("\nWith exception:\n")
    
    try:
        with FileHandler("/tmp/test_cm.txt", "r") as f:
            print("  Inside 'with' block")
            raise ValueError("Oops!")
    except ValueError:
        print("  Exception propagated")
    
    # Cleanup
    import os
    os.unlink("/tmp/test_cm.txt")
    
    print(f"""
Context managers are like RAII in C++, or like:
    FILE *f = fopen("file", "w");
    // ... 
    fclose(f);  // Always remember to close!

But 'with' GUARANTEES cleanup even on exception!
""")


# =============================================================================
# ATTRIBUTE ACCESS
# =============================================================================

def understand_attribute_access():
    """
    __getattr__, __setattr__, __delattr__, __getattribute__
    """
    
    print("\n" + "=" * 70)
    print("ATTRIBUTE ACCESS METHODS")
    print("=" * 70)
    
    class TrackedObject:
        """Object that logs all attribute access."""
        
        def __init__(self, name):
            # Must use object.__setattr__ to avoid recursion!
            object.__setattr__(self, '_name', name)
            object.__setattr__(self, '_data', {})
        
        def __getattr__(self, name):
            """
            Called when attribute is NOT found through normal lookup.
            (After checking __dict__, class, parents)
            """
            print(f"  __getattr__ called for '{name}'")
            if name in self._data:
                return self._data[name]
            raise AttributeError(f"'{type(self).__name__}' has no attribute '{name}'")
        
        def __setattr__(self, name, value):
            """
            Called for EVERY attribute assignment.
            Be careful of infinite recursion!
            """
            print(f"  __setattr__ called: {name} = {value}")
            if name.startswith('_'):
                object.__setattr__(self, name, value)
            else:
                self._data[name] = value
        
        def __delattr__(self, name):
            """Called when deleting an attribute."""
            print(f"  __delattr__ called for '{name}'")
            if name in self._data:
                del self._data[name]
            else:
                raise AttributeError(name)
    
    print("Demonstration:\n")
    
    obj = TrackedObject("test")
    
    print("\nSetting obj.x = 10:")
    obj.x = 10
    
    print("\nGetting obj.x:")
    val = obj.x
    print(f"  Value: {val}")
    
    print("\nGetting obj.missing:")
    try:
        obj.missing
    except AttributeError as e:
        print(f"  AttributeError: {e}")
    
    print(f"""
Method purposes:
    __getattr__:      Fallback for missing attributes
    __setattr__:      ALL attribute assignments
    __delattr__:      Attribute deletion
    __getattribute__: ALL attribute access (even existing ones)
    
Use cases:
    - Lazy loading of attributes
    - Attribute validation
    - Logging/debugging
    - Proxy objects
""")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_repr_str()
    understand_comparison()
    understand_arithmetic()
    understand_inplace()
    understand_container()
    understand_callable()
    understand_context_manager()
    understand_attribute_access()
    
    print("\n" + "=" * 70)
    print("SUMMARY: MAGIC METHODS")
    print("=" * 70)
    print("""
    Category            Methods
    ─────────────────────────────────────────────────────────────
    String              __repr__, __str__, __format__
    Comparison          __eq__, __lt__, __le__, __gt__, __ge__, __hash__
    Arithmetic          __add__, __sub__, __mul__, __truediv__, __mod__
    Reversed            __radd__, __rsub__, __rmul__ (for a + obj)
    In-place            __iadd__, __isub__, __imul__ (for +=)
    Unary               __neg__, __pos__, __abs__, __invert__
    Container           __len__, __getitem__, __setitem__, __contains__
    Iteration           __iter__, __next__, __reversed__
    Callable            __call__
    Context             __enter__, __exit__
    Attributes          __getattr__, __setattr__, __delattr__
    Lifecycle           __new__, __init__, __del__
    
This is what makes Python "Pythonic" - operator overloading
lets you write natural code:
    
    vector1 + vector2
    fraction1 == fraction2
    item in inventory
    with FileHandler() as f:
    
Instead of C-style:
    vector_add(&v1, &v2)
    fraction_equals(&f1, &f2)
    inventory_contains(inv, item)
    f = fopen(); ...; fclose(f);
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement a Complex number class:
   - __add__, __sub__, __mul__, __truediv__
   - __abs__ (magnitude), __eq__
   - __repr__, __str__

2. Implement a Matrix class:
   - __add__ (matrix addition)
   - __mul__ (matrix multiplication)
   - __getitem__ for matrix[row][col] access
   - __repr__ with nice formatting

3. Implement a Range class (like built-in range):
   - __init__(start, stop, step)
   - __len__, __getitem__, __iter__
   - __contains__ (check if value in range)

4. Implement a cached_property decorator:
   - Uses __get__ descriptor protocol
   - Computes value once, caches it
   - @cached_property def expensive_computation(self): ...

5. Implement a JSON-like object:
   - __getattr__ for obj.key access
   - __getitem__ for obj['key'] access
   - __setattr__ and __setitem__
   - Load from dict, access either way

6. Implement a Polynomial class:
   - __init__ takes coefficients: Polynomial(1, 2, 3) = x^2 + 2x + 3
   - __add__, __mul__ for polynomial arithmetic
   - __call__ to evaluate: p(5) = 25 + 10 + 3 = 38
   - __repr__ with nice formatting

7. Implement a safe dict wrapper:
   - Returns None for missing keys (like dict.get)
   - Support nested access: d.a.b.c (returns None if path doesn't exist)
   - Use __getattr__ and __getitem__
"""
