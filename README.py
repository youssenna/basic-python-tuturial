# =============================================================================
# PYTHON LEARNING PATH - FROM C TO PYTHON (42 EDITION)
# =============================================================================
#
# Welcome! This curriculum is designed specifically for 42 students
# who are proficient in C and want to learn Python DEEPLY.
#
# This is NOT a superficial tutorial. Each file explains:
# - HOW things work internally
# - WHY Python does things this way
# - Comparisons with your C knowledge (malloc, pointers, structs)
# - The actual memory layout and system calls
#
# You already know programming. Now learn PYTHON THE RIGHT WAY.
#
# =============================================================================
# CURRICULUM OVERVIEW
# =============================================================================
#
# MODULE 0: HOW PYTHON WORKS (00_how_python_works/)
# -------------------------------------------------
# START HERE! Understand the internals first.
# 01_python_internals.py - CPython, bytecode, dis module, .pyc files
# 02_memory_management.py - Stack/heap, reference counting, GC (vs malloc/free)
# 03_program_entry.py    - Why no main()?, sys.argv (vs argc/argv)
# 04_system_calls.py     - How print() calls write(), buffering
# 05_objects_explained.py - Everything is a PyObject, id(), type()
#
# MODULE 1: PYTHON BASICS (01_basics/)
# ------------------------------------
# With deep explanations of internals!
# 01_variables_types.py  - Variables are pointers, PyObject structure
# 02_collections.py      - How list/dict work internally (dynamic array, hash)
# 03_control_flow.py     - Bytecode behind if/for/while
# 04_functions.py        - Function objects, closures, call stack internals
# 05_file_io.py          - File descriptors, layers, with statement
#
# MODULE 2: DATA STRUCTURES (02_data_structures/)
# -----------------------------------------------
# Implementing structures you know from C, with Python internals explained.
# 01_linked_list.py      - Nodes, memory layout, __slots__, GC for cycles
# 02_stack_queue.py      - List vs deque, why pop(0) is O(n), push_swap!
# 03_hash_tree.py        - Dict internals, open addressing, BST
#
# MODULE 3: OOP FUNDAMENTALS (03_oop/)
# ------------------------------------
# Deep dive into Python's object model.
# 01_classes.py          - Classes are objects, __dict__, attribute lookup
# 02_inheritance.py      - MRO (C3 linearization), super(), composition
# 03_magic_methods.py    - Operator overloading, descriptors, protocols
#
# MODULE 4: ADVANCED PYTHON (04_advanced/)
# ----------------------------------------
# Power features with full explanations.
# 01_decorators.py       - Closures, wrapper functions, @functools.wraps
# 02_generators.py       - Iterator protocol, yield, lazy evaluation
# 03_exceptions.py       - Stack unwinding, exception objects, traceback
# 04_modules.py          - Import internals, sys.modules, packages
#
# MODULE 5: PROJECTS (05_projects/)
# ---------------------------------
# Apply everything - recreate 42 projects in Python!
# 01_get_next_line.py    - GNL with generators (compare to your C version)
# 02_ft_printf.py        - String formatting internals
# 03_push_swap_visualizer.py - Visualize your push_swap with matplotlib!
# 04_cli_tool.py         - argparse, sys.argv, real CLI application
# 05_web_scraper.py      - HTTP, sockets, requests library
#
# =============================================================================
# HOW TO USE THIS CURRICULUM
# =============================================================================
#
# 1. START WITH MODULE 0:
#    This is crucial! Understand HOW Python works before writing code.
#    - What is bytecode? What is CPython?
#    - How does memory management work without malloc?
#    - Why is there no main()?
#    - What are objects really?
#
# 2. LEARNING APPROACH:
#    - Read through each file top to bottom
#    - Run the file to see demonstrations: python filename.py
#    - Read the C comparisons to connect with what you know
#    - Complete the exercises at the bottom
#    - Experiment! Modify the code and see what happens
#
# 3. SUGGESTED ORDER:
#    Module 0 -> Module 1 -> Module 2 -> Module 3 -> Module 4 -> Module 5
#    Don't skip! Each builds on previous knowledge.
#
# 4. RUNNING THE CODE:
#    python 00_how_python_works/01_python_internals.py
#    python 01_basics/01_variables_types.py
#    etc.
#
# 5. TOOLS FOR EXPLORATION:
#    - id(obj)           - Get memory address
#    - type(obj)         - Get type
#    - sys.getsizeof()   - Get object size in bytes
#    - sys.getrefcount() - Get reference count
#    - dis.dis(func)     - See bytecode
#    - dir(obj)          - List attributes
#    - help(obj)         - Get documentation
#
# =============================================================================
# KEY DIFFERENCES: C vs PYTHON
# =============================================================================
#
# | Concept          | C                          | Python                   |
# |------------------|----------------------------|--------------------------|
# | Types            | Static, declared           | Dynamic, inferred        |
# | Memory           | Manual (malloc/free)       | Automatic (ref counting) |
# | Strings          | char arrays, null-term     | Immutable string objects |
# | Arrays           | Fixed size, one type       | Dynamic lists, any type  |
# | Structs          | struct keyword             | Classes                  |
# | Pointers         | Explicit with * and &      | Everything is a pointer! |
# | Error handling   | Return codes, errno        | Exceptions               |
# | Compilation      | Compile to machine code    | Compile to bytecode      |
# | Header files     | #include                   | import                   |
# | NULL             | NULL / 0                   | None (singleton object)  |
# | Boolean          | 0 and non-zero             | True / False (objects!)  |
# | Entry point      | int main()                 | if __name__ == "__main__"|
#
# =============================================================================
# TIPS FOR 42 PROGRAMMERS
# =============================================================================
#
# 1. EVERYTHING IS AN OBJECT - even integers, functions, classes!
#    x = 42  # x points to an integer object on the heap
#
# 2. VARIABLES ARE POINTERS - just without the * syntax
#    a = [1, 2]
#    b = a       # Both point to same list!
#    b.append(3) # a is also [1, 2, 3]!
#
# 3. NO MEMORY MANAGEMENT - but understand reference counting
#    Objects are freed when refcount hits 0
#    Circular references handled by garbage collector
#
# 4. USE THE RIGHT STRUCTURE:
#    - list = dynamic array (not linked list!)
#    - deque = efficient push/pop both ends
#    - dict = hash table
#    - set = hash set
#
# 5. EMBRACE PYTHONIC IDIOMS:
#    C:  for (int i = 0; i < n; i++) process(arr[i]);
#    Py: for item in arr: process(item)
#
#    C:  char *s = malloc(len + 1); strcpy(s, src);
#    Py: s = src  # Strings are immutable, no copy needed!
#
# 6. READ THE BYTECODE when curious:
#    import dis
#    dis.dis(my_function)  # See what Python is really doing
#
# 7. PREFER 'with' for file handling:
#    Py: with open('file.txt') as f: content = f.read()
#
# 8. DON'T fight the language - do it the Python way!
#
# =============================================================================
# GOOD LUCK AND HAVE FUN!
# =============================================================================

if __name__ == "__main__":
    print("Welcome to the Python Learning Path!")
    print("Start with: python 01_basics/01_variables_types.py")

