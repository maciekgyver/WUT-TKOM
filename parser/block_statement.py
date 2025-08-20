from parser.node import Node
from dataclasses import dataclass
from typing import List

from parser.statements.statement import Statement


@dataclass
class BlockStatement(Node):
    statements: List[Statement]

    def accept(self, visitor) -> None:
        visitor.visit_block_statement(self)
