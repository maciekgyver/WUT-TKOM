from dataclasses import dataclass

from parser.expressions.expression import Expression
from parser.node import Node


@dataclass
class Assignment(Node):
    var_name: str
    expression: Expression

    def accept(self, visitor) -> None:
        visitor.visit_assignment(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(var_name={self.var_name})"
