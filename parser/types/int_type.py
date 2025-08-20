from dataclasses import dataclass

from parser.node import Node


@dataclass
class IntType(Node):
    value: int

    def accept(self, visitor):
        visitor.visit_int_type(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(value={self.value})"
