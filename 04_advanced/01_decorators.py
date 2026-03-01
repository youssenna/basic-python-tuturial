"""
=============================================================================
LESSON 01: DECORATORS - DEEP DIVE
=============================================================================

Decorators are one of Python's most powerful features.
They let you modify functions without changing their code.

In C, you might achieve similar effects with:
    - Function pointers
    - Wrapper functions
    - Macros

In Python, decorators are clean and elegant:
    @logged
    def my_function():
        pass

This is equivalent to:
    def my_function():
        pass
    my_function = logged(my_function)

=============================================================================
"""

import time
import functools


# =============================================================================
# FUNCTIONS ARE OBJECTS
# =============================================================================

def understand_functions_as_objects():
    """
    In Python, functions are first-class objects.
    You can pass them around, store them, return them.
    
    In C, you'd use function pointers:
        void (*func_ptr)(int) = &my_function;
        func_ptr(42);  // Call through pointer
    """
    
    print("=" * 70)
    print("FUNCTIONS ARE OBJECTS")
    print("=" * 70)
    
    def greet(name):
        """A simple function."""
        return f"Hello, {name}!"
    
    print(f"""
Functions are objects:
    greet is a function object at {id(greet)}
    type(greet) = {type(greet)}
    
Functions have attributes:
    greet.__name__ = {greet.__name__!r}
    greet.__doc__ = {greet.__doc__!r}
    greet.__code__ = {greet.__code__}
    
Functions can be:
""")
    
    # Assigned to variables
    say_hello = greet
    print(f"  Assigned: say_hello = greet")
    print(f"    say_hello('World') = {say_hello('World')!r}")
    
    # Stored in data structures
    funcs = [greet, len, print]
    print(f"  Stored: funcs = [greet, len, print]")
    
    # Passed as arguments
    def apply(func, arg):
        return func(arg)
    
    result = apply(greet, "Python")
    print(f"  Passed: apply(greet, 'Python') = {result!r}")
    
    # Returned from functions
    def get_greeter():
        def inner_greet(name):
            return f"Hi, {name}!"
        return inner_greet
    
    greeter = get_greeter()
    print(f"  Returned: greeter('Alice') = {greeter('Alice')!r}")


# =============================================================================
# CLOSURES
# =============================================================================

def understand_closures():
    """
    A closure is a function that "remembers" its enclosing scope.
    
    In C, you don't have closures. You'd have to:
        - Pass extra context as parameters
        - Use global variables
        - Create structs to hold context
    """
    
    print("\n" + "=" * 70)
    print("CLOSURES")
    print("=" * 70)
    
    def make_multiplier(factor):
        """
        Returns a function that multiplies by 'factor'.
        The inner function "closes over" the 'factor' variable.
        """
        def multiplier(x):
            return x * factor  # 'factor' is from enclosing scope!
        return multiplier
    
    double = make_multiplier(2)
    triple = make_multiplier(3)
    
    print(f"""
Creating multipliers:
    double = make_multiplier(2)
    triple = make_multiplier(3)

Each closure remembers its own 'factor':
    double(5) = {double(5)}
    triple(5) = {triple(5)}

How it works internally:
    double.__closure__ = {double.__closure__}
    double.__closure__[0].cell_contents = {double.__closure__[0].cell_contents}
    
    triple.__closure__[0].cell_contents = {triple.__closure__[0].cell_contents}

The closure stores references to variables from the enclosing scope!
""")
    
    # Visualize
    print("Memory layout (conceptually):")
    print(f"""
    make_multiplier(2):
        factor = 2 (in cell)
        multiplier function -> closes over cell
        
    double:
        +------------------+
        | __closure__      | -> [cell containing 2]
        | __code__         | -> bytecode for x * factor
        +------------------+
        
    triple:
        +------------------+
        | __closure__      | -> [cell containing 3]
        | __code__         | -> same bytecode!
        +------------------+
""")


# =============================================================================
# BASIC DECORATOR
# =============================================================================

def understand_basic_decorator():
    """
    A decorator is a function that takes a function and returns a new function.
    """
    
    print("\n" + "=" * 70)
    print("BASIC DECORATOR")
    print("=" * 70)
    
    def my_decorator(func):
        """A simple decorator that adds logging."""
        def wrapper(*args, **kwargs):
            print(f"  [LOG] Calling {func.__name__}")
            result = func(*args, **kwargs)
            print(f"  [LOG] {func.__name__} returned {result!r}")
            return result
        return wrapper
    
    # Without @ syntax
    def add(a, b):
        return a + b
    
    add = my_decorator(add)  # This is what @ does!
    
    print("Manual decoration:")
    print(f"  add = my_decorator(add)")
    print(f"  add(2, 3):")
    result = add(2, 3)
    print(f"  Result: {result}")
    
    print("\nWith @ syntax:")
    
    @my_decorator
    def multiply(a, b):
        return a * b
    
    print("  @my_decorator")
    print("  def multiply(a, b): ...")
    print("  multiply(4, 5):")
    result = multiply(4, 5)
    print(f"  Result: {result}")
    
    print(f"""
The @ syntax is just syntactic sugar:
    
    @decorator
    def func():
        pass
    
Is EXACTLY equivalent to:
    
    def func():
        pass
    func = decorator(func)
""")


# =============================================================================
# PRESERVING FUNCTION METADATA
# =============================================================================

def understand_functools_wraps():
    """
    Decorators replace functions, which loses metadata.
    Use @functools.wraps to preserve it!
    """
    
    print("\n" + "=" * 70)
    print("PRESERVING FUNCTION METADATA")
    print("=" * 70)
    
    # Without @wraps
    def bad_decorator(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    
    @bad_decorator
    def my_function():
        """This is my docstring."""
        pass
    
    print(f"""
Problem without @functools.wraps:
    my_function.__name__ = {my_function.__name__!r}
    my_function.__doc__ = {my_function.__doc__!r}
    
The wrapper replaced the original function's metadata!
""")
    
    # With @wraps
    def good_decorator(func):
        @functools.wraps(func)  # Copies metadata from func to wrapper
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    
    @good_decorator
    def another_function():
        """This is another docstring."""
        pass
    
    print(f"""
With @functools.wraps:
    another_function.__name__ = {another_function.__name__!r}
    another_function.__doc__ = {another_function.__doc__!r}
    
The metadata is preserved!

ALWAYS use @functools.wraps in your decorators!
""")


# =============================================================================
# DECORATORS WITH ARGUMENTS
# =============================================================================

def understand_decorator_with_args():
    """
    Sometimes you want to pass arguments to a decorator.
    This requires an extra level of nesting!
    """
    
    print("\n" + "=" * 70)
    print("DECORATORS WITH ARGUMENTS")
    print("=" * 70)
    
    def repeat(times):
        """A decorator factory that creates a decorator."""
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                results = []
                for _ in range(times):
                    results.append(func(*args, **kwargs))
                return results
            return wrapper
        return decorator
    
    @repeat(times=3)
    def greet(name):
        return f"Hello, {name}!"
    
    print(f"""
Decorator with arguments:
    
    @repeat(times=3)
    def greet(name):
        return f"Hello, {{name}}!"
        
This is evaluated as:
    1. repeat(times=3) is called -> returns 'decorator' function
    2. decorator(greet) is called -> returns 'wrapper' function
    3. greet is now 'wrapper'
    
greet("World"):
    {greet("World")}
""")
    
    # Practical example: timing with threshold
    def time_it(threshold=0.0):
        """Log execution time if it exceeds threshold."""
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                start = time.perf_counter()
                result = func(*args, **kwargs)
                elapsed = time.perf_counter() - start
                
                if elapsed >= threshold:
                    print(f"  [TIME] {func.__name__} took {elapsed:.4f}s")
                return result
            return wrapper
        return decorator
    
    @time_it(threshold=0.001)
    def slow_function():
        time.sleep(0.01)
        return "done"
    
    @time_it(threshold=1.0)  # Won't log because under threshold
    def fast_function():
        return "done"
    
    print("With threshold parameter:")
    print("  @time_it(threshold=0.001)")
    slow_function()
    
    print("  @time_it(threshold=1.0) - won't log:")
    fast_function()


# =============================================================================
# CLASS-BASED DECORATORS
# =============================================================================

def understand_class_decorator():
    """
    Decorators can also be classes!
    The class must be callable (__call__).
    """
    
    print("\n" + "=" * 70)
    print("CLASS-BASED DECORATORS")
    print("=" * 70)
    
    class CountCalls:
        """Decorator that counts function calls."""
        
        def __init__(self, func):
            functools.update_wrapper(self, func)
            self.func = func
            self.count = 0
        
        def __call__(self, *args, **kwargs):
            self.count += 1
            print(f"  Call #{self.count} to {self.func.__name__}")
            return self.func(*args, **kwargs)
    
    @CountCalls
    def say_hello():
        return "Hello!"
    
    print("Class decorator usage:")
    say_hello()
    say_hello()
    say_hello()
    print(f"  Total calls: {say_hello.count}")
    
    print(f"""
Class decorators are useful when you need:
    - State that persists between calls
    - Multiple methods (reset count, etc.)
    - Cleaner code for complex decorators
""")


# =============================================================================
# DECORATING CLASSES
# =============================================================================

def understand_class_decoration():
    """
    You can also decorate entire classes!
    """
    
    print("\n" + "=" * 70)
    print("DECORATING CLASSES")
    print("=" * 70)
    
    def add_greeting(cls):
        """Add a greeting method to any class."""
        cls.greet = lambda self: f"Hello, I am {self.name}!"
        return cls
    
    @add_greeting
    class Person:
        def __init__(self, name):
            self.name = name
    
    person = Person("Alice")
    print(f"person.greet() = {person.greet()!r}")
    
    # More practical: singleton decorator
    def singleton(cls):
        """Ensure only one instance of a class exists."""
        instances = {}
        
        @functools.wraps(cls)
        def get_instance(*args, **kwargs):
            if cls not in instances:
                instances[cls] = cls(*args, **kwargs)
            return instances[cls]
        
        return get_instance
    
    @singleton
    class Database:
        def __init__(self):
            print("  Creating Database instance...")
    
    print("\nSingleton pattern:")
    db1 = Database()
    db2 = Database()
    print(f"  db1 is db2: {db1 is db2}")


# =============================================================================
# STACKING DECORATORS
# =============================================================================

def understand_stacking():
    """
    Multiple decorators can be stacked.
    They are applied bottom-up, executed top-down.
    """
    
    print("\n" + "=" * 70)
    print("STACKING DECORATORS")
    print("=" * 70)
    
    def bold(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return f"<b>{func(*args, **kwargs)}</b>"
        return wrapper
    
    def italic(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return f"<i>{func(*args, **kwargs)}</i>"
        return wrapper
    
    @bold
    @italic
    def greet(name):
        return f"Hello, {name}!"
    
    print(f"""
Stacked decorators:
    
    @bold
    @italic
    def greet(name):
        return f"Hello, {{name}}!"
    
Is equivalent to:
    
    greet = bold(italic(greet))
    
Applied bottom-up: italic first, then bold
Executed top-down: bold's wrapper calls italic's wrapper

Result:
    greet("World") = {greet("World")!r}
""")


# =============================================================================
# PRACTICAL EXAMPLES
# =============================================================================

def practical_examples():
    """Real-world decorator examples."""
    
    print("\n" + "=" * 70)
    print("PRACTICAL DECORATOR EXAMPLES")
    print("=" * 70)
    
    # 1. Memoization (caching)
    print("\n1. Memoization (caching):")
    
    def memoize(func):
        """Cache function results."""
        cache = {}
        
        @functools.wraps(func)
        def wrapper(*args):
            if args not in cache:
                cache[args] = func(*args)
            return cache[args]
        
        wrapper.cache = cache  # Allow access to cache
        return wrapper
    
    @memoize
    def fibonacci(n):
        if n < 2:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    
    print(f"  fibonacci(30) = {fibonacci(30)}")
    print(f"  Cache size: {len(fibonacci.cache)}")
    
    # Note: Python has @functools.lru_cache built-in!
    print("  (Use @functools.lru_cache for production code)")
    
    # 2. Retry decorator
    print("\n2. Retry decorator:")
    
    def retry(max_attempts=3, delay=0.1):
        """Retry a function on failure."""
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                last_exception = None
                for attempt in range(1, max_attempts + 1):
                    try:
                        return func(*args, **kwargs)
                    except Exception as e:
                        last_exception = e
                        print(f"  Attempt {attempt} failed: {e}")
                        time.sleep(delay)
                raise last_exception
            return wrapper
        return decorator
    
    call_count = 0
    
    @retry(max_attempts=3)
    def flaky_function():
        global call_count
        call_count += 1
        if call_count < 3:
            raise ValueError("Not ready yet!")
        return "Success!"
    
    result = flaky_function()
    print(f"  Result: {result}")
    
    # 3. Validation decorator
    print("\n3. Type validation:")
    
    def validate_types(*types):
        """Validate argument types."""
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args):
                for arg, expected_type in zip(args, types):
                    if not isinstance(arg, expected_type):
                        raise TypeError(
                            f"Expected {expected_type.__name__}, "
                            f"got {type(arg).__name__}"
                        )
                return func(*args)
            return wrapper
        return decorator
    
    @validate_types(str, int)
    def repeat_string(s, n):
        return s * n
    
    print(f"  repeat_string('ab', 3) = {repeat_string('ab', 3)!r}")
    
    try:
        repeat_string("ab", "3")
    except TypeError as e:
        print(f"  repeat_string('ab', '3') -> TypeError: {e}")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_functions_as_objects()
    understand_closures()
    understand_basic_decorator()
    understand_functools_wraps()
    understand_decorator_with_args()
    understand_class_decorator()
    understand_class_decoration()
    understand_stacking()
    practical_examples()
    
    print("\n" + "=" * 70)
    print("SUMMARY: DECORATORS")
    print("=" * 70)
    print("""
    Concept                 Explanation
    ─────────────────────────────────────────────────────────────
    Functions as objects    Can be passed, stored, returned
    Closures                Functions that remember enclosing scope
    Basic decorator         Takes function, returns wrapped function
    @functools.wraps        Preserves original function metadata
    Decorator with args     Returns a decorator (decorator factory)
    Class decorator         Class with __call__ method
    Decorating classes      Modify class after definition
    Stacking                Applied bottom-up, executed top-down
    
Common use cases:
    - Logging
    - Timing/profiling
    - Caching (memoization)
    - Authentication/authorization
    - Input validation
    - Retry logic
    - Rate limiting
    
In C, you'd achieve similar with:
    - Function pointers
    - Wrapper functions  
    - Macros (for compile-time decoration)
    
Python decorators are more elegant and flexible!
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement @debug decorator:
   - Print function name and arguments
   - Print return value
   - Print exceptions if raised

2. Implement @throttle(calls_per_second) decorator:
   - Limit how often a function can be called
   - Sleep if called too frequently

3. Implement @deprecated(message) decorator:
   - Print deprecation warning when function is called
   - Include custom message

4. Implement @require_auth decorator:
   - Check if user is authenticated (use global or parameter)
   - Raise exception if not

5. Implement @trace decorator:
   - Track call depth for recursive functions
   - Print indented call tree
   - Show arguments and return values

6. Implement @once decorator:
   - Function can only be called once
   - Subsequent calls return cached result

7. Implement @register decorator for plugin system:
   - Maintain list of decorated functions
   - Allow discovery of all plugins
   - Example: @register("handlers")
"""
