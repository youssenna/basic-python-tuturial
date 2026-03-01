"""
=============================================================================
PROJECT 03: Push_swap Visualizer
=============================================================================
Create a visualizer for your push_swap project!

This project combines:
- File I/O (reading operations)
- Data structures (stacks)
- OOP (representing state)
- Visualization (optional with matplotlib or terminal)
=============================================================================
"""

from collections import deque
import time
import sys
import os


class PushSwapSimulator:
    """
    Simulates push_swap operations.
    
    This class represents both stacks and can execute operations,
    just like the checker program in the 42 project.
    """
    
    def __init__(self, numbers):
        """Initialize stack A with numbers, stack B empty."""
        self.stack_a = deque(numbers)
        self.stack_b = deque()
        self.operations_count = 0
        self.history = []  # Store states for visualization
        self._save_state("initial")
    
    def _save_state(self, operation):
        """Save current state for visualization."""
        self.history.append({
            'operation': operation,
            'stack_a': list(self.stack_a),
            'stack_b': list(self.stack_b),
        })
    
    # ========================
    # SWAP OPERATIONS
    # ========================
    
    def sa(self):
        """Swap first 2 elements of stack A."""
        if len(self.stack_a) >= 2:
            self.stack_a[0], self.stack_a[1] = self.stack_a[1], self.stack_a[0]
        self.operations_count += 1
        self._save_state("sa")
    
    def sb(self):
        """Swap first 2 elements of stack B."""
        if len(self.stack_b) >= 2:
            self.stack_b[0], self.stack_b[1] = self.stack_b[1], self.stack_b[0]
        self.operations_count += 1
        self._save_state("sb")
    
    def ss(self):
        """sa and sb at the same time."""
        if len(self.stack_a) >= 2:
            self.stack_a[0], self.stack_a[1] = self.stack_a[1], self.stack_a[0]
        if len(self.stack_b) >= 2:
            self.stack_b[0], self.stack_b[1] = self.stack_b[1], self.stack_b[0]
        self.operations_count += 1
        self._save_state("ss")
    
    # ========================
    # PUSH OPERATIONS
    # ========================
    
    def pa(self):
        """Push first element of B onto A."""
        if self.stack_b:
            self.stack_a.appendleft(self.stack_b.popleft())
        self.operations_count += 1
        self._save_state("pa")
    
    def pb(self):
        """Push first element of A onto B."""
        if self.stack_a:
            self.stack_b.appendleft(self.stack_a.popleft())
        self.operations_count += 1
        self._save_state("pb")
    
    # ========================
    # ROTATE OPERATIONS
    # ========================
    
    def ra(self):
        """Rotate A up - first becomes last."""
        if self.stack_a:
            self.stack_a.rotate(-1)
        self.operations_count += 1
        self._save_state("ra")
    
    def rb(self):
        """Rotate B up - first becomes last."""
        if self.stack_b:
            self.stack_b.rotate(-1)
        self.operations_count += 1
        self._save_state("rb")
    
    def rr(self):
        """ra and rb at the same time."""
        if self.stack_a:
            self.stack_a.rotate(-1)
        if self.stack_b:
            self.stack_b.rotate(-1)
        self.operations_count += 1
        self._save_state("rr")
    
    # ========================
    # REVERSE ROTATE OPERATIONS
    # ========================
    
    def rra(self):
        """Reverse rotate A - last becomes first."""
        if self.stack_a:
            self.stack_a.rotate(1)
        self.operations_count += 1
        self._save_state("rra")
    
    def rrb(self):
        """Reverse rotate B - last becomes first."""
        if self.stack_b:
            self.stack_b.rotate(1)
        self.operations_count += 1
        self._save_state("rrb")
    
    def rrr(self):
        """rra and rrb at the same time."""
        if self.stack_a:
            self.stack_a.rotate(1)
        if self.stack_b:
            self.stack_b.rotate(1)
        self.operations_count += 1
        self._save_state("rrr")
    
    # ========================
    # UTILITIES
    # ========================
    
    def execute(self, operation):
        """Execute a single operation by name."""
        ops = {
            'sa': self.sa, 'sb': self.sb, 'ss': self.ss,
            'pa': self.pa, 'pb': self.pb,
            'ra': self.ra, 'rb': self.rb, 'rr': self.rr,
            'rra': self.rra, 'rrb': self.rrb, 'rrr': self.rrr,
        }
        
        op = operation.strip().lower()
        if op in ops:
            ops[op]()
            return True
        return False
    
    def execute_all(self, operations):
        """Execute a list of operations."""
        for op in operations:
            if op.strip():
                if not self.execute(op):
                    raise ValueError(f"Unknown operation: {op}")
    
    def is_sorted(self):
        """Check if stack A is sorted and B is empty."""
        if self.stack_b:
            return False
        return list(self.stack_a) == sorted(self.stack_a)
    
    def __str__(self):
        a_str = ' '.join(map(str, self.stack_a))
        b_str = ' '.join(map(str, self.stack_b))
        return f"A: [{a_str}]\nB: [{b_str}]"


# ========================
# TERMINAL VISUALIZER
# ========================

def visualize_terminal(simulator, delay=0.3, max_height=20):
    """
    Visualize push_swap in the terminal.
    Shows bars representing numbers in each stack.
    """
    
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def draw_state(state, step, total):
        clear_screen()
        
        stack_a = state['stack_a']
        stack_b = state['stack_b']
        operation = state['operation']
        
        # Find max value for scaling
        all_nums = stack_a + stack_b
        if not all_nums:
            return
        
        max_val = max(all_nums)
        min_val = min(all_nums)
        
        # Calculate bar widths (scale to terminal width)
        width = 30
        
        print("=" * 70)
        print(f"Step {step}/{total}: {operation}")
        print("=" * 70)
        print()
        
        # Print stacks side by side
        max_len = max(len(stack_a), len(stack_b), 1)
        
        print(f"{'Stack A':^35} | {'Stack B':^35}")
        print("-" * 35 + "-+-" + "-" * 35)
        
        for i in range(max_len):
            # Stack A
            if i < len(stack_a):
                val = stack_a[i]
                bar_len = int((val - min_val + 1) / (max_val - min_val + 1) * width) if max_val != min_val else width
                bar = '█' * bar_len
                a_part = f"{val:3d} {bar:<{width}}"
            else:
                a_part = " " * 35
            
            # Stack B
            if i < len(stack_b):
                val = stack_b[i]
                bar_len = int((val - min_val + 1) / (max_val - min_val + 1) * width) if max_val != min_val else width
                bar = '█' * bar_len
                b_part = f"{val:3d} {bar:<{width}}"
            else:
                b_part = " " * 35
            
            print(f"{a_part} | {b_part}")
        
        print()
        print(f"A size: {len(stack_a):3d} | B size: {len(stack_b):3d}")
        print()
    
    # Animate through history
    for i, state in enumerate(simulator.history):
        draw_state(state, i, len(simulator.history) - 1)
        time.sleep(delay)
    
    # Final status
    if simulator.is_sorted():
        print("✅ Stack is sorted!")
    else:
        print("❌ Stack is NOT sorted!")
    print(f"Total operations: {simulator.operations_count}")


# ========================
# SIMPLE TEXT VISUALIZER
# ========================

def visualize_simple(simulator):
    """Simple text-based visualization (no animation)."""
    
    print("\n" + "=" * 50)
    print("PUSH_SWAP EXECUTION TRACE")
    print("=" * 50)
    
    for i, state in enumerate(simulator.history):
        print(f"\nStep {i}: {state['operation']}")
        print(f"  A: {state['stack_a']}")
        print(f"  B: {state['stack_b']}")
    
    print("\n" + "=" * 50)
    if simulator.is_sorted():
        print("✅ RESULT: Sorted!")
    else:
        print("❌ RESULT: Not sorted!")
    print(f"Total operations: {simulator.operations_count}")
    print("=" * 50)


# ========================
# CHECKER FUNCTION
# ========================

def checker(numbers, operations):
    """
    Check if operations sort the numbers.
    
    Like the checker program in the 42 project.
    
    Args:
        numbers: List of integers
        operations: List of operation strings
    
    Returns:
        (bool, int): (is_sorted, operation_count)
    """
    sim = PushSwapSimulator(numbers)
    sim.execute_all(operations)
    return sim.is_sorted(), sim.operations_count


# ========================
# DEMONSTRATION
# ========================

if __name__ == "__main__":
    print("=== PUSH_SWAP SIMULATOR ===\n")
    
    # Example: Sort [3, 2, 1]
    numbers = [3, 2, 1]
    operations = ["sa", "rra"]
    
    print(f"Initial numbers: {numbers}")
    print(f"Operations: {operations}")
    print()
    
    sim = PushSwapSimulator(numbers)
    print(f"Initial state:\n{sim}\n")
    
    sim.execute_all(operations)
    print(f"Final state:\n{sim}\n")
    
    is_sorted, count = checker(numbers, operations)
    print(f"Sorted: {is_sorted}")
    print(f"Operations: {count}")
    
    # Larger example
    print("\n" + "=" * 50)
    print("LARGER EXAMPLE")
    print("=" * 50 + "\n")
    
    numbers = [5, 3, 4, 1, 2]
    operations = [
        "pb", "pb",           # Push 5 and 3 to B
        "ra",                  # Rotate A
        "pa", "pa",           # Push back to A
        "ra", "ra", "ra",     # Rotate A
    ]
    
    print(f"Numbers: {numbers}")
    print(f"Operations: {operations}")
    
    sim = PushSwapSimulator(numbers)
    sim.execute_all(operations)
    
    # Simple visualization
    visualize_simple(sim)
    
    # Uncomment for animated terminal visualization:
    # sim2 = PushSwapSimulator(numbers)
    # sim2.execute_all(operations)
    # visualize_terminal(sim2, delay=0.5)


# ========================
# EXERCISES
# ========================

"""
EXERCISES:

1. Read operations from a file or stdin:
   def read_operations(filename):
       ...

2. Implement a simple sorting algorithm in Python and generate operations:
   def simple_sort(numbers):
       # Return list of operations to sort numbers
       ...

3. Add validation:
   - Check for duplicate numbers
   - Check for invalid operations
   - Check for non-integer input

4. Create a graphical visualizer using matplotlib or pygame

5. Implement operation optimization:
   - Replace ra + rb with rr
   - Remove redundant operations (ra followed by rra)

6. Generate test cases:
   - Random permutations
   - Already sorted
   - Reverse sorted
   - Various sizes (3, 5, 100, 500)

7. Benchmark: Count operations for different input sizes
   and compare with 42 requirements:
   - 3 numbers: <= 3 operations
   - 5 numbers: <= 12 operations
   - 100 numbers: <= 700 operations
   - 500 numbers: <= 5500 operations

Try implementing these below!
"""

# Your code here:
