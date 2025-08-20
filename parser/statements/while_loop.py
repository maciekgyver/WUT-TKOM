from dataclasses import dataclass

from parser.statements.condition_and_block import ConditionAndBlock
from parser.statements.statement import Statement


@dataclass
class WhileLoop(Statement):
    condition_and_block: ConditionAndBlock

    def accept(self, visitor) -> None:
        visitor.visit_while_loop(self)
