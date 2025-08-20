from dataclasses import dataclass

from parser.expressions.condition import Condition
from parser.operators import ComparisonOperator


@dataclass
class Comparison(Condition):
    operator: ComparisonOperator

    def accept(self, visitor) -> None:
        visitor.visit_comparison(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(operator={self.operator})"
