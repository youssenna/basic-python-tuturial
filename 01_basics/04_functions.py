"""
=============================================================================
LESSON 04: FUNCTIONS - DEEP UNDERSTANDING
=============================================================================

In C, functions are straightforward:
    int add(int a, int b) { return a + b; }
    
In Python, functions are FIRST-CLASS OBJECTS!
    - Functions can be assigned to variables
    - Functions can be passed as arguments
    - Functions can be returned from other functions
    - Functions can be defined inside other functions

This is similar to function pointers in C, but much more powerful!
"""

import dis
import sys
import inspect


# =============================================================================
# HOW PYTHON FUNCTIONS WORK INTERNALLY
# =============================================================================

def understand_functions_internally():
    """
    Python functions are OBJECTS! Let's look inside.
    
    When you write:
        def add(a, b):
            return a + b
            
    Python creates a PyFunctionObject with:
        - __name__: function name
        - __code__: compiled bytecode
        - __defaults__: default argument values
        - __globals__: reference to global namespace
        - __closure__: for closures (nested functions)
    """
    
    print("=" * 70)
    print("FUNCTIONS ARE OBJECTS")
    print("=" * 70)
    
    def add(a, b):
        """Add two numbers."""
        return a + b
    
    print("def add(a, b):")
    print('    """Add two numbers."""')
    print("    return a + b")
    print()
    
    print(f"add is an object!")
    print(f"  type(add)        = {type(add)}")
    print(f"  id(add)          = {id(add)}")
    print(f"  add.__name__     = '{add.__name__}'")
    print(f"  add.__doc__      = '{add.__doc__}'")
    print(f"  add.__module__   = '{add.__module__}'")
    
    print(f"\nFunction code object:")
    code = add.__code__
    print(f"  add.__code__             = {code}")
    print(f"  add.__code__.co_varnames = {code.co_varnames}")
    print(f"  add.__code__.co_argcount = {code.co_argcount}")
    
    print("\nBytecode:")
    dis.dis(add)
    
    print("""
In C terms, a Python function is like:

    struct PyFunctionObject {
        PyObject *func_name;      // "add"
        PyObject *func_code;      // Compiled bytecode
        PyObject *func_globals;   // Global namespace dict
        PyObject *func_defaults;  // Default arg values
        PyObject *func_closure;   // Closure variables
        PyObject *func_doc;       // Docstring
    };
    
This is why functions can be:
    - Assigned to variables
    - Passed as arguments  
    - Stored in data structures
""")


# =============================================================================
# FUNCTION ARGUMENTS
# =============================================================================

def understand_arguments():
    """
    Python has flexible argument handling.
    
    In C:
        - Fixed arguments: int func(int a, int b)
        - Variadic: int printf(const char *fmt, ...)
        
    In Python:
        - Positional arguments
        - Keyword arguments
        - Default values
        - *args (like va_list)
        - **kwargs (no C equivalent!)
    """
    
    print("\n" + "=" * 70)
    print("FUNCTION ARGUMENTS")
    print("=" * 70)
    
    print("""
C function arguments:
    int add(int a, int b) {
        return a + b;
    }
    add(1, 2);  // Must pass exactly 2 args, in order
    
Python has much more flexibility!
""")
    
    # Positional arguments
    print("1. POSITIONAL ARGUMENTS (like C):")
    
    def greet(name, greeting):
        return f"{greeting}, {name}!"
    
    print(f"   def greet(name, greeting): ...")
    print(f"   greet('Alice', 'Hello') = {greet('Alice', 'Hello')}")
    
    # Keyword arguments
    print("\n2. KEYWORD ARGUMENTS (call by name):")
    print(f"   greet(greeting='Hi', name='Bob') = {greet(greeting='Hi', name='Bob')}")
    print("   (Order doesn't matter when using keywords!)")
    
    # Default values
    print("\n3. DEFAULT VALUES:")
    
    def greet2(name, greeting="Hello"):
        return f"{greeting}, {name}!"
    
    print(f"   def greet2(name, greeting='Hello'): ...")
    print(f"   greet2('Charlie') = {greet2('Charlie')}")
    print(f"   greet2('Charlie', 'Hi') = {greet2('Charlie', 'Hi')}")
    
    # WARNING about mutable defaults!
    print("\n   ⚠️  WARNING: Mutable default arguments are DANGEROUS!")
    print("""
    # BAD:
    def append_to(item, lst=[]):  # Default list is SHARED!
        lst.append(item)
        return lst
    
    append_to(1)  # Returns [1]
    append_to(2)  # Returns [1, 2] - NOT [2]!
    
    # GOOD:
    def append_to(item, lst=None):
        if lst is None:
            lst = []
        lst.append(item)
        return lst
""")


def understand_args_kwargs():
    """
    *args and **kwargs - variable arguments.
    
    In C:
        void func(int fixed, ...) {
            va_list args;
            va_start(args, fixed);
            // va_arg(args, type) for each arg
            va_end(args);
        }
        
    In Python:
        def func(*args, **kwargs):
            # args is a tuple of positional args
            # kwargs is a dict of keyword args
    """
    
    print("\n" + "=" * 70)
    print("*args AND **kwargs")
    print("=" * 70)
    
    print("""
*args - collects extra POSITIONAL arguments into a tuple
**kwargs - collects extra KEYWORD arguments into a dict

Compare to C's variadic functions:
    
    // C:
    int sum(int count, ...) {
        va_list args;
        va_start(args, count);
        int total = 0;
        for (int i = 0; i < count; i++)
            total += va_arg(args, int);
        va_end(args);
        return total;
    }
    sum(3, 10, 20, 30);  // Must pass count!
    
    # Python:
    def sum(*args):
        return sum(args)
    sum(10, 20, 30)  # No count needed!
""")
    
    # *args example
    def print_all(*args):
        print(f"  args = {args}")
        print(f"  type(args) = {type(args)}")
        for i, arg in enumerate(args):
            print(f"  args[{i}] = {arg}")
    
    print("*args example:")
    print("  def print_all(*args): ...")
    print("  print_all(1, 'hello', [1,2,3]):")
    print_all(1, 'hello', [1,2,3])
    
    # **kwargs example
    def print_kwargs(**kwargs):
        print(f"  kwargs = {kwargs}")
        print(f"  type(kwargs) = {type(kwargs)}")
        for key, value in kwargs.items():
            print(f"  kwargs['{key}'] = {value}")
    
    print("\n**kwargs example:")
    print("  def print_kwargs(**kwargs): ...")
    print("  print_kwargs(name='Alice', age=25, city='Paris'):")
    print_kwargs(name='Alice', age=25, city='Paris')
    
    # Combined
    print("\nCombined example:")
    
    def universal(*args, **kwargs):
        print(f"  args = {args}")
        print(f"  kwargs = {kwargs}")
    
    print("  def universal(*args, **kwargs): ...")
    print("  universal(1, 2, 3, x=10, y=20):")
    universal(1, 2, 3, x=10, y=20)
    
    # Unpacking
    print("\nUNPACKING with * and **:")
    print("""
You can UNPACK sequences and dicts when calling functions:

    def func(a, b, c):
        return a + b + c
    
    args = [1, 2, 3]
    func(*args)       # Same as func(1, 2, 3)
    
    kwargs = {'a': 1, 'b': 2, 'c': 3}
    func(**kwargs)    # Same as func(a=1, b=2, c=3)
""")


# =============================================================================
# FIRST-CLASS FUNCTIONS
# =============================================================================

def understand_first_class():
    """
    Functions are FIRST-CLASS CITIZENS in Python.
    
    This is like function pointers in C, but much easier:
    
    In C:
        int (*func_ptr)(int, int) = add;
        result = func_ptr(1, 2);
        
    In Python:
        func = add
        result = func(1, 2)
    """
    
    print("\n" + "=" * 70)
    print("FIRST-CLASS FUNCTIONS")
    print("=" * 70)
    
    print("""
In C, you can use function pointers:
    
    int add(int a, int b) { return a + b; }
    int sub(int a, int b) { return a - b; }
    
    int (*operation)(int, int);
    operation = add;
    operation(5, 3);  // Returns 8
    operation = sub;
    operation(5, 3);  // Returns 2
    
In Python, functions ARE objects - no special syntax needed!
""")
    
    def add(a, b):
        return a + b
    
    def sub(a, b):
        return a - b
    
    # Functions as variables
    print("1. ASSIGN to variables:")
    operation = add
    print(f"   operation = add")
    print(f"   operation(5, 3) = {operation(5, 3)}")
    operation = sub
    print(f"   operation = sub")
    print(f"   operation(5, 3) = {operation(5, 3)}")
    
    # Functions in data structures
    print("\n2. STORE in data structures:")
    operations = {
        '+': add,
        '-': sub,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b,
    }
    print(f"   operations = {{'+': add, '-': sub, '*': lambda, ...}}")
    print(f"   operations['+'](10, 5) = {operations['+'](10, 5)}")
    print(f"   operations['*'](10, 5) = {operations['*'](10, 5)}")
    
    # Functions as arguments
    print("\n3. PASS as arguments:")
    
    def apply_operation(func, a, b):
        return func(a, b)
    
    print(f"   def apply_operation(func, a, b): return func(a, b)")
    print(f"   apply_operation(add, 10, 5) = {apply_operation(add, 10, 5)}")
    
    # Functions returning functions
    print("\n4. RETURN from functions:")
    
    def make_multiplier(n):
        def multiply(x):
            return x * n
        return multiply
    
    print(f"   def make_multiplier(n):")
    print(f"       def multiply(x): return x * n")
    print(f"       return multiply")
    
    double = make_multiplier(2)
    triple = make_multiplier(3)
    print(f"   double = make_multiplier(2)")
    print(f"   triple = make_multiplier(3)")
    print(f"   double(5) = {double(5)}")
    print(f"   triple(5) = {triple(5)}")


# =============================================================================
# LAMBDA FUNCTIONS
# =============================================================================

def understand_lambda():
    """
    Lambda = anonymous function (single expression).
    
    In C, no direct equivalent. Closest is:
        - Function pointer to a regular function
        - Or blocks (Apple's extension)
        
    In Python:
        lambda x, y: x + y
    """
    
    print("\n" + "=" * 70)
    print("LAMBDA FUNCTIONS")
    print("=" * 70)
    
    print("""
Lambda creates a small anonymous function:

    lambda arguments: expression
    
    # This:
    add = lambda x, y: x + y
    
    # Is equivalent to:
    def add(x, y):
        return x + y

Lambdas are limited to a SINGLE EXPRESSION (no statements!).
""")
    
    # Basic lambda
    add = lambda x, y: x + y
    print(f"Basic lambda:")
    print(f"  add = lambda x, y: x + y")
    print(f"  add(3, 4) = {add(3, 4)}")
    
    # Common use: sorting
    print("\nCommon use - custom sorting:")
    
    students = [
        ('Alice', 85),
        ('Bob', 92),
        ('Charlie', 78),
    ]
    
    print(f"  students = {students}")
    
    # Sort by score
    by_score = sorted(students, key=lambda s: s[1])
    print(f"  sorted by score: {by_score}")
    
    # Sort by name
    by_name = sorted(students, key=lambda s: s[0])
    print(f"  sorted by name: {by_name}")
    
    # Common use: map and filter
    print("\nCommon use - map and filter:")
    
    numbers = [1, 2, 3, 4, 5]
    print(f"  numbers = {numbers}")
    
    doubled = list(map(lambda x: x * 2, numbers))
    print(f"  map(lambda x: x * 2, numbers) = {doubled}")
    
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"  filter(lambda x: x % 2 == 0, numbers) = {evens}")
    
    print("""
Note: List comprehensions are often clearer than map/filter:
    
    doubled = [x * 2 for x in numbers]         # vs map
    evens = [x for x in numbers if x % 2 == 0] # vs filter
""")


# =============================================================================
# CLOSURES
# =============================================================================

def understand_closures():
    """
    Closures: functions that "remember" their enclosing scope.
    
    This is possible because Python functions store a reference
    to their enclosing namespace (__closure__).
    """
    
    print("\n" + "=" * 70)
    print("CLOSURES")
    print("=" * 70)
    
    print("""
A CLOSURE is a function that remembers values from its enclosing scope,
even after that scope has finished executing.

    def make_counter():
        count = 0  # This is in the enclosing scope
        
        def counter():
            nonlocal count  # Access enclosing scope variable
            count += 1
            return count
        
        return counter  # Return the inner function
    
    c = make_counter()
    c()  # 1
    c()  # 2
    c()  # 3
    
The inner function "closes over" the variable 'count'.
""")
    
    def make_counter():
        count = 0
        
        def counter():
            nonlocal count  # Modify the enclosing variable
            count += 1
            return count
        
        return counter
    
    c1 = make_counter()
    c2 = make_counter()  # Separate counter!
    
    print("Demo:")
    print(f"  c1 = make_counter()")
    print(f"  c2 = make_counter()")
    print(f"  c1() = {c1()}")  # 1
    print(f"  c1() = {c1()}")  # 2
    print(f"  c2() = {c2()}")  # 1 (separate count!)
    print(f"  c1() = {c1()}")  # 3
    
    # Look at the closure
    print(f"\nInspecting the closure:")
    print(f"  c1.__closure__ = {c1.__closure__}")
    print(f"  c1.__closure__[0].cell_contents = {c1.__closure__[0].cell_contents}")
    
    print("""
HOW IT WORKS:
    When the inner function is created, Python stores references
    to the variables it uses from the enclosing scope in __closure__.
    
    These are "cell" objects that contain the actual values.
    Even after make_counter() returns, the cell still exists!
    
Compare to C:
    C doesn't have closures natively. You'd need to:
    - Pass a struct containing the "captured" variables
    - Or use a library like libffi or Blocks (Apple extension)
""")


# =============================================================================
# SCOPE AND NAMESPACES
# =============================================================================

def understand_scope():
    """
    Python has a specific scope resolution order: LEGB
    
    Local -> Enclosing -> Global -> Built-in
    
    In C:
        - Local (within function)
        - Global (file or extern)
        - No "enclosing" scope (no nested functions)
    """
    
    print("\n" + "=" * 70)
    print("SCOPE AND NAMESPACES (LEGB Rule)")
    print("=" * 70)
    
    print("""
Python searches for names in this order:

    L - Local:      Inside the current function
    E - Enclosing:  Inside enclosing functions (for nested functions)
    G - Global:     At the module level
    B - Built-in:   Python's built-in names (print, len, etc.)

This is called the LEGB rule.
""")
    
    global_var = "I'm global"
    
    def outer():
        enclosing_var = "I'm enclosing"
        
        def inner():
            local_var = "I'm local"
            print(f"    local_var = '{local_var}'")
            print(f"    enclosing_var = '{enclosing_var}'")
            print(f"    global_var = '{global_var}'")
            print(f"    len = {len}")  # Built-in!
        
        inner()
    
    print("Example:")
    outer()
    
    # global and nonlocal keywords
    print("\n'global' and 'nonlocal' keywords:")
    print("""
To MODIFY a variable from an outer scope, you need a keyword:

    global_var = 0
    
    def modify_global():
        global global_var  # Declare we want the global one
        global_var = 10    # Now we can modify it
    
    def outer():
        count = 0
        
        def inner():
            nonlocal count  # Declare we want the enclosing one
            count += 1      # Now we can modify it
        
        inner()

Without these keywords, assignment creates a NEW local variable!
""")


# =============================================================================
# DECORATORS PREVIEW
# =============================================================================

def understand_decorators_intro():
    """
    Decorators are functions that wrap other functions.
    This is a preview - we'll cover them in depth later!
    """
    
    print("\n" + "=" * 70)
    print("DECORATORS (Preview)")
    print("=" * 70)
    
    print("""
A decorator is a function that takes a function and returns a modified function.

    def my_decorator(func):
        def wrapper(*args, **kwargs):
            print("Before function call")
            result = func(*args, **kwargs)
            print("After function call")
            return result
        return wrapper
    
    @my_decorator
    def say_hello():
        print("Hello!")
    
    # @my_decorator is syntactic sugar for:
    # say_hello = my_decorator(say_hello)
""")
    
    def my_decorator(func):
        def wrapper(*args, **kwargs):
            print("  [Before]")
            result = func(*args, **kwargs)
            print("  [After]")
            return result
        return wrapper
    
    @my_decorator
    def say_hello(name):
        print(f"  Hello, {name}!")
    
    print("Demo:")
    print("  @my_decorator")
    print("  def say_hello(name): print(f'Hello, {name}!')")
    print("\n  say_hello('Alice'):")
    say_hello('Alice')


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_functions_internally()
    understand_arguments()
    understand_args_kwargs()
    understand_first_class()
    understand_lambda()
    understand_closures()
    understand_scope()
    understand_decorators_intro()
    
    print("\n" + "=" * 70)
    print("SUMMARY: FUNCTIONS C vs PYTHON")
    print("=" * 70)
    print("""
    C                           Python
    ─────────────────────────────────────────────────────────
    Fixed arguments             Flexible (*args, **kwargs)
    Function pointers           Functions ARE objects
    No default args (kinda)     Default arguments
    No keyword args             Keyword arguments
    No nested functions         Nested functions + closures
    No anonymous functions      Lambda expressions
    Preprocessor macros         Decorators
    
Key insight: In Python, functions are OBJECTS with attributes!
They can be passed around, stored, and inspected just like any data.

This enables powerful patterns:
    - Higher-order functions (map, filter, sorted)
    - Callbacks and event handlers
    - Decorators (modify function behavior)
    - Closures (functions with "memory")
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Write a function that accepts any number of arguments and returns
   their sum, product, and average as a tuple.

2. Implement a simple memoization decorator:
   @memoize
   def fib(n):
       if n < 2: return n
       return fib(n-1) + fib(n-2)
   
   The decorator should cache results to avoid recalculating.

3. Create a "function factory" that generates math operations:
   add = make_operation('+')
   add(3, 4)  # Returns 7
   
   mul = make_operation('*')
   mul(3, 4)  # Returns 12

4. Write a function that takes another function and returns
   a version of it that prints its arguments and return value.

5. Use closures to create a "bank account" that supports
   deposit(), withdraw(), and balance() operations.

6. Investigate the __code__ attribute of a function.
   What information does it contain?
"""
