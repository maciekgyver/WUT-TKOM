from dataclasses import dataclass

from parser.expressions.condition import Condition
from parser.operators import AdditionOperator


@dataclass
class Addition(Condition):
    addition_operator: AdditionOperator

    def accept(self, visitor) -> None:
        visitor.visit_addition(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(operator={self.addition_operator})"
