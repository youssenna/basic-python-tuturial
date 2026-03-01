"""
=============================================================================
LESSON 03: CONTROL FLOW - HOW IT WORKS INTERNALLY
=============================================================================

In C, you have:
    if, else, switch
    for, while, do-while
    break, continue, goto
    
In Python, you have:
    if, elif, else
    for, while (no do-while!)
    break, continue (no goto!)
    match (Python 3.10+ - like switch)
    
But HOW does Python execute these? Let's understand!
"""

import dis


# =============================================================================
# IF STATEMENTS - HOW THEY COMPILE TO BYTECODE
# =============================================================================

def understand_if_statements():
    """
    If statements in Python compile to bytecode jumps.
    
    In C (assembly):
        cmp eax, 0
        je else_branch
        ; then code
        jmp end_if
        else_branch:
        ; else code
        end_if:
        
    In Python (bytecode):
        LOAD_NAME x
        POP_JUMP_IF_FALSE else_label
        ; then code
        JUMP_FORWARD end_label
        else_label:
        ; else code
        end_label:
    """
    
    print("=" * 70)
    print("IF STATEMENTS - BYTECODE ANALYSIS")
    print("=" * 70)
    
    print("""
Python 'if' compiles to bytecode jumps, similar to assembly!

Let's see the bytecode for:

    def check(x):
        if x > 0:
            return "positive"
        else:
            return "non-positive"
""")
    
    def check(x):
        if x > 0:
            return "positive"
        else:
            return "non-positive"
    
    print("Bytecode:")
    dis.dis(check)
    
    print("""
Explanation:
    LOAD_FAST x         - Push x onto stack
    LOAD_CONST 0        - Push 0 onto stack
    COMPARE_OP >        - Compare, push True/False
    POP_JUMP_IF_FALSE   - Jump if False (to else branch)
    LOAD_CONST 'positive' - If True, load result
    RETURN_VALUE        - Return it
    
This is exactly like assembly conditional jumps!
""")
    
    # Basic syntax
    print("\n" + "-" * 50)
    print("Basic if syntax:")
    print("""
C:                              Python:
if (x > 0) {                    if x > 0:
    printf("positive");             print("positive")
} else if (x < 0) {             elif x < 0:
    printf("negative");             print("negative")
} else {                        else:
    printf("zero");                 print("zero")
}                               # No braces! Indentation matters!
""")


def understand_truthiness():
    """
    In Python, ANY object can be tested for truthiness.
    
    In C:
        if (0)      -> false
        if (1)      -> true
        if (ptr)    -> true if not NULL
        
    In Python:
        if 0:       -> False
        if 1:       -> True
        if []:      -> False (empty is falsy!)
        if [1,2]:   -> True (non-empty is truthy!)
    """
    
    print("\n" + "=" * 70)
    print("TRUTHINESS - WHAT'S TRUE AND FALSE?")
    print("=" * 70)
    
    print("""
Every object has a boolean value!

Python calls these methods to determine truthiness:
    1. __bool__() if defined -> returns True/False
    2. __len__() if defined -> returns 0 (False) or non-zero (True)
    3. Otherwise -> True
    
HOW IT WORKS INTERNALLY:

    // In CPython's C code:
    int PyObject_IsTrue(PyObject *v) {
        if (v == Py_True)
            return 1;
        if (v == Py_False)
            return 0;
        if (v == Py_None)
            return 0;
        // ... check __bool__, __len__, etc.
    }
""")
    
    # Test values
    print("Testing truthiness:")
    
    values = [
        True, False,
        1, 0, -1, 42,
        1.0, 0.0,
        "hello", "",
        [1, 2], [],
        {"a": 1}, {},
        {1, 2}, set(),
        None,
    ]
    
    for val in values:
        result = bool(val)
        print(f"  bool({val!r:15}) = {result}")
    
    print("""
Rules:
    False: None, False, 0 (any numeric), empty sequences/collections
    True: Everything else!
    
This is why you can write:
    if my_list:          # Instead of: if len(my_list) > 0:
        process(my_list)
    
    if name:             # Instead of: if name != "":
        greet(name)
""")


# =============================================================================
# FOR LOOPS - THE ITERATOR PROTOCOL
# =============================================================================

def understand_for_loops():
    """
    Python's 'for' is completely different from C's 'for'!
    
    In C:
        for (int i = 0; i < n; i++) {
            // i is just a number you increment
        }
        
    In Python:
        for item in iterable:
            // item comes from an ITERATOR
            
    Python's for uses the ITERATOR PROTOCOL:
        1. Call iter(iterable) to get an iterator
        2. Call next(iterator) to get each item
        3. Stop when StopIteration is raised
    """
    
    print("\n" + "=" * 70)
    print("FOR LOOPS - THE ITERATOR PROTOCOL")
    print("=" * 70)
    
    print("""
C's for loop:
    for (int i = 0; i < 5; i++) {
        printf("%d\\n", i);
    }
    
Python's for loop:
    for i in range(5):
        print(i)
        
These look similar but work COMPLETELY differently!
""")
    
    print("\nWhat Python's for loop REALLY does:")
    print("""
    for item in iterable:
        process(item)
    
    # Is equivalent to:
    
    iterator = iter(iterable)    # Get iterator object
    while True:
        try:
            item = next(iterator)  # Get next item
            process(item)
        except StopIteration:      # No more items
            break
""")
    
    # Demonstrate manually
    print("Manual iteration:")
    lst = [10, 20, 30]
    print(f"  lst = {lst}")
    
    iterator = iter(lst)
    print(f"  iterator = iter(lst)")
    print(f"  type(iterator) = {type(iterator)}")
    
    print(f"  next(iterator) = {next(iterator)}")
    print(f"  next(iterator) = {next(iterator)}")
    print(f"  next(iterator) = {next(iterator)}")
    print(f"  next(iterator) -> raises StopIteration!")
    
    # Range is not a list!
    print("\n" + "-" * 50)
    print("range() is NOT a list - it's a lazy sequence!")
    print("""
In Python 2:
    range(1000000)  # Creates a list of 1 million integers!
    
In Python 3:
    range(1000000)  # Creates a range OBJECT (no memory used!)
    
range() generates numbers ON DEMAND.
This is called LAZY EVALUATION.
""")
    
    import sys
    print(f"  sys.getsizeof(range(10))      = {sys.getsizeof(range(10))} bytes")
    print(f"  sys.getsizeof(range(1000000)) = {sys.getsizeof(range(1000000))} bytes")
    print(f"  (Same size! Range is just start, stop, step)")
    
    # enumerate and zip
    print("\n" + "-" * 50)
    print("Useful iteration tools:")
    print("""
enumerate() - get index AND value:

    C:                              Python:
    for (int i = 0; i < n; i++)     for i, val in enumerate(lst):
        printf("%d: %d", i, arr[i])     print(f"{i}: {val}")
""")
    
    print("enumerate example:")
    for i, fruit in enumerate(['apple', 'banana', 'cherry']):
        print(f"  {i}: {fruit}")
    
    print("""
zip() - iterate multiple sequences together:

    C:                              Python:
    for (int i = 0; i < n; i++)     for a, b in zip(list1, list2):
        printf("%d %d", a[i], b[i])     print(a, b)
""")
    
    print("zip example:")
    names = ['Alice', 'Bob', 'Charlie']
    ages = [25, 30, 35]
    for name, age in zip(names, ages):
        print(f"  {name} is {age}")


# =============================================================================
# WHILE LOOPS
# =============================================================================

def understand_while_loops():
    """
    While loops work similarly to C, but with Python's truthiness rules.
    """
    
    print("\n" + "=" * 70)
    print("WHILE LOOPS")
    print("=" * 70)
    
    print("""
C:                              Python:
while (condition) {             while condition:
    // body                         # body
}                               # (indentation ends loop)

do {                            # No do-while in Python!
    // body                     # Use while True + break:
} while (condition);            while True:
                                    # body
                                    if not condition:
                                        break
""")
    
    # While loop with else (Python-specific!)
    print("Python-specific: while...else!")
    print("""
The else block runs if the loop completes WITHOUT break:

    while condition:
        if found:
            break
    else:
        # Runs only if loop didn't break!
        print("Not found")
        
This is useful for search patterns:
""")
    
    def find_in_list(lst, target):
        i = 0
        while i < len(lst):
            if lst[i] == target:
                print(f"    Found {target} at index {i}")
                break
            i += 1
        else:
            print(f"    {target} not found!")
    
    print("  Looking for 3 in [1, 2, 3, 4, 5]:")
    find_in_list([1, 2, 3, 4, 5], 3)
    print("  Looking for 9 in [1, 2, 3, 4, 5]:")
    find_in_list([1, 2, 3, 4, 5], 9)


# =============================================================================
# BREAK, CONTINUE, PASS
# =============================================================================

def understand_break_continue():
    """
    break and continue work like in C.
    pass is Python-specific (do nothing).
    """
    
    print("\n" + "=" * 70)
    print("BREAK, CONTINUE, PASS")
    print("=" * 70)
    
    print("""
break    - Exit the loop immediately (same as C)
continue - Skip to next iteration (same as C)
pass     - Do nothing (placeholder - no C equivalent)
""")
    
    print("break example:")
    for i in range(10):
        if i == 5:
            print(f"  Breaking at i={i}")
            break
        print(f"  i={i}")
    
    print("\ncontinue example:")
    for i in range(5):
        if i == 2:
            print(f"  Skipping i={i}")
            continue
        print(f"  i={i}")
    
    print("\npass example:")
    print("""
    # pass is used when you need a statement but have nothing to do:
    
    class MyEmptyClass:
        pass  # Define class with no methods yet
    
    def placeholder_function():
        pass  # Will implement later
    
    if condition:
        pass  # Do nothing in this branch
    else:
        do_something()
""")


# =============================================================================
# MATCH STATEMENT (Python 3.10+)
# =============================================================================

def understand_match():
    """
    Python 3.10 added 'match' - like C's switch but more powerful!
    
    In C:
        switch (x) {
            case 1: ... break;
            case 2: ... break;
            default: ...
        }
        
    In Python 3.10+:
        match x:
            case 1: ...
            case 2: ...
            case _: ...  # default
    """
    
    print("\n" + "=" * 70)
    print("MATCH STATEMENT (Python 3.10+)")
    print("=" * 70)
    
    print("""
C switch:                       Python match:
switch (x) {                    match x:
    case 1:                         case 1:
        printf("one");                  print("one")
        break;                      case 2:
    case 2:                             print("two")
        printf("two");              case _:  # default
        break;                          print("other")
    default:
        printf("other");
}

Python's match is MORE powerful - it can:
    - Match patterns (not just values)
    - Destructure sequences and objects
    - Use guards (if conditions)
""")
    
    # Basic match
    def describe(x):
        match x:
            case 0:
                return "zero"
            case 1:
                return "one"
            case _:
                return "something else"
    
    print("Basic match:")
    print(f"  describe(0) = {describe(0)}")
    print(f"  describe(1) = {describe(1)}")
    print(f"  describe(42) = {describe(42)}")
    
    # Pattern matching
    print("\nPattern matching (destructuring):")
    
    def analyze_point(point):
        match point:
            case (0, 0):
                return "origin"
            case (x, 0):
                return f"on x-axis at x={x}"
            case (0, y):
                return f"on y-axis at y={y}"
            case (x, y):
                return f"point at ({x}, {y})"
            case _:
                return "not a point"
    
    print(f"  analyze_point((0, 0)) = {analyze_point((0, 0))}")
    print(f"  analyze_point((5, 0)) = {analyze_point((5, 0))}")
    print(f"  analyze_point((0, 3)) = {analyze_point((0, 3))}")
    print(f"  analyze_point((2, 3)) = {analyze_point((2, 3))}")
    
    print("""
This is MUCH more powerful than C's switch!
You can destructure tuples, lists, objects, and more.
""")


# =============================================================================
# TERNARY OPERATOR
# =============================================================================

def understand_ternary():
    """
    Python has a ternary operator, but with different syntax than C.
    """
    
    print("\n" + "=" * 70)
    print("TERNARY OPERATOR")
    print("=" * 70)
    
    print("""
C ternary:
    result = condition ? value_if_true : value_if_false;
    
Python ternary:
    result = value_if_true if condition else value_if_false
    
Example:
    C:      max = (a > b) ? a : b;
    Python: max = a if a > b else b
""")
    
    a, b = 10, 20
    maximum = a if a > b else b
    print(f"  a = {a}, b = {b}")
    print(f"  max = a if a > b else b")
    print(f"  max = {maximum}")
    
    # Nested ternary (use sparingly!)
    print("\nNested ternary (use sparingly!):")
    x = 0
    result = "positive" if x > 0 else ("negative" if x < 0 else "zero")
    print(f"  x = {x}")
    print(f"  'positive' if x > 0 else ('negative' if x < 0 else 'zero')")
    print(f"  result = '{result}'")


# =============================================================================
# SHORT-CIRCUIT EVALUATION
# =============================================================================

def understand_short_circuit():
    """
    Python uses short-circuit evaluation, just like C.
    But with a twist - 'and' and 'or' return VALUES, not True/False!
    """
    
    print("\n" + "=" * 70)
    print("SHORT-CIRCUIT EVALUATION")
    print("=" * 70)
    
    print("""
C short-circuit:
    if (ptr != NULL && ptr->value > 0)  // Safe! Second part not evaluated if NULL
    
Python short-circuit:
    if ptr is not None and ptr.value > 0:  # Same! Second part skipped if None
    
BUT Python's 'and' and 'or' return the ACTUAL VALUE, not True/False!
""")
    
    print("'and' returns:")
    print("  - First falsy value, OR")
    print("  - Last value if all truthy")
    
    print(f"\n  0 and 'hello'     = {0 and 'hello'}  (0 is falsy, returned)")
    print(f"  'hi' and 'hello'  = {'hi' and 'hello'}  (all truthy, last returned)")
    print(f"  '' and 'hello'    = {repr('' and 'hello')}  ('' is falsy, returned)")
    
    print("\n'or' returns:")
    print("  - First truthy value, OR")
    print("  - Last value if all falsy")
    
    print(f"\n  0 or 'hello'      = {0 or 'hello'}  (0 falsy, try next)")
    print(f"  'hi' or 'hello'   = {'hi' or 'hello'}  ('hi' truthy, returned)")
    print(f"  '' or 'hello'     = {repr('' or 'hello')}  ('' falsy, try next)")
    print(f"  0 or '' or None   = {repr(0 or '' or None)}  (all falsy, last returned)")
    
    print("""
Common pattern - default values:
    name = input_name or "Unknown"
    # If input_name is empty/None, use "Unknown"
""")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_if_statements()
    understand_truthiness()
    understand_for_loops()
    understand_while_loops()
    understand_break_continue()
    understand_match()
    understand_ternary()
    understand_short_circuit()
    
    print("\n" + "=" * 70)
    print("SUMMARY: C vs PYTHON CONTROL FLOW")
    print("=" * 70)
    print("""
    C                       Python                  Notes
    ─────────────────────────────────────────────────────────────
    if/else                 if/elif/else            No parentheses needed
    switch/case             match/case              Python 3.10+, more powerful
    for (i=0;i<n;i++)      for i in range(n)       Iterator-based
    while                   while                   Similar
    do-while                (none)                  Use while True + break
    break/continue          break/continue          Same
    goto                    (none)                  Not in Python!
    cond ? a : b            a if cond else b        Different syntax
    &&, ||, !               and, or, not            Keywords, not symbols
    
Key differences:
    1. No braces - indentation defines blocks!
    2. for loops use iterators, not index variables
    3. 'and'/'or' return values, not just True/False
    4. Every object has a boolean value (truthy/falsy)
    5. else can follow for/while (runs if no break)
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Write a function that uses the iterator protocol manually
   (using iter() and next()) to iterate through a list.

2. Implement FizzBuzz using:
   a) A for loop
   b) A list comprehension
   c) The match statement (Python 3.10+)

3. Use the while...else pattern to search for a value in a list.
   Print whether it was found or not.

4. What does this expression return? Trace through step by step:
   0 or "" or [] or "found" or None
   
5. Rewrite this C code in Pythonic style:
   
   int sum = 0;
   for (int i = 0; i < n; i++) {
       if (arr[i] % 2 == 0) {
           sum += arr[i];
       }
   }
   
   (Use sum(), filter/comprehension)

6. Look at the bytecode (using dis.dis()) for a simple if-else
   statement and explain each instruction.
"""
