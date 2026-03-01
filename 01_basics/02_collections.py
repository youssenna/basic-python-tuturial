"""
=============================================================================
LESSON 02: COLLECTIONS - HOW THEY WORK INTERNALLY
=============================================================================

In C, you have arrays:
    int arr[10];           // Fixed size, same type
    arr[0] = 42;           // Direct memory access
    
In Python, you have multiple collection types:
    - list   (dynamic array, like C's realloc'd arrays)
    - tuple  (immutable sequence)
    - dict   (hash table, like your hash map project!)
    - set    (hash set)

Let's understand HOW each one works internally!
"""

import sys
from collections import deque


# =============================================================================
# LISTS - DYNAMIC ARRAYS
# =============================================================================

def understand_lists():
    """
    Python lists are DYNAMIC ARRAYS - like malloc + realloc in C.
    
    In C:
        int *arr = malloc(10 * sizeof(int));
        // Need more space?
        arr = realloc(arr, 20 * sizeof(int));
        
    In Python:
        lst = []           # Start empty
        lst.append(42)     # Grows automatically!
        
    HOW IT WORKS:
        - List stores a pointer to an array of PyObject pointers
        - When array is full, allocates NEW larger array (over-allocates!)
        - Copies pointers to new array
        - Old array is freed
    """
    
    print("=" * 70)
    print("LISTS - DYNAMIC ARRAYS")
    print("=" * 70)
    
    print("""
Internal structure:

    PyListObject:
    +------------------+
    | ob_refcnt        |
    | ob_type          |
    | ob_size          |  <- Number of elements
    | allocated        |  <- Allocated slots (>= ob_size)
    | *ob_item         |  <- Pointer to array of pointers
    +------------------+
              |
              v
    +------+------+------+------+------+------+
    | ptr0 | ptr1 | ptr2 | NULL | NULL | NULL |  <- Over-allocated!
    +------+------+------+------+------+------+
       |      |      |
       v      v      v
      42    "hi"   [1,2]    <- Different types allowed!
""")
    
    # Show growth pattern
    print("List growth demonstration:")
    lst = []
    last_size = 0
    
    for i in range(20):
        lst.append(i)
        current_size = sys.getsizeof(lst)
        if current_size != last_size:
            print(f"  len={len(lst):2d}, size={current_size} bytes (grew!)")
            last_size = current_size
    
    print("""
Notice: Size doesn't increase every append!
Python OVER-ALLOCATES to amortize resize cost.

Growth pattern: 0, 4, 8, 16, 24, 32, 40, 52, 64, ...
Formula (approximately): new_size = old_size + (old_size >> 3) + 6
""")
    
    # Time complexity
    print("\nTime Complexity (Big O):")
    print("""
    Operation          Python List    C Array
    ─────────────────────────────────────────
    Index access       O(1)           O(1)
    Append            *O(1)           N/A (fixed size)
    Insert at start    O(n)           O(n)
    Insert at middle   O(n)           O(n)
    Delete by index    O(n)           O(n)
    Search             O(n)           O(n)
    
    *Amortized O(1) - usually O(1), occasionally O(n) when resizing
""")
    
    # List operations
    print("\nList operations:")
    lst = [1, 2, 3, 4, 5]
    print(f"lst = {lst}")
    print(f"  lst[0]     = {lst[0]}       # Index: O(1)")
    print(f"  lst[-1]    = {lst[-1]}       # Negative index")
    print(f"  lst[1:3]   = {lst[1:3]}    # Slice (creates new list!)")
    print(f"  lst[::-1]  = {lst[::-1]}  # Reverse (new list)")
    print(f"  len(lst)   = {len(lst)}       # O(1) - size is stored")
    print(f"  3 in lst   = {3 in lst}   # O(n) - must search")
    
    # List is mutable!
    print("\nLists are MUTABLE:")
    lst = [1, 2, 3]
    print(f"  lst = {lst}, id = {id(lst)}")
    lst[0] = 999
    print(f"  lst[0] = 999")
    print(f"  lst = {lst}, id = {id(lst)}  # Same object!")
    
    lst.append(4)
    print(f"  lst.append(4)")
    print(f"  lst = {lst}, id = {id(lst)}  # Still same object!")


def understand_list_vs_array():
    """Compare Python list to C array."""
    
    print("\n" + "=" * 70)
    print("PYTHON LIST vs C ARRAY")
    print("=" * 70)
    
    print("""
C Array:
    int arr[5] = {1, 2, 3, 4, 5};
    
    Memory (contiguous integers):
    +---+---+---+---+---+
    | 1 | 2 | 3 | 4 | 5 |  <- Actual values stored
    +---+---+---+---+---+
    
    - Fixed size
    - Single type
    - Values stored directly
    - Very cache-friendly (data is contiguous)
    - sizeof(arr) = 5 * sizeof(int) = 20 bytes

Python List:
    lst = [1, 2, 3, 4, 5]
    
    Memory (array of pointers):
    +-----+-----+-----+-----+-----+
    | ptr | ptr | ptr | ptr | ptr |  <- Pointers to PyObjects
    +-----+-----+-----+-----+-----+
       |     |     |     |     |
       v     v     v     v     v
      [1]   [2]   [3]   [4]   [5]   <- Each is a PyObject!
    
    - Dynamic size
    - Any types can mix
    - Pointers to objects
    - Less cache-friendly (data scattered in memory)
    - Much more memory used!
""")
    
    lst = [1, 2, 3, 4, 5]
    print(f"Memory usage:")
    print(f"  C: 5 * sizeof(int) = ~20 bytes")
    print(f"  Python list object: {sys.getsizeof(lst)} bytes")
    print(f"  Plus each integer object: {sys.getsizeof(1)} bytes each")
    print(f"  Total: ~{sys.getsizeof(lst) + 5 * sys.getsizeof(1)} bytes")


# =============================================================================
# TUPLES - IMMUTABLE SEQUENCES
# =============================================================================

def understand_tuples():
    """
    Tuples are IMMUTABLE lists.
    
    Why use them?
        - Can be dictionary keys (lists can't!)
        - Safer - can't be accidentally modified
        - Slightly more memory efficient
        - Slightly faster (no need for resize logic)
    """
    
    print("\n" + "=" * 70)
    print("TUPLES - IMMUTABLE SEQUENCES")
    print("=" * 70)
    
    print("""
Tuple vs List:

    List:                    Tuple:
    lst = [1, 2, 3]         tup = (1, 2, 3)
    lst[0] = 99  # OK!      tup[0] = 99  # ERROR!
    lst.append(4)  # OK!    No append method!
    
Why tuples exist:
    1. Dictionary keys must be hashable (immutable)
    2. Function arguments/returns often use tuples
    3. Named tuples for structured data
    4. Slightly more memory efficient
""")
    
    lst = [1, 2, 3]
    tup = (1, 2, 3)
    
    print(f"Memory comparison:")
    print(f"  list [1, 2, 3]: {sys.getsizeof(lst)} bytes")
    print(f"  tuple (1, 2, 3): {sys.getsizeof(tup)} bytes")
    print(f"  (Tuple is slightly smaller - no resize overhead)")
    
    # Tuple unpacking
    print("\nTuple unpacking (very Pythonic!):")
    print("""
In C:
    int arr[3] = {1, 2, 3};
    int a = arr[0];
    int b = arr[1];
    int c = arr[2];
    
In Python:
    a, b, c = (1, 2, 3)  # Unpacking!
    
    # Swap without temp variable:
    a, b = b, a
    
    # Extended unpacking:
    first, *rest = [1, 2, 3, 4, 5]  # first=1, rest=[2,3,4,5]
    first, *middle, last = [1, 2, 3, 4, 5]  # first=1, middle=[2,3,4], last=5
""")
    
    # Demonstrate
    a, b, c = (1, 2, 3)
    print(f"  a, b, c = (1, 2, 3)")
    print(f"  a={a}, b={b}, c={c}")
    
    a, b = 1, 2
    print(f"\n  a, b = 1, 2  ->  a={a}, b={b}")
    a, b = b, a
    print(f"  a, b = b, a  ->  a={a}, b={b}  (swapped!)")


# =============================================================================
# DICTIONARIES - HASH TABLES
# =============================================================================

def understand_dicts():
    """
    Python dicts are HASH TABLES - you might have built one in C!
    
    In C:
        struct entry {
            char *key;
            void *value;
            struct entry *next;  // For collision handling
        };
        
        struct hashtable {
            struct entry **buckets;
            size_t size;
        };
        
    Python's dict is similar but more sophisticated:
        - Open addressing (not chaining)
        - Compact dict since Python 3.6
        - Maintains insertion order!
    """
    
    print("\n" + "=" * 70)
    print("DICTIONARIES - HASH TABLES")
    print("=" * 70)
    
    print("""
How hash tables work (you might know from C!):

    1. hash(key) -> integer
    2. index = hash % table_size
    3. Store at table[index]
    
    Collision handling:
    - C often uses chaining (linked lists)
    - Python uses open addressing (probing)
    
    Internal structure (simplified):
    
    d = {"cat": 1, "dog": 2}
    
    Hash indices:          Entries:
    +-------+             +-------+-------+
    | idx 0 | -------->   | "cat" |   1   |
    +-------+             +-------+-------+
    | idx 1 | (empty)
    +-------+             +-------+-------+
    | idx 2 | -------->   | "dog" |   2   |
    +-------+             +-------+-------+
    | ...   |
""")
    
    # Hash function
    print("Hash function:")
    keys = ["hello", "world", 42, (1, 2, 3)]
    for k in keys:
        print(f"  hash({k!r:15}) = {hash(k)}")
    
    print("\nWhy some things can't be dict keys:")
    print("  Lists are mutable, so hash would change -> can't be keys!")
    print("  dict[[1,2,3]] = 'x'  # TypeError: unhashable type: 'list'")
    print("  Tuples are immutable, so they CAN be keys!")
    
    # Time complexity
    print("\nTime Complexity:")
    print("""
    Operation          Dict           C Array by index
    ─────────────────────────────────────────────────
    Get by key         O(1) avg       N/A
    Set key            O(1) avg       N/A
    Delete key         O(1) avg       N/A
    Check if key       O(1) avg       O(n) search
    
    (O(n) worst case when many collisions, but rare with good hash)
""")
    
    # Dict operations
    print("Dict operations:")
    d = {"name": "Alice", "age": 25, "city": "Paris"}
    print(f"d = {d}")
    print(f"  d['name']      = {d['name']}  # O(1) lookup")
    print(f"  d.get('job')   = {d.get('job')}     # Returns None if missing")
    print(f"  d.get('job', 'N/A') = {d.get('job', 'N/A')}  # Default value")
    print(f"  'age' in d     = {'age' in d}    # O(1) check")
    print(f"  d.keys()       = {list(d.keys())}")
    print(f"  d.values()     = {list(d.values())}")
    print(f"  d.items()      = {list(d.items())}")
    
    # Dict preserves insertion order (Python 3.7+)
    print("\nDict preserves insertion order (since Python 3.7):")
    print("  This was NOT guaranteed in older Python versions!")


# =============================================================================
# SETS - HASH SETS
# =============================================================================

def understand_sets():
    """
    Sets are like dicts but only keys, no values.
    Also a hash table internally!
    
    Perfect for:
        - Removing duplicates
        - Fast membership testing
        - Set operations (union, intersection, etc.)
    """
    
    print("\n" + "=" * 70)
    print("SETS - HASH SETS")
    print("=" * 70)
    
    print("""
Set = dict with only keys, no values

    In C, you might implement as:
        struct hashset {
            struct entry **buckets;  // Just keys, no values
            size_t size;
        };
    
    Python set is similar to dict internally.
""")
    
    # Creating sets
    print("Creating sets:")
    s1 = {1, 2, 3, 4, 5}
    s2 = set([1, 2, 2, 3, 3, 3])  # Duplicates removed!
    print(f"  s1 = {{1, 2, 3, 4, 5}}")
    print(f"  s2 = set([1, 2, 2, 3, 3, 3]) = {s2}")
    print(f"  Empty set: set() (NOT {{}} - that's an empty dict!)")
    
    # Set operations
    print("\nSet operations:")
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print(f"  a = {a}")
    print(f"  b = {b}")
    print(f"  a | b (union)        = {a | b}")
    print(f"  a & b (intersection) = {a & b}")
    print(f"  a - b (difference)   = {a - b}")
    print(f"  a ^ b (symmetric)    = {a ^ b}")
    
    # Fast membership
    print("\nFast membership testing:")
    print("  5 in {1,2,3,4,5}  # O(1)!")
    print("  5 in [1,2,3,4,5]  # O(n) - must search")
    
    # Use case: remove duplicates
    print("\nCommon use case - remove duplicates:")
    lst = [1, 2, 2, 3, 3, 3, 4]
    unique = list(set(lst))
    print(f"  list(set([1, 2, 2, 3, 3, 3, 4])) = {unique}")


# =============================================================================
# SLICING
# =============================================================================

def understand_slicing():
    """
    Slicing is one of Python's most powerful features!
    
    In C:
        You'd need to manually copy elements to a new array.
        
    In Python:
        lst[start:stop:step] - clean and powerful!
    """
    
    print("\n" + "=" * 70)
    print("SLICING - POWERFUL INDEXING")
    print("=" * 70)
    
    print("""
Slice syntax: sequence[start:stop:step]
    - start: Beginning index (inclusive)
    - stop:  Ending index (exclusive)
    - step:  Step size (default 1)
    
All are optional!
""")
    
    lst = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"lst = {lst}")
    
    print(f"\nBasic slicing:")
    print(f"  lst[2:5]   = {lst[2:5]}      # Elements 2, 3, 4")
    print(f"  lst[:3]    = {lst[:3]}       # First 3")
    print(f"  lst[7:]    = {lst[7:]}       # From 7 to end")
    print(f"  lst[:]     = {lst[:]}     # Copy entire list!")
    
    print(f"\nNegative indices:")
    print(f"  lst[-1]    = {lst[-1]}         # Last element")
    print(f"  lst[-3:]   = {lst[-3:]}       # Last 3")
    print(f"  lst[:-2]   = {lst[:-2]}  # All except last 2")
    
    print(f"\nWith step:")
    print(f"  lst[::2]   = {lst[::2]}    # Every other")
    print(f"  lst[1::2]  = {lst[1::2]}    # Odd indices")
    print(f"  lst[::-1]  = {lst[::-1]}  # Reversed!")
    
    print("""
In C, reversing would be:
    for (int i = 0; i < n/2; i++) {
        int temp = arr[i];
        arr[i] = arr[n-1-i];
        arr[n-1-i] = temp;
    }
    
In Python:
    reversed_lst = lst[::-1]  # That's it!
""")


# =============================================================================
# LIST COMPREHENSIONS
# =============================================================================

def understand_comprehensions():
    """
    List comprehensions - Pythonic way to create lists!
    
    In C:
        int squares[10];
        for (int i = 0; i < 10; i++)
            squares[i] = i * i;
            
    In Python:
        squares = [i * i for i in range(10)]
    """
    
    print("\n" + "=" * 70)
    print("LIST COMPREHENSIONS")
    print("=" * 70)
    
    print("""
List comprehension syntax:
    [expression for item in iterable if condition]
    
Compare with C loop:
    C:
        int squares[10];
        for (int i = 0; i < 10; i++)
            squares[i] = i * i;
            
    Python:
        squares = [i * i for i in range(10)]
""")
    
    # Examples
    print("Examples:")
    
    squares = [i * i for i in range(10)]
    print(f"  [i * i for i in range(10)] = {squares}")
    
    evens = [i for i in range(20) if i % 2 == 0]
    print(f"  [i for i in range(20) if i % 2 == 0] = {evens}")
    
    words = ["hello", "world", "python"]
    upper = [w.upper() for w in words]
    print(f"  [w.upper() for w in words] = {upper}")
    
    # Dict comprehension
    print("\nDict comprehension:")
    sq_dict = {i: i*i for i in range(5)}
    print(f"  {{i: i*i for i in range(5)}} = {sq_dict}")
    
    # Set comprehension
    print("\nSet comprehension:")
    sq_set = {i % 3 for i in range(10)}
    print(f"  {{i % 3 for i in range(10)}} = {sq_set}")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_lists()
    understand_list_vs_array()
    understand_tuples()
    understand_dicts()
    understand_sets()
    understand_slicing()
    understand_comprehensions()
    
    print("\n" + "=" * 70)
    print("SUMMARY: WHEN TO USE WHAT")
    print("=" * 70)
    print("""
    Collection   | Use when you need...
    ─────────────┼──────────────────────────────────────
    list         | Ordered, mutable, indexed access
    tuple        | Ordered, immutable, dict keys, unpacking
    dict         | Key-value pairs, fast lookup by key
    set          | Unique values, fast membership, set math
    
    Time Complexity Comparison:
    
    Operation    | list  | dict/set | Notes
    ─────────────┼───────┼──────────┼──────────────────
    Index        | O(1)  | N/A      | lst[i]
    Lookup       | O(n)  | O(1)     | x in collection
    Append       | O(1)* | N/A      | *amortized
    Insert       | O(n)  | O(1)     | dict/set: add()
    Delete       | O(n)  | O(1)     | 
    
    Memory: list < set ≈ dict (hash tables have overhead)
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement a simple hash table in Python (like you might have in C)
   - Use a list of buckets
   - Implement put(key, value), get(key), delete(key)
   - Handle collisions with chaining

2. Given a list, remove all duplicates while preserving order.
   (Hint: both set() and dict.fromkeys() can help)

3. Flatten a nested list [[1,2], [3,4], [5,6]] into [1,2,3,4,5,6]
   using list comprehension.

4. Create a dict that maps each word in a sentence to its length.
   "hello world python" -> {"hello": 5, "world": 5, "python": 6}

5. Find all common elements between two lists using sets.

6. Implement a function that groups a list of tuples by first element:
   [(1, 'a'), (2, 'b'), (1, 'c')] -> {1: ['a', 'c'], 2: ['b']}

7. Compare the memory usage of:
   - A list of 1000 integers
   - A tuple of 1000 integers
   - A set of 1000 integers
   
   Use sys.getsizeof() and explain the differences.
"""


