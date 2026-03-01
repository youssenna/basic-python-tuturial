"""
=============================================================================
LESSON 02: STACK AND QUEUE - THE PUSH_SWAP CONNECTION
=============================================================================

You know stacks from push_swap! Let's understand how they work in Python
and what's happening under the hood.

In C (push_swap), you implemented:
    typedef struct s_stack {
        int     *array;
        int     top;
        int     capacity;
    } t_stack;
    
    void push(t_stack *stack, int value);
    int pop(t_stack *stack);

In Python, you can use a list as a stack - but let's understand WHY
it works and what operations are O(1) vs O(n).

=============================================================================
"""

import sys
import time
from collections import deque


# =============================================================================
# LIST AS A STACK - WHAT'S HAPPENING INTERNALLY?
# =============================================================================

def understand_list_as_stack():
    """
    Python lists are DYNAMIC ARRAYS, not linked lists!
    
    In C, you might implement a stack as:
        - Linked list (each push = malloc, pop = free)
        - Dynamic array (realloc when full)
        
    Python's list is a dynamic array (like C's vector/ArrayList).
    """
    
    print("=" * 70)
    print("LIST AS A STACK - INTERNAL STRUCTURE")
    print("=" * 70)
    
    print("""
Python list internal structure (simplified):

    PyListObject:
        +------------------+
        | ob_refcnt        |  Reference count
        | ob_type          |  Points to 'list' type
        | ob_size          |  Number of elements (len)
        | allocated        |  Capacity of internal array
        | **ob_item        |  -> Array of PyObject pointers
        +------------------+
                |
                v
        +---+---+---+---+---+---+---+---+
        | * | * | * | * |   |   |   |   |  <- Pointer array
        +---+---+---+---+---+---+---+---+
          |   |   |   |
          v   v   v   v
         42  17  99   3   (actual objects on heap)

This is like C's:
    typedef struct {
        size_t  size;       // ob_size
        size_t  capacity;   // allocated
        void    **items;    // ob_item (array of pointers)
    } dynamic_array;
""")
    
    # Demonstrate internal state
    stack = []
    
    print("Let's trace list operations:\n")
    
    for i in range(10):
        old_size = sys.getsizeof(stack)
        stack.append(i)
        new_size = sys.getsizeof(stack)
        
        if new_size != old_size:
            print(f"  append({i}): size {old_size} -> {new_size} bytes (RESIZED!)")
        else:
            print(f"  append({i}): size stays {new_size} bytes")
    
    print(f"""
Notice the jumps in size? That's REALLOCATION happening!
Just like when you call realloc() in C.

Python over-allocates to make future appends O(1) amortized.
Growth pattern: 0, 4, 8, 16, 24, 32, 40, 52, 64, ...

This is why list.append() is O(1) amortized - same as push_swap!
""")


# =============================================================================
# STACK USING LIST
# =============================================================================

def understand_list_stack_operations():
    """
    Stack operations with a list and their complexity.
    """
    
    print("\n" + "=" * 70)
    print("STACK OPERATIONS - COMPLEXITY ANALYSIS")
    print("=" * 70)
    
    print("""
Stack using Python list:

    Operation           Method              Complexity
    ─────────────────────────────────────────────────────
    Push                list.append(x)      O(1) amortized
    Pop                 list.pop()          O(1)
    Peek                list[-1]            O(1)
    Is Empty            len(list) == 0      O(1)
    
WHY O(1)?
    
    append(x):
        - Add element at the end
        - Usually just increment size and set pointer
        - Occasionally needs realloc (amortized O(1))
        
    pop():
        - Remove last element
        - Just decrement size and return pointer
        - No data movement needed!
        - Memory occasionally shrinks
    
    list[-1]:
        - Direct array access: items[size - 1]
        - Just pointer arithmetic!
        
Compare to push_swap:
    sa, sb, ss - swap top two: O(1)
    pa, pb     - push from one to other: O(1)
    ra, rb, rr - rotate: O(n) if array, O(1) if deque
""")
    
    # Demonstrate
    print("Demonstration:\n")
    
    stack = []
    
    # Push
    print("  Push operations (append):")
    for x in [1, 2, 3, 4, 5]:
        stack.append(x)
        print(f"    push({x}): stack = {stack}")
    
    # Pop
    print("\n  Pop operations:")
    while stack:
        top = stack.pop()
        print(f"    pop() = {top}: stack = {stack}")


# =============================================================================
# WARNING: WRONG WAY TO USE LIST AS STACK
# =============================================================================

def understand_bad_stack_operations():
    """
    Using list.insert(0, x) and list.pop(0) is O(n) - SLOW!
    """
    
    print("\n" + "=" * 70)
    print("WARNING: DON'T USE insert(0, x) OR pop(0)!")
    print("=" * 70)
    
    print("""
WRONG WAY to use list as stack:

    stack.insert(0, x)  # Push to front - O(n)!
    stack.pop(0)        # Pop from front - O(n)!
    
Why O(n)?

    Before insert(0, 'X'):
        +---+---+---+---+
        | A | B | C |   |
        +---+---+---+---+
    
    After insert(0, 'X'):
        +---+---+---+---+
        | X | A | B | C |  <- Every element had to MOVE!
        +---+---+---+---+
    
    This is like C's:
        memmove(&arr[1], &arr[0], size * sizeof(void*));
        arr[0] = new_element;
    
    For n elements, you move n elements = O(n)
""")
    
    # Benchmark to prove it
    print("Benchmark: append vs insert(0)")
    
    sizes = [1000, 5000, 10000]
    
    for n in sizes:
        # Test append (correct way)
        stack1 = []
        start = time.perf_counter()
        for i in range(n):
            stack1.append(i)
        append_time = time.perf_counter() - start
        
        # Test insert(0) (wrong way)
        stack2 = []
        start = time.perf_counter()
        for i in range(n):
            stack2.insert(0, i)
        insert_time = time.perf_counter() - start
        
        print(f"\n  n = {n}:")
        print(f"    append():    {append_time*1000:.3f} ms")
        print(f"    insert(0):   {insert_time*1000:.3f} ms")
        print(f"    Ratio: insert is {insert_time/append_time:.1f}x slower")


# =============================================================================
# DEQUE - DOUBLE-ENDED QUEUE
# =============================================================================

def understand_deque():
    """
    collections.deque is implemented as a DOUBLY-LINKED LIST of blocks.
    It gives O(1) operations on BOTH ends!
    """
    
    print("\n" + "=" * 70)
    print("DEQUE (DOUBLE-ENDED QUEUE)")
    print("=" * 70)
    
    print("""
collections.deque is optimized for both ends:

    Operation               List        Deque
    ────────────────────────────────────────────
    append(x)              O(1)*       O(1)
    pop()                  O(1)        O(1)
    appendleft(x)          O(n)        O(1)  ← BIG DIFFERENCE!
    popleft()              O(n)        O(1)  ← BIG DIFFERENCE!
    
    * amortized
    
Internal structure of deque:

    +-------+     +-------+     +-------+
    | Block | <-> | Block | <-> | Block |
    +-------+     +-------+     +-------+
    |  ...  |     | A B C |     |  ...  |
    +-------+     +-------+     +-------+
    
    Each block holds multiple items.
    Doubly-linked allows O(1) access to both ends.
    
This is like a linked list of arrays - best of both worlds!
""")
    
    from collections import deque
    
    d = deque()
    
    print("Demonstration:\n")
    
    # Append to both ends
    print("  Operations on deque:")
    d.append('B')
    print(f"    append('B'):      {list(d)}")
    d.append('C')
    print(f"    append('C'):      {list(d)}")
    d.appendleft('A')
    print(f"    appendleft('A'):  {list(d)}")
    
    # Pop from both ends
    right = d.pop()
    print(f"    pop() = '{right}':       {list(d)}")
    left = d.popleft()
    print(f"    popleft() = '{left}':  {list(d)}")
    
    # For push_swap rotations!
    print("\n  Rotations (like push_swap ra/rra):")
    d = deque([1, 2, 3, 4, 5])
    print(f"    Initial:    {list(d)}")
    
    d.rotate(-1)  # Rotate left (like 'ra')
    print(f"    rotate(-1): {list(d)} (like 'ra')")
    
    d.rotate(1)   # Rotate right (like 'rra')
    print(f"    rotate(1):  {list(d)} (like 'rra')")
    
    print("""
For push_swap in Python, use deque!
    - rotate(-1) = ra (move first to last)
    - rotate(1)  = rra (move last to first)
    - Both are O(1)!
""")


# =============================================================================
# IMPLEMENTING A STACK CLASS
# =============================================================================

class Stack:
    """
    Stack implementation with all the push_swap operations.
    
    This is similar to what you built in C, but with Python syntax.
    """
    
    __slots__ = ['_items', '_name']
    
    def __init__(self, name='stack'):
        """
        Initialize empty stack.
        
        C equivalent:
            t_stack *new_stack(void) {
                t_stack *s = malloc(sizeof(t_stack));
                s->array = NULL;
                s->top = -1;
                s->capacity = 0;
                return s;
            }
        """
        self._items = []
        self._name = name
    
    def __len__(self):
        return len(self._items)
    
    def __repr__(self):
        return f"Stack({self._name}: {self._items})"
    
    def __iter__(self):
        """Iterate from top to bottom."""
        return reversed(self._items)
    
    def is_empty(self):
        """Check if stack is empty."""
        return len(self._items) == 0
    
    def push(self, item):
        """
        Push item onto stack. O(1) amortized.
        
        C equivalent:
            void push(t_stack *s, int value) {
                if (s->top >= s->capacity - 1)
                    resize(s);
                s->array[++s->top] = value;
            }
        """
        self._items.append(item)
    
    def pop(self):
        """
        Pop and return top item. O(1).
        
        C equivalent:
            int pop(t_stack *s) {
                if (s->top < 0)
                    return ERROR;
                return s->array[s->top--];
            }
        """
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()
    
    def peek(self):
        """Return top item without removing. O(1)."""
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]
    
    def swap(self):
        """
        Swap top two elements (like push_swap's sa/sb). O(1).
        
        C equivalent:
            void swap(t_stack *s) {
                if (s->top < 1)
                    return;
                int temp = s->array[s->top];
                s->array[s->top] = s->array[s->top - 1];
                s->array[s->top - 1] = temp;
            }
        """
        if len(self._items) < 2:
            return
        self._items[-1], self._items[-2] = self._items[-2], self._items[-1]


class PushSwapStack:
    """
    Stack optimized for push_swap operations using deque.
    All operations are O(1)!
    """
    
    __slots__ = ['_items', '_name']
    
    def __init__(self, name='stack', items=None):
        self._items = deque(items) if items else deque()
        self._name = name
    
    def __len__(self):
        return len(self._items)
    
    def __repr__(self):
        return f"{self._name}: {list(self._items)}"
    
    def __iter__(self):
        return iter(self._items)
    
    def is_empty(self):
        return len(self._items) == 0
    
    def push(self, item):
        """Push to top (front of deque). O(1)."""
        self._items.appendleft(item)
    
    def pop(self):
        """Pop from top (front of deque). O(1)."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.popleft()
    
    def peek(self):
        """Peek at top. O(1)."""
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[0]
    
    def swap(self):
        """sa/sb: Swap first 2 elements. O(1)."""
        if len(self._items) < 2:
            return
        self._items[0], self._items[1] = self._items[1], self._items[0]
    
    def rotate(self):
        """ra/rb: First element becomes last. O(1)."""
        if len(self._items) < 2:
            return
        self._items.rotate(-1)
    
    def reverse_rotate(self):
        """rra/rrb: Last element becomes first. O(1)."""
        if len(self._items) < 2:
            return
        self._items.rotate(1)


def demo_push_swap():
    """Demonstrate push_swap operations."""
    
    print("\n" + "=" * 70)
    print("PUSH_SWAP SIMULATION")
    print("=" * 70)
    
    a = PushSwapStack('a', [3, 2, 5, 1, 4])
    b = PushSwapStack('b')
    
    def show():
        print(f"    {a}")
        print(f"    {b}")
    
    print("\nInitial state:")
    show()
    
    print("\nsa (swap top 2 of a):")
    a.swap()
    show()
    
    print("\npb (push from a to b):")
    b.push(a.pop())
    show()
    
    print("\nra (rotate a):")
    a.rotate()
    show()
    
    print("\nrra (reverse rotate a):")
    a.reverse_rotate()
    show()


# =============================================================================
# QUEUE IMPLEMENTATION
# =============================================================================

class Queue:
    """
    FIFO Queue - First In, First Out.
    
    Use deque for O(1) on both ends!
    
    In C, you'd implement this as:
        - Linked list (O(1) enqueue and dequeue)
        - Circular buffer (O(1) amortized)
    """
    
    __slots__ = ['_items']
    
    def __init__(self):
        self._items = deque()
    
    def __len__(self):
        return len(self._items)
    
    def __repr__(self):
        return f"Queue({list(self._items)})"
    
    def is_empty(self):
        return len(self._items) == 0
    
    def enqueue(self, item):
        """
        Add item to back of queue. O(1).
        
        C equivalent:
            void enqueue(t_queue *q, int value) {
                t_node *new = new_node(value);
                if (q->tail)
                    q->tail->next = new;
                else
                    q->head = new;
                q->tail = new;
            }
        """
        self._items.append(item)
    
    def dequeue(self):
        """
        Remove and return front item. O(1).
        
        C equivalent:
            int dequeue(t_queue *q) {
                t_node *temp = q->head;
                int value = temp->value;
                q->head = temp->next;
                if (!q->head)
                    q->tail = NULL;
                free(temp);
                return value;
            }
        """
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()
    
    def peek(self):
        """Return front item without removing. O(1)."""
        if self.is_empty():
            raise IndexError("peek at empty queue")
        return self._items[0]


def demo_queue():
    """Demonstrate queue operations."""
    
    print("\n" + "=" * 70)
    print("QUEUE DEMONSTRATION")
    print("=" * 70)
    
    q = Queue()
    
    print("\nEnqueue operations:")
    for x in ['A', 'B', 'C', 'D']:
        q.enqueue(x)
        print(f"  enqueue('{x}'): {q}")
    
    print("\nDequeue operations:")
    while not q.is_empty():
        front = q.dequeue()
        print(f"  dequeue() = '{front}': {q}")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_list_as_stack()
    understand_list_stack_operations()
    understand_bad_stack_operations()
    understand_deque()
    demo_push_swap()
    demo_queue()
    
    print("\n" + "=" * 70)
    print("SUMMARY: STACK & QUEUE")
    print("=" * 70)
    print("""
    Data Structure      Best Implementation     Operations
    ─────────────────────────────────────────────────────────────
    Stack (LIFO)        list                    append/pop = O(1)
    Stack (push_swap)   deque                   all operations O(1)
    Queue (FIFO)        deque                   append/popleft = O(1)
    
Key takeaways:
    1. list.append() and list.pop() are O(1) - use for stack
    2. list.insert(0) and list.pop(0) are O(n) - AVOID!
    3. deque gives O(1) on BOTH ends
    4. For push_swap operations, use deque with rotate()
    
C vs Python:
    - No manual memory management
    - No capacity tracking (automatic resizing)
    - Same algorithmic complexity
    - Choose the right data structure!
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement a push_swap checker:
   - Read operations from stdin
   - Apply them to stacks
   - Check if stack_a is sorted and stack_b is empty

2. Implement a push_swap solver:
   - Take unsorted numbers
   - Output minimal operations to sort
   - Start with simple algorithm, optimize later

3. Implement bracket matching:
   - Check if brackets are balanced: "([{}])" -> True
   - Use a stack
   - Handle (), [], {}

4. Implement evaluate postfix expression:
   - "3 4 + 2 *" = (3 + 4) * 2 = 14
   - Use a stack

5. Implement a printer queue simulation:
   - Jobs have priority (1-5)
   - Higher priority prints first
   - Use multiple queues or priority queue

6. Implement MinStack:
   - push, pop, top in O(1)
   - getMin() also in O(1)
   - Track minimum as you go

7. Benchmark deque vs list:
   - Compare rotate operations
   - Compare front insertions/deletions
   - Visualize the difference
"""
