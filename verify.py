"""
Quick verification script for the compiler.
Tests the basic y = a*x + b example.
"""

from compiler import Compiler

def main():
    print("=" * 70)
    print("COMPILER VERIFICATION TEST")
    print("=" * 70)
    print()
    
    # Create compiler
    compiler = Compiler()
    
    # Test 1: y = a*x + b
    print("Test 1: y = a*x + b")
    print("-" * 70)
    expression = "a*x + b"
    inputs = {'a': 2.0, 'x': 5.0, 'b': 3.0}
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"Expression: {expression}")
    print(f"Inputs: a={inputs['a']}, x={inputs['x']}, b={inputs['b']}")
    print()
    print("Computation Graph:")
    print(result['graph'].visualize())
    print()
    print("Generated Assembly:")
    print(result['assembly'])
    print()
    print(f"Result: y = {result['output']}")
    expected = inputs['a'] * inputs['x'] + inputs['b']
    print(f"Expected: {expected}")
    print(f"✓ PASS" if result['output'] == expected else "✗ FAIL")
    print()
    
    # Test 2: More complex expression
    print("=" * 70)
    print("Test 2: y = (a + b) * c")
    print("-" * 70)
    expression = "(a + b) * c"
    inputs = {'a': 3.0, 'b': 2.0, 'c': 4.0}
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"Expression: {expression}")
    print(f"Inputs: a={inputs['a']}, b={inputs['b']}, c={inputs['c']}")
    print()
    print("Generated Assembly:")
    print(result['assembly'])
    print()
    print(f"Result: y = {result['output']}")
    expected = (inputs['a'] + inputs['b']) * inputs['c']
    print(f"Expected: {expected}")
    print(f"✓ PASS" if result['output'] == expected else "✗ FAIL")
    print()
    
    print("=" * 70)
    print("VERIFICATION COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    main()
