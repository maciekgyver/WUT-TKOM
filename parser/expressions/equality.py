from dataclasses import dataclass

from parser.expressions.condition import Condition
from parser.operators import EqualityOperator


@dataclass
class Equality(Condition):
    operator: EqualityOperator

    def accept(self, visitor) -> None:
        visitor.visit_equality(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(operator={self.operator})"
