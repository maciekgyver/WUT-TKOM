from typing import List
from dataclasses import dataclass

from parser.function_definition import FunctionDefinition
from parser.parameter import Parameter
from parser.block_statement import BlockStatement


@dataclass
class InputFunction(FunctionDefinition):
    name = "input"
    parameters: List[Parameter]
    block_statement: BlockStatement

    def print(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"

    def accept(self, visitor):
        visitor.visit_print_function(self)
