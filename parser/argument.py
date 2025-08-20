from dataclasses import dataclass

from parser.expressions.expression import Expression
from parser.node import Node


@dataclass
class Argument(Node):
    expression: Expression

    def accept(self, visitor) -> None:
        visitor.visit_argument(self)
