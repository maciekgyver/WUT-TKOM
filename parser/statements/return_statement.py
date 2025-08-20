from dataclasses import dataclass

from parser.expressions.expression import Expression
from parser.statements.statement import Statement


@dataclass
class ReturnStatement(Statement):
    expression: Expression

    def accept(self, visitor) -> None:
        visitor.visit_return_statement(self)
