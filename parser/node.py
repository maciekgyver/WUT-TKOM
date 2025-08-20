from dataclasses import dataclass

from lexer.position import Position


@dataclass
class Node:
    position: Position
    buffer: str

    def accept(self, visitor):
        visitor.visit(self)

    def print(self):
        return f"{self.__class__.__name__}"
