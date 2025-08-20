from dataclasses import dataclass

from parser.expressions.expression import Expression
from parser.terms.term import Term


@dataclass
class Negation(Expression):
    term: Term

    def accept(self, visitor) -> None:
        visitor.visit_negation(self)
