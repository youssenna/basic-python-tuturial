"""
=============================================================================
PROJECT 01: get_next_line in Python
=============================================================================
Recreating your 42 get_next_line project in Python.
Compare the complexity with your C implementation!

C Version:
    - Manual buffer management
    - Handle partial reads
    - Track static variable for leftover
    - Memory management with malloc/free
    
Python Version:
    - Built-in iteration handles everything
    - Or we can recreate the buffer logic as practice
=============================================================================
"""


# ========================
# PYTHON'S EASY WAY
# ========================

def get_next_line_easy(filename):
    """
    Get lines from file - the Pythonic way.
    
    This is what Python developers actually use.
    Files are iterable - each iteration returns a line!
    """
    with open(filename, 'r') as f:
        for line in f:
            yield line


# ========================
# C-STYLE IMPLEMENTATION (For Learning)
# ========================

class GetNextLine:
    """
    get_next_line as a class - similar to your C implementation.
    
    In C, you used a static variable to store leftover buffer.
    Here, we use instance attributes.
    """
    
    BUFFER_SIZE = 42  # Classic 42!
    
    def __init__(self, filename):
        """
        Initialize like opening a file descriptor in C.
        
        C: int fd = open(filename, O_RDONLY);
        """
        self.fd = open(filename, 'rb')  # Binary mode for raw control
        self.leftover = b""  # Static variable equivalent
        self.eof = False
    
    def get_next_line(self):
        """
        Read and return the next line.
        
        Returns the line including newline, or None at EOF.
        Just like your C version!
        """
        if self.eof and not self.leftover:
            return None
        
        # Keep reading until we find a newline or EOF
        while b'\n' not in self.leftover and not self.eof:
            chunk = self.fd.read(self.BUFFER_SIZE)
            if not chunk:
                self.eof = True
                break
            self.leftover += chunk
        
        # Extract the line
        if b'\n' in self.leftover:
            newline_pos = self.leftover.index(b'\n')
            line = self.leftover[:newline_pos + 1]
            self.leftover = self.leftover[newline_pos + 1:]
        else:
            # Last line without newline
            line = self.leftover
            self.leftover = b""
        
        if not line:
            return None
        
        # Decode to string (assuming UTF-8)
        return line.decode('utf-8')
    
    def close(self):
        """Close the file descriptor."""
        self.fd.close()
    
    def __enter__(self):
        """Context manager support."""
        return self
    
    def __exit__(self, *args):
        """Close on exit."""
        self.close()
    
    def __iter__(self):
        """Make it iterable."""
        return self
    
    def __next__(self):
        """Get next line for iteration."""
        line = self.get_next_line()
        if line is None:
            raise StopIteration
        return line


# ========================
# STANDALONE FUNCTION VERSION
# ========================

# Store state in a dictionary (like static variables per fd in C)
_gnl_buffers = {}

def get_next_line(fd):
    """
    Standalone function version - closest to C implementation.
    
    Uses a module-level dict to store leftover buffers per file descriptor.
    This mimics the static variable approach in C.
    """
    BUFFER_SIZE = 42
    
    # Initialize buffer for this fd
    if fd not in _gnl_buffers:
        _gnl_buffers[fd] = ""
    
    buffer = _gnl_buffers[fd]
    
    # Read until newline or EOF
    while '\n' not in buffer:
        try:
            chunk = fd.read(BUFFER_SIZE)
            if not chunk:  # EOF
                break
            buffer += chunk
        except Exception:
            break
    
    # Extract line
    if '\n' in buffer:
        newline_pos = buffer.index('\n')
        line = buffer[:newline_pos + 1]
        _gnl_buffers[fd] = buffer[newline_pos + 1:]
    else:
        line = buffer
        _gnl_buffers[fd] = ""
    
    return line if line else None


def gnl_clear(fd=None):
    """Clear buffer(s) - like freeing static variables."""
    if fd is None:
        _gnl_buffers.clear()
    elif fd in _gnl_buffers:
        del _gnl_buffers[fd]


# ========================
# DEMONSTRATION
# ========================

if __name__ == "__main__":
    # Create a test file
    test_content = """Line 1: Hello World!
Line 2: This is a test file
Line 3: For get_next_line
Line 4: Multiple lines
Line 5: The end"""
    
    with open("test_gnl.txt", "w") as f:
        f.write(test_content)
    
    print("=== PYTHONIC WAY ===\n")
    for line in get_next_line_easy("test_gnl.txt"):
        print(f"Got: {line!r}")
    
    print("\n=== CLASS-BASED (C-STYLE) ===\n")
    with GetNextLine("test_gnl.txt") as gnl:
        line_num = 1
        while True:
            line = gnl.get_next_line()
            if line is None:
                break
            print(f"Line {line_num}: {line!r}")
            line_num += 1
    
    print("\n=== ITERABLE CLASS ===\n")
    with GetNextLine("test_gnl.txt") as gnl:
        for i, line in enumerate(gnl, 1):
            print(f"Line {i}: {line!r}")
    
    print("\n=== STANDALONE FUNCTION ===\n")
    with open("test_gnl.txt", "r") as fd:
        line_num = 1
        while True:
            line = get_next_line(fd)
            if line is None:
                break
            print(f"Line {line_num}: {line!r}")
            line_num += 1
        gnl_clear(fd)
    
    # Cleanup
    import os
    os.remove("test_gnl.txt")
    
    print("\n" + "="*60)
    print("COMPARISON: C vs Python get_next_line")
    print("="*60)
    print("""
C Implementation (~100-200 lines):
- Manual buffer management with malloc/realloc
- Careful tracking of read position
- Static variable for leftover bytes
- Handle BUFFER_SIZE edge cases
- Memory leak prevention
- NULL checks everywhere

Python Implementation (5 lines for basic version):
- Built-in file iteration
- Automatic memory management
- Automatic encoding handling
- No buffer management needed
- No memory leaks possible

The 42 C version teaches you HOW things work internally.
Python lets you be productive and focus on the problem!
""")


# ========================
# EXERCISES
# ========================

"""
EXERCISES:

1. Add support for reading from multiple files simultaneously
   (like the bonus part of get_next_line)

2. Add a BUFFER_SIZE parameter that can be changed

3. Handle binary files properly

4. Add error handling for:
   - File not found
   - Permission denied
   - File deleted while reading

5. Compare performance: Python's built-in vs your implementation
   for a very large file (1GB+)

Try implementing these below!
"""

# Your code here:
