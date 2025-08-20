from dataclasses import dataclass

from parser.expressions.expression import Expression
from parser.node import Node


@dataclass
class VariableDeclaration(Node):
    name: str
    expression: Expression

    def accept(self, visitor) -> None:
        visitor.visit_variable_declaration(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"
