"""
Test Suite for the Deep Learning Compiler

Comprehensive tests for all compiler components.
"""

import unittest
from compiler import Compiler, Parser, CodeGenerator
from graph import Graph, Node, OpType
from assembly import VirtualMachine, AssemblyProgram, RegisterAllocator


class TestGraph(unittest.TestCase):
    """Test computation graph functionality."""
    
    def test_node_creation(self):
        """Test creating different types of nodes."""
        input_node = Node(OpType.INPUT, name="x")
        self.assertEqual(input_node.op_type, OpType.INPUT)
        self.assertEqual(input_node.name, "x")
        
        const_node = Node(OpType.CONSTANT, value=5.0)
        self.assertEqual(const_node.op_type, OpType.CONSTANT)
        self.assertEqual(const_node.value, 5.0)
    
    def test_node_operators(self):
        """Test operator overloading for building graphs."""
        x = Node(OpType.INPUT, name="x")
        y = x + 5
        
        self.assertEqual(y.op_type, OpType.ADD)
        self.assertEqual(len(y.inputs), 2)
        self.assertEqual(y.inputs[0], x)
        self.assertEqual(y.inputs[1].value, 5.0)
    
    def test_graph_topological_sort(self):
        """Test topological sorting of graph nodes."""
        graph = Graph()
        a = graph.add_input("a")
        b = graph.add_input("b")
        c = a + b
        graph.add_output(c)
        
        sorted_nodes = graph.topological_sort()
        
        # Inputs should come before the add operation
        a_idx = sorted_nodes.index(a)
        b_idx = sorted_nodes.index(b)
        c_idx = sorted_nodes.index(c)
        
        self.assertTrue(a_idx < c_idx)
        self.assertTrue(b_idx < c_idx)


class TestParser(unittest.TestCase):
    """Test expression parser."""
    
    def test_simple_addition(self):
        """Test parsing simple addition."""
        parser = Parser()
        graph = Graph()
        
        result = parser.parse("a + b", graph)
        
        self.assertEqual(result.op_type, OpType.ADD)
        self.assertEqual(len(result.inputs), 2)
    
    def test_multiplication(self):
        """Test parsing multiplication."""
        parser = Parser()
        graph = Graph()
        
        result = parser.parse("a * b", graph)
        
        self.assertEqual(result.op_type, OpType.MUL)
    
    def test_precedence(self):
        """Test operator precedence (multiplication before addition)."""
        parser = Parser()
        graph = Graph()
        
        result = parser.parse("a + b * c", graph)
        
        # Root should be addition
        self.assertEqual(result.op_type, OpType.ADD)
        # Right child should be multiplication
        self.assertEqual(result.inputs[1].op_type, OpType.MUL)
    
    def test_parentheses(self):
        """Test parentheses override precedence."""
        parser = Parser()
        graph = Graph()
        
        result = parser.parse("(a + b) * c", graph)
        
        # Root should be multiplication
        self.assertEqual(result.op_type, OpType.MUL)
        # Left child should be addition
        self.assertEqual(result.inputs[0].op_type, OpType.ADD)
    
    def test_constants(self):
        """Test parsing constants."""
        parser = Parser()
        graph = Graph()
        
        result = parser.parse("5 + 3", graph)
        
        self.assertEqual(result.op_type, OpType.ADD)
        self.assertEqual(result.inputs[0].value, 5.0)
        self.assertEqual(result.inputs[1].value, 3.0)


class TestCodeGenerator(unittest.TestCase):
    """Test assembly code generation."""
    
    def test_generate_simple(self):
        """Test generating code for a simple expression."""
        graph = Graph()
        a = graph.add_input("a")
        b = graph.add_input("b")
        c = a + b
        c.name = "c"
        graph.add_output(c)
        
        generator = CodeGenerator()
        program = generator.generate(graph)
        
        # Should have instructions for loading a, b, and adding them
        self.assertGreater(len(program.instructions), 0)
        
        # Check that we have LOAD and ADD instructions
        opcodes = [instr.opcode for instr in program.instructions]
        self.assertIn("LOAD", opcodes)
        self.assertIn("ADD", opcodes)


class TestVirtualMachine(unittest.TestCase):
    """Test virtual machine execution."""
    
    def test_load_instruction(self):
        """Test LOAD instruction."""
        vm = VirtualMachine()
        program = AssemblyProgram()
        program.add_instruction("LOAD", "r0", "5.0")
        
        registers = vm.execute(program, {})
        
        self.assertEqual(registers["r0"], 5.0)
    
    def test_add_instruction(self):
        """Test ADD instruction."""
        vm = VirtualMachine()
        program = AssemblyProgram()
        program.add_instruction("LOAD", "r0", "5.0")
        program.add_instruction("LOAD", "r1", "3.0")
        program.add_instruction("ADD", "r2", "r0", "r1")
        
        registers = vm.execute(program, {})
        
        self.assertEqual(registers["r2"], 8.0)
    
    def test_mul_instruction(self):
        """Test MUL instruction."""
        vm = VirtualMachine()
        program = AssemblyProgram()
        program.add_instruction("LOAD", "r0", "4.0")
        program.add_instruction("LOAD", "r1", "3.0")
        program.add_instruction("MUL", "r2", "r0", "r1")
        
        registers = vm.execute(program, {})
        
        self.assertEqual(registers["r2"], 12.0)


class TestCompiler(unittest.TestCase):
    """Test end-to-end compilation."""
    
    def test_linear_function(self):
        """Test compiling y = a*x + b"""
        compiler = Compiler()
        expression = "a*x + b"
        inputs = {'a': 2.0, 'x': 5.0, 'b': 3.0}
        
        result = compiler.compile_and_run(expression, inputs)
        
        expected = inputs['a'] * inputs['x'] + inputs['b']
        self.assertEqual(result['output'], expected)
    
    def test_quadratic(self):
        """Test compiling y = a*x*x + b*x + c"""
        compiler = Compiler()
        expression = "a*x*x + b*x + c"
        inputs = {'a': 1.0, 'x': 3.0, 'b': 2.0, 'c': 1.0}
        
        result = compiler.compile_and_run(expression, inputs)
        
        expected = inputs['a'] * inputs['x']**2 + inputs['b'] * inputs['x'] + inputs['c']
        self.assertEqual(result['output'], expected)
    
    def test_complex_expression(self):
        """Test compiling (a + b) * (c - d)"""
        compiler = Compiler()
        expression = "(a + b) * (c - d)"
        inputs = {'a': 3.0, 'b': 2.0, 'c': 10.0, 'd': 4.0}
        
        result = compiler.compile_and_run(expression, inputs)
        
        expected = (inputs['a'] + inputs['b']) * (inputs['c'] - inputs['d'])
        self.assertEqual(result['output'], expected)
    
    def test_division(self):
        """Test compiling expressions with division."""
        compiler = Compiler()
        expression = "a / b"
        inputs = {'a': 10.0, 'b': 2.0}
        
        result = compiler.compile_and_run(expression, inputs)
        
        expected = inputs['a'] / inputs['b']
        self.assertEqual(result['output'], expected)
    
    def test_subtraction(self):
        """Test compiling expressions with subtraction."""
        compiler = Compiler()
        expression = "a - b"
        inputs = {'a': 10.0, 'b': 3.0}
        
        result = compiler.compile_and_run(expression, inputs)
        
        expected = inputs['a'] - inputs['b']
        self.assertEqual(result['output'], expected)


def main():
    """Run all tests."""
    unittest.main(verbosity=2)


if __name__ == "__main__":
    main()
