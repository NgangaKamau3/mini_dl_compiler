"""
Computation Graph Data Structures

Defines nodes and graph representation for the deep learning compiler.
"""

from typing import List, Dict, Any, Optional
from enum import Enum


class OpType(Enum):
    """Operation types supported in the computation graph."""
    INPUT = "input"
    CONSTANT = "constant"
    ADD = "add"
    SUB = "sub"
    MUL = "mul"
    DIV = "div"


class Node:
    """Represents a node in the computation graph."""
    
    _id_counter = 0
    
    def __init__(self, op_type: OpType, inputs: List['Node'] = None, value: Any = None, name: str = None):
        """
        Initialize a computation graph node.
        
        Args:
            op_type: Type of operation this node represents
            inputs: List of input nodes (for operations)
            value: Constant value (for CONSTANT nodes)
            name: Optional name for the node
        """
        self.op_type = op_type
        self.inputs = inputs or []
        self.value = value
        self.name = name or f"v{Node._id_counter}"
        self.id = Node._id_counter
        Node._id_counter += 1
    
    def __repr__(self):
        if self.op_type == OpType.CONSTANT:
            return f"Node({self.name}, {self.op_type.value}, value={self.value})"
        elif self.op_type == OpType.INPUT:
            return f"Node({self.name}, {self.op_type.value})"
        else:
            input_names = [n.name for n in self.inputs]
            return f"Node({self.name}, {self.op_type.value}, inputs={input_names})"
    
    def __add__(self, other):
        """Overload + operator for building graphs."""
        if isinstance(other, (int, float)):
            other = Node(OpType.CONSTANT, value=other)
        return Node(OpType.ADD, inputs=[self, other])
    
    def __radd__(self, other):
        """Reverse add for expressions like: 5 + node"""
        return self.__add__(other)
    
    def __mul__(self, other):
        """Overload * operator for building graphs."""
        if isinstance(other, (int, float)):
            other = Node(OpType.CONSTANT, value=other)
        return Node(OpType.MUL, inputs=[self, other])
    
    def __rmul__(self, other):
        """Reverse multiply for expressions like: 5 * node"""
        return self.__mul__(other)
    
    def __sub__(self, other):
        """Overload - operator for building graphs."""
        if isinstance(other, (int, float)):
            other = Node(OpType.CONSTANT, value=other)
        return Node(OpType.SUB, inputs=[self, other])
    
    def __rsub__(self, other):
        """Reverse subtract for expressions like: 5 - node"""
        if isinstance(other, (int, float)):
            other = Node(OpType.CONSTANT, value=other)
        return Node(OpType.SUB, inputs=[other, self])
    
    def __truediv__(self, other):
        """Overload / operator for building graphs."""
        if isinstance(other, (int, float)):
            other = Node(OpType.CONSTANT, value=other)
        return Node(OpType.DIV, inputs=[self, other])
    
    def __rtruediv__(self, other):
        """Reverse divide for expressions like: 5 / node"""
        if isinstance(other, (int, float)):
            other = Node(OpType.CONSTANT, value=other)
        return Node(OpType.DIV, inputs=[other, self])


class Graph:
    """Represents a computation graph."""
    
    def __init__(self):
        """Initialize an empty computation graph."""
        self.nodes: List[Node] = []
        self.inputs: List[Node] = []
        self.outputs: List[Node] = []
    
    def add_input(self, name: str) -> Node:
        """
        Add an input node to the graph.
        
        Args:
            name: Name of the input variable
            
        Returns:
            The created input node
        """
        node = Node(OpType.INPUT, name=name)
        self.nodes.append(node)
        self.inputs.append(node)
        return node
    
    def add_output(self, node: Node):
        """
        Mark a node as an output of the graph.
        
        Args:
            node: The node to mark as output
        """
        if node not in self.outputs:
            self.outputs.append(node)
        self._collect_nodes(node)
    
    def _collect_nodes(self, node: Node):
        """
        Recursively collect all nodes reachable from the given node.
        
        Args:
            node: Starting node for collection
        """
        if node in self.nodes:
            return
        
        self.nodes.append(node)
        for input_node in node.inputs:
            self._collect_nodes(input_node)
    
    def topological_sort(self) -> List[Node]:
        """
        Return nodes in topological order (dependencies before dependents).
        
        Returns:
            List of nodes in topological order
        """
        visited = set()
        result = []
        
        def visit(node: Node):
            if node.id in visited:
                return
            visited.add(node.id)
            
            for input_node in node.inputs:
                visit(input_node)
            
            result.append(node)
        
        for output in self.outputs:
            visit(output)
        
        return result
    
    def visualize(self) -> str:
        """
        Create a text visualization of the graph.
        
        Returns:
            String representation of the graph structure
        """
        lines = ["Computation Graph:"]
        lines.append("=" * 50)
        
        sorted_nodes = self.topological_sort()
        
        for node in sorted_nodes:
            if node.op_type == OpType.INPUT:
                lines.append(f"{node.name}: INPUT")
            elif node.op_type == OpType.CONSTANT:
                lines.append(f"{node.name}: CONSTANT = {node.value}")
            else:
                input_names = ", ".join(n.name for n in node.inputs)
                lines.append(f"{node.name}: {node.op_type.value.upper()}({input_names})")
        
        lines.append("=" * 50)
        output_names = ", ".join(n.name for n in self.outputs)
        lines.append(f"Outputs: {output_names}")
        
        return "\n".join(lines)
    
    def __repr__(self):
        return f"Graph(nodes={len(self.nodes)}, inputs={len(self.inputs)}, outputs={len(self.outputs)})"
