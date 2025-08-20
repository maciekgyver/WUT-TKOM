from typing import List
from dataclasses import dataclass

from parser.parameter import Parameter
from parser.block_statement import BlockStatement
from parser.node import Node


@dataclass
class FunctionDefinition(Node):
    name: str
    parameters: List[Parameter]
    block_statement: BlockStatement

    def print(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"

    def accept(self, visitor):
        visitor.visit_function_definition(self)
