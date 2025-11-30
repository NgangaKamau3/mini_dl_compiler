"""
Example Programs for the Deep Learning Compiler

Demonstrates various compilation scenarios.
"""

from compiler import Compiler


def example_linear():
    """Example: Linear function y = a*x + b"""
    print("=" * 70)
    print("LINEAR FUNCTION: y = a*x + b")
    print("=" * 70)
    
    compiler = Compiler()
    expression = "a*x + b"
    inputs = {'a': 2.0, 'x': 5.0, 'b': 3.0}
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"\nExpression: {expression}")
    print(f"Inputs: {inputs}")
    print()
    print(result['graph'].visualize())
    print()
    print(result['assembly'])
    print()
    print(f"Result: y = {result['output']}")
    print(f"Verification: {inputs['a']} * {inputs['x']} + {inputs['b']} = {inputs['a'] * inputs['x'] + inputs['b']}")
    print()


def example_quadratic():
    """Example: Quadratic y = a*x*x + b*x + c"""
    print("=" * 70)
    print("QUADRATIC FUNCTION: y = a*x*x + b*x + c")
    print("=" * 70)
    
    compiler = Compiler()
    expression = "a*x*x + b*x + c"
    inputs = {'a': 1.0, 'x': 3.0, 'b': 2.0, 'c': 1.0}
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"\nExpression: {expression}")
    print(f"Inputs: {inputs}")
    print()
    print(result['graph'].visualize())
    print()
    print(result['assembly'])
    print()
    expected = inputs['a'] * inputs['x']**2 + inputs['b'] * inputs['x'] + inputs['c']
    print(f"Result: y = {result['output']}")
    print(f"Verification: {expected}")
    print()


def example_complex():
    """Example: Complex expression with multiple operations"""
    print("=" * 70)
    print("COMPLEX EXPRESSION: y = (a + b) * (c - d) / e")
    print("=" * 70)
    
    compiler = Compiler()
    expression = "(a + b) * (c - d) / e"
    inputs = {'a': 3.0, 'b': 2.0, 'c': 10.0, 'd': 4.0, 'e': 2.0}
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"\nExpression: {expression}")
    print(f"Inputs: {inputs}")
    print()
    print(result['graph'].visualize())
    print()
    print(result['assembly'])
    print()
    expected = (inputs['a'] + inputs['b']) * (inputs['c'] - inputs['d']) / inputs['e']
    print(f"Result: y = {result['output']}")
    print(f"Verification: {expected}")
    print()


def example_neural_layer():
    """Example: Simple neural network layer (weighted sum)"""
    print("=" * 70)
    print("NEURAL LAYER: y = w1*x1 + w2*x2 + w3*x3 + b")
    print("=" * 70)
    
    compiler = Compiler()
    expression = "w1*x1 + w2*x2 + w3*x3 + b"
    inputs = {
        'w1': 0.5, 'x1': 1.0,
        'w2': 0.3, 'x2': 2.0,
        'w3': 0.2, 'x3': 3.0,
        'b': 0.1
    }
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"\nExpression: {expression}")
    print(f"Inputs: {inputs}")
    print()
    print(result['graph'].visualize())
    print()
    print(result['assembly'])
    print()
    expected = (inputs['w1']*inputs['x1'] + inputs['w2']*inputs['x2'] + 
                inputs['w3']*inputs['x3'] + inputs['b'])
    print(f"Result: y = {result['output']}")
    print(f"Verification: {expected}")
    print()


def main():
    """Run all examples."""
    examples = [
        example_linear,
        example_quadratic,
        example_complex,
        example_neural_layer
    ]
    
    for i, example in enumerate(examples):
        if i > 0:
            print("\n" * 2)
        example()


if __name__ == "__main__":
    main()
