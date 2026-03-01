"""
=============================================================================
CHAPTER 04: SYSTEM CALLS - HOW PRINT() REALLY WORKS
=============================================================================

In C, you know that printf ultimately calls write():
    
    printf("hello")  →  ...formatting...  →  write(1, "hello", 5)
    
And write() is a SYSTEM CALL - a request to the kernel!

Does Python's print() also use system calls?
YES! Let's trace the entire path.

=============================================================================
THE JOURNEY: print() → system call
=============================================================================

    print("hello")
         ↓
    sys.stdout.write("hello\n")
         ↓
    TextIOWrapper.write()  (Python's text buffer)
         ↓
    BufferedWriter.write() (Python's binary buffer)
         ↓
    FileIO.write()         (Python's raw file object)
         ↓
    C: write()             (libc wrapper)
         ↓
    SYSCALL: sys_write     (kernel function)
         ↓
    Device driver          (terminal driver)
         ↓
    Your screen!

Let's explore each layer.
"""

import sys
import os
import io


def understand_print():
    """Trace what print() actually does."""
    
    print("=" * 70)
    print("WHAT DOES print() DO?")
    print("=" * 70)
    
    print("""
The print() function is defined in C (in CPython's bltinmodule.c).

Simplified version of what it does:

    def print(*objects, sep=' ', end='\\n', file=None, flush=False):
        if file is None:
            file = sys.stdout
        
        # Convert all objects to strings
        text = sep.join(str(obj) for obj in objects)
        
        # Add the ending (usually newline)
        text += end
        
        # Write to the file (stdout by default)
        file.write(text)
        
        # Flush if requested
        if flush:
            file.flush()

So print() is just a convenience wrapper around file.write()!
""")


def understand_stdout_layers():
    """Explore the layers in sys.stdout."""
    
    print("\n" + "=" * 70)
    print("sys.stdout LAYERS")
    print("=" * 70)
    
    print(f"""
sys.stdout is not a simple file - it has layers!

Type: {type(sys.stdout)}

Let's unwrap the layers:
""")
    
    # Layer 1: TextIOWrapper
    print(f"Layer 1: TextIOWrapper")
    print(f"  Type: {type(sys.stdout)}")
    print(f"  Encoding: {sys.stdout.encoding}")
    print(f"  Newline mode: {sys.stdout.newlines}")
    
    # Layer 2: BufferedWriter
    buffer = sys.stdout.buffer
    print(f"\nLayer 2: BufferedWriter (sys.stdout.buffer)")
    print(f"  Type: {type(buffer)}")
    
    # Layer 3: FileIO (raw)
    raw = buffer.raw
    print(f"\nLayer 3: FileIO (sys.stdout.buffer.raw)")
    print(f"  Type: {type(raw)}")
    print(f"  File descriptor: {raw.fileno()}")
    print(f"  Mode: {raw.mode}")
    
    print("""
The layers:
    
    TextIOWrapper:   Handles text encoding (UTF-8)
                     Converts str ↔ bytes
                     
    BufferedWriter:  Collects data in a buffer
                     Writes to OS in larger chunks (efficient!)
                     
    FileIO:          Direct interface to OS file descriptor
                     Calls OS write() system call
""")


def understand_file_descriptors():
    """File descriptors - same as in C!"""
    
    print("\n" + "=" * 70)
    print("FILE DESCRIPTORS")
    print("=" * 70)
    
    print("""
File descriptors work EXACTLY like in C!

In C:
    int fd = open("file.txt", O_RDONLY);  // Returns integer fd
    read(fd, buf, size);
    write(fd, buf, size);
    close(fd);
    
In Python (low-level):
    import os
    
    fd = os.open("file.txt", os.O_RDONLY)  # Returns integer fd
    data = os.read(fd, size)
    os.write(fd, data)
    os.close(fd)
    
Same system calls! Same file descriptor integers!
""")
    
    print("Standard file descriptors:")
    print(f"  stdin:  fd = {sys.stdin.fileno()}  (same as C's STDIN_FILENO)")
    print(f"  stdout: fd = {sys.stdout.fileno()}  (same as C's STDOUT_FILENO)")
    print(f"  stderr: fd = {sys.stderr.fileno()}  (same as C's STDERR_FILENO)")
    
    # Demonstrate low-level write
    print("\nUsing os.write() (raw system call wrapper):")
    message = b"  This was written with os.write()!\n"
    os.write(1, message)  # Write to fd 1 (stdout)


def understand_buffering():
    """Understand I/O buffering - why flush() matters."""
    
    print("\n" + "=" * 70)
    print("I/O BUFFERING")
    print("=" * 70)
    
    print("""
In C, you know about buffering:
    
    // stdio.h buffering modes:
    setvbuf(stdout, NULL, _IONBF, 0);  // No buffering
    setvbuf(stdout, NULL, _IOLBF, 0);  // Line buffering
    setvbuf(stdout, NULL, _IOFBF, 0);  // Full buffering
    
    // Or force flush:
    fflush(stdout);

Python has the same concepts:

    # Buffering modes (when opening files):
    open("file.txt", "w", buffering=0)   # No buffering (binary only)
    open("file.txt", "w", buffering=1)   # Line buffering (text only)
    open("file.txt", "w", buffering=-1)  # System default

    # Force flush:
    sys.stdout.flush()
    print("hello", flush=True)

Why buffering exists:
    - System calls are EXPENSIVE (context switch to kernel)
    - Better to batch many small writes into one big write
    - Trade-off: latency vs throughput
""")
    
    print("stdout buffering behavior:")
    print(f"  Is TTY: {sys.stdout.isatty()}")
    
    if sys.stdout.isatty():
        print("  Mode: Line-buffered (flushes on newline)")
    else:
        print("  Mode: Fully-buffered (flushes when buffer full)")
    
    print("""
This is why you sometimes need flush=True:
    
    # Progress indicator without newline:
    for i in range(10):
        print(".", end="", flush=True)  # Without flush, nothing appears!
        time.sleep(0.1)
    print()  # Final newline
""")


def understand_syscalls():
    """Trace actual system calls."""
    
    print("\n" + "=" * 70)
    print("TRACING SYSTEM CALLS")
    print("=" * 70)
    
    print("""
You can trace Python's system calls using strace (Linux):

    $ strace -e trace=write python -c "print('hello')"
    
    write(1, "hello\\n", 6)  = 6
    +++ exited with 0 +++

That's the SAME system call you'd see from C!

    $ strace -e trace=write ./c_program
    
    write(1, "hello\\n", 6)  = 6

The write() system call signature (from Linux):
    
    ssize_t write(int fd, const void *buf, size_t count);
    
    - fd:    File descriptor (1 = stdout)
    - buf:   Pointer to data
    - count: Number of bytes
    - Returns: Number of bytes written, or -1 on error

Python's os.write() is a thin wrapper:
    
    os.write(1, b"hello\\n")  # Calls write(1, "hello\\n", 6)
""")
    
    print("""
Common system calls Python uses:

File Operations:
    open()   - Open a file
    read()   - Read from file descriptor
    write()  - Write to file descriptor
    close()  - Close file descriptor
    lseek()  - Move file position
    fstat()  - Get file info

Process Operations:
    fork()   - Create child process
    exec()   - Execute program
    wait()   - Wait for child
    exit()   - Exit process
    kill()   - Send signal

Memory Operations:
    brk()    - Extend heap
    mmap()   - Map memory
    munmap() - Unmap memory

Network Operations:
    socket() - Create socket
    bind()   - Bind address
    listen() - Listen for connections
    accept() - Accept connection
    connect()- Connect to server
""")


def understand_ctypes():
    """Access C libraries directly with ctypes."""
    
    print("\n" + "=" * 70)
    print("CALLING C DIRECTLY: ctypes")
    print("=" * 70)
    
    print("""
Python can call C functions directly using ctypes!
This gives you direct access to libc and system calls.

This is like using dlopen/dlsym in C, or like Python's FFI.
""")
    
    import ctypes
    import ctypes.util
    
    # Find libc
    libc_name = ctypes.util.find_library('c')
    print(f"libc location: {libc_name}")
    
    # Load libc
    libc = ctypes.CDLL(libc_name)
    
    # Call getpid() - just like in C!
    print(f"\nCalling libc's getpid():")
    print(f"  libc.getpid() = {libc.getpid()}")
    print(f"  os.getpid()   = {os.getpid()}  (same!)")
    
    # Call write() directly
    print(f"\nCalling libc's write() directly:")
    message = b"  Hello from libc.write()!\n"
    libc.write(1, message, len(message))
    
    # Call strlen()
    print(f"\nCalling libc's strlen():")
    test_string = b"Hello, World!"
    libc.strlen.argtypes = [ctypes.c_char_p]
    libc.strlen.restype = ctypes.c_size_t
    result = libc.strlen(test_string)
    print(f"  strlen('{test_string.decode()}') = {result}")
    
    print("""
With ctypes, you can:
    - Call any C library function
    - Access system calls directly
    - Use C structs
    - Pass pointers
    
It's like writing C inside Python!
""")


def understand_raw_syscall():
    """Make raw system calls without libc."""
    
    print("\n" + "=" * 70)
    print("RAW SYSTEM CALLS (Advanced)")
    print("=" * 70)
    
    print("""
You can even bypass libc and make raw syscalls!

On Linux x86_64, system calls are made with the syscall instruction:
    - Syscall number in RAX
    - Arguments in RDI, RSI, RDX, R10, R8, R9
    - Return value in RAX

Syscall numbers (on x86_64 Linux):
    write = 1
    read  = 0
    open  = 2
    close = 3
    stat  = 4
    ...

In C, you'd use inline assembly or syscall():
    
    #include <sys/syscall.h>
    long result = syscall(SYS_write, 1, "hello\\n", 6);

In Python, you can use ctypes to call syscall():
""")
    
    try:
        import ctypes
        
        libc = ctypes.CDLL(None)  # Default libc
        syscall = libc.syscall
        
        # Write syscall (syscall number 1 on x86_64)
        # ssize_t write(int fd, const void *buf, size_t count)
        SYS_write = 1
        message = b"  Hello from raw syscall!\n"
        
        syscall.restype = ctypes.c_long
        result = syscall(SYS_write, 1, message, len(message))
        
        print(f"  syscall returned: {result} (bytes written)")
        
    except Exception as e:
        print(f"  Could not make raw syscall: {e}")
        print("  (This works on Linux x86_64)")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_print()
    understand_stdout_layers()
    understand_file_descriptors()
    understand_buffering()
    understand_syscalls()
    understand_ctypes()
    understand_raw_syscall()
    
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print("""
print("hello") execution path:

    1. print() formats the output
    2. sys.stdout.write() adds to text buffer
    3. TextIOWrapper encodes to UTF-8 bytes
    4. BufferedWriter collects in buffer
    5. FileIO writes to file descriptor
    6. Python calls libc's write()
    7. libc makes syscall instruction
    8. Kernel handles write()
    9. Data goes to terminal driver
    10. Characters appear on screen!

Key insight: Python's high-level print() ultimately makes
the SAME system calls as your C programs!

The interpreter is just a C program that:
    - Parses your Python code
    - Executes it by calling C functions
    - Those C functions make system calls
    
There's no magic - just layers of abstraction!

To trace system calls yourself:
    strace python -c "print('hello')"
    
Compare with C:
    strace ./hello_world
    
You'll see the same write(1, ...) calls!
""")
