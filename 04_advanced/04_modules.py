"""
=============================================================================
LESSON 04: MODULES AND PACKAGES - DEEP DIVE
=============================================================================

In C, you organize code with:
    - Header files (.h) for declarations
    - Source files (.c) for implementations
    - #include to bring in declarations
    - Linking to combine compiled objects

In Python:
    - Modules are .py files
    - Packages are directories with __init__.py
    - 'import' loads and executes code
    
Let's understand HOW this works!

=============================================================================
"""

import sys
import importlib
import os


# =============================================================================
# WHAT IS A MODULE?
# =============================================================================

def understand_modules():
    """
    A module is just a .py file that can be imported.
    """
    
    print("=" * 70)
    print("WHAT IS A MODULE?")
    print("=" * 70)
    
    print(f"""
In C:
    // math_utils.h
    int add(int a, int b);
    
    // math_utils.c
    #include "math_utils.h"
    int add(int a, int b) {{ return a + b; }}
    
    // main.c
    #include "math_utils.h"
    int result = add(1, 2);

In Python:
    # math_utils.py
    def add(a, b):
        return a + b
    
    # main.py
    import math_utils
    result = math_utils.add(1, 2)
    
    # or
    from math_utils import add
    result = add(1, 2)

Key difference:
    - C #include is TEXT SUBSTITUTION (preprocessor)
    - Python import EXECUTES the module file!
""")
    
    # Module is an object
    import os
    
    print(f"A module is an object:")
    print(f"  type(os) = {type(os)}")
    print(f"  os.__name__ = {os.__name__!r}")
    print(f"  os.__file__ = {os.__file__!r}")
    print(f"  dir(os)[:5] = {dir(os)[:5]}...")


# =============================================================================
# IMPORT INTERNALS
# =============================================================================

def understand_import_internals():
    """
    What happens when you import a module?
    """
    
    print("\n" + "=" * 70)
    print("IMPORT INTERNALS")
    print("=" * 70)
    
    print(f"""
When you write 'import math', Python:

    1. CHECK CACHE: Is it already in sys.modules?
       If yes, return cached module object.
    
    2. FIND MODULE: Search in order:
       a. Built-in modules (sys.builtin_module_names)
       b. Frozen modules (compiled into interpreter)
       c. Import path (sys.path)
    
    3. CREATE MODULE OBJECT:
       - Empty module object created
       - Added to sys.modules (before execution!)
    
    4. EXECUTE MODULE CODE:
       - Run the .py file in module's namespace
       - Define functions, classes, variables
    
    5. BIND NAME:
       - 'import X' -> bind 'X' in current namespace
       - 'from X import Y' -> bind 'Y' in current namespace
""")
    
    # Show sys.path
    print("Import search path (sys.path):")
    for i, path in enumerate(sys.path[:5]):
        print(f"  {i}. {path}")
    if len(sys.path) > 5:
        print(f"  ... and {len(sys.path) - 5} more")
    
    # Show cached modules
    print(f"\nCached modules (sys.modules):")
    print(f"  Total loaded: {len(sys.modules)}")
    print(f"  Examples: {list(sys.modules.keys())[:10]}...")


# =============================================================================
# MODULE CACHING
# =============================================================================

def understand_caching():
    """
    Modules are cached - only executed once!
    """
    
    print("\n" + "=" * 70)
    print("MODULE CACHING")
    print("=" * 70)
    
    print(f"""
Module code runs ONCE, at first import:

    # mymodule.py
    print("Module is loading!")
    x = 10
    
    # main.py
    import mymodule    # Prints "Module is loading!"
    import mymodule    # Nothing printed - cached!
    import mymodule    # Still cached!
    
    # All refer to SAME object:
    mymodule.x = 20    # Modifies the cached module
    
    # In another file:
    import mymodule
    print(mymodule.x)  # 20 - sees the modification!

This is why you see sys.modules cache:
""")
    
    import json
    
    print(f"  'json' in sys.modules: {'json' in sys.modules}")
    print(f"  id(json) = {id(json)}")
    
    # Import again
    import json as json2
    print(f"  id(json2) = {id(json2)}")
    print(f"  Same object: {json is json2}")
    
    print(f"""
To reload a module (e.g., during development):
    import importlib
    importlib.reload(mymodule)
    
This re-executes the module code!
""")


# =============================================================================
# IMPORT STYLES
# =============================================================================

def understand_import_styles():
    """
    Different ways to import and their implications.
    """
    
    print("\n" + "=" * 70)
    print("IMPORT STYLES")
    print("=" * 70)
    
    print(f"""
1. IMPORT MODULE:
    import os
    
    - Adds 'os' to namespace
    - Use as: os.path.join(...)
    - Module namespace is separate
    
2. IMPORT WITH ALIAS:
    import numpy as np
    
    - Adds 'np' to namespace
    - Use as: np.array(...)
    - Common for long module names

3. FROM IMPORT:
    from os.path import join
    
    - Adds 'join' to namespace
    - Use as: join(...)
    - Only imports specific names

4. FROM IMPORT STAR (avoid!):
    from os import *
    
    - Imports ALL public names
    - Pollutes namespace
    - Hard to trace where names come from
    - Only use in interactive sessions

5. RELATIVE IMPORTS (in packages):
    from . import sibling
    from .. import parent_module
    from .sibling import something
    
    - Only works inside packages
    - '.' = current package
    - '..' = parent package
""")
    
    # Demonstrate namespace differences
    print("Namespace effects:\n")
    
    # Style 1: module stays separate
    import json
    print(f"  import json: 'json' in dir() = {'json' in dir()}")
    
    # Style 3: names brought in
    from json import dumps
    print(f"  from json import dumps: 'dumps' in dir() = {'dumps' in dir()}")


# =============================================================================
# PACKAGES
# =============================================================================

def understand_packages():
    """
    Packages are directories that contain modules.
    """
    
    print("\n" + "=" * 70)
    print("PACKAGES")
    print("=" * 70)
    
    print(f"""
A PACKAGE is a directory with Python modules:

    mypackage/
    ├── __init__.py     # Makes it a package (can be empty)
    ├── module1.py
    ├── module2.py
    └── subpackage/
        ├── __init__.py
        └── module3.py

Importing:
    import mypackage               # Runs __init__.py
    import mypackage.module1       # Imports specific module
    from mypackage import module1  # Same, different syntax
    from mypackage.subpackage import module3

__init__.py purposes:
    1. Mark directory as package (required before Python 3.3)
    2. Package initialization code
    3. Define __all__ for 'from package import *'
    4. Provide convenient imports

Example __init__.py:
    # mypackage/__init__.py
    from .module1 import important_function
    from .module2 import AnotherClass
    
    __all__ = ['important_function', 'AnotherClass']
    
Now users can do:
    from mypackage import important_function
""")
    
    # Show real package structure
    import json
    print(f"json package location: {json.__file__}")
    
    import os.path
    print(f"os.path module: {os.path}")
    print(f"  (os.path is actually posixpath or ntpath depending on OS)")


# =============================================================================
# __name__ AND __main__
# =============================================================================

def understand_name_main():
    """
    Understanding the if __name__ == "__main__" idiom.
    """
    
    print("\n" + "=" * 70)
    print("__name__ AND __main__")
    print("=" * 70)
    
    print(f"""
Every module has a __name__ attribute:

    When IMPORTED:
        import mymodule      # mymodule.__name__ = 'mymodule'
        
    When RUN DIRECTLY:
        python mymodule.py   # __name__ = '__main__'

This enables the common pattern:

    # mymodule.py
    def useful_function():
        return "I'm useful!"
    
    def main():
        print("Running as script!")
        print(useful_function())
    
    if __name__ == "__main__":
        main()

Benefits:
    1. Can import without running main()
    2. Can run as script to test
    3. Common for CLI tools

This file's __name__: {__name__!r}
""")
    
    print(f"""
In C, you always have main():
    int main(int argc, char **argv) {{
        return 0;
    }}
    
In Python, the entry point depends on HOW you run it:
    python script.py      -> script.py is __main__
    python -m module      -> module.py is __main__
    import module         -> module.py is just 'module'
""")


# =============================================================================
# CIRCULAR IMPORTS
# =============================================================================

def understand_circular_imports():
    """
    Understanding and avoiding circular import issues.
    """
    
    print("\n" + "=" * 70)
    print("CIRCULAR IMPORTS")
    print("=" * 70)
    
    print(f"""
Circular imports happen when:
    - module_a imports module_b
    - module_b imports module_a
    
This can cause problems:

    # module_a.py
    from module_b import func_b  # module_b not fully loaded yet!
    
    def func_a():
        return "A"
    
    # module_b.py
    from module_a import func_a  # module_a not fully loaded yet!
    
    def func_b():
        return "B"

What happens:
    1. Python starts loading module_a
    2. module_a tries to import from module_b
    3. Python starts loading module_b (module_a not complete!)
    4. module_b tries to import from module_a
    5. Python finds module_a in cache (but it's incomplete)
    6. ImportError or AttributeError!

Solutions:

1. RESTRUCTURE CODE:
   - Move shared code to third module
   - Reduce coupling between modules

2. IMPORT AT FUNCTION LEVEL:
   def func():
       from other_module import needed_thing
       # Import happens when function runs, not at load time

3. IMPORT MODULE, NOT NAMES:
   import module_a  # Works better than: from module_a import x
   # Use: module_a.x later

4. DEFER IMPORTS TO BOTTOM:
   # Define classes/functions first
   class MyClass:
       pass
   
   # Imports that might be circular at bottom
   from other_module import something
""")


# =============================================================================
# NAMESPACE PACKAGES (Python 3.3+)
# =============================================================================

def understand_namespace_packages():
    """
    Packages without __init__.py
    """
    
    print("\n" + "=" * 70)
    print("NAMESPACE PACKAGES")
    print("=" * 70)
    
    print(f"""
Since Python 3.3, __init__.py is optional!

REGULAR PACKAGE (with __init__.py):
    mypackage/
    ├── __init__.py
    └── module.py

NAMESPACE PACKAGE (without __init__.py):
    mypackage/
    └── module.py

Namespace packages allow:
    - Package split across multiple directories
    - Multiple distributions contribute to same package
    
Example:
    /path1/mycompany/product1/
    /path2/mycompany/product2/
    
    Both are part of 'mycompany' namespace package!
    import mycompany.product1
    import mycompany.product2

For simple packages, still use __init__.py:
    - Clearer intent
    - Initialization code
    - Control __all__
""")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_modules()
    understand_import_internals()
    understand_caching()
    understand_import_styles()
    understand_packages()
    understand_name_main()
    understand_circular_imports()
    understand_namespace_packages()
    
    print("\n" + "=" * 70)
    print("SUMMARY: MODULES AND PACKAGES")
    print("=" * 70)
    print("""
    Concept                 Description
    ─────────────────────────────────────────────────────────────
    Module                  A .py file
    Package                 A directory with modules
    __init__.py            Package initialization
    import X               Load and bind 'X'
    from X import Y        Load X, bind 'Y'
    sys.path               Where Python searches
    sys.modules            Cache of loaded modules
    __name__               '__main__' when run directly
    __all__                What 'from X import *' imports
    
C vs Python:
    C:      #include (text substitution at compile time)
    Python: import (execute module at runtime)
    
    C:      Separate compilation + linking
    Python: Modules loaded dynamically
    
    C:      Header guards for double inclusion
    Python: Automatic caching (run once)
    
Best practices:
    1. Use 'import module', not 'from module import *'
    2. Put imports at top of file
    3. Organize related code in packages
    4. Use if __name__ == "__main__" for scripts
    5. Avoid circular imports
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Create a package structure:
   mymath/
   ├── __init__.py
   ├── basic.py    (add, subtract, multiply, divide)
   ├── advanced.py (power, sqrt, log)
   └── stats.py    (mean, median, mode)
   
   Make 'from mymath import add' work via __init__.py

2. Implement lazy loading:
   - Package that doesn't import heavy dependencies at load
   - Import them when first used
   - Use __getattr__ at package level

3. Create a plugin system:
   - plugins/ directory
   - Each .py file is a plugin
   - Automatically discover and load all plugins
   - Use importlib

4. Debug import order:
   - Create modules that print when loaded
   - Explore import order with different import styles
   - Understand caching behavior

5. Create a CLI tool:
   - Package with __main__.py
   - Can run as: python -m mypackage
   - Accepts command line arguments

6. Resolve circular imports:
   - Create two modules with circular dependency
   - Fix using different strategies
   - Test each solution

7. Create a package with version:
   - __version__ in __init__.py
   - setup.py or pyproject.toml
   - Make it installable with pip
"""
