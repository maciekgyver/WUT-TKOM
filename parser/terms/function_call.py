from dataclasses import dataclass
from typing import List

from parser.argument import Argument
from parser.terms.term import Term


@dataclass
class FunctionCall(Term):
    name: str
    arguments: List[Argument]

    def accept(self, visitor) -> None:
        visitor.visit_function_call(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"
