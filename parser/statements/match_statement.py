from dataclasses import dataclass
from typing import List

from parser.block_statement import BlockStatement
from parser.expressions.expression import Expression
from parser.statements.condition_and_block import ConditionAndBlock
from parser.statements.statement import Statement


@dataclass
class MatchStatement(Statement):
    expression: Expression
    case_conditions_and_blocks: List[ConditionAndBlock]
    default_block: BlockStatement

    def accept(self, visitor) -> None:
        visitor.visit_match_statement(self)
