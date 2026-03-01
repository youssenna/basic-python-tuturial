
"""
=============================================================================
LESSON 03: HASH TABLES AND TREES - DEEP DIVE
=============================================================================

Hash tables and trees are fundamental data structures.
In C, you'd implement these with structs and pointers.
In Python, dict IS a hash table - but let's understand HOW it works!

C hash table:
    typedef struct s_entry {
        char            *key;
        void            *value;
        struct s_entry  *next;  // Chaining for collisions
    } t_entry;
    
    typedef struct s_hashtable {
        t_entry **buckets;
        size_t  size;
        size_t  count;
    } t_hashtable;

Python's dict is similar, but uses OPEN ADDRESSING instead of chaining!

=============================================================================
"""

import sys
import time
import hashlib


# =============================================================================
# HASH FUNCTIONS - THE FOUNDATION
# =============================================================================

def understand_hash_functions():
    """
    Hash functions convert data to integers.
    
    In C, you'd write your own:
        unsigned long hash(char *str) {
            unsigned long hash = 5381;  // djb2 algorithm
            int c;
            while ((c = *str++))
                hash = ((hash << 5) + hash) + c;
            return hash;
        }
    
    In Python, use built-in hash()!
    """
    
    print("=" * 70)
    print("HASH FUNCTIONS")
    print("=" * 70)
    
    print("""
A hash function:
    1. Takes any data -> Returns an integer
    2. Same input -> Same output (deterministic)
    3. Different inputs -> Usually different outputs
    4. Uniform distribution (spread evenly)
    
Python's hash() function:
""")
    
    # Hash different types
    examples = [
        "hello",
        "world",
        42,
        3.14,
        (1, 2, 3),
        frozenset([1, 2, 3]),
    ]
    
    for obj in examples:
        h = hash(obj)
        print(f"    hash({obj!r:20}) = {h}")
    
    print("""
Notice:
    - Strings, numbers, tuples are hashable
    - Lists, sets, dicts are NOT hashable (they're mutable!)
    
Why? A hash table REQUIRES consistent hash values.
If you could mutate a list after using it as a key,
the hash would change and you couldn't find it anymore!
""")
    
    print("\nHash collision example:")
    # In Python 3, hash randomization is enabled by default
    # But we can still show the concept
    
    print(f"""
    hash('hello') % 10 = {hash('hello') % 10}
    hash('world') % 10 = {hash('world') % 10}
    
When two keys hash to the same bucket, we have a COLLISION.
Hash tables must handle collisions!
""")


# =============================================================================
# PYTHON DICT INTERNALS
# =============================================================================

def understand_dict_internals():
    """
    Python's dict uses OPEN ADDRESSING with PROBING.
    
    Not chaining (linked lists) like many C implementations!
    """
    
    print("\n" + "=" * 70)
    print("PYTHON DICT INTERNALS")
    print("=" * 70)
    
    print("""
Python 3.6+ dict structure (simplified):

    PyDictObject:
        +------------------+
        | ma_used          |  Number of items (len)
        | ma_version_tag   |  Version for fast iteration
        | ma_keys          |  -> Keys table
        | ma_values        |  -> Values array (compact dicts)
        +------------------+
    
    Keys table (PyDictKeysObject):
        +------------------+
        | dk_refcnt        |
        | dk_size          |  Size of hash table (power of 2)
        | dk_entries       |  -> Entry array
        | dk_indices       |  -> Index array (sparse)
        +------------------+

    Before Python 3.6 (unordered):
        [hash][key][value][hash][key][value]...
        
    Python 3.6+ (ordered by insertion):
        Sparse indices: [5][empty][-1][2][empty][0]...
        Dense entries:  [key0, val0][key1, val1]...
        
    This is why dicts now maintain insertion order!
""")
    
    # Demonstrate insertion order
    d = {}
    d['first'] = 1
    d['second'] = 2
    d['third'] = 3
    
    print(f"Dict: {d}")
    print(f"Keys in order: {list(d.keys())}")
    print("\nInsertion order is preserved since Python 3.7 (guaranteed)")
    
    # Memory usage
    empty_dict = {}
    small_dict = {'a': 1}
    medium_dict = {str(i): i for i in range(10)}
    large_dict = {str(i): i for i in range(100)}
    
    print(f"""
Memory usage:
    Empty dict:      {sys.getsizeof(empty_dict)} bytes
    1 item:          {sys.getsizeof(small_dict)} bytes
    10 items:        {sys.getsizeof(medium_dict)} bytes
    100 items:       {sys.getsizeof(large_dict)} bytes
    
Dict grows when it gets too full (load factor ~2/3).
Like realloc() in C, but automatic!
""")


# =============================================================================
# IMPLEMENTING A HASH TABLE
# =============================================================================

class HashTable:
    """
    Simple hash table with chaining (for learning).
    
    This is closer to what you'd build in C:
        - Array of buckets
        - Each bucket is a linked list of key-value pairs
    """
    
    def __init__(self, size=8):
        """
        C equivalent:
            t_hashtable *ht_new(size_t size) {
                t_hashtable *ht = malloc(sizeof(t_hashtable));
                ht->buckets = calloc(size, sizeof(t_entry*));
                ht->size = size;
                ht->count = 0;
                return ht;
            }
        """
        self.size = size
        self.buckets = [[] for _ in range(size)]  # List of lists
        self.count = 0
    
    def _hash(self, key):
        """
        Compute bucket index for a key.
        
        C equivalent:
            size_t index = hash(key) % ht->size;
        """
        return hash(key) % self.size
    
    def _resize(self, new_size):
        """
        Resize and rehash all entries.
        
        C equivalent: malloc new array, rehash all entries, free old array.
        """
        old_buckets = self.buckets
        self.size = new_size
        self.buckets = [[] for _ in range(new_size)]
        self.count = 0
        
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)
    
    def put(self, key, value):
        """
        Insert or update key-value pair. O(1) average.
        
        C equivalent:
            size_t index = hash(key) % ht->size;
            t_entry *entry = ht->buckets[index];
            
            // Search for existing key
            while (entry) {
                if (strcmp(entry->key, key) == 0) {
                    entry->value = value;  // Update
                    return;
                }
                entry = entry->next;
            }
            
            // Not found - insert at head
            t_entry *new = new_entry(key, value);
            new->next = ht->buckets[index];
            ht->buckets[index] = new;
            ht->count++;
        """
        # Check load factor
        if self.count >= self.size * 0.7:
            self._resize(self.size * 2)
        
        index = self._hash(key)
        bucket = self.buckets[index]
        
        # Check if key exists
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # Update
                return
        
        # Insert new
        bucket.append((key, value))
        self.count += 1
    
    def get(self, key, default=None):
        """
        Get value for key. O(1) average.
        
        C equivalent:
            size_t index = hash(key) % ht->size;
            t_entry *entry = ht->buckets[index];
            
            while (entry) {
                if (strcmp(entry->key, key) == 0)
                    return entry->value;
                entry = entry->next;
            }
            return NULL;
        """
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for k, v in bucket:
            if k == key:
                return v
        
        return default
    
    def delete(self, key):
        """
        Delete key. O(1) average.
        """
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                return True
        
        return False
    
    def __repr__(self):
        items = []
        for bucket in self.buckets:
            for k, v in bucket:
                items.append(f"{k!r}: {v!r}")
        return "{" + ", ".join(items) + "}"
    
    def visualize(self):
        """Show internal structure."""
        print(f"\nHashTable (size={self.size}, count={self.count}):")
        for i, bucket in enumerate(self.buckets):
            if bucket:
                pairs = " -> ".join(f"[{k!r}:{v!r}]" for k, v in bucket)
                print(f"  Bucket {i}: {pairs}")
            else:
                print(f"  Bucket {i}: (empty)")


def demo_hash_table():
    """Demonstrate hash table operations."""
    
    print("\n" + "=" * 70)
    print("HASH TABLE DEMONSTRATION")
    print("=" * 70)
    
    ht = HashTable(size=4)  # Small size to show collisions
    
    print("\nInserting items:")
    items = [("name", "Alice"), ("age", 25), ("city", "Paris"), ("job", "Dev")]
    
    for key, value in items:
        ht.put(key, value)
        print(f"  put({key!r}, {value!r})")
    
    ht.visualize()
    
    print(f"\nget('name') = {ht.get('name')}")
    print(f"get('missing') = {ht.get('missing', 'default')}")
    
    print("\nUpdating 'age' to 26:")
    ht.put("age", 26)
    print(f"get('age') = {ht.get('age')}")


# =============================================================================
# BINARY SEARCH TREE
# =============================================================================

class TreeNode:
    """
    Node in a binary search tree.
    
    C equivalent:
        typedef struct s_node {
            int             value;
            struct s_node   *left;
            struct s_node   *right;
        } t_node;
    """
    
    __slots__ = ['value', 'left', 'right']
    
    def __init__(self, value):
        """
        C equivalent:
            t_node *new_node(int value) {
                t_node *node = malloc(sizeof(t_node));
                node->value = value;
                node->left = NULL;
                node->right = NULL;
                return node;
            }
        """
        self.value = value
        self.left = None
        self.right = None
    
    def __repr__(self):
        return f"TreeNode({self.value})"


class BinarySearchTree:
    """
    Binary Search Tree implementation.
    
    Properties:
        - Left subtree contains smaller values
        - Right subtree contains larger values
        - O(log n) search/insert/delete (balanced)
        - O(n) worst case (unbalanced)
    """
    
    __slots__ = ['root', '_size']
    
    def __init__(self):
        self.root = None
        self._size = 0
    
    def __len__(self):
        return self._size
    
    def insert(self, value):
        """
        Insert value into BST. O(log n) average, O(n) worst.
        
        C equivalent (iterative):
            void insert(t_bst *bst, int value) {
                t_node *new = new_node(value);
                
                if (!bst->root) {
                    bst->root = new;
                    return;
                }
                
                t_node *current = bst->root;
                while (1) {
                    if (value < current->value) {
                        if (!current->left) {
                            current->left = new;
                            return;
                        }
                        current = current->left;
                    } else {
                        if (!current->right) {
                            current->right = new;
                            return;
                        }
                        current = current->right;
                    }
                }
            }
        """
        if not self.root:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)
        self._size += 1
    
    def _insert_recursive(self, node, value):
        """Recursive insert helper."""
        if value < node.value:
            if node.left:
                self._insert_recursive(node.left, value)
            else:
                node.left = TreeNode(value)
        else:
            if node.right:
                self._insert_recursive(node.right, value)
            else:
                node.right = TreeNode(value)
    
    def search(self, value):
        """
        Search for value in BST. O(log n) average, O(n) worst.
        
        C equivalent:
            t_node *search(t_node *root, int value) {
                while (root) {
                    if (value == root->value)
                        return root;
                    else if (value < root->value)
                        root = root->left;
                    else
                        root = root->right;
                }
                return NULL;
            }
        """
        current = self.root
        while current:
            if value == current.value:
                return current
            elif value < current.value:
                current = current.left
            else:
                current = current.right
        return None
    
    def __contains__(self, value):
        """Enable 'in' operator."""
        return self.search(value) is not None
    
    # =========================================================================
    # TRAVERSALS
    # =========================================================================
    
    def inorder(self):
        """
        In-order traversal: Left -> Root -> Right
        Returns sorted values!
        
        C equivalent:
            void inorder(t_node *node) {
                if (!node) return;
                inorder(node->left);
                printf("%d ", node->value);
                inorder(node->right);
            }
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)
    
    def preorder(self):
        """Pre-order: Root -> Left -> Right"""
        result = []
        self._preorder_recursive(self.root, result)
        return result
    
    def _preorder_recursive(self, node, result):
        if node:
            result.append(node.value)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def postorder(self):
        """Post-order: Left -> Right -> Root"""
        result = []
        self._postorder_recursive(self.root, result)
        return result
    
    def _postorder_recursive(self, node, result):
        if node:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.value)
    
    def level_order(self):
        """
        Level-order (BFS): Level by level.
        Uses a queue!
        """
        if not self.root:
            return []
        
        from collections import deque
        
        result = []
        queue = deque([self.root])
        
        while queue:
            node = queue.popleft()
            result.append(node.value)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return result
    
    def visualize(self, node=None, prefix="", is_left=True):
        """Print tree structure."""
        if node is None:
            node = self.root
        
        if node is None:
            print("(empty tree)")
            return
        
        if node.right:
            self.visualize(node.right, prefix + ("│   " if is_left else "    "), False)
        
        print(prefix + ("└── " if is_left else "┌── ") + str(node.value))
        
        if node.left:
            self.visualize(node.left, prefix + ("    " if is_left else "│   "), True)


def demo_bst():
    """Demonstrate BST operations."""
    
    print("\n" + "=" * 70)
    print("BINARY SEARCH TREE DEMONSTRATION")
    print("=" * 70)
    
    bst = BinarySearchTree()
    
    # Insert values
    values = [50, 30, 70, 20, 40, 60, 80]
    print(f"\nInserting: {values}")
    
    for v in values:
        bst.insert(v)
    
    print("\nTree structure:")
    bst.visualize()
    
    # Traversals
    print(f"\nIn-order (sorted!):  {bst.inorder()}")
    print(f"Pre-order:           {bst.preorder()}")
    print(f"Post-order:          {bst.postorder()}")
    print(f"Level-order (BFS):   {bst.level_order()}")
    
    # Search
    print(f"\n40 in bst: {40 in bst}")
    print(f"45 in bst: {45 in bst}")


# =============================================================================
# COMPARING DICT VS HASH TABLE VS BST
# =============================================================================

def compare_data_structures():
    """Compare performance of different data structures."""
    
    print("\n" + "=" * 70)
    print("PERFORMANCE COMPARISON")
    print("=" * 70)
    
    print("""
Operation Complexity:

    Operation       dict (hash)     BST (balanced)    BST (worst)
    ────────────────────────────────────────────────────────────────
    Insert          O(1)*           O(log n)          O(n)
    Search          O(1)*           O(log n)          O(n)
    Delete          O(1)*           O(log n)          O(n)
    Min/Max         O(n)            O(log n)          O(n)
    Sorted Order    O(n log n)      O(n)              O(n)
    
    * amortized
    
When to use which:
    - dict: Most cases! Fast lookup by key.
    - BST: Need sorted order, range queries, min/max.
    - Neither in Python: Use built-in data structures!
""")
    
    n = 10000
    data = list(range(n))
    import random
    random.shuffle(data)
    
    # Benchmark dict
    start = time.perf_counter()
    d = {}
    for x in data:
        d[x] = x
    dict_insert = time.perf_counter() - start
    
    start = time.perf_counter()
    for x in data:
        _ = d[x]
    dict_search = time.perf_counter() - start
    
    # Benchmark BST
    start = time.perf_counter()
    bst = BinarySearchTree()
    for x in data:
        bst.insert(x)
    bst_insert = time.perf_counter() - start
    
    start = time.perf_counter()
    for x in data:
        _ = bst.search(x)
    bst_search = time.perf_counter() - start
    
    print(f"""
Benchmark with {n} elements:

    Structure       Insert          Search
    ─────────────────────────────────────────
    dict            {dict_insert*1000:.3f} ms       {dict_search*1000:.3f} ms
    BST             {bst_insert*1000:.3f} ms       {bst_search*1000:.3f} ms
    
Dict is faster because:
    1. O(1) vs O(log n)
    2. Highly optimized C implementation
    3. Better cache locality
    
Use BST when you need:
    - Ordered iteration
    - Range queries (all values between x and y)
    - Predecessor/successor queries
""")


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    understand_hash_functions()
    understand_dict_internals()
    demo_hash_table()
    demo_bst()
    compare_data_structures()
    
    print("\n" + "=" * 70)
    print("SUMMARY: HASH TABLES AND TREES")
    print("=" * 70)
    print("""
    C                               Python
    ─────────────────────────────────────────────────────────────
    Custom hash table               dict (built-in, optimized!)
    djb2/sdbm hash function         hash() built-in
    Chaining with linked lists      Open addressing with probing
    Manual collision handling       Automatic
    BST with malloc/free            Classes with automatic memory
    
Key insights:
    1. Python's dict IS a hash table - just use it!
    2. dict is O(1) for insert/search/delete
    3. dict maintains insertion order (Python 3.7+)
    4. BST gives O(log n) with sorted order
    5. For production, use built-in structures
    
When to implement your own:
    - Learning/understanding
    - Need custom behavior
    - Interview preparation
    - Specialized requirements
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement hash table with open addressing:
   - Linear probing for collisions
   - Delete with tombstones
   - Compare with chaining

2. Implement delete for BST:
   - Handle 3 cases: leaf, one child, two children
   - For two children: replace with inorder successor

3. Implement BST balancing:
   - AVL tree or Red-Black tree
   - Maintain O(log n) height

4. Implement range query for BST:
   - def range_query(self, low, high) -> list
   - Return all values between low and high

5. Implement LRU Cache:
   - Use dict + doubly linked list
   - O(1) get and put
   - Evict least recently used when full

6. Implement Trie (prefix tree):
   - For efficient string prefix queries
   - Used in autocomplete

7. Count word frequencies in a file:
   - Use dict
   - Compare performance with custom hash table

8. Implement a spell checker:
   - Load dictionary into hash set
   - Check if words exist
   - Suggest corrections (edit distance)
"""
