from dataclasses import dataclass

from parser.node import Node


@dataclass
class FloatType(Node):
    value: float

    def accept(self, visitor):
        visitor.visit_float_type(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(value={self.value})"
