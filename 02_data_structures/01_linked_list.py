"""
=============================================================================
LESSON 01: LINKED LISTS - PYTHON vs C DEEP DIVE
=============================================================================

You've built linked lists in C with malloc, pointers, and manual memory.
Let's understand EXACTLY how this translates to Python.

In C, your node looked like this:
    typedef struct s_node {
        void            *data;
        struct s_node   *next;
    } t_node;
    
    t_node *new_node(void *data) {
        t_node *node = malloc(sizeof(t_node));
        if (!node)
            return (NULL);
        node->data = data;
        node->next = NULL;
        return (node);
    }

In Python, the SAME memory layout exists under the hood!
But Python manages it for you.

=============================================================================
"""

import sys
import ctypes


# =============================================================================
# UNDERSTANDING NODE MEMORY LAYOUT
# =============================================================================

def understand_node_memory():
    """
    A Python object has hidden fields, just like your C struct!
    
    Your C struct:
        struct s_node {
            void            *data;      // 8 bytes (pointer)
            struct s_node   *next;      // 8 bytes (pointer)
        };
        // Total: 16 bytes
        
    Python object (PyObject):
        struct _object {
            Py_ssize_t      ob_refcnt;  // 8 bytes (reference count)
            PyTypeObject    *ob_type;   // 8 bytes (pointer to type)
            // ... your data follows ...
        };
        
    So a Python Node object has:
        - 8 bytes: reference count
        - 8 bytes: pointer to Node class
        - 8 bytes: pointer to __dict__ (attribute storage)
        - 8 bytes: pointer to __weakref__
        - Your actual attributes (data, next) are in __dict__
    """
    
    print("=" * 70)
    print("NODE MEMORY LAYOUT")
    print("=" * 70)
    
    # Simple node class
    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None
    
    node = Node(42)
    
    print(f"""
Creating: node = Node(42)

Memory inspection:
    id(node) = {id(node)} (memory address)
    sys.getsizeof(node) = {sys.getsizeof(node)} bytes (basic object overhead)
    
But wait - where are data and next stored?
    
    node.__dict__ = {node.__dict__}
    sys.getsizeof(node.__dict__) = {sys.getsizeof(node.__dict__)} bytes
    
Total memory for node object: ~{sys.getsizeof(node) + sys.getsizeof(node.__dict__)} bytes

Compare to C:
    sizeof(t_node) = 16 bytes (just two pointers!)
    
Python nodes are HEAVIER because:
    1. Reference counting overhead
    2. Type pointer
    3. Dictionary for attributes
    4. Each attribute is also an object!
""")
    
    print(f"""
Let's trace the pointers:
    
    node is at:           {hex(id(node))}
    node.__dict__ is at:  {hex(id(node.__dict__))}
    node.data (42) is at: {hex(id(node.data))}
    node.next (None) at:  {hex(id(node.next))}
    
In C you'd have:
    node->data pointing directly to memory containing 42
    node->next = NULL (0x0)
    
In Python:
    node has a __dict__ that maps "data" -> PyObject(42)
                              and "next" -> None object
""")


# =============================================================================
# WHY NO MALLOC/FREE?
# =============================================================================

def understand_no_malloc():
    """
    In C:
        t_node *node = malloc(sizeof(t_node));
        // ... use node ...
        free(node);  // YOU must do this!
        
    In Python:
        node = Node(data)
        # ... use node ...
        # No free() needed! Why?
    """
    
    print("\n" + "=" * 70)
    print("WHY NO MALLOC/FREE?")
    print("=" * 70)
    
    print("""
Python uses REFERENCE COUNTING for memory management.

Every object has a hidden counter:
    - Counter increases when something references it
    - Counter decreases when reference goes away
    - When counter hits 0, memory is freed automatically!

Let's see it in action:
""")
    
    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None
        
        def __del__(self):
            """Called when object is being garbage collected!"""
            print(f"    [GC] Node({self.data}) is being freed!")
    
    print("Creating node = Node(1):")
    node = Node(1)
    print(f"    sys.getrefcount(node) = {sys.getrefcount(node)}")
    print("    (Shows 2 because getrefcount itself creates a reference)")
    
    print("\nCreating another_ref = node:")
    another_ref = node
    print(f"    sys.getrefcount(node) = {sys.getrefcount(node)}")
    
    print("\nDeleting another_ref:")
    del another_ref
    print(f"    sys.getrefcount(node) = {sys.getrefcount(node)}")
    
    print("\nDeleting node (last reference):")
    del node
    print("    (Node was automatically freed!)")
    
    print("""
In C, forgetting free() causes MEMORY LEAKS.
In Python, memory is freed automatically when nothing references it!

But there's a catch: CIRCULAR REFERENCES...
""")


# =============================================================================
# CIRCULAR REFERENCES
# =============================================================================

def understand_circular_references():
    """
    What if two nodes point to each other?
    
    In C:
        node_a->next = node_b;
        node_b->next = node_a;
        // If you lose the pointers, you have a memory leak!
        // You must manually break the cycle before freeing.
        
    In Python:
        node_a.next = node_b
        node_b.next = node_a
        # Reference counting alone can't handle this!
        # But Python has a CYCLE DETECTOR (garbage collector)
    """
    
    print("\n" + "=" * 70)
    print("CIRCULAR REFERENCES")
    print("=" * 70)
    
    import gc
    
    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None
    
    print("""
Creating a circular reference:
    node_a = Node('A')
    node_b = Node('B')
    node_a.next = node_b
    node_b.next = node_a  # Circular!
    
    If we delete node_a and node_b, can they be freed?
    - node_a still has refcount >= 1 (node_b.next points to it)
    - node_b still has refcount >= 1 (node_a.next points to it)
    - Neither can be freed by reference counting alone!
""")
    
    node_a = Node('A')
    node_b = Node('B')
    node_a.next = node_b
    node_b.next = node_a
    
    print(f"Before del: gc.get_count() = {gc.get_count()}")
    print("(Counts for generation 0, 1, 2 garbage collection)")
    
    del node_a
    del node_b
    
    print(f"After del: gc.get_count() = {gc.get_count()}")
    print("\nRunning gc.collect()...")
    collected = gc.collect()
    print(f"gc.collect() freed {collected} objects")
    
    print("""
Python's garbage collector runs periodically to detect cycles.
It can find and free circular references!

This is why you don't need to worry about circular linked lists
leaking memory in Python (unlike C where you must be careful).
""")


# =============================================================================
# IMPLEMENTING A LINKED LIST
# =============================================================================

class Node:
    """
    A node in a linked list.
    
    Memory layout (conceptually):
        +------------------+
        | ob_refcnt: 8B    |  <- Reference count
        | ob_type: 8B      |  <- Points to Node class object
        | __dict__: 8B     |  -> { 'data': obj, 'next': Node|None }
        | __weakref__: 8B  |
        +------------------+
    
    Compare to C:
        +------------------+
        | data: 8B         |  <- Pointer to data
        | next: 8B         |  <- Pointer to next node
        +------------------+
    """
    
    __slots__ = ['data', 'next']  # Optimization: avoid __dict__!
    
    def __init__(self, data):
        """
        C equivalent:
            t_node *node = malloc(sizeof(t_node));
            if (!node)
                return (NULL);
            node->data = data;
            node->next = NULL;
            return (node);
        
        Python: No malloc needed, no NULL check needed!
        (If memory allocation fails, Python raises MemoryError)
        """
        self.data = data
        self.next = None
    
    def __repr__(self):
        return f"Node({self.data!r})"


def understand_slots():
    """
    __slots__ is an optimization that makes Python objects more C-like!
    """
    
    print("\n" + "=" * 70)
    print("__slots__ OPTIMIZATION")
    print("=" * 70)
    
    class NodeWithDict:
        def __init__(self, data):
            self.data = data
            self.next = None
    
    class NodeWithSlots:
        __slots__ = ['data', 'next']
        
        def __init__(self, data):
            self.data = data
            self.next = None
    
    n1 = NodeWithDict(42)
    n2 = NodeWithSlots(42)
    
    print(f"""
Without __slots__:
    Attributes stored in __dict__: {n1.__dict__}
    sys.getsizeof(n1) = {sys.getsizeof(n1)} bytes
    
With __slots__:
    No __dict__! Attributes stored directly in object.
    sys.getsizeof(n2) = {sys.getsizeof(n2)} bytes
    
Using __slots__:
    - Saves memory (no __dict__)
    - Faster attribute access
    - More like C structs!
    - But: can't add new attributes dynamically
""")


class LinkedList:
    """
    Singly linked list implementation.
    
    Compare to your C implementation:
        typedef struct s_list {
            t_node  *head;
            size_t  size;
        } t_list;
    """
    
    __slots__ = ['head', '_size']
    
    def __init__(self):
        """
        C equivalent:
            t_list *list = malloc(sizeof(t_list));
            list->head = NULL;
            list->size = 0;
            return (list);
        """
        self.head = None
        self._size = 0
    
    def __len__(self):
        """
        Return size in O(1).
        
        C equivalent:
            return (list->size);
        """
        return self._size
    
    def __repr__(self):
        """Visual representation for debugging."""
        if not self.head:
            return "LinkedList([])"
        
        nodes = []
        current = self.head
        while current:
            nodes.append(repr(current.data))
            current = current.next
        return f"LinkedList([{' -> '.join(nodes)}])"
    
    # =========================================================================
    # INSERTION OPERATIONS
    # =========================================================================
    
    def push_front(self, data):
        """
        Add element at the beginning. O(1)
        
        C equivalent (ft_lstadd_front):
            void ft_lstadd_front(t_list **lst, t_list *new) {
                if (!lst || !new)
                    return;
                new->next = *lst;
                *lst = new;
            }
        """
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self._size += 1
    
    def push_back(self, data):
        """
        Add element at the end. O(n)
        
        C equivalent (ft_lstadd_back):
            void ft_lstadd_back(t_list **lst, t_list *new) {
                t_list *last;
                
                if (!*lst) {
                    *lst = new;
                    return;
                }
                last = ft_lstlast(*lst);
                last->next = new;
            }
        """
        new_node = Node(data)
        
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        
        self._size += 1
    
    def insert_after(self, prev_node, data):
        """
        Insert after a given node. O(1)
        
        C equivalent:
            t_node *new = new_node(data);
            new->next = prev->next;
            prev->next = new;
        """
        if prev_node is None:
            raise ValueError("prev_node cannot be None")
        
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node
        self._size += 1
    
    # =========================================================================
    # DELETION OPERATIONS
    # =========================================================================
    
    def pop_front(self):
        """
        Remove and return first element. O(1)
        
        C equivalent:
            if (!list->head)
                return (NULL);
            t_node *temp = list->head;
            void *data = temp->data;
            list->head = temp->next;
            free(temp);  // We don't need this in Python!
            return (data);
        """
        if not self.head:
            raise IndexError("pop from empty list")
        
        data = self.head.data
        self.head = self.head.next  # Old node automatically freed!
        self._size -= 1
        return data
    
    def pop_back(self):
        """
        Remove and return last element. O(n)
        """
        if not self.head:
            raise IndexError("pop from empty list")
        
        if not self.head.next:
            data = self.head.data
            self.head = None
            self._size -= 1
            return data
        
        current = self.head
        while current.next.next:
            current = current.next
        
        data = current.next.data
        current.next = None  # Remove last node
        self._size -= 1
        return data
    
    def remove(self, data):
        """
        Remove first occurrence of data.
        
        C equivalent:
            t_node *current = list->head;
            t_node *prev = NULL;
            
            while (current) {
                if (current->data == data) {
                    if (prev)
                        prev->next = current->next;
                    else
                        list->head = current->next;
                    free(current);
                    return (1);
                }
                prev = current;
                current = current->next;
            }
            return (0);
        """
        if not self.head:
            raise ValueError(f"{data} not found")
        
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return
        
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next
        
        raise ValueError(f"{data} not found")
    
    # =========================================================================
    # SEARCH AND ACCESS
    # =========================================================================
    
    def find(self, data):
        """
        Find node containing data. O(n)
        
        C equivalent:
            t_node *current = list->head;
            while (current) {
                if (current->data == data)
                    return (current);
                current = current->next;
            }
            return (NULL);
        """
        current = self.head
        while current:
            if current.data == data:
                return current
            current = current.next
        return None
    
    def __contains__(self, data):
        """Enable 'in' operator: data in linked_list"""
        return self.find(data) is not None
    
    def __getitem__(self, index):
        """
        Access by index. O(n) - this is why lists are usually better!
        
        Enables: linked_list[0], linked_list[2], etc.
        """
        if index < 0:
            index = self._size + index
        
        if index < 0 or index >= self._size:
            raise IndexError("index out of range")
        
        current = self.head
        for _ in range(index):
            current = current.next
        return current.data
    
    # =========================================================================
    # ITERATION
    # =========================================================================
    
    def __iter__(self):
        """
        Make list iterable!
        
        C equivalent:
            t_node *current = list->head;
            while (current) {
                // do something with current
                current = current->next;
            }
        
        Python:
            for item in linked_list:
                # do something with item
        """
        current = self.head
        while current:
            yield current.data  # yield makes this a GENERATOR
            current = current.next
    
    # =========================================================================
    # UTILITY METHODS
    # =========================================================================
    
    def reverse(self):
        """
        Reverse the list in-place. O(n)
        
        C equivalent:
            t_node *prev = NULL;
            t_node *current = list->head;
            t_node *next = NULL;
            
            while (current) {
                next = current->next;
                current->next = prev;
                prev = current;
                current = next;
            }
            list->head = prev;
        """
        prev = None
        current = self.head
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        self.head = prev
    
    def clear(self):
        """
        Remove all elements.
        
        C equivalent (ft_lstclear):
            void ft_lstclear(t_list **lst, void (*del)(void *)) {
                t_list *temp;
                
                while (*lst) {
                    temp = (*lst)->next;
                    del((*lst)->content);
                    free(*lst);
                    *lst = temp;
                }
                *lst = NULL;
            }
        
        Python: Just set head to None! GC handles the rest.
        """
        self.head = None
        self._size = 0


# =============================================================================
# DEMONSTRATION
# =============================================================================

def demo_linked_list():
    """Demonstrate linked list operations."""
    
    print("\n" + "=" * 70)
    print("LINKED LIST DEMONSTRATION")
    print("=" * 70)
    
    lst = LinkedList()
    print(f"\nEmpty list: {lst}")
    print(f"len(lst) = {len(lst)}")
    
    # Push front
    print("\nPushing to front: 1, 2, 3")
    lst.push_front(1)
    lst.push_front(2)
    lst.push_front(3)
    print(f"List: {lst}")
    
    # Push back
    print("\nPushing to back: 0")
    lst.push_back(0)
    print(f"List: {lst}")
    
    # Access by index
    print(f"\nlst[0] = {lst[0]}")
    print(f"lst[2] = {lst[2]}")
    print(f"lst[-1] = {lst[-1]} (last element)")
    
    # Iteration
    print("\nIterating:")
    for item in lst:
        print(f"  {item}")
    
    # Membership
    print(f"\n2 in lst: {2 in lst}")
    print(f"5 in lst: {5 in lst}")
    
    # Pop
    print(f"\nlst.pop_front() = {lst.pop_front()}")
    print(f"List: {lst}")
    
    # Reverse
    print("\nReversing:")
    lst.reverse()
    print(f"List: {lst}")
    
    # Memory addresses
    print("\nMemory inspection:")
    print(f"  lst.head = {lst.head} at {hex(id(lst.head))}")
    print(f"  lst.head.next = {lst.head.next} at {hex(id(lst.head.next))}")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_node_memory()
    understand_no_malloc()
    understand_circular_references()
    understand_slots()
    demo_linked_list()
    
    print("\n" + "=" * 70)
    print("SUMMARY: LINKED LISTS C vs PYTHON")
    print("=" * 70)
    print("""
    C                           Python
    ─────────────────────────────────────────────────────────
    malloc(sizeof(t_node))      Node(data) - automatic!
    free(node)                  Not needed (reference counting)
    node->data                  node.data
    node->next = NULL           node.next = None
    Check for NULL              Check for None
    Manual memory management    Automatic garbage collection
    Segfault on bad pointer     AttributeError on None access
    
Key insights:
    1. Python nodes are HEAVIER (more memory overhead)
    2. No malloc/free, but same logic!
    3. Use __slots__ for memory optimization
    4. Circular references are handled automatically
    5. Iteration is built-in with __iter__
    
When to use LinkedList in Python:
    - Learning/teaching data structures
    - Need O(1) insertion at arbitrary positions
    - Memory-constrained scenarios with many deletions
    
In practice, Python's built-in list is usually better:
    - It's a dynamic array with O(1) append
    - Much faster due to cache locality
    - Built-in and highly optimized
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement ft_lstmap equivalent:
   - Create new list by applying function to each element
   - def map(self, func) -> LinkedList

2. Implement merge_sorted:
   - Merge two sorted linked lists into one sorted list
   - def merge_sorted(lst1, lst2) -> LinkedList

3. Implement cycle detection:
   - Floyd's cycle detection algorithm (slow/fast pointers)
   - def has_cycle(self) -> bool

4. Implement find_middle:
   - Find middle element in one pass
   - Use two pointers (slow and fast)

5. Compare performance:
   - Benchmark LinkedList.push_front vs list.insert(0, x)
   - Benchmark LinkedList.push_back vs list.append(x)
   - Benchmark iteration speed
   - Use time.perf_counter() for measurement

6. Implement doubly linked list:
   - Add prev pointer
   - O(1) pop_back

7. Implement LRU Cache using a linked list:
   - Most recently used at front
   - Least recently used at back
   - O(1) access using dict for lookup
"""
