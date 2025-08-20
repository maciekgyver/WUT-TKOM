from dataclasses import dataclass

from parser.expressions.expression import Expression


@dataclass
class Bracket(Expression):
    expression: Expression

    def accept(self, visitor) -> None:
        visitor.visit_bracket(self)
