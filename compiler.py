"""
Deep Learning Compiler

Main compiler implementation that parses expressions, builds computation graphs,
and generates pseudo-assembly code.
"""

import re
from typing import Dict, Any
from graph import Graph, Node, OpType
from assembly import AssemblyProgram, RegisterAllocator, VirtualMachine


class Parser:
    """Simple expression parser for building computation graphs."""
    
    def __init__(self):
        """Initialize the parser."""
        self.variables: Dict[str, Node] = {}
    
    def parse(self, expression: str, graph: Graph) -> Node:
        """
        Parse a mathematical expression into a computation graph.
        
        This is a simple recursive descent parser that handles:
        - Variables (a, x, b, etc.)
        - Constants (numbers)
        - Binary operations (+, -, *, /)
        - Parentheses for grouping
        
        Args:
            expression: Mathematical expression string
            graph: Graph to add nodes to
            
        Returns:
            Root node of the parsed expression
        """
        # Remove whitespace
        expression = expression.replace(" ", "")
        
        # Parse the expression
        result = self._parse_expression(expression, graph)
        return result
    
    def _parse_expression(self, expr: str, graph: Graph) -> Node:
        """Parse addition and subtraction (lowest precedence)."""
        # Find the rightmost + or - not in parentheses
        level = 0
        for i in range(len(expr) - 1, -1, -1):
            if expr[i] == ')':
                level += 1
            elif expr[i] == '(':
                level -= 1
            elif level == 0 and expr[i] in ['+', '-']:
                left = self._parse_expression(expr[:i], graph)
                right = self._parse_term(expr[i+1:], graph)
                
                if expr[i] == '+':
                    return Node(OpType.ADD, inputs=[left, right])
                else:
                    return Node(OpType.SUB, inputs=[left, right])
        
        return self._parse_term(expr, graph)
    
    def _parse_term(self, expr: str, graph: Graph) -> Node:
        """Parse multiplication and division (higher precedence)."""
        # Find the rightmost * or / not in parentheses
        level = 0
        for i in range(len(expr) - 1, -1, -1):
            if expr[i] == ')':
                level += 1
            elif expr[i] == '(':
                level -= 1
            elif level == 0 and expr[i] in ['*', '/']:
                left = self._parse_term(expr[:i], graph)
                right = self._parse_factor(expr[i+1:], graph)
                
                if expr[i] == '*':
                    return Node(OpType.MUL, inputs=[left, right])
                else:
                    return Node(OpType.DIV, inputs=[left, right])
        
        return self._parse_factor(expr, graph)
    
    def _parse_factor(self, expr: str, graph: Graph) -> Node:
        """Parse factors (numbers, variables, and parenthesized expressions)."""
        # Handle parentheses
        if expr.startswith('(') and expr.endswith(')'):
            return self._parse_expression(expr[1:-1], graph)
        
        # Try to parse as a number
        try:
            value = float(expr)
            return Node(OpType.CONSTANT, value=value)
        except ValueError:
            pass
        
        # Must be a variable
        if expr not in self.variables:
            # Create an input node for this variable
            self.variables[expr] = graph.add_input(expr)
        
        return self.variables[expr]


class CodeGenerator:
    """Generates pseudo-assembly from computation graphs."""
    
    def __init__(self):
        """Initialize the code generator."""
        self.allocator = RegisterAllocator()
    
    def generate(self, graph: Graph) -> AssemblyProgram:
        """
        Generate assembly code from a computation graph.
        
        Args:
            graph: The computation graph to compile
            
        Returns:
            Generated assembly program
        """
        program = AssemblyProgram()
        self.allocator.reset()
        
        # Get nodes in topological order
        sorted_nodes = graph.topological_sort()
        
        # Generate code for each node
        for node in sorted_nodes:
            self._generate_node(node, program)
        
        return program
    
    def _generate_node(self, node: Node, program: AssemblyProgram):
        """
        Generate assembly for a single node.
        
        Args:
            node: The node to generate code for
            program: Assembly program to add instructions to
        """
        dest_reg = self.allocator.allocate(node.name)
        
        if node.op_type == OpType.INPUT:
            # Load input from memory
            program.add_instruction("LOAD", dest_reg, node.name, 
                                  comment=f"Load input '{node.name}'")
        
        elif node.op_type == OpType.CONSTANT:
            # Load constant value
            program.add_instruction("LOAD", dest_reg, str(node.value),
                                  comment=f"Load constant {node.value}")
        
        elif node.op_type == OpType.ADD:
            # Add two values
            src1 = self.allocator.get_register(node.inputs[0].name)
            src2 = self.allocator.get_register(node.inputs[1].name)
            program.add_instruction("ADD", dest_reg, src1, src2,
                                  comment=f"{node.inputs[0].name} + {node.inputs[1].name}")
        
        elif node.op_type == OpType.SUB:
            # Subtract two values
            src1 = self.allocator.get_register(node.inputs[0].name)
            src2 = self.allocator.get_register(node.inputs[1].name)
            program.add_instruction("SUB", dest_reg, src1, src2,
                                  comment=f"{node.inputs[0].name} - {node.inputs[1].name}")
        
        elif node.op_type == OpType.MUL:
            # Multiply two values
            src1 = self.allocator.get_register(node.inputs[0].name)
            src2 = self.allocator.get_register(node.inputs[1].name)
            program.add_instruction("MUL", dest_reg, src1, src2,
                                  comment=f"{node.inputs[0].name} * {node.inputs[1].name}")
        
        elif node.op_type == OpType.DIV:
            # Divide two values
            src1 = self.allocator.get_register(node.inputs[0].name)
            src2 = self.allocator.get_register(node.inputs[1].name)
            program.add_instruction("DIV", dest_reg, src1, src2,
                                  comment=f"{node.inputs[0].name} / {node.inputs[1].name}")


class Compiler:
    """Main compiler class that orchestrates parsing and code generation."""
    
    def __init__(self):
        """Initialize the compiler."""
        self.parser = Parser()
        self.code_generator = CodeGenerator()
    
    def compile(self, expression: str, output_name: str = "y") -> tuple[Graph, AssemblyProgram]:
        """
        Compile an expression into assembly code.
        
        Args:
            expression: Mathematical expression to compile
            output_name: Name for the output variable
            
        Returns:
            Tuple of (computation graph, assembly program)
        """
        # Create a new graph
        graph = Graph()
        
        # Parse the expression into a graph
        output_node = self.parser.parse(expression, graph)
        output_node.name = output_name
        graph.add_output(output_node)
        
        # Generate assembly code
        assembly = self.code_generator.generate(graph)
        
        return graph, assembly
    
    def compile_and_run(self, expression: str, inputs: Dict[str, float], 
                       output_name: str = "y") -> Dict[str, Any]:
        """
        Compile and execute an expression.
        
        Args:
            expression: Mathematical expression to compile
            inputs: Dictionary mapping variable names to values
            output_name: Name for the output variable
            
        Returns:
            Dictionary with compilation and execution results
        """
        # Compile the expression
        graph, assembly = self.compile(expression, output_name)
        
        # Execute the assembly
        vm = VirtualMachine()
        registers = vm.execute(assembly, inputs)
        
        # Get the output value
        output_reg = self.code_generator.allocator.get_register(output_name)
        output_value = registers.get(output_reg, 0.0)
        
        return {
            'graph': graph,
            'assembly': assembly,
            'registers': registers,
            'output': output_value
        }


def main():
    """Example usage of the compiler."""
    print("=" * 60)
    print("TINY DEEP LEARNING COMPILER")
    print("=" * 60)
    print()
    
    # Create a compiler instance
    compiler = Compiler()
    
    # Example 1: Linear function y = a*x + b
    print("Example 1: Linear function y = a*x + b")
    print("-" * 60)
    
    expression = "a*x + b"
    inputs = {'a': 2.0, 'x': 5.0, 'b': 3.0}
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"Expression: {expression}")
    print(f"Inputs: {inputs}")
    print()
    print(result['graph'].visualize())
    print()
    print(result['assembly'])
    print()
    print(f"Output: y = {result['output']}")
    print(f"Expected: {inputs['a'] * inputs['x'] + inputs['b']}")
    print()
    
    # Example 2: Quadratic expression
    print("=" * 60)
    print("Example 2: Quadratic y = a*x*x + b*x + c")
    print("-" * 60)
    
    expression = "a*x*x + b*x + c"
    inputs = {'a': 1.0, 'x': 3.0, 'b': 2.0, 'c': 1.0}
    
    result = compiler.compile_and_run(expression, inputs)
    
    print(f"Expression: {expression}")
    print(f"Inputs: {inputs}")
    print()
    print(result['graph'].visualize())
    print()
    print(result['assembly'])
    print()
    print(f"Output: y = {result['output']}")
    expected = inputs['a'] * inputs['x'] * inputs['x'] + inputs['b'] * inputs['x'] + inputs['c']
    print(f"Expected: {expected}")
    print()


if __name__ == "__main__":
    main()
