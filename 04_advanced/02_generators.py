"""
=============================================================================
LESSON 02: GENERATORS AND ITERATORS - DEEP DIVE
=============================================================================

Generators are one of Python's most powerful features for memory efficiency.
They allow you to process large data sets without loading everything into memory.

In C, you'd have to:
    - Manage state manually with structs
    - Use callbacks
    - Implement your own iteration logic

In Python, generators handle all this elegantly!

=============================================================================
"""

import sys


# =============================================================================
# THE ITERATOR PROTOCOL
# =============================================================================

def understand_iterator_protocol():
    """
    The iterator protocol is HOW Python's 'for' loop works under the hood.
    """
    
    print("=" * 70)
    print("THE ITERATOR PROTOCOL")
    print("=" * 70)
    
    print(f"""
When you write:
    for item in collection:
        process(item)

Python does this internally:
    1. iterator = iter(collection)     # Calls collection.__iter__()
    2. Loop:
       a. item = next(iterator)        # Calls iterator.__next__()
       b. process(item)
       c. Repeat until StopIteration is raised
       
An ITERABLE is any object with __iter__() method.
An ITERATOR is any object with __next__() method.

Examples:
    list is ITERABLE -> iter(list) returns an ITERATOR
    file is ITERATOR -> it has both __iter__ and __next__
""")
    
    # Manual iteration
    print("Manual iteration:")
    
    my_list = [1, 2, 3]
    print(f"  my_list = {my_list}")
    
    iterator = iter(my_list)
    print(f"  iterator = iter(my_list): {iterator}")
    
    print(f"  next(iterator) = {next(iterator)}")
    print(f"  next(iterator) = {next(iterator)}")
    print(f"  next(iterator) = {next(iterator)}")
    
    try:
        next(iterator)
    except StopIteration:
        print("  next(iterator) -> StopIteration!")
    
    print(f"""
This is exactly what 'for' does automatically!

In C, you might do:
    for (int i = 0; i < list->size; i++) {{
        process(list->items[i]);
    }}
    
Python's approach is more flexible - works with any iterable!
""")


# =============================================================================
# IMPLEMENTING AN ITERATOR
# =============================================================================

def understand_custom_iterator():
    """
    You can implement your own iterator using __iter__ and __next__.
    """
    
    print("\n" + "=" * 70)
    print("CUSTOM ITERATOR")
    print("=" * 70)
    
    class CountUp:
        """
        Iterator that counts from start to end.
        
        C equivalent:
            typedef struct s_countup {
                int current;
                int end;
            } t_countup;
            
            int countup_next(t_countup *c) {
                if (c->current >= c->end)
                    return -1;  // Signal end
                return c->current++;
            }
        """
        
        def __init__(self, start, end):
            self.current = start
            self.end = end
        
        def __iter__(self):
            """Return self - iterator is its own iterable."""
            return self
        
        def __next__(self):
            """Return next value or raise StopIteration."""
            if self.current >= self.end:
                raise StopIteration
            value = self.current
            self.current += 1
            return value
    
    print("Using custom iterator:")
    
    counter = CountUp(1, 5)
    print(f"  for n in CountUp(1, 5):")
    for n in counter:
        print(f"    {n}")
    
    print(f"""
Memory usage:
    CountUp(1, 1000000) stores just 2 integers!
    list(range(1, 1000000)) stores 1 million integers!
    
    sys.getsizeof(CountUp(1, 1000000)) = {sys.getsizeof(CountUp(1, 1000000))} bytes
    sys.getsizeof(list(range(1, 1000000))) = {sys.getsizeof(list(range(1, 1000000)))} bytes
    
This is the power of lazy evaluation!
""")


# =============================================================================
# GENERATORS - THE EASY WAY
# =============================================================================

def understand_generators():
    """
    Generators are a simple way to create iterators using 'yield'.
    """
    
    print("\n" + "=" * 70)
    print("GENERATORS")
    print("=" * 70)
    
    def count_up(start, end):
        """
        Generator function - uses 'yield' instead of 'return'.
        
        When you call this, it returns a GENERATOR OBJECT,
        not the actual values!
        """
        current = start
        while current < end:
            yield current  # Pause here, return value
            current += 1   # Resume here on next call
    
    print(f"""
Generator function with 'yield':
    
    def count_up(start, end):
        current = start
        while current < end:
            yield current
            current += 1

When you call it:
    gen = count_up(1, 5)
    type(gen) = {type(count_up(1, 5))}
    
It doesn't run the function! It creates a generator object.
The function runs step-by-step as you iterate.
""")
    
    gen = count_up(1, 5)
    print(f"  next(gen) = {next(gen)}")
    print(f"  next(gen) = {next(gen)}")
    print(f"  next(gen) = {next(gen)}")
    print(f"  next(gen) = {next(gen)}")
    
    try:
        next(gen)
    except StopIteration:
        print("  next(gen) -> StopIteration!")
    
    print("\nUsing in for loop:")
    for n in count_up(1, 5):
        print(f"    {n}")


# =============================================================================
# HOW YIELD WORKS INTERNALLY
# =============================================================================

def understand_yield_internals():
    """
    Understanding what happens when you 'yield'.
    """
    
    print("\n" + "=" * 70)
    print("HOW YIELD WORKS INTERNALLY")
    print("=" * 70)
    
    def traced_generator():
        print("    [1] Starting generator")
        yield "first"
        print("    [2] After first yield")
        yield "second"
        print("    [3] After second yield")
        yield "third"
        print("    [4] Generator finished")
    
    print("Tracing generator execution:\n")
    
    gen = traced_generator()
    print(f"  Created generator: {gen}")
    print("  (Function hasn't started running yet!)\n")
    
    print("  Calling next(gen):")
    value = next(gen)
    print(f"  Received: {value!r}\n")
    
    print("  Calling next(gen) again:")
    value = next(gen)
    print(f"  Received: {value!r}\n")
    
    print("  Calling next(gen) again:")
    value = next(gen)
    print(f"  Received: {value!r}\n")
    
    print("  Calling next(gen) one more time:")
    try:
        next(gen)
    except StopIteration:
        print("  StopIteration raised!")
    
    print(f"""
Generator state machine:

    Call count_up(1, 5):
        -> Creates generator object
        -> Remembers: current=1, end=5
        -> Points to START of function
    
    First next():
        -> Runs until 'yield current'
        -> Saves state (current=1)
        -> Returns 1
        -> Points to AFTER yield
    
    Second next():
        -> Resumes after yield
        -> current += 1 (now 2)
        -> Loop continues
        -> Reaches yield again
        -> Returns 2
    
    ...and so on...
    
    Last next() when current >= end:
        -> while condition fails
        -> Function ends
        -> Raises StopIteration

This is like a C state machine, but Python manages it!
""")


# =============================================================================
# GENERATOR EXPRESSIONS
# =============================================================================

def understand_generator_expressions():
    """
    Generator expressions are like list comprehensions, but lazy!
    """
    
    print("\n" + "=" * 70)
    print("GENERATOR EXPRESSIONS")
    print("=" * 70)
    
    # List comprehension - creates entire list in memory
    list_comp = [x ** 2 for x in range(10)]
    
    # Generator expression - lazy, creates values on demand
    gen_exp = (x ** 2 for x in range(10))
    
    print(f"""
List comprehension vs Generator expression:

    List:      [x ** 2 for x in range(10)]
    Generator: (x ** 2 for x in range(10))
    
    Just change brackets to parentheses!
    
Types:
    list_comp: {type(list_comp)}
    gen_exp: {type(gen_exp)}
    
Memory:
    list_comp: {sys.getsizeof(list_comp)} bytes (stores all values)
    gen_exp: {sys.getsizeof(gen_exp)} bytes (stores only generator state)
""")
    
    # For large data, the difference is huge!
    print("Memory comparison for 1 million items:")
    
    # DON'T actually create the list - it would use too much memory
    gen_million = (x ** 2 for x in range(1_000_000))
    print(f"  Generator for 1M items: {sys.getsizeof(gen_million)} bytes")
    print(f"  List for 1M items: ~8 MB (8 bytes × 1M)")
    
    print(f"""
When to use which:
    List comprehension:
        - Need to iterate multiple times
        - Need random access (list[i])
        - Data fits in memory
        
    Generator expression:
        - Iterate once
        - Large or infinite data
        - Memory constrained
        - Streaming/pipeline processing
""")


# =============================================================================
# GENERATOR PIPELINES
# =============================================================================

def understand_pipelines():
    """
    Generators can be chained into pipelines for efficient data processing.
    """
    
    print("\n" + "=" * 70)
    print("GENERATOR PIPELINES")
    print("=" * 70)
    
    print(f"""
Pipelines process data stream through multiple stages:
    
    source -> filter -> transform -> filter -> output
    
Each stage is a generator that pulls from the previous!
""")
    
    # Sample data
    data = [
        "Alice,25,Engineer",
        "Bob,30,Designer",
        "Charlie,22,Developer",
        "Diana,35,Manager",
        "Eve,28,Developer",
    ]
    
    # Pipeline stages
    def parse_lines(lines):
        """Parse CSV lines into dicts."""
        for line in lines:
            name, age, role = line.split(',')
            yield {'name': name, 'age': int(age), 'role': role}
    
    def filter_by_role(records, role):
        """Filter records by role."""
        for record in records:
            if record['role'] == role:
                yield record
    
    def extract_names(records):
        """Extract just the names."""
        for record in records:
            yield record['name']
    
    # Build pipeline
    print("Pipeline: source -> parse -> filter(Developer) -> extract names")
    
    pipeline = extract_names(
        filter_by_role(
            parse_lines(data),
            'Developer'
        )
    )
    
    print(f"\n  Pipeline object: {pipeline}")
    print("  Nothing has executed yet!")
    
    print("\n  Consuming pipeline:")
    for name in pipeline:
        print(f"    {name}")
    
    print(f"""
Key insight:
    - No intermediate lists are created!
    - Each record flows through the entire pipeline
    - Memory usage is constant regardless of data size
    
This is like Unix pipes:
    cat data.csv | grep Developer | cut -d, -f1
    
Same concept, same efficiency!
""")


# =============================================================================
# YIELD FROM
# =============================================================================

def understand_yield_from():
    """
    'yield from' delegates to another generator.
    """
    
    print("\n" + "=" * 70)
    print("YIELD FROM")
    print("=" * 70)
    
    def flatten_v1(nested):
        """Flatten without yield from - verbose."""
        for item in nested:
            if isinstance(item, list):
                for sub_item in flatten_v1(item):
                    yield sub_item
            else:
                yield item
    
    def flatten_v2(nested):
        """Flatten with yield from - elegant."""
        for item in nested:
            if isinstance(item, list):
                yield from flatten_v2(item)  # Delegate!
            else:
                yield item
    
    nested = [1, [2, 3, [4, 5]], 6, [7, [8, 9]]]
    
    print(f"Nested list: {nested}")
    print(f"Flattened: {list(flatten_v2(nested))}")
    
    print(f"""
'yield from' is equivalent to:
    
    for item in iterable:
        yield item
        
But it also handles:
    - Generator delegation (send, throw, close)
    - Return values from generators
    - Much more efficient!
    
Use cases:
    - Delegating to sub-generators
    - Flattening nested iterables
    - Chaining generators
""")
    
    # Chaining example
    def chain(*iterables):
        """Chain multiple iterables."""
        for it in iterables:
            yield from it
    
    result = list(chain([1, 2], [3, 4], [5, 6]))
    print(f"\nchain([1,2], [3,4], [5,6]) = {result}")


# =============================================================================
# SEND AND GENERATORS AS COROUTINES
# =============================================================================

def understand_send():
    """
    Generators can receive values via send(), making them coroutines.
    """
    
    print("\n" + "=" * 70)
    print("SEND() AND COROUTINES")
    print("=" * 70)
    
    def accumulator():
        """Generator that accumulates values sent to it."""
        total = 0
        while True:
            value = yield total  # Receive value, yield current total
            if value is None:
                break
            total += value
    
    print(f"""
Generators can RECEIVE values via send():

    def accumulator():
        total = 0
        while True:
            value = yield total  # yield AND receive!
            if value is None:
                break
            total += value
""")
    
    acc = accumulator()
    
    # Must prime the generator first
    result = next(acc)  # or acc.send(None)
    print(f"  next(acc) = {result} (initial)")
    
    result = acc.send(10)
    print(f"  acc.send(10) = {result}")
    
    result = acc.send(20)
    print(f"  acc.send(20) = {result}")
    
    result = acc.send(5)
    print(f"  acc.send(5) = {result}")
    
    print(f"""
How send() works:
    1. value = yield total
       - First, yields 'total'
       - Then PAUSES, waiting for send()
    
    2. acc.send(10)
       - Resumes generator
       - 'value' becomes 10
       - Continues until next yield
       
This makes generators into two-way communication channels!
""")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_iterator_protocol()
    understand_custom_iterator()
    understand_generators()
    understand_yield_internals()
    understand_generator_expressions()
    understand_pipelines()
    understand_yield_from()
    understand_send()
    
    print("\n" + "=" * 70)
    print("SUMMARY: GENERATORS AND ITERATORS")
    print("=" * 70)
    print("""
    Concept                 Description
    ─────────────────────────────────────────────────────────────
    Iterator protocol       __iter__ + __next__, StopIteration
    Iterable               Object with __iter__
    Iterator               Object with __next__
    Generator function     Function with 'yield'
    Generator expression   (x for x in items)
    yield                  Pause and return value
    yield from             Delegate to another generator
    send()                 Send value INTO generator
    
Memory efficiency:
    - Generators compute values ON DEMAND
    - No need to store entire sequence
    - Constant memory for any size data
    
Use cases:
    - Large files (process line by line)
    - Infinite sequences
    - Pipeline processing
    - Memory-constrained environments
    - Lazy evaluation
    
In C, you'd need:
    - Manual state machine
    - Struct to hold state
    - Explicit function to get next value
    
Python generators automate all of this!
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement a generator that reads a large file line by line:
   - Don't load entire file into memory
   - Strip whitespace from each line
   - Skip empty lines

2. Implement an infinite Fibonacci generator:
   - def fibonacci():
         yield 0, 1, 1, 2, 3, 5, 8, ...
   - Use itertools.islice to get first N

3. Implement a sliding window generator:
   - def sliding_window(iterable, n):
         yield (0,1,2), (1,2,3), (2,3,4), ...
   - Use collections.deque

4. Implement a generator pipeline for log analysis:
   - Read log file
   - Filter by level (ERROR, WARNING)
   - Parse timestamp and message
   - Group by hour

5. Implement a lazy range with step:
   - Works like range(start, stop, step)
   - But also supports float steps!

6. Implement a generator that yields all permutations:
   - Without using itertools.permutations
   - Use recursion with yield from

7. Create a coroutine-based state machine:
   - Use send() to transition states
   - Implement a simple traffic light
   - States: GREEN -> YELLOW -> RED -> GREEN

8. Implement a generator that interleaves multiple iterables:
   - interleave([1,2,3], ['a','b','c']) -> 1, 'a', 2, 'b', 3, 'c'
   - Handle different lengths
"""
