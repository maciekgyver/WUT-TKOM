from typing import Union

from parser.argument import Argument
from parser.assignment import Assignment
from parser.block_statement import BlockStatement
from parser.constant_declaration import ConstantDeclaration
from parser.expressions.addition import Addition
from parser.expressions.and_condition import AndCondition
from parser.expressions.bracket import Bracket
from parser.expressions.comparison import Comparison
from parser.expressions.concatenation import Concatenation
from parser.expressions.condition import Condition
from parser.expressions.equality import Equality
from parser.expressions.expression import Expression
from parser.expressions.multiplication import Multiplication
from parser.expressions.negation import Negation
from parser.expressions.or_condition import OrCondition
from parser.expressions.xor_condition import XorCondition
from parser.function_definition import FunctionDefinition
from parser.node import Node
from parser.program import Program
from parser.statements.condition_and_block import ConditionAndBlock
from parser.statements.for_loop import ForLoop
from parser.statements.if_statement import IfStatement
from parser.statements.match_statement import MatchStatement
from parser.statements.return_statement import ReturnStatement
from parser.statements.while_loop import WhileLoop
from parser.terms.function_call import FunctionCall
from parser.terms.identifier import Identifier
from parser.terms.minus import Minus
from parser.terms.term import Term
from parser.terms.value import Value
from parser.types.boolean_type import BooleanType
from parser.types.float_type import FloatType
from parser.types.int_type import IntType
from parser.types.match_exp_holder import MatchExpHolder
from parser.types.null_type import NullType
from parser.types.string_type import StringType
from parser.variable_declaration import VariableDeclaration
from visitors.visitor import Visitor


class PrinterVisitor(Visitor):
    def __init__(self):
        self.object_tree: str = ""
        self._indent: int = 0

    def visit(self, node: Node):
        self._add_node_to_tree(node)

    def visit_string_type(self, node: StringType):
        self._add_node_to_tree(node)

    def visit_null_type(self, node: NullType):
        self._add_node_to_tree(node)

    def visit_match_exp_holder(self, node: MatchExpHolder):
        self._add_node_to_tree(node)

    def visit_int_type(self, node: IntType):
        self._add_node_to_tree(node)

    def visit_float_type(self, node: FloatType):
        self._add_node_to_tree(node)

    def visit_boolean_type(self, node: BooleanType):
        self._add_node_to_tree(node)

    def visit_identifier(self, node: BooleanType):
        self._add_node_to_tree(node)

    def visit_bracket(self, node: Bracket):
        self._visit_node_with_one_child(node, node.expression)

    def visit_condition(self, node: Condition):
        self._add_node_to_tree(node)
        self._indent += 1
        node.left.accept(self)
        node.right.accept(self)
        self._indent -= 1

    def visit_concatenation(self, node: Concatenation):
        self.visit_condition(node)

    def visit_addition(self, node: Addition):
        self.visit_condition(node)

    def visit_and_condition(self, node: AndCondition):
        self.visit_condition(node)

    def visit_comparison(self, node: Comparison):
        self.visit_condition(node)

    def visit_equality(self, node: Equality):
        self.visit_condition(node)

    def visit_multiplication(self, node: Multiplication):
        self.visit_condition(node)

    def visit_or_condition(self, node: OrCondition):
        self.visit_condition(node)

    def visit_xor_condition(self, node: XorCondition):
        self.visit_condition(node)

    def visit_negation(self, node: Negation):
        self._visit_node_with_one_child(node, node.term)

    def visit_condition_and_block(self, node: ConditionAndBlock):
        self._add_node_to_tree(node)
        self._indent += 1
        node.condition.accept(self)
        node.block.accept(self)
        self._indent -= 1

    def visit_for_loop(self, node: ForLoop):
        self._add_node_to_tree(node)
        self._indent += 1
        node.iter_var.accept(self)
        node.stop_exp.accept(self)
        if node.step_exp:
            node.step_exp.accept(self)
        node.block.accept(self)
        self._indent -= 1

    def visit_if_statement(self, node: IfStatement):
        self._add_node_to_tree(node)
        self._indent += 1
        node.main_condition_and_block.accept(self)
        for else_if in node.elif_conditions_and_blocks:
            else_if.accept(self)
        if node.else_block:
            node.else_block.accept(self)
        self._indent -= 1

    def visit_match_statement(self, node: MatchStatement):
        self._add_node_to_tree(node)
        self._indent += 1
        node.expression.accept(self)
        for case in node.case_conditions_and_blocks:
            case.accept(self)
        if node.default_block:
            node.default_block.accept(self)
        self._indent -= 1

    def visit_return_statement(self, node: ReturnStatement):
        self._visit_node_with_one_child(node, node.expression)

    def visit_while_loop(self, node: WhileLoop):
        self._visit_node_with_one_child(node, node.condition_and_block)

    def visit_function_call(self, node: FunctionCall):
        self._add_node_to_tree(node)
        self._indent += 1
        for arg in node.arguments:
            arg.accept(self)
        self._indent -= 1

    def visit_minus(self, node: Minus):
        self._visit_node_with_one_child(node, node.term)

    def visit_value(self, node: Value):
        self._visit_node_with_one_child(node, node.term)

    def visit_argument(self, node: Argument):
        self._visit_node_with_one_child(node, node.expression)

    def visit_assignment(self, node: Assignment):
        self._visit_node_with_one_child(node, node.expression)

    def visit_block_statement(self, node: BlockStatement):
        self._add_node_to_tree(node)
        self._indent += 1
        for statement in node.statements:
            statement.accept(self)
        self._indent -= 1

    def visit_constant_declaration(self, node: ConstantDeclaration):
        self._visit_node_with_one_child(node, node.expression)

    def visit_function_definition(self, node: FunctionDefinition):
        self._add_node_to_tree(node)
        self._indent += 1
        for param in node.parameters:
            param.accept(self)
        node.block_statement.accept(self)
        self._indent -= 1

    def visit_program(self, node: Program):
        self._add_node_to_tree(node)
        self._indent += 1
        for fun_def in node.functions.values():
            fun_def.accept(self)
        self._indent -= 1

    def visit_variable_declaration(self, node: VariableDeclaration):
        self._visit_node_with_one_child(node, node.expression)

    def _visit_node_with_one_child(
        self,
        node: Node,
        child: Union[Expression, Identifier, FunctionCall, Term, ConditionAndBlock],
    ):
        self._add_node_to_tree(node)
        self._indent += 1
        child.accept(self)
        self._indent -= 1

    def _add_node_to_tree(self, node):
        self.object_tree += self._indent * "  " + node.print() + "\n"
