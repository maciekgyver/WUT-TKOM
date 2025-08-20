from dataclasses import dataclass

from parser.node import Node


@dataclass
class BooleanType(Node):
    value: bool

    def accept(self, visitor):
        visitor.visit_boolean_type(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(value={self.value})"
