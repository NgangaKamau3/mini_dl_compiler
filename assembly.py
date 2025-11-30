"""
Pseudo-Assembly Instruction Set and Virtual Machine

Defines the target assembly language and a simple VM to execute it.
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class Instruction:
    """Represents a single assembly instruction."""
    opcode: str
    operands: List[str]
    
    def __str__(self):
        if not self.operands:
            return f"  {self.opcode}"
        return f"  {self.opcode} {', '.join(self.operands)}"


class RegisterAllocator:
    """Simple register allocator for pseudo-assembly generation."""
    
    def __init__(self):
        """Initialize the register allocator."""
        self.register_map: Dict[str, str] = {}
        self.next_register = 0
    
    def allocate(self, name: str) -> str:
        """
        Allocate a register for a variable.
        
        Args:
            name: Variable name
            
        Returns:
            Register name (e.g., 'r0', 'r1', ...)
        """
        if name not in self.register_map:
            reg = f"r{self.next_register}"
            self.register_map[name] = reg
            self.next_register += 1
        return self.register_map[name]
    
    def get_register(self, name: str) -> Optional[str]:
        """
        Get the register assigned to a variable.
        
        Args:
            name: Variable name
            
        Returns:
            Register name or None if not allocated
        """
        return self.register_map.get(name)
    
    def reset(self):
        """Reset the allocator state."""
        self.register_map.clear()
        self.next_register = 0


class AssemblyProgram:
    """Represents a complete assembly program."""
    
    def __init__(self):
        """Initialize an empty assembly program."""
        self.instructions: List[Instruction] = []
        self.comments: Dict[int, str] = {}
    
    def add_instruction(self, opcode: str, *operands: str, comment: str = None):
        """
        Add an instruction to the program.
        
        Args:
            opcode: Instruction opcode
            *operands: Instruction operands
            comment: Optional comment for this instruction
        """
        self.instructions.append(Instruction(opcode, list(operands)))
        if comment:
            self.comments[len(self.instructions) - 1] = comment
    
    def __str__(self):
        """Generate assembly code as a string."""
        lines = ["# Pseudo-Assembly Code", "# " + "=" * 48, ""]
        
        for i, instr in enumerate(self.instructions):
            line = str(instr)
            if i in self.comments:
                line += f"  # {self.comments[i]}"
            lines.append(line)
        
        return "\n".join(lines)
    
    def __repr__(self):
        return f"AssemblyProgram({len(self.instructions)} instructions)"


class VirtualMachine:
    """Simple virtual machine to execute pseudo-assembly."""
    
    def __init__(self):
        """Initialize the virtual machine."""
        self.registers: Dict[str, float] = {}
        self.memory: Dict[str, float] = {}
    
    def execute(self, program: AssemblyProgram, inputs: Dict[str, float]) -> Dict[str, float]:
        """
        Execute an assembly program.
        
        Args:
            program: The assembly program to execute
            inputs: Dictionary mapping input names to values
            
        Returns:
            Dictionary of register values after execution
        """
        self.registers.clear()
        self.memory.clear()
        self.memory.update(inputs)
        
        for instr in program.instructions:
            self._execute_instruction(instr)
        
        return dict(self.registers)
    
    def _execute_instruction(self, instr: Instruction):
        """
        Execute a single instruction.
        
        Args:
            instr: The instruction to execute
        """
        opcode = instr.opcode
        operands = instr.operands
        
        if opcode == "LOAD":
            # LOAD reg, value/name
            reg = operands[0]
            source = operands[1]
            
            # Try to parse as number, otherwise load from memory
            try:
                value = float(source)
            except ValueError:
                value = self.memory.get(source, 0.0)
            
            self.registers[reg] = value
        
        elif opcode == "STORE":
            # STORE name, reg
            name = operands[0]
            reg = operands[1]
            self.memory[name] = self.registers[reg]
        
        elif opcode == "ADD":
            # ADD dest, src1, src2
            dest = operands[0]
            src1 = operands[1]
            src2 = operands[2]
            self.registers[dest] = self.registers[src1] + self.registers[src2]
        
        elif opcode == "SUB":
            # SUB dest, src1, src2
            dest = operands[0]
            src1 = operands[1]
            src2 = operands[2]
            self.registers[dest] = self.registers[src1] - self.registers[src2]
        
        elif opcode == "MUL":
            # MUL dest, src1, src2
            dest = operands[0]
            src1 = operands[1]
            src2 = operands[2]
            self.registers[dest] = self.registers[src1] * self.registers[src2]
        
        elif opcode == "DIV":
            # DIV dest, src1, src2
            dest = operands[0]
            src1 = operands[1]
            src2 = operands[2]
            self.registers[dest] = self.registers[src1] / self.registers[src2]
        
        elif opcode == "MOV":
            # MOV dest, src
            dest = operands[0]
            src = operands[1]
            self.registers[dest] = self.registers[src]
        
        else:
            raise ValueError(f"Unknown opcode: {opcode}")
