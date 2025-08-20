from copy import copy
from typing import Optional, List, Callable

from error_handler.base_error import BaseError
from error_handler.error_handler import ErrorHandler
from error_handler.interpreter_errors import (
    NoSuchFunctionError,
    InvalidArgumentsNumber,
    ArgumentNotExecutedError,
    VariableIsNotMutableError,
    InvalidIteratorType,
    InvalidStopExpType,
    InvalidStepExpType, InvalidOperationError, CannotDivideByZeroError, VariableDoesNotExistError,
    VariableAlreadyExistsError,
)
from interpreter.environment import Environment
from interpreter.function_call_context import FunctionCallContext
from interpreter.operations.adder import Adder
from interpreter.operations.comparison_comparator import ComparisonComparator
from interpreter.operations.divider import Divider
from interpreter.operations.equality_comparator import EqualityComparator
from interpreter.operations.minus_operator import MinusOperator
from interpreter.operations.mod_operator import ModOperator
from interpreter.operations.multiplier import Multiplier
from interpreter.operations.subtractor import Subtractor
from interpreter.params import BUILD_IN_FUNCTIONS
from interpreter.result import Result
from interpreter.scope import Scope
from interpreter.variable import Variable
from lexer.position import Position
from parser.operators import MultiplicationOperator, AdditionOperator
from parser.terms.value import Value
from interpreter.visitation_result.bool_vr import BoolVR
from interpreter.visitation_result.float_vr import FloatVR
from interpreter.visitation_result.int_vr import IntVR
from interpreter.visitation_result.null_vr import NullVR
from interpreter.visitation_result.string_vr import StringVR
from interpreter.visitation_result.type_vr import TypeVR
from visitors.visitor import Visitor
from parser.argument import Argument
from parser.assignment import Assignment
from parser.block_statement import BlockStatement
from parser.constant_declaration import ConstantDeclaration
from parser.expressions.addition import Addition
from parser.expressions.and_condition import AndCondition
from parser.expressions.bracket import Bracket
from parser.expressions.comparison import Comparison
from parser.expressions.concatenation import Concatenation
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


class InterpreterVisitor(Visitor):
    def __init__(self, error_handler: ErrorHandler, output_fun: Callable):
        self._error_handler = error_handler
        self._env = Environment()
        self._last_result: Optional[Result] = None
        self._output_fun = output_fun

    def _handle_error(self, critical: bool, error: type(BaseError), node: Node):
        self._error_handler.on_parser_error(
            critical,
            error(position=node.position, buffer=node.buffer),
        )

    def visit(self, node: Node):
        pass

    def visit_addition(self, node: Addition):
        left = self._get_exp_result(node.left)
        right = self._get_exp_result(node.right)
        if node.addition_operator == AdditionOperator.MINUS:
            adder = Subtractor(left.value_vr, right.value_vr)
        else:
            adder = Adder(left.value_vr, right.value_vr)
        if not (result := adder.result()):
            self._handle_error(True, InvalidOperationError, node)
            return
        self._last_result = result

    def visit_and_condition(self, node: AndCondition):
        if not self._get_exp_result(node.left).value_vr.value:
            self._last_result = Result(BoolVR(value=False))
            return
        if self._get_exp_result(node.right).value_vr.value:
            self._last_result = Result(BoolVR(value=True))
            return
        self._last_result = Result(BoolVR(value=False))

    def visit_bracket(self, node: Bracket):
        node.expression.accept(self)

    def visit_comparison(self, node: Comparison):
        left = self._get_exp_result(node.left)
        right = self._get_exp_result(node.right)
        comparator = ComparisonComparator(left.value_vr, right.value_vr, node.operator)
        if not (result := comparator.result()):
            self._handle_error(True, InvalidOperationError, node)
            return
        self._last_result = result

    def visit_concatenation(self, node: Concatenation):
        left = self._get_exp_result(node.left)
        right = self._get_exp_result(node.right)
        self._last_result = Result(
            StringVR(f"{left.value_vr.value}{right.value_vr.value}")
        )

    def visit_equality(self, node: Equality):
        left = self._get_exp_result(node.left)
        right = self._get_exp_result(node.right)
        comparator = EqualityComparator(left.value_vr, right.value_vr, node.operator)
        if not (result := comparator.result()):
            self._handle_error(True, InvalidOperationError, node)
            return
        self._last_result = result

    def visit_multiplication(self, node: Multiplication):
        left = self._get_exp_result(node.left)
        right = self._get_exp_result(node.right)
        if node.mul_operator == MultiplicationOperator.DIV:
            operator = Divider(left.value_vr, right.value_vr)
        elif node.mul_operator == MultiplicationOperator.MOD:
            operator = ModOperator(left.value_vr, right.value_vr)
        else:
            operator = Multiplier(left.value_vr, right.value_vr)
        try:
            if not (result := operator.result()):
                self._handle_error(True, InvalidOperationError, node)
                return
        except ZeroDivisionError:
            self._handle_error(True, CannotDivideByZeroError, node)
            return
        self._last_result = result

    def visit_negation(self, node: Negation):
        node.term.accept(self)
        self._last_result.value_vr = BoolVR(not self._last_result.value_vr.value)

    def visit_or_condition(self, node: OrCondition):
        if self._get_exp_result(node.left).value_vr.value:
            self._last_result = Result(BoolVR(value=True))
            return
        if self._get_exp_result(node.right).value_vr.value:
            self._last_result = Result(BoolVR(value=True))
            return
        self._last_result = Result(BoolVR(value=False))

    def visit_xor_condition(self, node: XorCondition):
        left = self._get_exp_result(node.left)
        right = self._get_exp_result(node.right)
        self._last_result = Result(
            BoolVR(value=True if left.value_vr.value != right.value_vr.value else False)
        )

    def visit_condition_and_block(self, node: ConditionAndBlock):
        pass

    def visit_for_loop(self, node: ForLoop):
        self._env.last_context().add_scope(Scope())
        node.iter_var.accept(self)
        if not (iter_var := self._env.get_variable(node.iter_var.name)):
            self._handle_error(True, VariableDoesNotExistError, node.iter_var)
            return
        if iter_var.value_vr.type != int:
            self._handle_error(True, InvalidIteratorType, node.iter_var)
        stop_exp = self._get_exp_result(node.stop_exp)
        if stop_exp.value_vr.type != int:
            self._handle_error(True, InvalidStopExpType, node.stop_exp)
        step_exp = 1
        if node.step_exp:
            result = self._get_exp_result(node.step_exp)
            if result.value_vr.type != int:
                self._handle_error(True, InvalidStepExpType, node.step_exp)
            step_exp = result.value_vr.value

        while iter_var.value_vr.value < stop_exp.value_vr.value:
            node.block.accept(self)
            if self._last_result.is_returned:
                break
            iter_var.value_vr.value += step_exp

        self._env.last_context().remove_scope()

    def visit_if_statement(self, node: IfStatement):
        main_condition_result = self._get_exp_result(
            node.main_condition_and_block.condition
        )
        if main_condition_result.value_vr.value:
            node.main_condition_and_block.block.accept(self)
            return
        for con_and_block in node.elif_conditions_and_blocks:
            condition_result = self._get_exp_result(con_and_block.condition)
            if condition_result.value_vr.value:
                con_and_block.block.accept(self)
                return
        if node.else_block:
            node.else_block.accept(self)

    def visit_match_statement(self, node: MatchStatement):
        result = self._get_exp_result(node.expression)
        var = Variable(False, result.value_vr)
        if not self._env.last_context().add_variable(var, "#"):
            self._handle_error(True, VariableAlreadyExistsError, node.expression)
        for con_and_block in node.case_conditions_and_blocks:
            condition_result = self._get_exp_result(con_and_block.condition)
            if condition_result.value_vr.value:
                con_and_block.block.accept(self)
                return
        if node.default_block:
            node.default_block.accept(self)

    def visit_return_statement(self, node: ReturnStatement):
        node.expression.accept(self)
        self._last_result.is_returned = True

    def visit_while_loop(self, node: WhileLoop):
        condition = self._get_exp_result(node.condition_and_block.condition)
        while condition.value_vr.value:
            node.condition_and_block.block.accept(self)
            if self._last_result.is_returned:
                break
            condition = self._get_exp_result(node.condition_and_block.condition)

    def visit_function_call(self, node: FunctionCall):
        if not (fun_def := self._env.get_fun_def(node.name)):
            self._handle_error(True, NoSuchFunctionError, node)
        if node.name in BUILD_IN_FUNCTIONS:
            self._execute_build_in_function(node)
            return
        params = fun_def.parameters
        args = node.arguments
        if len(params) != len(args):
            self._handle_error(True, InvalidArgumentsNumber, node)

        fun_call_context = FunctionCallContext(node.name)

        for arg, param in zip(args, params):
            result = self._get_exp_result(arg.expression)
            var = (
                Variable(is_mutable=param.is_mutable, value_vr=copy(result.value_vr))
                if not result.reference
                else result.reference
            )
            if not fun_call_context.add_variable(var, param.name):
                self._handle_error(True, VariableAlreadyExistsError, param)
        self._env.add_context(fun_call_context)

        fun_def.block_statement.accept(self)
        self._last_result.is_returned = False
        self._env.pop_context()

    def visit_value(self, node: Value):
        node.term.accept(self)
        self._last_result.reference = None

    def visit_identifier(self, node: Identifier):
        if not (var := self._env.get_variable(node.name)):
            self._handle_error(True, VariableDoesNotExistError, node)
            return
        self._last_result = Result(var.value_vr, reference=var)

    def visit_minus(self, node: Minus):
        result = self._get_exp_result(node.term)
        minus_operator = MinusOperator(result.value_vr)
        if not (result := minus_operator.result()):
            self._handle_error(True, InvalidOperationError, node)
            return
        self._last_result = result

    def visit_boolean_type(self, node: BooleanType):
        self._last_result = Result(BoolVR(value=node.value))

    def visit_float_type(self, node: FloatType):
        self._last_result = Result(FloatVR(value=node.value))

    def visit_int_type(self, node: IntType):
        self._last_result = Result(IntVR(value=node.value))

    def visit_match_exp_holder(self, node: MatchExpHolder):
        if not (var := self._env.get_variable("#")):
            self._handle_error(True, VariableDoesNotExistError, node)
            return
        self._last_result = Result(var.value_vr)

    def visit_null_type(self, node: NullType):
        self._last_result = Result(NullVR(value=None))

    def visit_string_type(self, node: StringType):
        self._last_result = Result(StringVR(value=node.value))

    def visit_argument(self, node: Argument):
        node.expression.accept(self)

    def visit_assignment(self, node: Assignment):
        if not (var := self._env.get_variable(node.var_name)):
            self._handle_error(True, VariableDoesNotExistError, node)
            return
        if not var.is_mutable:
            self._handle_error(True, VariableIsNotMutableError, node)
        result = self._get_exp_result(node.expression)
        var.value_vr = result.value_vr

    def visit_block_statement(self, node: BlockStatement):
        self._env.last_context().add_scope(Scope())
        for statement in node.statements:
            statement.accept(self)
            if self._last_result.is_returned:
                break
            self._last_result = Result(NullVR(None))
        self._env.last_context().remove_scope()

    def visit_constant_declaration(self, node: ConstantDeclaration):
        result = self._get_exp_result(node.expression)
        var = (
            Variable(False, copy(result.value_vr))
            if not result.reference
            else result.reference
        )
        if not self._env.last_context().add_variable(var, node.name):
            self._handle_error(True, VariableAlreadyExistsError, node)

    def visit_function_definition(self, node: FunctionDefinition):
        pass

    def visit_parameter(self, node: Parameter):
        pass

    def visit_program(self, node: Program):
        self._env.add_fun_definitions(node.functions)
        for fun_def in self._env.fun_definitions.values():
            fun_def.accept(self)
        if self._env.get_fun_def("main"):
            FunctionCall(Position(0, 0), "", "main", []).accept(self)

    def visit_variable_declaration(self, node: VariableDeclaration):
        result = self._get_exp_result(node.expression)
        var = (
            Variable(True, copy(result.value_vr))
            if not result.reference
            else result.reference
        )
        if not self._env.last_context().add_variable(var, node.name):
            self._handle_error(True, VariableAlreadyExistsError, node)

    def _get_exp_result(self, expression) -> Optional[Result]:
        expression.accept(self)
        if not (result := self._last_result):
            self._handle_error(True, ArgumentNotExecutedError, expression)
            return
        self._last_result = Result(NullVR(None))
        return result

    def visit_print_function(self, node: FunctionDefinition):
        pass

    def _execute_build_in_function(self, fun_call: FunctionCall) -> None:
        args = fun_call.arguments
        if fun_call.name == "print":
            self._execute_print(args)
        elif fun_call.name == "input" and len(args) == 1:
            self._execute_input(args[0])
        elif fun_call.name == "type" and len(args) == 1:
            self._execute_type(args[0])

    def _execute_print(self, args: List[Argument]) -> None:
        for arg in args:
            result = self._get_exp_result(arg.expression)
            self._output_fun(str(result.value_vr.value))

    def _execute_input(self, arg: Argument) -> None:
        result = self._get_exp_result(arg.expression)
        self._last_result = Result(StringVR(input(result.value_vr.value)))

    def _execute_type(self, arg: Argument) -> None:
        result = self._get_exp_result(arg.expression)
        self._last_result = Result(TypeVR(type(result.value_vr.value)))
