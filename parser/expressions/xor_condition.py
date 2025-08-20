from dataclasses import dataclass

from parser.expressions.condition import Condition


@dataclass
class XorCondition(Condition):
    def accept(self, visitor) -> None:
        visitor.visit_xor_condition(self)
