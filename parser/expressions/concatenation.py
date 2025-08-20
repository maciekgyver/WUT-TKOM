from dataclasses import dataclass

from parser.expressions.condition import Condition


@dataclass
class Concatenation(Condition):
    def accept(self, visitor) -> None:
        visitor.visit_concatenation(self)
