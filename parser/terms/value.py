from dataclasses import dataclass
from typing import Union

from parser.terms.function_call import FunctionCall
from parser.terms.identifier import Identifier
from parser.terms.term import Term


@dataclass
class Value(Term):
    term: Union[Identifier, FunctionCall]

    def accept(self, visitor) -> None:
        visitor.visit_value(self)
