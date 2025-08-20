from dataclasses import dataclass

from parser.expressions.condition import Condition


@dataclass
class AndCondition(Condition):
    def accept(self, visitor) -> None:
        visitor.visit_and_condition(self)
