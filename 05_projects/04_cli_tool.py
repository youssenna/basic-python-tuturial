"""
=============================================================================
PROJECT 04: Command-Line Interface (CLI) Tool
=============================================================================
Build a professional CLI tool using Python's argparse module.

This combines:
- Argument parsing (like your C getopt or manual parsing)
- File I/O
- Error handling
- Good UX practices

This is a practical skill - many Python tools are CLI-based!
=============================================================================
"""

import argparse
import os
import sys
from pathlib import Path


# ========================
# SIMPLE CLI EXAMPLE
# ========================

def simple_cli():
    """
    Basic argparse example.
    
    Compare with C:
        int main(int argc, char **argv) {
            for (int i = 0; i < argc; i++)
                printf("argv[%d] = %s\\n", i, argv[i]);
        }
    """
    parser = argparse.ArgumentParser(
        description="A simple CLI tool example",
        epilog="This is shown at the bottom of help"
    )
    
    # Positional argument (required)
    parser.add_argument('filename', help='File to process')
    
    # Optional arguments
    parser.add_argument('-v', '--verbose', 
                        action='store_true',
                        help='Enable verbose output')
    
    parser.add_argument('-n', '--number', 
                        type=int, 
                        default=10,
                        help='Number of lines (default: 10)')
    
    parser.add_argument('-o', '--output',
                        type=str,
                        help='Output file (default: stdout)')
    
    args = parser.parse_args()
    
    print(f"Filename: {args.filename}")
    print(f"Verbose: {args.verbose}")
    print(f"Number: {args.number}")
    print(f"Output: {args.output}")
    
    return args


# ========================
# FILE UTILITY CLI (Like cat, head, tail)
# ========================

def create_file_util_cli():
    """Create a file utility with subcommands like cat, head, tail."""
    
    parser = argparse.ArgumentParser(
        prog='pyfile',
        description='Python File Utilities - like cat, head, tail, wc combined'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # --- cat command ---
    cat_parser = subparsers.add_parser('cat', help='Display file contents')
    cat_parser.add_argument('files', nargs='+', help='Files to display')
    cat_parser.add_argument('-n', '--number', action='store_true', 
                            help='Number all output lines')
    
    # --- head command ---
    head_parser = subparsers.add_parser('head', help='Display first lines')
    head_parser.add_argument('file', help='File to read')
    head_parser.add_argument('-n', '--lines', type=int, default=10,
                             help='Number of lines (default: 10)')
    
    # --- tail command ---
    tail_parser = subparsers.add_parser('tail', help='Display last lines')
    tail_parser.add_argument('file', help='File to read')
    tail_parser.add_argument('-n', '--lines', type=int, default=10,
                             help='Number of lines (default: 10)')
    
    # --- wc command ---
    wc_parser = subparsers.add_parser('wc', help='Word, line, character counts')
    wc_parser.add_argument('files', nargs='+', help='Files to count')
    wc_parser.add_argument('-l', '--lines', action='store_true',
                           help='Count lines only')
    wc_parser.add_argument('-w', '--words', action='store_true',
                           help='Count words only')
    wc_parser.add_argument('-c', '--chars', action='store_true',
                           help='Count characters only')
    
    # --- find command ---
    find_parser = subparsers.add_parser('find', help='Find files')
    find_parser.add_argument('directory', nargs='?', default='.',
                             help='Directory to search (default: .)')
    find_parser.add_argument('-n', '--name', help='Filename pattern')
    find_parser.add_argument('-t', '--type', choices=['f', 'd'],
                             help='File type: f=file, d=directory')
    
    return parser


# ========================
# COMMAND IMPLEMENTATIONS
# ========================

def cmd_cat(args):
    """Implement cat command."""
    line_num = 0
    for filename in args.files:
        try:
            with open(filename, 'r') as f:
                for line in f:
                    line_num += 1
                    if args.number:
                        print(f"{line_num:6d}  {line}", end='')
                    else:
                        print(line, end='')
        except FileNotFoundError:
            print(f"pyfile: {filename}: No such file", file=sys.stderr)
        except PermissionError:
            print(f"pyfile: {filename}: Permission denied", file=sys.stderr)


def cmd_head(args):
    """Implement head command."""
    try:
        with open(args.file, 'r') as f:
            for i, line in enumerate(f):
                if i >= args.lines:
                    break
                print(line, end='')
    except FileNotFoundError:
        print(f"pyfile: {args.file}: No such file", file=sys.stderr)
        sys.exit(1)


def cmd_tail(args):
    """Implement tail command."""
    try:
        with open(args.file, 'r') as f:
            lines = f.readlines()
            for line in lines[-args.lines:]:
                print(line, end='')
    except FileNotFoundError:
        print(f"pyfile: {args.file}: No such file", file=sys.stderr)
        sys.exit(1)


def cmd_wc(args):
    """Implement wc command."""
    total_lines = total_words = total_chars = 0
    
    for filename in args.files:
        try:
            with open(filename, 'r') as f:
                content = f.read()
                lines = content.count('\n')
                words = len(content.split())
                chars = len(content)
                
                total_lines += lines
                total_words += words
                total_chars += chars
                
                # Print based on flags
                parts = []
                if args.lines or not (args.lines or args.words or args.chars):
                    parts.append(f"{lines:8d}")
                if args.words or not (args.lines or args.words or args.chars):
                    parts.append(f"{words:8d}")
                if args.chars or not (args.lines or args.words or args.chars):
                    parts.append(f"{chars:8d}")
                parts.append(filename)
                print(" ".join(parts))
                
        except FileNotFoundError:
            print(f"pyfile: {filename}: No such file", file=sys.stderr)
    
    # Print total if multiple files
    if len(args.files) > 1:
        parts = []
        if args.lines or not (args.lines or args.words or args.chars):
            parts.append(f"{total_lines:8d}")
        if args.words or not (args.lines or args.words or args.chars):
            parts.append(f"{total_words:8d}")
        if args.chars or not (args.lines or args.words or args.chars):
            parts.append(f"{total_chars:8d}")
        parts.append("total")
        print(" ".join(parts))


def cmd_find(args):
    """Implement find command."""
    import fnmatch
    
    directory = Path(args.directory)
    
    if not directory.exists():
        print(f"pyfile: {args.directory}: No such directory", file=sys.stderr)
        sys.exit(1)
    
    for path in directory.rglob('*'):
        # Filter by type
        if args.type == 'f' and not path.is_file():
            continue
        if args.type == 'd' and not path.is_dir():
            continue
        
        # Filter by name pattern
        if args.name and not fnmatch.fnmatch(path.name, args.name):
            continue
        
        print(path)


# ========================
# MAIN CLI RUNNER
# ========================

def run_file_util():
    """Run the file utility CLI."""
    parser = create_file_util_cli()
    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        sys.exit(0)
    
    commands = {
        'cat': cmd_cat,
        'head': cmd_head,
        'tail': cmd_tail,
        'wc': cmd_wc,
        'find': cmd_find,
    }
    
    commands[args.command](args)


# ========================
# COLORED OUTPUT
# ========================

class Colors:
    """ANSI color codes for terminal output."""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'


def colored(text, color):
    """Wrap text in color codes."""
    return f"{color}{text}{Colors.RESET}"


def print_success(message):
    print(colored(f"✓ {message}", Colors.GREEN))


def print_error(message):
    print(colored(f"✗ {message}", Colors.RED), file=sys.stderr)


def print_warning(message):
    print(colored(f"⚠ {message}", Colors.YELLOW))


def print_info(message):
    print(colored(f"ℹ {message}", Colors.CYAN))


# ========================
# PROGRESS BAR
# ========================

def progress_bar(current, total, width=50, prefix=''):
    """Display a progress bar."""
    percent = current / total
    filled = int(width * percent)
    bar = '█' * filled + '░' * (width - filled)
    print(f'\r{prefix}|{bar}| {percent*100:.1f}%', end='', flush=True)
    if current == total:
        print()


# ========================
# INTERACTIVE PROMPTS
# ========================

def confirm(message, default=False):
    """Ask for yes/no confirmation."""
    suffix = " [Y/n]" if default else " [y/N]"
    response = input(message + suffix + " ").strip().lower()
    
    if not response:
        return default
    return response in ('y', 'yes')


def prompt(message, default=None, validator=None):
    """Prompt for input with optional default and validation."""
    if default:
        message += f" [{default}]"
    
    while True:
        response = input(message + ": ").strip()
        
        if not response and default:
            response = default
        
        if validator:
            try:
                return validator(response)
            except Exception as e:
                print_error(str(e))
        else:
            return response


def select(message, options):
    """Let user select from a list of options."""
    print(message)
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")
    
    while True:
        try:
            choice = int(input("Enter number: "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            print_error(f"Choose 1-{len(options)}")
        except ValueError:
            print_error("Enter a number")


# ========================
# DEMONSTRATION
# ========================

if __name__ == "__main__":
    print("=" * 60)
    print("CLI TOOL DEMONSTRATION")
    print("=" * 60)
    
    # Demo colors
    print("\n--- Colors ---")
    print_success("This is a success message")
    print_error("This is an error message")
    print_warning("This is a warning message")
    print_info("This is an info message")
    
    # Demo progress bar
    print("\n--- Progress Bar ---")
    import time
    for i in range(101):
        progress_bar(i, 100, prefix='Processing: ')
        time.sleep(0.02)
    
    # Demo prompts
    print("\n--- Interactive Prompts ---")
    print("(Press Enter for defaults)")
    
    name = prompt("Enter your name", default="User")
    print(f"Hello, {name}!")
    
    age = prompt("Enter your age", validator=lambda x: int(x) if int(x) > 0 else None)
    print(f"You are {age} years old")
    
    language = select("Choose your favorite language:", 
                      ["Python", "C", "JavaScript", "Rust"])
    print(f"You chose: {language}")
    
    if confirm("Would you like to continue?", default=True):
        print("Continuing...")
    else:
        print("Stopping...")
    
    print("\n" + "=" * 60)
    print("To run the file utility CLI, use:")
    print("  python 04_cli_tool.py cat <file>")
    print("  python 04_cli_tool.py head -n 5 <file>")
    print("  python 04_cli_tool.py wc <file>")
    print("  python 04_cli_tool.py find . -n '*.py'")
    print("=" * 60)
    
    # Uncomment to run the file utility:
    # run_file_util()


# ========================
# EXERCISES
# ========================

"""
EXERCISES:

1. Add a 'grep' subcommand:
   - Search for pattern in files
   - Support -i (case insensitive)
   - Support -n (show line numbers)
   - Support -c (count matches)

2. Add a 'diff' subcommand:
   - Compare two files
   - Show differences line by line

3. Add a 'sort' subcommand:
   - Sort lines in a file
   - Support -r (reverse)
   - Support -n (numeric sort)

4. Create a configuration file:
   - Store default options
   - Use JSON or YAML format

5. Add shell completion:
   - Generate completion scripts for bash/zsh
   - Use argcomplete library

6. Package the CLI:
   - Create setup.py
   - Make it installable with pip
   - Add entry point for command

Try implementing these below!
"""

# Your code here:
