from dataclasses import dataclass

from parser.expressions.condition import Condition


@dataclass
class OrCondition(Condition):
    def accept(self, visitor) -> None:
        visitor.visit_or_condition(self)
