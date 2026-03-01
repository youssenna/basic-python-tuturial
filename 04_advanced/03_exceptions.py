"""
=============================================================================
LESSON 03: EXCEPTION HANDLING - DEEP DIVE
=============================================================================

In C, error handling is manual:
    int result = do_something();
    if (result < 0) {
        // Handle error
        return -1;
    }
    
Python uses EXCEPTIONS for error handling.
This is cleaner, but you need to understand what's happening!

=============================================================================
"""

import sys
import traceback


# =============================================================================
# WHAT ARE EXCEPTIONS?
# =============================================================================

def understand_exceptions():
    """
    Exceptions are objects that represent errors.
    """
    
    print("=" * 70)
    print("WHAT ARE EXCEPTIONS?")
    print("=" * 70)
    
    print(f"""
In C, functions return error codes:
    int open_file(char *path) {{
        FILE *f = fopen(path, "r");
        if (!f)
            return -1;  // Error!
        // ...
        return 0;  // Success
    }}
    
    // Caller must check
    if (open_file("test.txt") < 0)
        handle_error();

Problems with error codes:
    1. Easy to forget to check
    2. Return value serves two purposes (error + data)
    3. Error handling clutters normal code flow

Python uses exceptions:
    try:
        open_file("test.txt")
    except FileNotFoundError:
        handle_error()

Benefits:
    1. Can't accidentally ignore (program crashes)
    2. Clean separation of normal and error code
    3. Rich error information (traceback)
""")
    
    # Exceptions are objects!
    try:
        1 / 0
    except ZeroDivisionError as e:
        print(f"Exception object: {e!r}")
        print(f"  type: {type(e)}")
        print(f"  args: {e.args}")
        print(f"  Memory address: {id(e)}")


# =============================================================================
# THE EXCEPTION HIERARCHY
# =============================================================================

def understand_exception_hierarchy():
    """
    Python exceptions form a class hierarchy.
    """
    
    print("\n" + "=" * 70)
    print("EXCEPTION HIERARCHY")
    print("=" * 70)
    
    print(f"""
Exception inheritance (simplified):

    BaseException
    ├── SystemExit          # sys.exit()
    ├── KeyboardInterrupt   # Ctrl+C
    ├── GeneratorExit       # Generator cleanup
    └── Exception           # All regular exceptions
        ├── ArithmeticError
        │   ├── ZeroDivisionError
        │   └── OverflowError
        ├── LookupError
        │   ├── IndexError
        │   └── KeyError
        ├── OSError
        │   ├── FileNotFoundError
        │   ├── PermissionError
        │   └── ConnectionError
        ├── TypeError
        ├── ValueError
        ├── AttributeError
        └── ... many more ...

Why does hierarchy matter?
    - 'except Exception' catches all normal exceptions
    - 'except LookupError' catches IndexError AND KeyError
    - Be specific to catch only what you expect!
""")
    
    # Demonstrate
    print("Catching parent class catches children:")
    
    errors = [
        ("1/0", "ZeroDivisionError"),
        ("[][0]", "IndexError"),
        ("{}['x']", "KeyError"),
    ]
    
    for code, expected in errors:
        try:
            eval(code)
        except LookupError as e:
            print(f"  {code} -> LookupError (actual: {type(e).__name__})")
        except ArithmeticError as e:
            print(f"  {code} -> ArithmeticError (actual: {type(e).__name__})")


# =============================================================================
# TRY/EXCEPT/ELSE/FINALLY
# =============================================================================

def understand_try_blocks():
    """
    Understanding all parts of exception handling.
    """
    
    print("\n" + "=" * 70)
    print("TRY / EXCEPT / ELSE / FINALLY")
    print("=" * 70)
    
    def divide(a, b):
        """Demonstrate all exception handling clauses."""
        try:
            print(f"  try: Attempting {a}/{b}")
            result = a / b
        except ZeroDivisionError:
            print("  except: Division by zero!")
            return None
        except TypeError as e:
            print(f"  except: Type error - {e}")
            return None
        else:
            print(f"  else: Success! Result = {result}")
            return result
        finally:
            print("  finally: This ALWAYS runs!")
    
    print("Test 1: Normal division")
    divide(10, 2)
    
    print("\nTest 2: Division by zero")
    divide(10, 0)
    
    print("\nTest 3: Type error")
    divide("10", 2)
    
    print(f"""
Execution order:
    1. try block runs
    2. If exception:
       - Matching except block runs
       - else is SKIPPED
    3. If no exception:
       - else block runs
       - except is skipped
    4. finally ALWAYS runs
       - Even if there's a return!
       - Even if there's an exception!

When to use each:
    try:      Code that might raise exception
    except:   Handle specific exceptions
    else:     Code that should run only if no exception
    finally:  Cleanup code (close files, release locks)
""")


# =============================================================================
# EXCEPTION INTERNALS
# =============================================================================

def understand_exception_internals():
    """
    What happens when an exception is raised?
    """
    
    print("\n" + "=" * 70)
    print("EXCEPTION INTERNALS")
    print("=" * 70)
    
    def level3():
        raise ValueError("Something went wrong!")
    
    def level2():
        level3()
    
    def level1():
        level2()
    
    print(f"""
When an exception is raised:
    1. Exception object is created
    2. Current frame is searched for 'except'
    3. If not found, frame is popped (unwinding)
    4. Repeat until handler found or top of stack
    5. If no handler, print traceback and exit
    
This is called STACK UNWINDING.
""")
    
    try:
        level1()
    except ValueError as e:
        print("Exception caught! Let's inspect it:\n")
        
        # Get exception info
        exc_type, exc_value, exc_tb = sys.exc_info()
        
        print(f"  exc_type: {exc_type}")
        print(f"  exc_value: {exc_value}")
        print(f"  exc_tb: {exc_tb}")
        
        print("\n  Traceback frames:")
        tb = exc_tb
        while tb:
            frame = tb.tb_frame
            print(f"    {frame.f_code.co_name}() at line {tb.tb_lineno}")
            print(f"      File: {frame.f_code.co_filename}")
            tb = tb.tb_next
        
        print("\n  Formatted traceback:")
        for line in traceback.format_exception(exc_type, exc_value, exc_tb):
            print("   ", line.rstrip())


# =============================================================================
# RAISING EXCEPTIONS
# =============================================================================

def understand_raising():
    """
    How to raise your own exceptions.
    """
    
    print("\n" + "=" * 70)
    print("RAISING EXCEPTIONS")
    print("=" * 70)
    
    print(f"""
Raising exceptions:
    raise ValueError("message")     # Create and raise
    raise ValueError                # Raise without message
    raise                           # Re-raise current exception
    raise NewError from original    # Chain exceptions
""")
    
    # Basic raise
    print("1. Basic raise:")
    try:
        raise ValueError("Invalid value!")
    except ValueError as e:
        print(f"   Caught: {e}")
    
    # Re-raise
    print("\n2. Re-raise:")
    try:
        try:
            raise ValueError("Original error")
        except ValueError:
            print("   Caught, doing something, then re-raising...")
            raise  # Re-raise the same exception
    except ValueError as e:
        print(f"   Caught again: {e}")
    
    # Exception chaining
    print("\n3. Exception chaining (from):")
    try:
        try:
            1 / 0
        except ZeroDivisionError as e:
            raise ValueError("Cannot process") from e
    except ValueError as e:
        print(f"   Caught: {e}")
        print(f"   Caused by: {e.__cause__}")
    
    print(f"""
Exception chaining with 'from':
    - Preserves the original exception
    - Shows both in traceback
    - Use when translating low-level to high-level errors
""")


# =============================================================================
# CUSTOM EXCEPTIONS
# =============================================================================

def understand_custom_exceptions():
    """
    Creating your own exception classes.
    """
    
    print("\n" + "=" * 70)
    print("CUSTOM EXCEPTIONS")
    print("=" * 70)
    
    # Simple custom exception
    class GameError(Exception):
        """Base exception for game errors."""
        pass
    
    class PlayerNotFoundError(GameError):
        """Raised when a player doesn't exist."""
        def __init__(self, player_name):
            self.player_name = player_name
            super().__init__(f"Player '{player_name}' not found")
    
    class InvalidMoveError(GameError):
        """Raised when a move is invalid."""
        def __init__(self, move, reason):
            self.move = move
            self.reason = reason
            super().__init__(f"Invalid move '{move}': {reason}")
    
    print(f"""
Custom exception hierarchy:
    Exception
    └── GameError (base for your app)
        ├── PlayerNotFoundError
        ├── InvalidMoveError
        └── etc.

Benefits:
    1. Can catch all game errors: except GameError
    2. Can catch specific: except PlayerNotFoundError
    3. Can add custom attributes: e.player_name
""")
    
    # Use them
    print("Using custom exceptions:\n")
    
    try:
        raise PlayerNotFoundError("Alice")
    except GameError as e:
        print(f"  GameError: {e}")
        if isinstance(e, PlayerNotFoundError):
            print(f"    Player name: {e.player_name}")
    
    try:
        raise InvalidMoveError("A1-B2", "piece is blocked")
    except InvalidMoveError as e:
        print(f"  InvalidMoveError: {e}")
        print(f"    Move: {e.move}")
        print(f"    Reason: {e.reason}")
    
    print(f"""
Best practices:
    1. Inherit from Exception (not BaseException)
    2. Create a base exception for your module/app
    3. Add useful attributes to exceptions
    4. Always call super().__init__()
    5. Document what raises each exception
""")


# =============================================================================
# CONTEXT MANAGERS AND EXCEPTIONS
# =============================================================================

def understand_context_exception():
    """
    How exceptions interact with context managers.
    """
    
    print("\n" + "=" * 70)
    print("CONTEXT MANAGERS AND EXCEPTIONS")
    print("=" * 70)
    
    class ManagedResource:
        """Resource with cleanup even on exception."""
        
        def __init__(self, name):
            self.name = name
        
        def __enter__(self):
            print(f"  __enter__: Acquiring {self.name}")
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            print(f"  __exit__: Releasing {self.name}")
            if exc_type:
                print(f"    Exception occurred: {exc_type.__name__}: {exc_val}")
            # Return False/None to propagate exception
            # Return True to suppress exception
            return False
    
    print("Normal execution:")
    with ManagedResource("resource"):
        print("  Inside with block")
    print("  After with block\n")
    
    print("Exception during execution:")
    try:
        with ManagedResource("resource"):
            print("  Inside with block")
            raise ValueError("Oops!")
    except ValueError:
        print("  Exception caught outside\n")
    
    print(f"""
Key points:
    1. __exit__ ALWAYS runs (like finally)
    2. __exit__ receives exception info
    3. Return True from __exit__ to suppress exception
    4. Common use: close files, release locks, cleanup

This is equivalent to C:
    resource_acquire();
    if (do_something() < 0) {{
        resource_release();
        return -1;
    }}
    resource_release();

But Python's 'with' is automatic and exception-safe!
""")


# =============================================================================
# BEST PRACTICES
# =============================================================================

def understand_best_practices():
    """
    Exception handling best practices.
    """
    
    print("\n" + "=" * 70)
    print("BEST PRACTICES")
    print("=" * 70)
    
    print(f"""
1. BE SPECIFIC - Catch only what you expect:
    
    # BAD - catches everything, hides bugs
    try:
        do_something()
    except:
        pass
    
    # BAD - too broad
    try:
        do_something()
    except Exception:
        pass
    
    # GOOD - specific exception
    try:
        value = d[key]
    except KeyError:
        value = default

2. DON'T USE EXCEPTIONS FOR FLOW CONTROL:
    
    # BAD - slow, unclear
    try:
        result = my_list[10]
    except IndexError:
        result = None
    
    # GOOD - check first
    if len(my_list) > 10:
        result = my_list[10]
    else:
        result = None

3. USE EAFP (Easier to Ask Forgiveness than Permission):
    But only when exception is UNLIKELY!
    
    # LBYL (Look Before You Leap) - C style
    if key in dictionary:
        value = dictionary[key]
    
    # EAFP (Pythonic when you expect key usually exists)
    try:
        value = dictionary[key]
    except KeyError:
        value = default

4. CLEAN UP IN FINALLY OR WITH:
    
    # BAD - cleanup might not happen
    f = open("file.txt")
    data = f.read()
    f.close()
    
    # GOOD - guaranteed cleanup
    with open("file.txt") as f:
        data = f.read()

5. LOG OR RE-RAISE - Don't swallow silently:
    
    # BAD
    try:
        risky_operation()
    except SomeError:
        pass  # Error ignored!
    
    # GOOD
    try:
        risky_operation()
    except SomeError:
        logger.error("Operation failed", exc_info=True)
        raise  # Re-raise

6. CREATE CUSTOM EXCEPTIONS FOR YOUR APP:
    
    class AppError(Exception):
        pass
    
    class ValidationError(AppError):
        pass
    
    class DatabaseError(AppError):
        pass
""")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_exceptions()
    understand_exception_hierarchy()
    understand_try_blocks()
    understand_exception_internals()
    understand_raising()
    understand_custom_exceptions()
    understand_context_exception()
    understand_best_practices()
    
    print("\n" + "=" * 70)
    print("SUMMARY: EXCEPTION HANDLING")
    print("=" * 70)
    print("""
    Concept                 Description
    ─────────────────────────────────────────────────────────────
    Exception               Object representing an error
    try/except              Handle potential errors
    else                    Runs if no exception
    finally                 Always runs (cleanup)
    raise                   Create and throw exception
    raise from              Chain exceptions
    Custom exceptions       Create your own error types
    
C vs Python error handling:
    C:      Return codes, manual checking
    Python: Exceptions, automatic propagation
    
    C:      Error handling mixed with normal code
    Python: Separate try/except blocks
    
    C:      No traceback by default
    Python: Full stack trace
    
Remember:
    - Be specific in what you catch
    - Don't silence errors
    - Clean up with 'with' or 'finally'
    - Create custom exceptions for clarity
    - Let exceptions propagate if you can't handle them
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement safe_divide:
   - Return None for invalid operations
   - Handle ZeroDivisionError and TypeError
   - Log what went wrong

2. Create a custom exception hierarchy:
   - FileProcessingError (base)
   - FileNotFoundError
   - FileFormatError
   - Include filename and line number attributes

3. Implement retry_on_exception decorator:
   - Takes max_retries parameter
   - Catches specified exception types
   - Adds exponential backoff

4. Implement a context manager for timing:
   - Records start time in __enter__
   - Prints elapsed time in __exit__
   - Still prints timing even on exception

5. Parse a config file with detailed errors:
   - Report line number of error
   - Report what was expected
   - Chain to original exception

6. Implement exception chaining:
   - Low-level: FileNotFoundError
   - Mid-level: ConfigurationError
   - High-level: ApplicationError
   - Preserve full chain

7. Create a validate() decorator:
   - Takes validation function
   - Raises ValidationError with details
   - Include argument name and value
"""
