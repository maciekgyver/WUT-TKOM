from dataclasses import dataclass

from parser.node import Node


@dataclass
class StringType(Node):
    value: str

    def accept(self, visitor):
        visitor.visit_string_type(self)

    def print(self) -> str:
        return f"{self.__class__.__name__}(value='{self.value}')"
