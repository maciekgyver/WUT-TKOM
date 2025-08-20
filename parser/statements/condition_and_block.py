from dataclasses import dataclass

from parser.block_statement import BlockStatement
from parser.expressions.condition import Condition
from parser.node import Node


@dataclass
class ConditionAndBlock(Node):
    condition: Condition
    block: BlockStatement

    def accept(self, visitor) -> None:
        visitor.visit_condition_and_block(self)
