from dataclasses import dataclass

from parser.expressions.expression import Expression


@dataclass
class Condition(Expression):
    left: "Condition"
    right: "Condition"

    def accept(self, visitor) -> None:
        visitor.visit_condition(self)
