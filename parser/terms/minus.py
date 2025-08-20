from dataclasses import dataclass

from parser.terms.term import Term


@dataclass
class Minus(Term):
    term: Term

    def accept(self, visitor) -> None:
        visitor.visit_minus(self)
