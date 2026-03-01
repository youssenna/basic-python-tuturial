"""
=============================================================================
LESSON 01: VARIABLES AND TYPES - DEEP UNDERSTANDING
=============================================================================

In C, you declare types explicitly:
    int x = 42;
    char *s = "hello";
    float f = 3.14;

In Python, types are INFERRED at runtime.
But what's really happening under the hood?

Let's understand EVERYTHING.
"""

import sys
import struct


# =============================================================================
# DYNAMIC TYPING EXPLAINED
# =============================================================================

def understand_dynamic_typing():
    """
    Python uses DYNAMIC TYPING - types are determined at runtime.
    
    In C (STATIC TYPING):
        int x = 42;       // Compiler knows x is int FOREVER
        x = "hello";      // ERROR! Can't change type
        
    In Python (DYNAMIC TYPING):
        x = 42            # x refers to int object
        x = "hello"       # x now refers to str object - OK!
        
    WHY does this work?
        - In C, 'x' IS a memory location of a specific size
        - In Python, 'x' is a NAME that can point to ANY object
    """
    
    print("=" * 70)
    print("DYNAMIC TYPING EXPLAINED")
    print("=" * 70)
    
    print("""
In C:
    int x = 42;
    
    Memory:
    +----+----+----+----+
    | 42 (4 bytes)      |  <-- x IS this memory
    +----+----+----+----+
    
In Python:
    x = 42
    
    Memory:
                 +------------------+
    x ---------> | PyObject (int)   |
                 | - refcount: 1    |
                 | - type: int      |
                 | - value: 42      |
                 +------------------+
                 
    'x' is a reference/pointer to an object!
""")
    
    # Demonstrate type changes
    x = 42
    print(f"x = 42")
    print(f"  type(x) = {type(x)}")
    print(f"  id(x)   = {id(x)}")
    
    x = "hello"
    print(f"\nx = 'hello'")
    print(f"  type(x) = {type(x)}")
    print(f"  id(x)   = {id(x)}  <- Different object!")
    
    x = [1, 2, 3]
    print(f"\nx = [1, 2, 3]")
    print(f"  type(x) = {type(x)}")
    print(f"  id(x)   = {id(x)}  <- Different object again!")
    
    print("""
The name 'x' simply points to different objects.
The old objects get garbage collected when nothing references them.
""")


# =============================================================================
# INTEGERS IN DEPTH
# =============================================================================

def understand_integers():
    """
    Python integers are OBJECTS, not raw bytes.
    And they can be ARBITRARILY LARGE!
    
    In C:
        int:       4 bytes, -2^31 to 2^31-1
        long:      8 bytes, -2^63 to 2^63-1
        Overflow:  Wraps around silently!
        
    In Python:
        int:       Unlimited size!
        Overflow:  Never happens!
        
    HOW? Python uses an array of "digits" internally.
    """
    
    print("\n" + "=" * 70)
    print("INTEGERS - DEEP DIVE")
    print("=" * 70)
    
    print("""
In C:
    int x = 2147483647;  // Max 32-bit signed int
    x = x + 1;           // OVERFLOW! x becomes -2147483648
    
In Python:
    x = 2147483647
    x = x + 1            // Just becomes 2147483648 - no overflow!
""")
    
    # Demonstrate arbitrary precision
    print("Arbitrary precision integers:")
    
    small = 42
    big = 10 ** 100  # 10^100 - impossible in C!
    huge = 2 ** 1000  # 2^1000
    
    print(f"\nsmall = 42")
    print(f"  sys.getsizeof(small) = {sys.getsizeof(small)} bytes")
    
    print(f"\nbig = 10 ** 100")
    print(f"  Value: {str(big)[:50]}... ({len(str(big))} digits!)")
    print(f"  sys.getsizeof(big) = {sys.getsizeof(big)} bytes")
    
    print(f"\nhuge = 2 ** 1000")
    print(f"  Number of digits: {len(str(huge))}")
    print(f"  sys.getsizeof(huge) = {sys.getsizeof(huge)} bytes")
    
    # How integers work internally
    print("""
HOW IT WORKS:
    
Python's PyLongObject stores an array of "digits":
    
    typedef struct {
        PyObject_VAR_HEAD       // refcount, type, size
        digit ob_digit[1];      // Array of 30-bit "digits"
    } PyLongObject;
    
Small number (fits in one digit):
    ob_digit = [42]
    
Big number (needs multiple digits):
    ob_digit = [digit_0, digit_1, digit_2, ...]
    value = digit_0 + digit_1 * 2^30 + digit_2 * 2^60 + ...
    
This is like how you learned long multiplication in school,
but with base 2^30 instead of base 10!
""")
    
    # Integer representations
    print("\nInteger representations:")
    n = 255
    print(f"n = {n}")
    print(f"  Binary:  {bin(n)}")      # 0b11111111
    print(f"  Octal:   {oct(n)}")      # 0o377
    print(f"  Hex:     {hex(n)}")      # 0xff
    print(f"  From C:  int n = 0xFF;   // Same value!")
    
    # Bitwise operations (same as C!)
    print("\nBitwise operations (same as C!):")
    a, b = 0b1100, 0b1010
    print(f"a = 0b1100 (12), b = 0b1010 (10)")
    print(f"  a & b  = {bin(a & b):8} ({a & b})")   # AND
    print(f"  a | b  = {bin(a | b):8} ({a | b})")   # OR
    print(f"  a ^ b  = {bin(a ^ b):8} ({a ^ b}")   # XOR
    print(f"  ~a     = {~a}  (two's complement)")    # NOT
    print(f"  a << 2 = {bin(a << 2):8} ({a << 2})") # Left shift
    print(f"  a >> 2 = {bin(a >> 2):8} ({a >> 2})") # Right shift


# =============================================================================
# FLOATS IN DEPTH
# =============================================================================

def understand_floats():
    """
    Python floats are 64-bit IEEE 754 - SAME AS C's double!
    
    In C:
        float:  32 bits, ~7 decimal digits precision
        double: 64 bits, ~15 decimal digits precision
        
    In Python:
        float:  64 bits (C double), ~15 decimal digits
        
    Float representation (IEEE 754):
        [sign: 1 bit][exponent: 11 bits][mantissa: 52 bits]
    """
    
    print("\n" + "=" * 70)
    print("FLOATS - DEEP DIVE")
    print("=" * 70)
    
    print("""
Python float = C double = 64-bit IEEE 754

    Memory layout:
    +---+----------+--------------------+
    | S |  Exp(11) |   Mantissa (52)    |
    +---+----------+--------------------+
      1      11            52 bits
      
    Value = (-1)^S × 1.mantissa × 2^(exp - 1023)
""")
    
    # Show float internals
    f = 3.14
    print(f"f = {f}")
    print(f"  sys.getsizeof(f) = {sys.getsizeof(f)} bytes")
    print(f"  (Object overhead + 8 bytes for the double)")
    
    # Pack/unpack to see bytes
    packed = struct.pack('d', f)
    print(f"  Raw bytes: {packed.hex()}")
    print(f"  Binary: {bin(int.from_bytes(packed, 'little'))}")
    
    # Float precision issues (SAME AS C!)
    print("\nFloat precision issues (SAME AS C!):")
    print(f"  0.1 + 0.2 = {0.1 + 0.2}")
    print(f"  0.1 + 0.2 == 0.3: {0.1 + 0.2 == 0.3}")
    print(f"  (This happens in C too with doubles!)")
    
    print("""
WHY?
    0.1 in binary is infinite: 0.0001100110011001100110011...
    Can't store infinite digits in 52-bit mantissa!
    
    Same problem in C:
        double a = 0.1 + 0.2;
        printf("%.17f\\n", a);  // 0.30000000000000004
""")
    
    # Special float values
    print("\nSpecial float values:")
    inf = float('inf')
    neg_inf = float('-inf')
    nan = float('nan')
    
    print(f"  float('inf')  = {inf}")
    print(f"  float('-inf') = {neg_inf}")
    print(f"  float('nan')  = {nan}")
    print(f"  1.0 / 0.0 would raise ZeroDivisionError (not inf!)")
    
    # Compare with C
    print("""
In C:
    #include <math.h>
    double inf = INFINITY;
    double nan = NAN;
    isnan(nan);  // 1 (true)
    isinf(inf);  // 1 (true)
    
In Python:
    import math
    math.isnan(float('nan'))  # True
    math.isinf(float('inf'))  # True
""")


# =============================================================================
# STRINGS IN DEPTH
# =============================================================================

def understand_strings():
    """
    Strings in Python vs C are COMPLETELY different!
    
    In C:
        char *s = "hello";  // Pointer to null-terminated array
        s[0] = 'H';         // Might work, might segfault!
        strlen(s);          // Count until \\0
        
    In Python:
        s = "hello"         # Immutable Unicode object
        s[0] = 'H'          # ERROR! Strings are immutable
        len(s)              # Length is stored, O(1)
        
    Python strings are:
        - Immutable (cannot change)
        - Unicode by default (UTF-8 or other)
        - Objects with methods
    """
    
    print("\n" + "=" * 70)
    print("STRINGS - DEEP DIVE")
    print("=" * 70)
    
    print("""
In C:
    char s[] = "hello";
    
    Memory:
    +---+---+---+---+---+---+
    | h | e | l | l | o | \\0|  (null-terminated)
    +---+---+---+---+---+---+
    
In Python:
    s = "hello"
    
    Memory:
    +----------------------+
    | PyUnicodeObject      |
    | - refcount: 1        |
    | - type: str          |
    | - length: 5          |  (stored, not counted!)
    | - hash: (cached)     |
    | - kind: 1byte/2byte/4byte |
    | - data: "hello"      |
    +----------------------+
""")
    
    s = "hello"
    print(f"s = 'hello'")
    print(f"  type(s) = {type(s)}")
    print(f"  len(s) = {len(s)}  (O(1) - length stored in object)")
    print(f"  sys.getsizeof(s) = {sys.getsizeof(s)} bytes")
    
    # Immutability
    print("\nStrings are IMMUTABLE:")
    print("  s[0] = 'H'  # This would raise TypeError!")
    print("  To 'modify', you create a NEW string:")
    new_s = 'H' + s[1:]
    print(f"  new_s = 'H' + s[1:] = '{new_s}'")
    print(f"  id(s) = {id(s)}, id(new_s) = {id(new_s)}  (different objects!)")
    
    # Unicode
    print("\nUnicode support:")
    unicode_s = "Hello, 世界! 🐍"
    print(f"  s = 'Hello, 世界! 🐍'")
    print(f"  len(s) = {len(unicode_s)}  (characters, not bytes!)")
    print(f"  sys.getsizeof(s) = {sys.getsizeof(unicode_s)} bytes")
    
    # Encoding
    print("\nEncoding (str → bytes):")
    s = "hello"
    b = s.encode('utf-8')
    print(f"  s.encode('utf-8') = {b}  (type: {type(b)})")
    print(f"  Back to string: {b.decode('utf-8')}")
    
    # String methods
    print("\nUseful string methods:")
    s = "  Hello World  "
    print(f"  s = '{s}'")
    print(f"  s.strip()       = '{s.strip()}'")
    print(f"  s.lower()       = '{s.lower()}'")
    print(f"  s.upper()       = '{s.upper()}'")
    print(f"  s.split()       = {s.split()}")
    print(f"  s.replace('o','0') = '{s.replace('o','0')}'")
    
    # Compare with C
    print("""
Common operations comparison:

    C                           Python
    ─────────────────────────   ─────────────────────────
    strlen(s)                   len(s)
    strcmp(a, b)                a == b  or  a < b
    strcpy(dest, src)           dest = src  (references!)
    strcat(a, b)                a + b  (new string)
    s[i]                        s[i]  (but can't assign!)
    strchr(s, 'x')              s.find('x')  or  'x' in s
    sprintf(buf, "%d", n)       str(n)  or  f"{n}"
""")


# =============================================================================
# NONE TYPE
# =============================================================================

def understand_none():
    """
    None is Python's "null" - but it's an OBJECT!
    
    In C:
        NULL is 0 (a null pointer)
        void *p = NULL;  // p points to address 0
        
    In Python:
        None is a singleton OBJECT of type NoneType
        There's only ONE None object in the entire program!
    """
    
    print("\n" + "=" * 70)
    print("None - PYTHON'S NULL")
    print("=" * 70)
    
    print("""
In C:
    int *p = NULL;  // NULL is typically ((void*)0)
    if (p == NULL)  // Check for null pointer
    
In Python:
    x = None        // None is a singleton object
    if x is None    // Use 'is' to check for None
""")
    
    x = None
    print(f"x = None")
    print(f"  type(x) = {type(x)}")
    print(f"  id(x) = {id(x)}")
    print(f"  x is None: {x is None}")
    
    # None is a singleton
    y = None
    print(f"\ny = None")
    print(f"  id(y) = {id(y)}  (SAME as id(x)!)")
    print(f"  x is y: {x is y}  (There's only ONE None object!)")
    
    # Use 'is' not '=='
    print("""
Always use 'is' to check for None:
    
    if x is None:       # Correct!
        pass
    
    if x == None:       # Works, but bad practice
        pass
        
Why? Classes can define __eq__ to return weird things:
    
    class Weird:
        def __eq__(self, other):
            return True
    
    w = Weird()
    w == None  # True (but w is not None!)
    w is None  # False (correct!)
""")


# =============================================================================
# BOOLEANS
# =============================================================================

def understand_booleans():
    """
    Python booleans are interesting - True and False are INTEGERS!
    
    In C:
        No built-in bool until C99
        0 is false, non-zero is true
        #include <stdbool.h> gives true/false
        
    In Python:
        True and False are objects
        bool is a subclass of int!
        True == 1, False == 0
    """
    
    print("\n" + "=" * 70)
    print("BOOLEANS - DEEP DIVE")
    print("=" * 70)
    
    print(f"True is an integer:")
    print(f"  type(True) = {type(True)}")
    print(f"  isinstance(True, int) = {isinstance(True, int)}")
    print(f"  True == 1: {True == 1}")
    print(f"  True + True = {True + True}")  # 2!
    print(f"  True * 10 = {True * 10}")      # 10!
    
    print(f"\nFalse is an integer:")
    print(f"  False == 0: {False == 0}")
    print(f"  False + 1 = {False + 1}")
    
    # Truthy and Falsy
    print("\nTruthy and Falsy values:")
    print("""
FALSY values (evaluate to False in boolean context):
    - None
    - False
    - 0, 0.0, 0j (zero of any numeric type)
    - '', [], {}, set(), () (empty sequences)
    - Objects with __bool__() returning False
    - Objects with __len__() returning 0

TRUTHY values (everything else!):
    - True
    - Non-zero numbers
    - Non-empty sequences
    - Most objects
""")
    
    falsy_values = [None, False, 0, 0.0, '', [], {}, set(), ()]
    print("Testing falsy values:")
    for val in falsy_values:
        print(f"  bool({val!r:10}) = {bool(val)}")


# =============================================================================
# TYPE CONVERSIONS
# =============================================================================

def understand_type_conversion():
    """
    Type conversion in Python vs C.
    """
    
    print("\n" + "=" * 70)
    print("TYPE CONVERSION")
    print("=" * 70)
    
    print("""
In C:
    int x = (int)3.14;           // Explicit cast, truncates
    float f = x;                  // Implicit promotion
    char *s = "42";
    int n = atoi(s);             // String to int
    
In Python:
    x = int(3.14)                # Explicit conversion (truncates)
    f = float(x)                 # Explicit conversion
    n = int("42")                # String to int (much safer!)
""")
    
    print("Converting between types:\n")
    
    # int conversions
    print("int() conversions:")
    print(f"  int(3.14)    = {int(3.14)}     # Truncates toward zero")
    print(f"  int(-3.14)   = {int(-3.14)}    # Truncates toward zero")
    print(f"  int('42')    = {int('42')}     # Parse string")
    print(f"  int('2a', 16) = {int('2a', 16)}  # Parse hex")
    print(f"  int('101', 2) = {int('101', 2)}  # Parse binary")
    
    # float conversions
    print("\nfloat() conversions:")
    print(f"  float(42)    = {float(42)}")
    print(f"  float('3.14') = {float('3.14')}")
    
    # str conversions
    print("\nstr() conversions:")
    print(f"  str(42)      = '{str(42)}'")
    print(f"  str(3.14)    = '{str(3.14)}'")
    print(f"  str([1,2,3]) = '{str([1,2,3])}'")
    
    # Error handling
    print("\nError handling (unlike C's silent failures!):")
    print("""
In C:
    atoi("hello")    // Returns 0, no error!
    atoi("42hello")  // Returns 42, ignores rest!
    
In Python:
    int("hello")     // Raises ValueError!
    int("42hello")   // Raises ValueError!
    
Python is SAFER - it tells you about errors.
""")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_dynamic_typing()
    understand_integers()
    understand_floats()
    understand_strings()
    understand_none()
    understand_booleans()
    understand_type_conversion()
    
    print("\n" + "=" * 70)
    print("SUMMARY: C TYPES vs PYTHON TYPES")
    print("=" * 70)
    print("""
| Concept        | C                    | Python                    |
|----------------|----------------------|---------------------------|
| Type binding   | Static (compile)     | Dynamic (runtime)         |
| int size       | Fixed (4/8 bytes)    | Unlimited                 |
| int overflow   | Silent wraparound    | Never (grows as needed)   |
| float          | 32/64 bit            | 64 bit only               |
| string         | char[] with \\0       | Immutable object          |
| null           | NULL (0)             | None (object)             |
| bool           | 0/non-zero           | False/True (also ints!)   |
| type check     | Compile time         | Runtime (isinstance)      |
| conversion     | Casts, atoi, etc.    | int(), str(), float()     |

Key insight: In Python, types are ATTACHED TO OBJECTS, not to variables.
Variables are just names that reference objects!
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. What happens when you do this?
   a = 256
   b = 256
   print(a is b)  # ?
   
   a = 257
   b = 257
   print(a is b)  # ?
   
   Why the difference? (Hint: small integer caching)

2. Why does this happen?
   print(0.1 + 0.2 == 0.3)  # False!
   
   How would you compare floats properly?

3. Given a string s = "hello", how do you:
   - Get the first character?
   - Get the last character?
   - Reverse it?
   - Check if it contains "ell"?
   - Convert to uppercase?

4. What's the difference between:
   str1 = "hello"
   str2 = "hello"
   str1 == str2  # ?
   str1 is str2  # ?

5. What does sys.getsizeof() return for:
   - An empty list []
   - An empty string ""
   - The number 0
   - The number 10**100
   
   Why are Python objects so much larger than C types?

6. Implement a function that converts a string to an integer
   WITHOUT using int(), handling negative numbers and errors.
   (Like you might have done in C for atoi)
"""
