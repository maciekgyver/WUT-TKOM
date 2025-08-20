from dataclasses import dataclass

from parser.terms.term import Term


@dataclass
class Identifier(Term):
    name: str

    def accept(self, visitor):
        visitor.visit_identifier(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"
