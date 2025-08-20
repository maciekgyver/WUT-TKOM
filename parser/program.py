from dataclasses import dataclass
from typing import Dict

from parser.function_definition import FunctionDefinition
from parser.node import Node


@dataclass
class Program(Node):
    functions: Dict[str, FunctionDefinition]

    def accept(self, visitor):
        visitor.visit_program(self)
