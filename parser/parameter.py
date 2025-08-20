from dataclasses import dataclass

from parser.node import Node


@dataclass
class Parameter(Node):
    name: str
    is_mutable: bool

    def __eq__(self, other) -> bool:
        return self.name == other.name

    def print(self) -> str:
        return f"{self.__class__.__name__}(name={self.name}, mutable={self.is_mutable})"
