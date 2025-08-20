from dataclasses import dataclass
from typing import Union

from parser.expressions.condition import Condition
from parser.expressions.negation import Negation
from parser.operators import MultiplicationOperator
from parser.terms.term import Term


@dataclass
class Multiplication(Condition):
    mul_operator: MultiplicationOperator
    right: Union[Term, Negation]

    def accept(self, visitor) -> None:
        visitor.visit_multiplication(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(operator={self.mul_operator})"
