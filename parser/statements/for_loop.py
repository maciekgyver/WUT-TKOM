from dataclasses import dataclass

from parser.block_statement import BlockStatement
from parser.expressions.expression import Expression
from parser.statements.statement import Statement
from parser.variable_declaration import VariableDeclaration


@dataclass
class ForLoop(Statement):
    iter_var: VariableDeclaration
    stop_exp: Expression
    step_exp: Expression
    block: BlockStatement

    def accept(self, visitor) -> None:
        visitor.visit_for_loop(self)
