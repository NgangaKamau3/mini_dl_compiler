# Tiny Deep Learning Compiler

A minimal compiler that parses simple computation graphs (e.g., `y = a*x + b`) and lowers them into pseudo-assembly instructions.

## Features

- **Expression Parser**: Parses mathematical expressions into Abstract Syntax Trees (AST)
- **Computation Graph**: Represents operations as a directed acyclic graph (DAG)
- **Code Generation**: Lowers computation graphs into pseudo-assembly
- **Virtual Machine**: Executes generated assembly code
- **Operator Support**: Addition, subtraction, multiplication, division, parentheses

## Architecture

```
Input Expression → Parser → AST → IR Builder → Computation Graph
                                                      ↓
                                              Code Generator
                                                      ↓
                                              Pseudo-Assembly
                                                      ↓
                                              Virtual Machine
```

## Quick Start

### Basic Usage

```python
from compiler import Compiler

# Create compiler instance
compiler = Compiler()

# Compile and run an expression
expression = "a*x + b"
inputs = {'a': 2.0, 'x': 5.0, 'b': 3.0}

result = compiler.compile_and_run(expression, inputs)

print(result['graph'].visualize())  # Show computation graph
print(result['assembly'])           # Show generated assembly
print(f"Output: {result['output']}")  # Show result
```

### Running Examples

```bash
# Run the main compiler demo
python compiler.py

# Run all examples
python examples.py

# Run tests
python test_compiler.py
```

## Instruction Set

The pseudo-assembly uses the following instructions:

| Instruction | Format | Description |
|------------|--------|-------------|
| `LOAD` | `LOAD reg, value/name` | Load a value or input into a register |
| `STORE` | `STORE name, reg` | Store register value to memory |
| `ADD` | `ADD dest, src1, src2` | Add two registers |
| `SUB` | `SUB dest, src1, src2` | Subtract two registers |
| `MUL` | `MUL dest, src1, src2` | Multiply two registers |
| `DIV` | `DIV dest, src1, src2` | Divide two registers |
| `MOV` | `MOV dest, src` | Copy register to another |

## Example: Linear Function

**Input Expression:** `y = a*x + b`

**Computation Graph:**
```
Computation Graph:
==================================================
a: INPUT
x: INPUT
b: INPUT
v0: MUL(a, x)
y: ADD(v0, b)
==================================================
Outputs: y
```

**Generated Assembly:**
```assembly
# Pseudo-Assembly Code
# ================================================

  LOAD r0, a  # Load input 'a'
  LOAD r1, x  # Load input 'x'
  LOAD r2, b  # Load input 'b'
  MUL r3, r0, r1  # a * x
  ADD r4, r3, r2  # v0 + b
```

**Execution:**
```python
inputs = {'a': 2.0, 'x': 5.0, 'b': 3.0}
# Output: y = 13.0  (2.0 * 5.0 + 3.0)
```

## Project Structure

```
writing/
├── compiler.py         # Main compiler implementation
├── graph.py           # Computation graph data structures
├── assembly.py        # Pseudo-assembly and virtual machine
├── examples.py        # Example programs
├── test_compiler.py   # Test suite
└── README.md          # This file
```

## Components

### Graph Module (`graph.py`)

- **`Node`**: Represents operations (INPUT, CONSTANT, ADD, MUL, etc.)
- **`Graph`**: Manages nodes and dependencies
- **`OpType`**: Enumeration of supported operations

### Assembly Module (`assembly.py`)

- **`Instruction`**: Represents a single assembly instruction
- **`AssemblyProgram`**: Collection of instructions
- **`RegisterAllocator`**: Allocates virtual registers
- **`VirtualMachine`**: Executes assembly programs

### Compiler Module (`compiler.py`)

- **`Parser`**: Recursive descent parser for expressions
- **`CodeGenerator`**: Generates assembly from graphs
- **`Compiler`**: Orchestrates parsing and code generation

## Supported Expressions

The compiler supports:

- **Variables**: `a`, `x`, `b`, etc.
- **Constants**: `5`, `3.14`, etc.
- **Binary Operations**: `+`, `-`, `*`, `/`
- **Parentheses**: `(a + b) * c`
- **Complex Expressions**: `a*x*x + b*x + c`

## Design Decisions

1. **Simple Register Allocation**: Uses unlimited virtual registers for simplicity
2. **Topological Ordering**: Ensures dependencies are computed before use
3. **Recursive Descent Parser**: Easy to understand and extend
4. **Operator Overloading**: Allows building graphs with Python operators
5. **Virtual Machine**: Enables testing without real hardware

## Future Extensions

- **Optimizations**: Constant folding, dead code elimination
- **Control Flow**: Conditionals and loops
- **Functions**: User-defined functions and calls
- **Type System**: Support for different data types
- **Real Backend**: Target actual assembly (x86, ARM, etc.)
- **Tensor Operations**: Matrix multiplication, convolution

## Testing

Run the test suite to verify correctness:

```bash
python test_compiler.py
```

Tests cover:
- Graph construction and topological sorting
- Expression parsing with various operators
- Code generation for different operations
- Virtual machine instruction execution
- End-to-end compilation and execution

## License

This is an educational project demonstrating compiler design principles.

## Author

Built as a demonstration of compiler construction for deep learning computations.
