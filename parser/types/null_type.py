from dataclasses import dataclass

from parser.node import Node


@dataclass
class NullType(Node):
    value = None

    def accept(self, visitor):
        visitor.visit_null_type(self)
