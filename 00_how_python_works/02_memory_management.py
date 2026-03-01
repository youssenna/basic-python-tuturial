"""
=============================================================================
CHAPTER 02: MEMORY MANAGEMENT - STACK, HEAP, AND NO MORE MALLOC!
=============================================================================

In C, you manage memory manually:
    - Stack: local variables, automatic
    - Heap: malloc/free, your responsibility
    - Memory leaks: YOUR PROBLEM
    - Segfaults: YOUR PROBLEM
    
In Python:
    - Everything is on the heap (managed by Python)
    - Reference counting + garbage collection
    - No malloc, no free, no leaks, no segfaults!
    
But HOW does it work? Let's understand everything.

=============================================================================
C MEMORY MODEL (What you know)
=============================================================================

    HIGH MEMORY
    +------------------+
    |      Stack       |  <- Local variables, function calls
    |        ↓         |     Grows downward
    |                  |
    |        ↑         |     Grows upward
    |       Heap       |  <- malloc/free
    +------------------+
    |       BSS        |  <- Uninitialized globals
    +------------------+
    |       Data       |  <- Initialized globals
    +------------------+
    |       Text       |  <- Your compiled code
    +------------------+
    LOW MEMORY

In C:
    void foo() {
        int x = 42;           // Stack - automatic, freed when function returns
        int *p = malloc(100); // Heap - YOU must free(p)!
    }  // x is gone, but p's memory is leaked if you didn't free!

=============================================================================
PYTHON MEMORY MODEL
=============================================================================

Python has a different model:

    +------------------+
    |   Python Heap    |  <- ALL Python objects live here
    |                  |     Managed by Python's memory allocator
    |   +----------+   |
    |   | PyObject |   |  <- Every value is a PyObject
    |   +----------+   |
    |   | PyObject |   |
    |   +----------+   |
    |   |   ...    |   |
    +------------------+
    |  Python's own    |  <- The interpreter's internal data
    |  C stack/heap    |
    +------------------+

Key insight: When you write x = 42 in Python:
    1. Python allocates a PyObject on its heap
    2. The PyObject contains: type info, reference count, and the value 42
    3. The name 'x' is stored in a dictionary, pointing to this object
    4. When nothing references the object, it's garbage collected
"""

import sys
import gc
import ctypes


# =============================================================================
# EVERYTHING IS AN OBJECT
# =============================================================================

def understand_objects():
    """In Python, EVERYTHING is an object - even integers!"""
    
    print("=" * 70)
    print("EVERYTHING IS AN OBJECT")
    print("=" * 70)
    
    print("""
In C:
    int x = 42;  // x IS the value 42, stored directly in memory (4 bytes)
    
In Python:
    x = 42  // x is a REFERENCE to a PyObject containing 42
    
The PyObject structure (in CPython's C code):

    typedef struct _object {
        Py_ssize_t ob_refcnt;    // Reference count
        PyTypeObject *ob_type;   // Pointer to type object
    } PyObject;
    
    typedef struct {
        PyObject ob_base;        // Base object
        Py_ssize_t ob_size;      // For variable-size objects
    } PyVarObject;
    
    // Integer object (simplified):
    typedef struct {
        PyObject ob_base;
        long ob_ival;            // The actual integer value
    } PyLongObject;
""")
    
    # Prove everything is an object
    x = 42
    s = "hello"
    lst = [1, 2, 3]
    
    print(f"\nProof - everything has id(), type(), and size:")
    print(f"  x = 42")
    print(f"    id(x)       = {id(x)} (memory address)")
    print(f"    type(x)     = {type(x)}")
    print(f"    sys.getsizeof(x) = {sys.getsizeof(x)} bytes")
    print(f"    (Compare: C int = 4 bytes, Python int = {sys.getsizeof(x)} bytes!)")
    
    print(f"\n  s = 'hello'")
    print(f"    id(s)       = {id(s)}")
    print(f"    type(s)     = {type(s)}")
    print(f"    sys.getsizeof(s) = {sys.getsizeof(s)} bytes")
    
    print(f"\n  Even functions are objects!")
    print(f"    id(print)   = {id(print)}")
    print(f"    type(print) = {type(print)}")


# =============================================================================
# REFERENCE COUNTING
# =============================================================================

def understand_refcount():
    """Python uses reference counting for memory management."""
    
    print("\n" + "=" * 70)
    print("REFERENCE COUNTING")
    print("=" * 70)
    
    print("""
Every PyObject has a reference count (ob_refcnt).

When refcount reaches 0, the object is immediately freed!
No need for free() - Python does it automatically.

How refcount changes:
    +1: Creating a reference (assignment, function arg, adding to list)
    -1: Deleting a reference (del, leaving scope, removing from list)
""")
    
    # Demonstrate reference counting
    # Note: sys.getrefcount adds 1 because it receives a reference!
    
    print("\nDemonstration:")
    
    a = []  # Create a new list
    print(f"  a = []")
    print(f"  refcount(a) = {sys.getrefcount(a)} (includes +1 for getrefcount call)")
    
    b = a  # Another reference to same object
    print(f"  b = a")
    print(f"  refcount(a) = {sys.getrefcount(a)} (now 2 references exist)")
    
    c = a  # Another reference
    print(f"  c = a")
    print(f"  refcount(a) = {sys.getrefcount(a)}")
    
    del b  # Remove one reference
    print(f"  del b")
    print(f"  refcount(a) = {sys.getrefcount(a)}")
    
    del c  # Remove another
    print(f"  del c")
    print(f"  refcount(a) = {sys.getrefcount(a)}")
    
    # Now only 'a' references the list
    # When 'a' goes out of scope or is deleted, refcount = 0, object freed!
    
    print("""
In C, this would be like:

    typedef struct {
        int refcount;
        void *data;
    } Object;
    
    Object* create() {
        Object* obj = malloc(sizeof(Object));
        obj->refcount = 1;
        return obj;
    }
    
    void incref(Object* obj) { obj->refcount++; }
    
    void decref(Object* obj) {
        obj->refcount--;
        if (obj->refcount == 0)
            free(obj);  // Automatic!
    }
""")


# =============================================================================
# GARBAGE COLLECTION
# =============================================================================

def understand_garbage_collection():
    """Reference counting alone can't handle cycles - enter GC!"""
    
    print("\n" + "=" * 70)
    print("GARBAGE COLLECTION")
    print("=" * 70)
    
    print("""
Problem: Reference counting can't handle CYCLES!

    a = []
    b = []
    a.append(b)  # a references b
    b.append(a)  # b references a - CYCLE!
    
    del a
    del b
    
    # Both lists still have refcount = 1 (each references the other)
    # Memory leak! They'll never be freed by refcount alone.

Solution: Python has a GARBAGE COLLECTOR for cycles.

The GC uses a "generational" algorithm:
    - Generation 0: New objects (collected frequently)
    - Generation 1: Survived one collection
    - Generation 2: Long-lived objects (collected rarely)

Young objects die young - most objects are temporary!
""")
    
    # Show GC info
    print(f"GC enabled: {gc.isenabled()}")
    print(f"GC thresholds: {gc.get_threshold()}")
    print(f"  (gen0 threshold, gen1 threshold, gen2 threshold)")
    print(f"GC counts: {gc.get_count()}")
    print(f"  (objects in gen0, gen1, gen2)")
    
    # Create and break a cycle
    print("\nCreating a reference cycle:")
    
    class Node:
        def __init__(self, name):
            self.name = name
            self.ref = None
        def __del__(self):
            print(f"    Node '{self.name}' is being deleted!")
    
    a = Node("A")
    b = Node("B")
    a.ref = b
    b.ref = a  # Cycle!
    
    print(f"  Created nodes A and B with cycle: A -> B -> A")
    print(f"  refcount(a) = {sys.getrefcount(a)}")
    
    del a
    del b
    print("  Deleted a and b (but cycle keeps them alive!)")
    print("  Forcing garbage collection...")
    
    collected = gc.collect()
    print(f"  GC collected {collected} objects")
    
    print("""
Key insight: Python combines TWO strategies:
    1. Reference counting - immediate cleanup for non-cycles
    2. Garbage collection - periodic cleanup for cycles
    
Compare to C:
    - Manual: You track everything yourself
    - Memory leaks: Your responsibility to prevent
    - Use-after-free: Your bug to find
    - Tools: valgrind, AddressSanitizer
    
Compare to other languages:
    - Java: Only GC, no refcount (pauses can be long)
    - Rust: Ownership system (compile-time, no runtime cost)
    - Go: GC with low latency focus
""")


# =============================================================================
# MEMORY INTERNALS
# =============================================================================

def understand_memory_internals():
    """Deep dive into Python's memory allocator."""
    
    print("\n" + "=" * 70)
    print("PYTHON'S MEMORY ALLOCATOR")
    print("=" * 70)
    
    print("""
Python doesn't call malloc() for every object!
It has its own memory allocator hierarchy:

    +------------------------+
    |    Python Objects      |  Your code: x = 42
    +------------------------+
            |
            v
    +------------------------+
    |  Object Allocator      |  PyObject_Malloc()
    |  (for small objects)   |  Handles objects < 512 bytes
    +------------------------+
            |
            v
    +------------------------+
    |   PyMem Allocator      |  PyMem_Malloc()
    |   (raw memory)         |  General purpose
    +------------------------+
            |
            v
    +------------------------+
    |    C malloc/free       |  System allocator
    +------------------------+
            |
            v
    +------------------------+
    |   OS (brk, mmap)       |  System calls
    +------------------------+

For small objects (< 512 bytes), Python uses ARENAS and POOLS:

    ARENA (256 KB)
    +------------------------------------------+
    |  POOL (4 KB)   |  POOL (4 KB)   | ...    |
    +----------------+----------------+--------+
    |  8-byte blocks |  16-byte blocks|  ...   |
    +----------------+----------------+--------+
    
Each pool contains blocks of ONE specific size.
This reduces fragmentation and speeds up allocation!
""")
    
    # Show object sizes
    print("\nObject sizes (to understand pool allocation):")
    objects = [
        ("None", None),
        ("True", True),
        ("0", 0),
        ("42", 42),
        ("10**100", 10**100),  # Big integer
        ("''", ""),
        ("'hello'", "hello"),
        ("()", ()),
        ("(1,2,3)", (1, 2, 3)),
        ("[]", []),
        ("[1,2,3]", [1, 2, 3]),
        ("{}", {}),
        ("{'a':1}", {'a': 1}),
    ]
    
    for name, obj in objects:
        print(f"  {name:20} : {sys.getsizeof(obj):4} bytes")


# =============================================================================
# SMALL INTEGER CACHING
# =============================================================================

def understand_interning():
    """Python caches small integers and strings!"""
    
    print("\n" + "=" * 70)
    print("OBJECT INTERNING (CACHING)")
    print("=" * 70)
    
    print("""
Python caches commonly used objects to save memory:

1. SMALL INTEGERS: -5 to 256 are pre-created and reused
2. STRINGS: Some strings are "interned" (single copy)
""")
    
    # Demonstrate small integer caching
    print("\nSmall integer caching:")
    
    a = 256
    b = 256
    print(f"  a = 256, b = 256")
    print(f"  a is b: {a is b}")  # True - same object!
    print(f"  id(a) = {id(a)}, id(b) = {id(b)}")
    
    a = 257
    b = 257
    print(f"\n  a = 257, b = 257")
    print(f"  a is b: {a is b}")  # False - different objects!
    print(f"  id(a) = {id(a)}, id(b) = {id(b)}")
    
    print("""
Why cache -5 to 256?
    - These are the most commonly used integers
    - Pre-creating them saves allocation time
    - Pre-creating them saves memory (one copy each)
    
In C terms, it's like:
    // At interpreter startup:
    PyObject* small_ints[262];  // -5 to 256
    for (int i = -5; i <= 256; i++)
        small_ints[i + 5] = create_int_object(i);
    
    // When you write x = 42:
    x = small_ints[42 + 5];  // Return cached object
""")
    
    # String interning
    print("\nString interning:")
    
    s1 = "hello"
    s2 = "hello"
    print(f"  s1 = 'hello', s2 = 'hello'")
    print(f"  s1 is s2: {s1 is s2}")  # Usually True for simple strings
    
    s3 = "hello world"
    s4 = "hello world"
    print(f"\n  s3 = 'hello world', s4 = 'hello world'")
    print(f"  s3 is s4: {s3 is s4}")  # May be True or False
    
    # Force interning
    s5 = sys.intern("hello world")
    s6 = sys.intern("hello world")
    print(f"\n  Using sys.intern():")
    print(f"  s5 is s6: {s5 is s6}")  # True - forced interning


# =============================================================================
# MEMORY PROFILING
# =============================================================================

def demonstrate_memory_profiling():
    """Show how to analyze memory usage."""
    
    print("\n" + "=" * 70)
    print("MEMORY PROFILING")
    print("=" * 70)
    
    print("""
Tools for memory analysis:

1. sys.getsizeof(obj)     - Size of one object (not deep)
2. gc module              - Garbage collector interface
3. tracemalloc module     - Track memory allocations
4. memory_profiler        - Line-by-line memory usage (pip install)
5. objgraph               - Visualize object references (pip install)
""")
    
    # Demonstrate tracemalloc
    import tracemalloc
    
    tracemalloc.start()
    
    # Do some allocations
    data = []
    for i in range(10000):
        data.append([i] * 100)
    
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    print(f"\nMemory tracking with tracemalloc:")
    print(f"  Current memory: {current / 1024 / 1024:.2f} MB")
    print(f"  Peak memory:    {peak / 1024 / 1024:.2f} MB")
    
    # Show what's using memory
    print(f"\nTotal objects tracked by GC: {len(gc.get_objects())}")
    
    # Count by type
    from collections import Counter
    type_counts = Counter(type(obj).__name__ for obj in gc.get_objects())
    print("\nTop 10 object types in memory:")
    for type_name, count in type_counts.most_common(10):
        print(f"  {type_name:30} : {count}")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_objects()
    understand_refcount()
    understand_garbage_collection()
    understand_memory_internals()
    understand_interning()
    demonstrate_memory_profiling()
    
    print("\n" + "=" * 70)
    print("SUMMARY: PYTHON MEMORY vs C MEMORY")
    print("=" * 70)
    print("""
C Memory Management:
    - Stack: Automatic for locals
    - Heap: Manual with malloc/free
    - Your responsibility: No leaks, no use-after-free
    - Tools: valgrind, ASan, careful coding
    
Python Memory Management:
    - Everything is a heap-allocated PyObject
    - Reference counting for immediate cleanup
    - Garbage collection for cycle cleanup
    - Small object pools for efficiency
    - Object interning for common values
    
Trade-offs:
    - Python uses MORE memory (objects have overhead)
    - Python has NO memory bugs (leaks, segfaults)
    - Python is SLOWER (indirection, GC pauses)
    - Python is EASIER (focus on logic, not memory)
    
You CAN'T do in Python:
    - Get a raw pointer to memory
    - Manually free memory
    - Have a dangling pointer
    - Buffer overflow (safe by default)
    
Understanding C memory helps you understand:
    - WHY Python works this way
    - What the interpreter is doing under the hood
    - When Python might be slow (many small allocations)
    - How to optimize if needed
""")
