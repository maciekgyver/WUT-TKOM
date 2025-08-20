from dataclasses import dataclass
from typing import List

from parser.block_statement import BlockStatement
from parser.statements.condition_and_block import ConditionAndBlock
from parser.statements.statement import Statement


@dataclass
class IfStatement(Statement):
    main_condition_and_block: ConditionAndBlock
    elif_conditions_and_blocks: List[ConditionAndBlock]
    else_block: BlockStatement

    def accept(self, visitor) -> None:
        visitor.visit_if_statement(self)
