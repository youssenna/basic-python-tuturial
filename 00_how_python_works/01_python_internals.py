"""
=============================================================================
CHAPTER 01: HOW PYTHON ACTUALLY WORKS - DEEP DIVE
=============================================================================

As a 42 student, you know C compiles to machine code.
But what about Python? Let's understand EVERYTHING.

=============================================================================
THE BIG PICTURE: C vs PYTHON EXECUTION
=============================================================================

C COMPILATION (what you know):
    
    source.c  -->  [Preprocessor]  -->  source.i (expanded)
                        |
                        v
                   [Compiler]  -->  source.s (assembly)
                        |
                        v
                   [Assembler]  -->  source.o (object file)
                        |
                        v
                   [Linker]  -->  executable (machine code)
                        |
                        v
                   [CPU executes directly]

    Your C program IS the machine code running on CPU!


PYTHON EXECUTION (what we'll learn):

    script.py  -->  [Python Interpreter]
                        |
                        v
                   [Lexer/Tokenizer]  -->  Tokens
                        |
                        v
                   [Parser]  -->  AST (Abstract Syntax Tree)
                        |
                        v
                   [Compiler]  -->  Bytecode (.pyc files)
                        |
                        v
                   [Python Virtual Machine (PVM)]  -->  Executes bytecode
                        |
                        v
                   [PVM makes system calls to OS]

    Your Python code is INTERPRETED by another program (the Python interpreter)!
    The Python interpreter itself is written in C!

=============================================================================
WHAT IS THE PYTHON INTERPRETER?
=============================================================================

The "python" command you run is actually a C program called CPython.
When you type: python script.py

You're running: /usr/bin/python3 (a compiled C program!)

This C program:
1. Reads your .py file
2. Parses it into an AST
3. Compiles it to bytecode
4. Executes the bytecode in a virtual machine

Let's see this in action:
"""

import sys
import dis
import ast
import py_compile
import os


def show_python_info():
    """Show information about the Python interpreter."""
    
    print("=" * 70)
    print("PYTHON INTERPRETER INFORMATION")
    print("=" * 70)
    
    # What Python are we running?
    print(f"\n1. EXECUTABLE PATH:")
    print(f"   {sys.executable}")
    print(f"   (This is a compiled C program!)")
    
    # Version info
    print(f"\n2. VERSION:")
    print(f"   {sys.version}")
    
    # Implementation (CPython, PyPy, Jython, etc.)
    print(f"\n3. IMPLEMENTATION:")
    print(f"   Name: {sys.implementation.name}")
    print(f"   (CPython = Python written in C)")
    print(f"   (PyPy = Python written in Python, with JIT)")
    print(f"   (Jython = Python for Java VM)")
    
    # Platform
    print(f"\n4. PLATFORM:")
    print(f"   {sys.platform}")
    
    # Byte order (endianness - you know this from C!)
    print(f"\n5. BYTE ORDER:")
    print(f"   {sys.byteorder}")
    print(f"   (Same as you learned in C - little/big endian)")
    
    # Size of basic types
    print(f"\n6. INTERNAL SIZES:")
    print(f"   Size of int (PyObject): {sys.getsizeof(0)} bytes")
    print(f"   Size of empty list: {sys.getsizeof([])} bytes")
    print(f"   Size of empty dict: {sys.getsizeof({})} bytes")
    print(f"   (Compare: In C, int is typically 4 bytes!)")
    print(f"   (Python int is an OBJECT with metadata!)")


"""
=============================================================================
STEP 1: LEXICAL ANALYSIS (TOKENIZATION)
=============================================================================

Just like in C compilation, the first step is breaking code into tokens.

In C:
    int x = 42;
    
    Tokens: [INT_KEYWORD] [IDENTIFIER:x] [EQUALS] [INTEGER:42] [SEMICOLON]

In Python:
    x = 42
    
    Tokens: [NAME:x] [EQUAL] [NUMBER:42] [NEWLINE]

Python doesn't need semicolons - NEWLINE is a token!
Python uses INDENTATION as tokens (INDENT, DEDENT) instead of braces!
"""

import tokenize
import io


def show_tokenization():
    """Show how Python tokenizes code."""
    
    print("\n" + "=" * 70)
    print("STEP 1: TOKENIZATION (Lexical Analysis)")
    print("=" * 70)
    
    code = '''
def add(a, b):
    result = a + b
    return result

x = add(1, 2)
'''
    
    print(f"\nSource code:")
    print(code)
    
    print("Tokens generated:")
    print("-" * 50)
    
    tokens = tokenize.generate_tokens(io.StringIO(code).readline)
    for tok in tokens:
        # tok = (type, string, start, end, line)
        print(f"  {tokenize.tok_name[tok.type]:10} : {tok.string!r:15} (line {tok.start[0]})")


"""
=============================================================================
STEP 2: PARSING - ABSTRACT SYNTAX TREE (AST)
=============================================================================

After tokenization, Python builds an AST - a tree representation of your code.

This is similar to what GCC does with C code!

    x = 1 + 2
    
    Becomes:
    
        Assign
        /    \
      Name   BinOp
       |     / | \
       x   1   +   2

The AST represents the STRUCTURE of your code, not just the text.
"""


def show_ast():
    """Show the Abstract Syntax Tree."""
    
    print("\n" + "=" * 70)
    print("STEP 2: ABSTRACT SYNTAX TREE (AST)")
    print("=" * 70)
    
    code = "x = 1 + 2"
    
    print(f"\nSource code: {code}")
    print("\nAST representation:")
    print("-" * 50)
    
    tree = ast.parse(code)
    print(ast.dump(tree, indent=2))
    
    print("\nExplanation:")
    print("  Module: The root (like a .c file)")
    print("    Assign: Assignment statement")
    print("      Name: Variable 'x' (store context = we're storing to it)")
    print("      BinOp: Binary operation")
    print("        left: Constant 1")
    print("        op: Add")
    print("        right: Constant 2")
    
    # More complex example
    print("\n" + "-" * 50)
    code2 = '''
def greet(name):
    return "Hello, " + name
'''
    print(f"Source code: {code2}")
    print("AST representation:")
    tree2 = ast.parse(code2)
    print(ast.dump(tree2, indent=2))


"""
=============================================================================
STEP 3: COMPILATION TO BYTECODE
=============================================================================

Unlike C which compiles to MACHINE CODE (CPU instructions),
Python compiles to BYTECODE (Python VM instructions).

MACHINE CODE (C):
    mov eax, 1      ; Put 1 in register
    add eax, 2      ; Add 2
    mov [x], eax    ; Store in x
    
    (Executed directly by your CPU!)

BYTECODE (Python):
    LOAD_CONST 1    ; Push 1 onto stack
    LOAD_CONST 2    ; Push 2 onto stack
    BINARY_ADD      ; Pop 2 values, add, push result
    STORE_NAME x    ; Pop and store in 'x'
    
    (Executed by the Python Virtual Machine!)

The .pyc files you see are BYTECODE files!
They're cached to avoid re-parsing on next run.
"""


def show_bytecode():
    """Show Python bytecode."""
    
    print("\n" + "=" * 70)
    print("STEP 3: BYTECODE COMPILATION")
    print("=" * 70)
    
    # Simple example
    code = "x = 1 + 2"
    print(f"\nSource: {code}")
    print("\nBytecode:")
    print("-" * 50)
    
    # Compile to code object
    code_obj = compile(code, '<string>', 'exec')
    
    # Disassemble to show bytecode
    dis.dis(code_obj)
    
    print("\nExplanation:")
    print("  RESUME       : Start of code block")
    print("  LOAD_CONST 1 : Push constant 1 onto the stack")
    print("  LOAD_CONST 2 : Push constant 2 onto the stack")
    print("  BINARY_OP +  : Pop 2 values, add them, push result")
    print("  STORE_NAME x : Pop value and store in variable 'x'")
    
    # Function example
    print("\n" + "-" * 50)
    print("Function bytecode:")
    
    def add(a, b):
        return a + b
    
    print(f"\ndef add(a, b):")
    print(f"    return a + b\n")
    dis.dis(add)
    
    print("\nExplanation:")
    print("  LOAD_FAST   : Load local variable (faster than LOAD_NAME)")
    print("  BINARY_OP   : Perform binary operation")
    print("  RETURN_VALUE: Return the top of stack")


def show_pyc_files():
    """Explain .pyc bytecode cache files."""
    
    print("\n" + "=" * 70)
    print("BYTECODE CACHE FILES (.pyc)")
    print("=" * 70)
    
    print("""
When you import a module, Python:
1. Checks if .pyc exists and is up-to-date
2. If yes: loads bytecode directly (faster!)
3. If no: parses .py, compiles to bytecode, saves .pyc

Location: __pycache__/ directory

You can manually compile:
    python -m py_compile script.py
    
Or compile a whole directory:
    python -m compileall /path/to/dir

The .pyc file contains:
- Magic number (Python version identifier)
- Timestamp (to check if source changed)
- File size
- Bytecode
""")
    
    # Show __pycache__ location
    print(f"Cache directory format: __pycache__/module.cpython-{sys.version_info.major}{sys.version_info.minor}.pyc")


"""
=============================================================================
STEP 4: THE PYTHON VIRTUAL MACHINE (PVM)
=============================================================================

The PVM is a STACK-BASED virtual machine (like Java's JVM).

In C, you work with registers and memory directly.
In Python, the VM uses a STACK for operations.

Example: x = 1 + 2

PVM Execution:
    
    Stack: []
    
    LOAD_CONST 1    Stack: [1]
    LOAD_CONST 2    Stack: [1, 2]
    BINARY_ADD      Stack: [3]       # Popped 1 and 2, pushed 3
    STORE_NAME x    Stack: []        # Popped 3, stored in 'x'

This is similar to how your HP calculator works (RPN)!
And similar to how your push_swap stacks work!
"""


def demonstrate_stack_execution():
    """Demonstrate stack-based execution."""
    
    print("\n" + "=" * 70)
    print("STEP 4: PYTHON VIRTUAL MACHINE (Stack-based)")
    print("=" * 70)
    
    print("""
PVM is a STACK MACHINE. All operations use a stack.

Example: result = (a + b) * c

Let's say a=2, b=3, c=4

Bytecode:              Stack after:
-----------------------------------------
LOAD_FAST a           [2]
LOAD_FAST b           [2, 3]
BINARY_ADD            [5]           # 2+3=5
LOAD_FAST c           [5, 4]
BINARY_MULTIPLY       [20]          # 5*4=20
STORE_FAST result     []            # stored 20

Compare to C (register machine):
    mov eax, [a]      ; eax = 2
    add eax, [b]      ; eax = 5
    imul eax, [c]     ; eax = 20
    mov [result], eax ; result = 20

Stack machine = simpler, more portable
Register machine = faster, hardware-specific
""")
    
    # Show actual bytecode for this
    def compute(a, b, c):
        result = (a + b) * c
        return result
    
    print("Actual bytecode for: result = (a + b) * c")
    dis.dis(compute)


"""
=============================================================================
THE GLOBAL INTERPRETER LOCK (GIL)
=============================================================================

IMPORTANT: CPython has a GIL (Global Interpreter Lock).

In C with pthreads:
    - Multiple threads can run truly in parallel
    - You use mutexes to protect shared data
    
In Python:
    - Only ONE thread can execute Python bytecode at a time!
    - The GIL is a mutex around the entire interpreter
    - This simplifies memory management but limits parallelism

Why? 
    - CPython's memory management (reference counting) is not thread-safe
    - Adding locks everywhere would slow down single-threaded code
    - The GIL is a pragmatic trade-off

Workarounds:
    - Use multiprocessing (separate processes, no shared memory)
    - Use C extensions that release the GIL
    - Use PyPy, Jython, or other implementations without GIL
"""


def explain_gil():
    """Explain the Global Interpreter Lock."""
    
    print("\n" + "=" * 70)
    print("THE GLOBAL INTERPRETER LOCK (GIL)")
    print("=" * 70)
    
    print("""
In C (what you know):

    pthread_t t1, t2;
    pthread_create(&t1, NULL, func1, NULL);  // Real parallel execution
    pthread_create(&t2, NULL, func2, NULL);  // Both run simultaneously!
    
In Python:

    import threading
    t1 = threading.Thread(target=func1)
    t2 = threading.Thread(target=func2)
    t1.start()
    t2.start()
    
    # NOT truly parallel! GIL means only one runs at a time.
    # They take turns holding the GIL.

When is this a problem?
    - CPU-bound tasks (calculations) - GIL is a bottleneck
    - NOT a problem for I/O-bound tasks (file, network) - GIL released during I/O

Solutions:
    1. multiprocessing module - uses separate processes
    2. C extensions that release GIL
    3. async/await for I/O-bound tasks
    4. Use numpy - releases GIL for array operations
""")
    
    # Check GIL status
    print(f"\nGIL check interval: {sys.getswitchinterval()} seconds")
    print("(How often threads check if they should give up the GIL)")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    show_python_info()
    show_tokenization()
    show_ast()
    show_bytecode()
    show_pyc_files()
    demonstrate_stack_execution()
    explain_gil()
    
    print("\n" + "=" * 70)
    print("SUMMARY: C vs PYTHON EXECUTION")
    print("=" * 70)
    print("""
C:
    source.c → [gcc] → machine code → [CPU runs directly]
    
Python:
    source.py → [Lexer] → tokens
              → [Parser] → AST  
              → [Compiler] → bytecode
              → [PVM interprets bytecode]
              → [PVM makes syscalls to OS]

Key insight: The Python interpreter (CPython) is itself a C program!
When you run Python, you're running a C program that interprets your code.

Next: Let's see how Python handles memory (no malloc/free!)
""")
