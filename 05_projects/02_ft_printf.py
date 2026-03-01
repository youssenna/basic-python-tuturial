"""
=============================================================================
PROJECT 02: ft_printf in Python
=============================================================================
Recreating printf-like functionality in Python.
Compare with your C ft_printf implementation!

C Version:
    - Parse format string manually
    - Handle variadic arguments (va_list)
    - Implement each conversion specifier
    - Handle flags, width, precision

Python Version:
    - f-strings handle most cases
    - Format specification mini-language
    - We'll build a custom version for learning
=============================================================================
"""

import sys


# ========================
# PYTHON'S BUILT-IN WAYS
# ========================

def demo_python_formatting():
    """Demonstrate Python's built-in string formatting."""
    
    name = "World"
    num = 42
    pi = 3.14159
    
    print("=== PYTHON'S BUILT-IN FORMATTING ===\n")
    
    # Method 1: f-strings (Python 3.6+) - PREFERRED
    print("f-strings:")
    print(f"  Hello, {name}!")
    print(f"  Number: {num}")
    print(f"  Pi: {pi:.2f}")
    print(f"  Hex: {num:#x}")
    print(f"  Binary: {num:#b}")
    print(f"  Padded: {num:10d}")
    print(f"  Left-aligned: {name:<10}|")
    print(f"  Right-aligned: {name:>10}|")
    print(f"  Centered: {name:^10}|")
    
    # Method 2: str.format()
    print("\nstr.format():")
    print("  Hello, {}!".format(name))
    print("  {0} {1} {0}".format("Hello", "World"))
    print("  {name} is {age}".format(name="Alice", age=25))
    
    # Method 3: % operator (old style, like C printf)
    print("\n% operator (C-style):")
    print("  Hello, %s!" % name)
    print("  Number: %d" % num)
    print("  Float: %.2f" % pi)
    print("  Hex: %x" % num)
    print("  Multiple: %s is %d" % (name, num))


# ========================
# CUSTOM FT_PRINTF IMPLEMENTATION
# ========================

class FormatSpecifier:
    """Parse and store a format specifier."""
    
    def __init__(self):
        self.flags = set()        # -, +, space, #, 0
        self.width = 0            # Minimum width
        self.precision = -1       # Precision (-1 = not specified)
        self.specifier = ''       # c, s, p, d, i, u, x, X, %


def parse_format_spec(fmt, pos):
    """
    Parse a format specifier starting at position after %.
    
    Returns (FormatSpecifier, new_position)
    
    Format: %[flags][width][.precision]specifier
    """
    spec = FormatSpecifier()
    
    # Parse flags
    while pos < len(fmt) and fmt[pos] in '-+ #0':
        spec.flags.add(fmt[pos])
        pos += 1
    
    # Parse width
    while pos < len(fmt) and fmt[pos].isdigit():
        spec.width = spec.width * 10 + int(fmt[pos])
        pos += 1
    
    # Parse precision
    if pos < len(fmt) and fmt[pos] == '.':
        pos += 1
        spec.precision = 0
        while pos < len(fmt) and fmt[pos].isdigit():
            spec.precision = spec.precision * 10 + int(fmt[pos])
            pos += 1
    
    # Parse specifier
    if pos < len(fmt):
        spec.specifier = fmt[pos]
        pos += 1
    
    return spec, pos


def format_arg(spec, arg):
    """
    Format an argument according to the specifier.
    
    Like your conversion functions in C:
    - ft_putchar for %c
    - ft_putstr for %s
    - ft_putnbr for %d
    etc.
    """
    result = ""
    
    if spec.specifier == '%':
        result = '%'
    
    elif spec.specifier == 'c':
        # Character
        if isinstance(arg, int):
            result = chr(arg)
        else:
            result = str(arg)[0] if arg else ''
    
    elif spec.specifier == 's':
        # String
        if arg is None:
            result = "(null)"
        else:
            result = str(arg)
            if spec.precision >= 0:
                result = result[:spec.precision]
    
    elif spec.specifier in 'di':
        # Signed integer
        result = str(int(arg))
        if '+' in spec.flags and arg >= 0:
            result = '+' + result
        elif ' ' in spec.flags and arg >= 0:
            result = ' ' + result
    
    elif spec.specifier == 'u':
        # Unsigned integer
        n = int(arg)
        if n < 0:
            n = n & 0xFFFFFFFF  # Convert to unsigned (32-bit)
        result = str(n)
    
    elif spec.specifier == 'x':
        # Hexadecimal lowercase
        n = int(arg)
        if n < 0:
            n = n & 0xFFFFFFFF
        result = hex(n)[2:]
        if '#' in spec.flags and n != 0:
            result = '0x' + result
    
    elif spec.specifier == 'X':
        # Hexadecimal uppercase
        n = int(arg)
        if n < 0:
            n = n & 0xFFFFFFFF
        result = hex(n)[2:].upper()
        if '#' in spec.flags and n != 0:
            result = '0X' + result
    
    elif spec.specifier == 'p':
        # Pointer (address)
        result = hex(id(arg))
    
    elif spec.specifier == 'f':
        # Float
        if spec.precision < 0:
            spec.precision = 6
        result = f"{float(arg):.{spec.precision}f}"
        if '+' in spec.flags and arg >= 0:
            result = '+' + result
    
    else:
        result = f"?{spec.specifier}?"
    
    # Apply width
    if len(result) < spec.width:
        padding = spec.width - len(result)
        if '-' in spec.flags:
            result = result + ' ' * padding
        elif '0' in spec.flags and spec.specifier in 'diuxXf':
            # Handle zero padding with sign
            if result and result[0] in '+-':
                result = result[0] + '0' * padding + result[1:]
            else:
                result = '0' * padding + result
        else:
            result = ' ' * padding + result
    
    return result


def ft_printf(fmt, *args):
    """
    Custom printf implementation.
    
    Supports: %c %s %p %d %i %u %x %X %%
    Flags: - + space # 0
    Width and precision
    
    Returns: Number of characters printed (like C printf)
    """
    result = ""
    arg_index = 0
    pos = 0
    
    while pos < len(fmt):
        if fmt[pos] == '%':
            pos += 1
            if pos >= len(fmt):
                break
            
            # Parse format specifier
            spec, pos = parse_format_spec(fmt, pos)
            
            # Get argument (if needed)
            if spec.specifier != '%':
                if arg_index < len(args):
                    arg = args[arg_index]
                    arg_index += 1
                else:
                    arg = None
            else:
                arg = None
            
            # Format and append
            result += format_arg(spec, arg)
        else:
            result += fmt[pos]
            pos += 1
    
    # Print and return length
    print(result, end='')
    return len(result)


# ========================
# DEMONSTRATION
# ========================

if __name__ == "__main__":
    demo_python_formatting()
    
    print("\n" + "="*60)
    print("=== CUSTOM FT_PRINTF ===")
    print("="*60 + "\n")
    
    # Basic tests
    print("Basic tests:")
    ft_printf("Hello, %s!\n", "World")
    ft_printf("Character: %c\n", 65)
    ft_printf("Integer: %d\n", 42)
    ft_printf("Negative: %d\n", -42)
    ft_printf("Unsigned: %u\n", -1)
    ft_printf("Hex: %x\n", 255)
    ft_printf("HEX: %X\n", 255)
    ft_printf("Pointer: %p\n", "Hello")
    ft_printf("Percent: %%\n")
    
    # Flags tests
    print("\nFlags tests:")
    ft_printf("Plus flag: %+d, %+d\n", 42, -42)
    ft_printf("Space flag: % d, % d\n", 42, -42)
    ft_printf("Hash flag: %#x, %#X\n", 255, 255)
    
    # Width tests
    print("\nWidth tests:")
    ft_printf("[%10s]\n", "hello")
    ft_printf("[%-10s]\n", "hello")
    ft_printf("[%10d]\n", 42)
    ft_printf("[%-10d]\n", 42)
    ft_printf("[%010d]\n", 42)
    
    # Precision tests
    print("\nPrecision tests:")
    ft_printf("[%.5s]\n", "hello world")
    ft_printf("[%.2f]\n", 3.14159)
    ft_printf("[%.5f]\n", 3.14159)
    
    # Multiple arguments
    print("\nMultiple arguments:")
    count = ft_printf("Name: %s, Age: %d, Score: %.2f\n", "Alice", 25, 95.5)
    print(f"(Printed {count} characters)")
    
    print("\n" + "="*60)
    print("COMPARISON: C ft_printf vs Python")
    print("="*60)
    print("""
C ft_printf Implementation:
- Handle va_list and va_arg macros
- Manual string parsing character by character
- Implement itoa, utoa, hex conversion from scratch
- Handle buffer sizes and write() calls
- Edge cases: NULL strings, min/max integers
- Usually 200-500 lines of code

Python ft_printf Implementation:
- Built-in type conversion
- String operations are simple
- No manual memory management
- About 100 lines of code

Python Native Approach (f-strings):
- Built into the language
- Handles everything automatically
- 1 line of code: print(f"Hello, {name}!")

The 42 project teaches you how formatting works internally.
In production Python, use f-strings!
""")


# ========================
# EXERCISES
# ========================

"""
EXERCISES:

1. Add support for field width with * (width from argument):
   ft_printf("%*d", 10, 42) -> "        42"

2. Add support for precision with * (precision from argument):
   ft_printf("%.*s", 5, "hello world") -> "hello"

3. Handle edge cases:
   - NULL/None string
   - Integer overflow
   - Empty format string

4. Add color support:
   ft_printf("%{red}Error:%{reset} %s", msg)

5. Implement fprintf that writes to a file:
   ft_fprintf(file, "...", args)

6. Benchmark your implementation vs Python's built-in formatting

Try implementing these below!
"""

# Your code here:
