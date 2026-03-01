"""
=============================================================================
LESSON 05: FILE I/O AND SYSTEM CALLS
=============================================================================

In C, you work with file I/O at different levels:
    - System calls: open(), read(), write(), close()
    - stdio library: fopen(), fread(), fwrite(), fclose()
    
In Python, you have similar layers:
    - Low-level: os.open(), os.read(), os.write(), os.close()
    - High-level: open(), file.read(), file.write()
    
Let's understand how Python file I/O works all the way down!
"""

import os
import sys
import io


# =============================================================================
# FILE I/O LAYERS
# =============================================================================

def understand_file_layers():
    """
    Python file I/O has multiple layers, just like C.
    
    In C:
        Low-level:  int fd = open("file", O_RDONLY);
                    read(fd, buf, size);
                    close(fd);
                    
        High-level: FILE *f = fopen("file", "r");
                    fread(buf, 1, size, f);
                    fclose(f);
                    
    In Python:
        Low-level:  fd = os.open("file", os.O_RDONLY)
                    os.read(fd, size)
                    os.close(fd)
                    
        High-level: f = open("file", "r")
                    f.read(size)
                    f.close()
    """
    
    print("=" * 70)
    print("FILE I/O LAYERS")
    print("=" * 70)
    
    print("""
Python's file I/O stack:

    Your code:         f = open("file.txt", "r")
                       text = f.read()
                              |
                              v
    TextIOWrapper:     Handles encoding (UTF-8)
                       Converts bytes <-> str
                              |
                              v
    BufferedReader:    Buffers reads for efficiency
                       (fewer system calls)
                              |
                              v
    FileIO:            Thin wrapper around file descriptor
                              |
                              v
    os module:         os.read(fd, size) - direct syscall wrapper
                              |
                              v
    libc:              read(fd, buf, size) - C library
                              |
                              v
    Kernel:            sys_read() - actual system call
                              |
                              v
    Hardware:          Disk controller, storage device

This is almost identical to C's FILE* layering!
""")


# =============================================================================
# LOW-LEVEL I/O (Like C system calls)
# =============================================================================

def understand_low_level_io():
    """
    os module provides direct access to system calls.
    This is equivalent to C's open(), read(), write(), close().
    """
    
    print("\n" + "=" * 70)
    print("LOW-LEVEL I/O (os module)")
    print("=" * 70)
    
    print("""
The os module wraps C system calls directly:

    C:                              Python:
    ──────────────────────────────────────────────────────
    int fd = open(path, flags);     fd = os.open(path, flags)
    ssize_t n = read(fd, buf, sz);  data = os.read(fd, sz)
    ssize_t n = write(fd, buf, sz); n = os.write(fd, data)
    close(fd);                      os.close(fd)
    off_t pos = lseek(fd, off, w);  pos = os.lseek(fd, off, w)
    
Same file descriptors, same system calls!
""")
    
    # Create a test file using low-level I/O
    print("Example: Low-level file I/O")
    
    # Create and write
    print("\n  Creating file with os.open() + os.write():")
    
    # O_CREAT = create if not exists
    # O_WRONLY = write only
    # O_TRUNC = truncate if exists
    fd = os.open("/tmp/test_lowlevel.txt", 
                 os.O_CREAT | os.O_WRONLY | os.O_TRUNC,
                 0o644)  # Permissions (like chmod)
    
    print(f"  fd = os.open(...) -> {fd}")
    print(f"  (File descriptor, just like in C!)")
    
    data = b"Hello from low-level I/O!\n"  # Must be bytes!
    bytes_written = os.write(fd, data)
    print(f"  os.write(fd, data) -> {bytes_written} bytes written")
    
    os.close(fd)
    print(f"  os.close(fd)")
    
    # Read back
    print("\n  Reading file with os.open() + os.read():")
    
    fd = os.open("/tmp/test_lowlevel.txt", os.O_RDONLY)
    print(f"  fd = os.open(..., O_RDONLY) -> {fd}")
    
    data = os.read(fd, 100)  # Read up to 100 bytes
    print(f"  os.read(fd, 100) -> {data}")
    
    os.close(fd)
    print(f"  os.close(fd)")
    
    # Cleanup
    os.unlink("/tmp/test_lowlevel.txt")
    
    print("""
When to use low-level I/O:
    - Need exact control over buffering
    - Working with special files (devices, pipes)
    - Interfacing with C code
    - Performance-critical code
    
For most cases, use the high-level open() function!
""")


# =============================================================================
# HIGH-LEVEL I/O (Python's open())
# =============================================================================

def understand_high_level_io():
    """
    Python's open() is like C's fopen() - buffered, convenient.
    """
    
    print("\n" + "=" * 70)
    print("HIGH-LEVEL I/O (open() function)")
    print("=" * 70)
    
    print("""
The open() function signature:

    open(file, mode='r', buffering=-1, encoding=None, ...)
    
Modes (similar to C's fopen):
    'r'   - Read (default)
    'w'   - Write (truncate)
    'a'   - Append
    'x'   - Exclusive create (error if exists)
    'b'   - Binary mode
    't'   - Text mode (default)
    '+'   - Read and write
    
    C comparison:
    Python      C fopen
    ──────────────────────
    'r'         "r"
    'w'         "w"
    'a'         "a"
    'rb'        "rb"
    'r+'        "r+"
""")
    
    # Text mode
    print("TEXT MODE (default):")
    
    # Write
    with open("/tmp/test_highlevel.txt", "w") as f:
        f.write("Line 1\n")
        f.write("Line 2\n")
        print(f"  Wrote to file using: with open(..., 'w') as f:")
    
    # Read
    with open("/tmp/test_highlevel.txt", "r") as f:
        content = f.read()
        print(f"  Read content: {repr(content)}")
    
    # Read lines
    with open("/tmp/test_highlevel.txt", "r") as f:
        lines = f.readlines()
        print(f"  f.readlines(): {lines}")
    
    # Binary mode
    print("\nBINARY MODE:")
    
    with open("/tmp/test_binary.bin", "wb") as f:
        f.write(b"\x00\x01\x02\x03\x04")
        print(f"  Wrote bytes: b'\\x00\\x01\\x02\\x03\\x04'")
    
    with open("/tmp/test_binary.bin", "rb") as f:
        data = f.read()
        print(f"  Read bytes: {data}")
    
    # Cleanup
    os.unlink("/tmp/test_highlevel.txt")
    os.unlink("/tmp/test_binary.bin")


# =============================================================================
# THE 'WITH' STATEMENT
# =============================================================================

def understand_with_statement():
    """
    The 'with' statement ensures files are closed properly.
    
    In C:
        FILE *f = fopen("file", "r");
        // ... do stuff ...
        fclose(f);  // Don't forget this!
        
        // Or with cleanup on error:
        FILE *f = fopen("file", "r");
        if (!f) return -1;
        if (do_something(f) < 0) {
            fclose(f);
            return -1;
        }
        fclose(f);
        
    In Python:
        with open("file", "r") as f:
            # ... do stuff ...
        # File is AUTOMATICALLY closed, even on error!
    """
    
    print("\n" + "=" * 70)
    print("THE 'WITH' STATEMENT (Context Managers)")
    print("=" * 70)
    
    print("""
Problem in C - forgetting to close:

    FILE *f = fopen("file", "r");
    // ... lots of code ...
    if (error) return -1;  // Forgot to fclose()!
    // ... more code ...
    fclose(f);

Problem in Python without 'with':

    f = open("file", "r")
    # ... lots of code ...
    if error:
        return  # File not closed!
    f.close()

Solution - the 'with' statement:

    with open("file", "r") as f:
        # ... lots of code ...
        if error:
            return  # File STILL gets closed!
    # f.close() called automatically here!
""")
    
    print("How 'with' works internally:")
    print("""
    with open("file") as f:
        process(f)
    
    # Is equivalent to:
    
    f = open("file")
    try:
        process(f)
    finally:
        f.close()  # ALWAYS runs, even on exception!
    
The 'with' statement uses the CONTEXT MANAGER PROTOCOL:
    __enter__() - called when entering the 'with' block
    __exit__()  - called when leaving (even on exception!)
""")
    
    # Demonstrate
    print("\nDemonstration:")
    
    with open("/tmp/with_demo.txt", "w") as f:
        print(f"  Inside 'with': f.closed = {f.closed}")
        f.write("Hello\n")
    
    print(f"  After 'with':  f.closed = {f.closed}")
    
    # Even on exception
    print("\n  Even on exception:")
    try:
        with open("/tmp/with_demo.txt", "r") as f:
            print(f"    Inside 'with': f.closed = {f.closed}")
            raise ValueError("Oops!")
    except ValueError:
        print(f"    After exception: f.closed = {f.closed}")
    
    os.unlink("/tmp/with_demo.txt")


# =============================================================================
# FILE OBJECT METHODS
# =============================================================================

def understand_file_methods():
    """
    File objects have many useful methods.
    """
    
    print("\n" + "=" * 70)
    print("FILE OBJECT METHODS")
    print("=" * 70)
    
    # Create test file
    with open("/tmp/test_methods.txt", "w") as f:
        f.write("Line 1\nLine 2\nLine 3\n")
    
    print("File methods (compared to C):")
    print("""
    Python              C equivalent        Description
    ─────────────────────────────────────────────────────────
    f.read()           fread entire file   Read all content
    f.read(n)          fread n bytes       Read n chars/bytes
    f.readline()       fgets               Read one line
    f.readlines()      (loop fgets)        Read all lines to list
    f.write(s)         fwrite/fputs        Write string/bytes
    f.writelines(lst)  (loop fputs)        Write list of strings
    f.seek(offset)     fseek               Move file position
    f.tell()           ftell               Get current position
    f.flush()          fflush              Flush buffer
    f.close()          fclose              Close file
    f.fileno()         fileno              Get file descriptor
""")
    
    print("\nDemonstration:")
    
    with open("/tmp/test_methods.txt", "r") as f:
        print(f"  f.tell() = {f.tell()} (at start)")
        
        line = f.readline()
        print(f"  f.readline() = {repr(line)}")
        print(f"  f.tell() = {f.tell()} (after reading line)")
        
        f.seek(0)  # Go back to start
        print(f"  f.seek(0) - back to start")
        print(f"  f.tell() = {f.tell()}")
        
        all_content = f.read()
        print(f"  f.read() = {repr(all_content)}")
        
        print(f"  f.fileno() = {f.fileno()} (the underlying fd!)")
    
    os.unlink("/tmp/test_methods.txt")


# =============================================================================
# ITERATING OVER FILES
# =============================================================================

def understand_file_iteration():
    """
    File objects are ITERATORS - you can loop over lines!
    
    In C:
        char line[1024];
        while (fgets(line, sizeof(line), f) != NULL) {
            // process line
        }
        
    In Python:
        for line in f:
            # process line
    """
    
    print("\n" + "=" * 70)
    print("ITERATING OVER FILES")
    print("=" * 70)
    
    # Create test file
    with open("/tmp/test_iter.txt", "w") as f:
        f.write("Line 1\nLine 2\nLine 3\n")
    
    print("""
File objects are iterators! You can loop over lines directly.

C:
    char line[1024];
    FILE *f = fopen("file", "r");
    while (fgets(line, sizeof(line), f) != NULL) {
        process(line);
    }
    fclose(f);

Python:
    with open("file", "r") as f:
        for line in f:
            process(line)
            
Much cleaner, and memory efficient!
(Doesn't load entire file into memory)
""")
    
    print("Demonstration:")
    
    with open("/tmp/test_iter.txt", "r") as f:
        for i, line in enumerate(f):
            print(f"  Line {i}: {repr(line)}")
    
    print("\nNote: Each line includes the newline character!")
    print("Use line.strip() to remove it.")
    
    os.unlink("/tmp/test_iter.txt")


# =============================================================================
# ENCODING AND DECODING
# =============================================================================

def understand_encoding():
    """
    Python 3 distinguishes between str (text) and bytes (binary).
    
    In C:
        Everything is bytes. char* doesn't know about encoding.
        You handle encoding yourself (or use libraries).
        
    In Python:
        str = Unicode text
        bytes = raw bytes
        open() handles encoding automatically in text mode!
    """
    
    print("\n" + "=" * 70)
    print("ENCODING AND DECODING")
    print("=" * 70)
    
    print("""
Python 3 clearly separates TEXT and BYTES:

    str   - Unicode text (like "hello" or "你好")
    bytes - Raw bytes (like b"\\x68\\x65\\x6c\\x6c\\x6f")
    
When reading/writing files:
    Text mode ('r', 'w'):   File content <-> str (uses encoding)
    Binary mode ('rb', 'wb'): File content <-> bytes (no encoding)

Encoding examples:
    "hello".encode('utf-8')   -> b'hello'
    b'hello'.decode('utf-8')  -> "hello"
    "你好".encode('utf-8')     -> b'\\xe4\\xbd\\xa0\\xe5\\xa5\\xbd'
""")
    
    # Demonstrate
    text = "Hello, 世界! 🐍"
    
    print(f"text = 'Hello, 世界! 🐍'")
    print(f"  len(text) = {len(text)} characters")
    
    utf8_bytes = text.encode('utf-8')
    print(f"\ntext.encode('utf-8'):")
    print(f"  = {utf8_bytes}")
    print(f"  len = {len(utf8_bytes)} bytes")
    
    # Write with encoding
    with open("/tmp/test_encoding.txt", "w", encoding="utf-8") as f:
        f.write(text)
    
    # Read back
    with open("/tmp/test_encoding.txt", "r", encoding="utf-8") as f:
        read_text = f.read()
        print(f"\nWritten and read back: {repr(read_text)}")
    
    # Read as binary to see raw bytes
    with open("/tmp/test_encoding.txt", "rb") as f:
        raw_bytes = f.read()
        print(f"Raw bytes in file: {raw_bytes}")
    
    os.unlink("/tmp/test_encoding.txt")
    
    print("""
Common encodings:
    'utf-8'     - Most common, variable length (1-4 bytes per char)
    'ascii'     - English only, 1 byte per char
    'latin-1'   - Western European, 1 byte per char
    'utf-16'    - Fixed 2 bytes per char (mostly)
    
In C, you'd have to handle all this manually!
Python does it for you in text mode.
""")


# =============================================================================
# STANDARD STREAMS
# =============================================================================

def understand_stdin_stdout():
    """
    Standard streams work like in C.
    
    In C:
        stdin, stdout, stderr are FILE* objects
        File descriptors 0, 1, 2
        
    In Python:
        sys.stdin, sys.stdout, sys.stderr are file objects
        Same file descriptors!
    """
    
    print("\n" + "=" * 70)
    print("STANDARD STREAMS")
    print("=" * 70)
    
    print("""
C:                              Python:
──────────────────────────────────────────────────
stdin                           sys.stdin
stdout                          sys.stdout  
stderr                          sys.stderr

These are file objects just like open() returns!
""")
    
    print(f"sys.stdin:  fd={sys.stdin.fileno()}, encoding={sys.stdin.encoding}")
    print(f"sys.stdout: fd={sys.stdout.fileno()}, encoding={sys.stdout.encoding}")
    print(f"sys.stderr: fd={sys.stderr.fileno()}, encoding={sys.stderr.encoding}")
    
    print("\nWriting to stderr:")
    sys.stderr.write("  This goes to stderr\n")
    
    print("\nprint() uses sys.stdout by default:")
    print("  print('Hello') is like: sys.stdout.write('Hello\\n')")
    
    print("\nRedirecting print:")
    print("  print('Error!', file=sys.stderr)  # Print to stderr")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_file_layers()
    understand_low_level_io()
    understand_high_level_io()
    understand_with_statement()
    understand_file_methods()
    understand_file_iteration()
    understand_encoding()
    understand_stdin_stdout()
    
    print("\n" + "=" * 70)
    print("SUMMARY: FILE I/O C vs PYTHON")
    print("=" * 70)
    print("""
    C                           Python
    ─────────────────────────────────────────────────────────
    open()/read()/write()       os.open()/os.read()/os.write()
    fopen()/fread()/fwrite()    open()/f.read()/f.write()
    FILE*                       file object (TextIOWrapper)
    fclose()                    f.close() or 'with' statement
    fgets()                     f.readline() or for line in f
    fprintf(stderr, ...)        print(..., file=sys.stderr)
    
Key differences:
    1. Python has text mode with automatic encoding
    2. 'with' statement ensures cleanup
    3. Files are iterators (for line in file)
    4. str vs bytes clearly separated
    5. High-level = easy, low-level available if needed
    
Same underlying system calls - just wrapped nicely!
""")


# =============================================================================
# EXERCISES
# =============================================================================

"""
EXERCISES:

1. Implement a simple 'cat' command:
   - Read filenames from command line
   - Print their contents to stdout
   - Handle errors gracefully

2. Implement 'head -n X file':
   - Read first X lines of a file
   - Use the file iterator

3. Implement 'wc file':
   - Count lines, words, and bytes
   - Compare with the actual wc command

4. Copy a binary file:
   - Read in chunks (not all at once!)
   - Write to destination
   - Show progress

5. Create a file that stores data in a simple format:
   - Write: name,age,city for multiple people
   - Read: parse back into a list of dicts

6. Compare performance:
   - Read a large file all at once: f.read()
   - Read line by line: for line in f
   - Read in chunks: while chunk := f.read(4096)
   - Measure time and memory usage

7. Use os.open() with various flags to:
   - Create a file that fails if it exists (O_EXCL)
   - Open for append
   - Open for read-write
"""
