"""
=============================================================================
CHAPTER 03: NO MAIN? ARGC/ARGV? - PROGRAM ENTRY AND ARGUMENTS
=============================================================================

In C, every program starts at main():
    
    int main(int argc, char **argv) {
        // argc = argument count
        // argv = argument vector (array of strings)
        return 0;
    }

In Python, there's NO main function! So how does it work?
And where are argc/argv?

=============================================================================
HOW PYTHON PROGRAMS START
=============================================================================

When you run: python script.py arg1 arg2

The Python interpreter (that C program!):
1. Reads script.py
2. Compiles to bytecode
3. Executes bytecode TOP TO BOTTOM
4. Exits when done (or on error)

There's no "entry point" - Python just runs from line 1!
"""

import sys
import os


def understand_program_execution():
    """Understand how Python programs are executed."""
    
    print("=" * 70)
    print("PYTHON PROGRAM EXECUTION")
    print("=" * 70)
    
    print("""
C Program Execution:
    
    1. OS loads executable into memory
    2. OS calls _start (in crt0.o)
    3. _start calls __libc_start_main
    4. __libc_start_main calls main(argc, argv)
    5. main() runs
    6. Return value of main() becomes exit code
    
Python Program Execution:
    
    1. OS runs: /usr/bin/python3 script.py
       (python3 is a compiled C program!)
    2. Python interpreter reads script.py
    3. Compiles to bytecode
    4. Executes bytecode from TOP to BOTTOM
    5. Every statement at module level runs
    6. When end of file reached, interpreter exits
    7. Exit code is 0 (success) unless sys.exit() called

Key difference:
    C: MUST have main(), that's where execution starts
    Python: NO required entry point, runs from top
""")


# =============================================================================
# THE __name__ TRICK - PYTHON'S "MAIN"
# =============================================================================

def understand_name_main():
    """Understand the if __name__ == '__main__' pattern."""
    
    print("\n" + "=" * 70)
    print("THE __name__ VARIABLE")
    print("=" * 70)
    
    print(f"""
Every Python module has a special variable: __name__

Current value of __name__: "{__name__}"

The rule:
    - If run directly (python script.py):  __name__ = "__main__"
    - If imported (import script):          __name__ = "script"

This is how we create a "main" function:

    def main():
        print("This is the main function")
    
    if __name__ == "__main__":
        main()

Why this works:
    - When you RUN the script directly: __name__ is "__main__", main() runs
    - When you IMPORT the script: __name__ is the module name, main() doesn't run

This is like having:
    // In C terms:
    if (this_is_the_main_file) {{
        main();
    }}
""")
    
    print(f"Right now, __name__ = '{__name__}'")
    if __name__ == "__main__":
        print("This script was RUN directly!")
    else:
        print("This script was IMPORTED!")


# =============================================================================
# ARGC AND ARGV IN PYTHON
# =============================================================================

def understand_argv():
    """sys.argv is Python's argc/argv."""
    
    print("\n" + "=" * 70)
    print("COMMAND LINE ARGUMENTS: sys.argv")
    print("=" * 70)
    
    print("""
In C:
    int main(int argc, char **argv) {
        printf("argc = %d\\n", argc);
        for (int i = 0; i < argc; i++)
            printf("argv[%d] = %s\\n", i, argv[i]);
        return 0;
    }
    
    $ ./program arg1 arg2
    argc = 3
    argv[0] = ./program
    argv[1] = arg1
    argv[2] = arg2

In Python:
    import sys
    
    print(f"argc = {len(sys.argv)}")
    for i, arg in enumerate(sys.argv):
        print(f"argv[{i}] = {arg}")
    
    $ python script.py arg1 arg2
    argc = 3
    argv[0] = script.py
    argv[1] = arg1
    argv[2] = arg2
""")
    
    print("Current sys.argv:")
    print(f"  len(sys.argv) = {len(sys.argv)} (this is like argc)")
    for i, arg in enumerate(sys.argv):
        print(f"  sys.argv[{i}] = '{arg}'")
    
    print("""
Key differences:
    C:      char **argv (array of char pointers, null-terminated strings)
    Python: list of str objects
    
    C:      argv[0] is the program name (./program or full path)
    Python: sys.argv[0] is the script name (script.py)
    
    C:      Must check argc before accessing argv[i]
    Python: Can use len(sys.argv), or try/except IndexError
""")


# =============================================================================
# ENVIRONMENT VARIABLES
# =============================================================================

def understand_environment():
    """Access environment variables like in C."""
    
    print("\n" + "=" * 70)
    print("ENVIRONMENT VARIABLES")
    print("=" * 70)
    
    print("""
In C:
    #include <stdlib.h>
    
    int main() {
        char *home = getenv("HOME");
        char *path = getenv("PATH");
        
        // Or access environ directly:
        extern char **environ;
        for (char **env = environ; *env; env++)
            printf("%s\\n", *env);
    }

In Python:
    import os
    
    home = os.environ.get("HOME")  # Returns None if not set
    home = os.environ["HOME"]      # Raises KeyError if not set
    
    # All environment variables:
    for key, value in os.environ.items():
        print(f"{key}={value}")
""")
    
    print("Example environment variables:")
    important_vars = ["HOME", "USER", "PATH", "SHELL", "PWD", "PYTHONPATH"]
    
    for var in important_vars:
        value = os.environ.get(var, "(not set)")
        if len(value) > 50:
            value = value[:50] + "..."
        print(f"  {var} = {value}")
    
    print(f"\nTotal environment variables: {len(os.environ)}")


# =============================================================================
# EXIT CODES
# =============================================================================

def understand_exit_codes():
    """Exit codes work like in C."""
    
    print("\n" + "=" * 70)
    print("EXIT CODES")
    print("=" * 70)
    
    print("""
In C:
    int main() {
        return 0;      // Success
        return 1;      // Error
        exit(42);      // Exit with code 42
    }
    
    $ ./program
    $ echo $?
    0

In Python:
    import sys
    
    sys.exit(0)        # Success
    sys.exit(1)        # Error
    sys.exit("Error!") # Prints message, exits with code 1
    
    # Or just let the script end (implicit exit(0))
    
    $ python script.py
    $ echo $?
    0

Common exit codes (same in C and Python):
    0:   Success
    1:   General error
    2:   Command line usage error
    126: Command not executable
    127: Command not found
    130: Killed by Ctrl+C (128 + SIGINT(2))
""")
    
    print("Current process ID:", os.getpid())
    print("Parent process ID:", os.getppid())


# =============================================================================
# STANDARD STREAMS
# =============================================================================

def understand_stdio():
    """Standard streams work like in C."""
    
    print("\n" + "=" * 70)
    print("STANDARD STREAMS: stdin, stdout, stderr")
    print("=" * 70)
    
    print("""
In C:
    #include <stdio.h>
    
    int main() {
        char buf[100];
        
        fgets(buf, 100, stdin);   // Read from stdin
        fputs(buf, stdout);       // Write to stdout
        fputs("Error!", stderr);  // Write to stderr
        
        // File descriptors:
        // stdin  = fd 0
        // stdout = fd 1
        // stderr = fd 2
    }

In Python:
    import sys
    
    line = sys.stdin.readline()    # Read from stdin
    sys.stdout.write(line)         # Write to stdout
    sys.stderr.write("Error!")     # Write to stderr
    
    # Or use print():
    print("To stdout")
    print("To stderr", file=sys.stderr)
    
    # File descriptors still work:
    sys.stdin.fileno()   # 0
    sys.stdout.fileno()  # 1
    sys.stderr.fileno()  # 2
""")
    
    print(f"stdin  file descriptor: {sys.stdin.fileno()}")
    print(f"stdout file descriptor: {sys.stdout.fileno()}")
    print(f"stderr file descriptor: {sys.stderr.fileno()}")
    
    print(f"\nstdout is a TTY: {sys.stdout.isatty()}")
    print(f"stdin is a TTY:  {sys.stdin.isatty()}")


# =============================================================================
# SIGNALS
# =============================================================================

def understand_signals():
    """Signal handling like in C."""
    
    print("\n" + "=" * 70)
    print("SIGNALS")
    print("=" * 70)
    
    print("""
In C:
    #include <signal.h>
    
    void handler(int signum) {
        printf("Caught signal %d\\n", signum);
    }
    
    int main() {
        signal(SIGINT, handler);   // Handle Ctrl+C
        signal(SIGTERM, handler);  // Handle kill
        // ...
    }

In Python:
    import signal
    
    def handler(signum, frame):
        print(f"Caught signal {signum}")
    
    signal.signal(signal.SIGINT, handler)   # Handle Ctrl+C
    signal.signal(signal.SIGTERM, handler)  # Handle kill
    
    # Default handlers:
    signal.SIG_DFL  # Default action
    signal.SIG_IGN  # Ignore signal
""")
    
    import signal
    
    print("Available signals:")
    common_signals = [
        ("SIGINT", "Interrupt (Ctrl+C)"),
        ("SIGTERM", "Termination (kill)"),
        ("SIGKILL", "Kill (can't catch!)"),
        ("SIGSTOP", "Stop (can't catch!)"),
        ("SIGCHLD", "Child process ended"),
        ("SIGALRM", "Alarm timer"),
        ("SIGUSR1", "User-defined 1"),
        ("SIGUSR2", "User-defined 2"),
    ]
    
    for sig_name, description in common_signals:
        if hasattr(signal, sig_name):
            sig_num = getattr(signal, sig_name)
            print(f"  {sig_name:10} ({sig_num:2}): {description}")


# =============================================================================
# DEMONSTRATION
# =============================================================================

if __name__ == "__main__":
    understand_program_execution()
    understand_name_main()
    understand_argv()
    understand_environment()
    understand_exit_codes()
    understand_stdio()
    understand_signals()
    
    print("\n" + "=" * 70)
    print("TRY IT YOURSELF")
    print("=" * 70)
    print("""
Run this script with arguments:

    python 03_program_entry.py arg1 arg2 "arg with spaces"

You'll see them in sys.argv!

Try these experiments:

1. Redirect stdin:
    echo "hello" | python -c "import sys; print(sys.stdin.read())"

2. Check exit code:
    python -c "import sys; sys.exit(42)"
    echo $?  # Should print 42

3. Redirect stdout/stderr:
    python script.py > output.txt 2> errors.txt

4. Environment variables:
    MY_VAR=hello python -c "import os; print(os.environ['MY_VAR'])"

5. Signal handling:
    # In one terminal:
    python -c "import time; [print(i) or time.sleep(1) for i in range(100)]"
    # In another terminal:
    kill -INT <pid>  # Sends SIGINT (like Ctrl+C)
""")
