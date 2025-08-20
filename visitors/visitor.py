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
from parser.expressions.multiplication import Multiplication
from parser.expressions.negation import Negation
from parser.expressions.or_condition import OrCondition
from parser.expressions.xor_condition import XorCondition
from parser.function_definition import FunctionDefinition
from parser.node import Node
from parser.parameter import Parameter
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
from parser.types.boolean_type import BooleanType
from parser.types.float_type import FloatType
from parser.types.int_type import IntType
from parser.types.match_exp_holder import MatchExpHolder
from parser.types.null_type import NullType
from parser.types.string_type import StringType
from parser.variable_declaration import VariableDeclaration


class Visitor:
    def visit(self, node: Node):
        pass

    def visit_addition(self, node: Addition):
        pass

    def visit_and_condition(self, node: AndCondition):
        pass

    def visit_bracket(self, node: Bracket):
        pass

    def visit_comparison(self, node: Comparison):
        pass

    def visit_concatenation(self, node: Concatenation):
        pass

    def visit_condition(self, node: Condition):
        pass

    def visit_equality(self, node: Equality):
        pass

    def visit_multiplication(self, node: Multiplication):
        pass

    def visit_negation(self, node: Negation):
        pass

    def visit_or_condition(self, node: OrCondition):
        pass

    def visit_xor_condition(self, node: XorCondition):
        pass

    def visit_condition_and_block(self, node: ConditionAndBlock):
        pass

    def visit_for_loop(self, node: ForLoop):
        pass

    def visit_if_statement(self, node: IfStatement):
        pass

    def visit_match_statement(self, node: MatchStatement):
        pass

    def visit_return_statement(self, node: ReturnStatement):
        pass

    def visit_while_loop(self, node: WhileLoop):
        pass

    def visit_function_call(self, node: FunctionCall):
        pass

    def visit_identifier(self, node: Identifier):
        pass

    def visit_minus(self, node: Minus):
        pass

    def visit_boolean_type(self, node: BooleanType):
        pass

    def visit_float_type(self, node: FloatType):
        pass

    def visit_int_type(self, node: IntType):
        pass

    def visit_match_exp_holder(self, node: MatchExpHolder):
        pass

    def visit_null_type(self, node: NullType):
        pass

    def visit_string_type(self, node: StringType):
        pass

    def visit_argument(self, node: Argument):
        pass

    def visit_assignment(self, node: Assignment):
        pass

    def visit_block_statement(self, node: BlockStatement):
        pass

    def visit_constant_declaration(self, node: ConstantDeclaration):
        pass

    def visit_function_definition(self, node: FunctionDefinition):
        pass

    def visit_parameter(self, node: Parameter):
        pass

    def visit_program(self, node: Program):
        pass

    def visit_variable_declaration(self, node: VariableDeclaration):
        pass
