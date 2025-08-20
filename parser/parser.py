from error_handler.base_error import BaseError
from error_handler.error_handler import ErrorHandler
from error_handler.parser_errors import (
    MissingLeftBracket,
    MissingFunctionParameterAfterComma,
    MultipleParametersWithSameName,
    MissingRightBracket,
    InvalidBlockStatement,
    MissingClosingBracket,
    MissingCondition,
    MissingAssignmentOperator,
    MissingIdentifier,
    MissingIteratorVariable,
    MissingColon,
    MissingStopExpression,
    MissingStepExpression,
    InvalidCondition,
    NoTermAfterNegation,
    InvalidExpression,
    NoTermAfterMinus,
    UnexpectedText,
    InvalidParameter,
    MissingExpression,
    MissingFunctionArgumentAfterComma,
    MissingSemicolon,
    MissingReturnExpression,
    MissingLeftCurlyBracket,
    MissingTermAfterValueOperator,
    MultipleFunctionsWithSameName,
    MissingRightCurlyBracket,
)
from lexer.lexer import Lexer
from lexer.position import Position
from lexer.token import Token
from lexer.token_type import TokenType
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
from parser.operators import MAP_TOKEN_TYPE_ON_OPERATOR
from parser.parameter import Parameter
from parser.program import Program
from parser.function_definition import FunctionDefinition
from typing import Dict, Optional, List, Union

from parser.statements.condition_and_block import ConditionAndBlock
from parser.statements.for_loop import ForLoop
from parser.statements.if_statement import IfStatement
from parser.statements.match_statement import MatchStatement
from parser.statements.return_statement import ReturnStatement
from parser.statements.while_loop import WhileLoop
from parser.statements.statement import Statement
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


class Parser:
    def __init__(self, lexer: Lexer, error_handler: ErrorHandler):
        self._lexer = lexer
        self._token: Optional[Token] = None
        self._error_handler = error_handler

    def _handle_error(self, critical: bool, error: type(BaseError)):
        position = self._token.position if self._token else Position(0, 0)
        self._error_handler.on_parser_error(
            critical,
            error(position=position, buffer=self._lexer.buffer),
        )

    def _consume_token(self) -> None:
        self._token = self._lexer.next_token()

    def _consume_token_if_type(self, token_type: TokenType) -> bool:
        if self._token.token_type == token_type:
            self._consume_token()
            return True
        return False

    def parse(self) -> Optional[Program]:
        functions: Dict[str, FunctionDefinition] = dict()
        self._consume_token()
        while fun_def := self._parse_fun_def():
            if fun_def.name in functions.keys():
                self._handle_error(True, MultipleFunctionsWithSameName)
            functions[fun_def.name] = fun_def
        if self._token:
            self._handle_error(True, UnexpectedText)
        return Program(Position(0, 0), "", functions)

    def _parse_fun_def(self) -> Optional[FunctionDefinition]:
        if not self._token:
            return
        position, buffer = self._token.position, self._lexer.buffer
        if not (self._consume_token_if_type(TokenType.FUN)):
            return
        if not (fun_name := self._get_identifier()):
            return
        if not self._consume_token_if_type(TokenType.LBRACK):
            self._handle_error(False, MissingLeftBracket)

        params = self._parse_params()
        if not self._consume_token_if_type(TokenType.RBRACK):
            self._handle_error(False, MissingRightBracket)

        if not (block := self._parse_block()):
            self._handle_error(True, InvalidBlockStatement)
            return
        return FunctionDefinition(position, buffer, fun_name, params, block)

    def _get_identifier(self) -> Optional[str]:
        if self._token.token_type != TokenType.IDENTIFIER:
            self._handle_error(True, MissingIdentifier)
            return
        name = self._token.value
        self._consume_token()
        return name

    def _parse_params(self) -> Optional[List[Parameter]]:
        parameters = []
        if not (param := self._parse_param()):
            return parameters
        parameters.append(param)
        while self._consume_token_if_type(TokenType.COMMA):
            if not (param := self._parse_param()):
                self._handle_error(False, MissingFunctionParameterAfterComma)
            elif param in parameters:
                self._handle_error(True, MultipleParametersWithSameName)
            else:
                parameters.append(param)
        return parameters

    def _parse_param(self) -> Optional[Parameter]:
        token_type = self._token.token_type
        if token_type == TokenType.RBRACK:
            return
        position, buffer = self._token.position, self._lexer.buffer
        if token_type not in (TokenType.CONST, TokenType.VAR):
            self._handle_error(True, InvalidParameter)
            return
        self._consume_token()
        if not (param_name := self._get_identifier()):
            return
        return Parameter(position, buffer, param_name, token_type == TokenType.VAR)

    def _parse_block(self) -> Optional[BlockStatement]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.LCURLBRACK):
            return
        statements = []
        while statement := self._parse_statement():
            statements.append(statement)
        if not self._consume_token_if_type(TokenType.RCURLBRACK):
            self._handle_error(False, MissingClosingBracket)
        return BlockStatement(position, buffer, statements)

    def _parse_statement(self) -> Optional[Statement]:
        if statement := self._parse_control_statement():
            return statement
        if statement := self._parse_assignment_or_function_call():
            return statement
        if statement := self._parse_declaration():
            return statement
        if statement := self._parse_return():
            return statement

    def _parse_control_statement(
        self,
    ) -> Optional[Union[IfStatement, ForLoop, WhileLoop, MatchStatement]]:
        if statement := self._parse_if_statement():
            return statement
        if statement := self._parse_for_loop():
            return statement
        if statement := self._parse_while_loop():
            return statement
        if statement := self._parse_match_statement():
            return statement

    def _parse_if_statement(self) -> Optional[IfStatement]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.IF):
            return
        if not (main_condition_and_block := self._parse_condition_and_block()):
            return
        elif_conditions_and_blocks = []
        while self._consume_token_if_type(TokenType.ELIF):
            elif_conditions_and_blocks.append(self._parse_condition_and_block())
        else_block = (
            self._parse_block() if self._consume_token_if_type(TokenType.ELSE) else None
        )
        return IfStatement(
            position,
            buffer,
            main_condition_and_block,
            elif_conditions_and_blocks,
            else_block,
        )

    def _parse_condition_and_block(self) -> Optional[ConditionAndBlock]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.LBRACK):
            self._handle_error(False, MissingLeftBracket)
        if not (condition := self._parse_condition()):
            self._handle_error(True, MissingCondition)
            return
        if not self._consume_token_if_type(TokenType.RBRACK):
            self._handle_error(False, MissingRightBracket)
        if not (block := self._parse_block()):
            self._handle_error(True, InvalidBlockStatement)
            return
        return ConditionAndBlock(position, buffer, condition, block)

    def _parse_expression(self) -> Optional[OrCondition]:
        return self._parse_condition()

    def _parse_condition(self) -> Optional[OrCondition]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_and_condition()):
            return
        while self._consume_token_if_type(TokenType.OR):
            if not (right := self._parse_and_condition()):
                self._handle_error(True, InvalidCondition)
                return
            left = OrCondition(position, buffer, left, right)
        return left

    def _parse_and_condition(self) -> Optional[AndCondition]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_xor_condition()):
            return
        while self._consume_token_if_type(TokenType.AND):
            if not (right := self._parse_xor_condition()):
                self._handle_error(True, InvalidCondition)
                return
            left = AndCondition(position, buffer, left, right)
        return left

    def _parse_xor_condition(self) -> Optional[XorCondition]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_equality()):
            return
        while self._consume_token_if_type(TokenType.XOR):
            if not (right := self._parse_equality()):
                self._handle_error(True, InvalidCondition)
                return
            left = XorCondition(position, buffer, left, right)
        return left

    def _parse_equality(self) -> Optional[Equality]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_comparison()):
            return
        token_type = self._token.token_type
        if token_type in (TokenType.EQUAL, TokenType.NOTEQUAL):
            self._consume_token()
            if not (right := self._parse_comparison()):
                self._handle_error(True, InvalidCondition)
                return
            left = Equality(
                position, buffer, left, right, MAP_TOKEN_TYPE_ON_OPERATOR[token_type]
            )
        return left

    def _parse_comparison(self) -> Optional[Comparison]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_concatenation()):
            return
        token_type = self._token.token_type
        if token_type in (
            TokenType.LESS,
            TokenType.LESSEQUAL,
            TokenType.MORE,
            TokenType.MOREEQUAL,
        ):
            self._consume_token()
            if not (right := self._parse_concatenation()):
                self._handle_error(True, InvalidCondition)
                return
            left = Comparison(
                position, buffer, left, right, MAP_TOKEN_TYPE_ON_OPERATOR[token_type]
            )
        return left

    def _parse_concatenation(self) -> Optional[Concatenation]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_addition()):
            return
        while self._consume_token_if_type(TokenType.CONCAT):
            if not (right := self._parse_addition()):
                self._handle_error(True, InvalidExpression)
                return
            left = Concatenation(position, buffer, left, right)
        return left

    def _parse_addition(self) -> Optional[Addition]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_multiplication()):
            return
        token_type = self._token.token_type
        while token_type in (TokenType.PLUS, TokenType.MINUS):
            self._consume_token()
            if not (right := self._parse_multiplication()):
                self._handle_error(True, InvalidExpression)
                return
            left = Addition(
                position, buffer, left, right, MAP_TOKEN_TYPE_ON_OPERATOR[token_type]
            )
            token_type = self._token.token_type
        return left

    def _parse_multiplication(self) -> Optional[Multiplication]:
        position, buffer = self._token.position, self._lexer.buffer
        if not (left := self._parse_negation()):
            return
        token_type = self._token.token_type
        while token_type in (TokenType.MUL, TokenType.DIV, TokenType.MOD):
            self._consume_token()
            if not (right := self._parse_negation()):
                self._handle_error(True, InvalidExpression)
                return
            left = Multiplication(
                position, buffer, left, right, MAP_TOKEN_TYPE_ON_OPERATOR[token_type]
            )
            token_type = self._token.token_type
        return left

    def _parse_negation(self) -> Optional[Union[Negation, Minus]]:
        position, buffer = self._token.position, self._lexer.buffer
        negated = self._consume_token_if_type(TokenType.NEG)
        if not (term := self._parse_minus_term()) and negated:
            self._handle_error(True, NoTermAfterNegation)
            return
        return Negation(position, buffer, term) if negated else term

    def _parse_minus_term(self) -> Optional[Union[Minus, Term, Bracket]]:
        position, buffer = self._token.position, self._lexer.buffer
        minus = self._consume_token_if_type(TokenType.MINUS)
        if not (term := self._parse_term()) and minus:
            self._handle_error(True, NoTermAfterMinus)
            return
        return Minus(position, buffer, term) if minus else term

    def _parse_term(self) -> Optional[Union[Term, Bracket]]:
        if term := self._parse_bracket():
            return term
        if term := self._parse_value_operator():
            return term
        if term := self._parse_identifier_or_fun_call():
            return term
        if term := self._parse_number():
            return term
        if term := self._parse_string():
            return term
        if term := self._parse_boolean():
            return term
        if term := self._parse_null():
            return term
        if term := self._parse_match_exp_holder():
            return term

    def _parse_bracket(self) -> Optional[Bracket]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.LBRACK):
            return
        if not (expression := self._parse_expression()):
            self._handle_error(True, InvalidExpression)
            return
        if not self._consume_token_if_type(TokenType.RBRACK):
            self._handle_error(False, MissingRightBracket)
        return Bracket(position, buffer, expression)

    def _parse_value_operator(self) -> Optional[Value]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.VALUE):
            return
        if not (term := self._parse_identifier_or_fun_call()):
            self._handle_error(True, MissingTermAfterValueOperator)
            return
        return Value(position, buffer, term)

    def _parse_identifier_or_fun_call(
        self,
    ) -> Optional[Union[Identifier, FunctionCall]]:
        position, buffer = self._token.position, self._lexer.buffer
        if self._token.token_type != TokenType.IDENTIFIER:
            return
        name = self._token.value
        self._consume_token()
        if fun_call := self._parse_rest_of_fun_call(name, position, buffer):
            return fun_call
        return Identifier(position, buffer, name)

    def _parse_rest_of_fun_call(
        self, name: str, position: Position, buffer: str
    ) -> Optional[FunctionCall]:
        if not self._consume_token_if_type(TokenType.LBRACK):
            return
        arguments = self._parse_arguments()
        if not self._consume_token_if_type(TokenType.RBRACK):
            self._handle_error(False, MissingRightBracket)
        return FunctionCall(position, buffer, name, arguments)

    def _parse_arguments(self) -> Optional[List[Argument]]:
        arguments = []
        if not (arg := self._parse_argument()):
            return arguments
        arguments.append(arg)
        while self._consume_token_if_type(TokenType.COMMA):
            if not (arg := self._parse_argument()):
                self._handle_error(False, MissingFunctionArgumentAfterComma)
                continue
            arguments.append(arg)
        return arguments

    def _parse_argument(self) -> Optional[Argument]:
        if self._token.token_type == TokenType.RBRACK:
            return
        position, buffer = self._token.position, self._lexer.buffer
        exp = self._parse_expression()
        return Argument(position, buffer, exp)

    def _parse_number(self) -> Optional[Union[IntType, FloatType]]:
        position, buffer = self._token.position, self._lexer.buffer
        if self._token.token_type == TokenType.INTEGER:
            value = self._token.value
            self._consume_token()
            return IntType(position, buffer, value)
        if self._token.token_type == TokenType.FLOAT:
            value = self._token.value
            self._consume_token()
            return FloatType(position, buffer, value)

    def _parse_string(self) -> Optional[StringType]:
        position, buffer = self._token.position, self._lexer.buffer
        if self._token.token_type == TokenType.STRING:
            value = self._token.value
            self._consume_token()
            return StringType(position, buffer, value)

    def _parse_boolean(self) -> Optional[BooleanType]:
        position, buffer = self._token.position, self._lexer.buffer
        if self._token.token_type in (TokenType.TRUE, TokenType.FALSE):
            value = True if self._token.token_type == TokenType.TRUE else False
            self._consume_token()
            return BooleanType(position, buffer, value)

    def _parse_null(self) -> Optional[NullType]:
        position, buffer = self._token.position, self._lexer.buffer
        if self._consume_token_if_type(TokenType.NULL):
            return NullType(position, buffer)

    def _parse_match_exp_holder(self) -> Optional[MatchExpHolder]:
        position, buffer = self._token.position, self._lexer.buffer
        if self._consume_token_if_type(TokenType.MATCHHOLDER):
            return MatchExpHolder(position, buffer)

    def _parse_for_loop(self) -> Optional[ForLoop]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.FOR):
            return
        if not self._consume_token_if_type(TokenType.LBRACK):
            self._handle_error(False, MissingLeftBracket)
        if not (iter_var := self._parse_variable_declaration()):
            self._handle_error(True, MissingIteratorVariable)
            return
        if not self._consume_token_if_type(TokenType.COLON):
            self._handle_error(False, MissingColon)
        if not (stop_exp := self._parse_expression()):
            self._handle_error(True, MissingStopExpression)
            return
        step_exp = None
        if self._consume_token_if_type(TokenType.COLON):
            if not (step_exp := self._parse_expression()):
                self._handle_error(True, MissingStepExpression)
                return
        if not self._consume_token_if_type(TokenType.RBRACK):
            self._handle_error(False, MissingRightBracket)
        if not (block := self._parse_block()):
            self._handle_error(True, InvalidBlockStatement)
            return
        return ForLoop(position, buffer, iter_var, stop_exp, step_exp, block)

    def _parse_while_loop(self) -> Optional[WhileLoop]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.WHILE):
            return
        if not (condition_and_block := self._parse_condition_and_block()):
            return
        return WhileLoop(position, buffer, condition_and_block)

    def _parse_match_statement(self) -> Optional[MatchStatement]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.MATCH):
            return
        if not self._consume_token_if_type(TokenType.LBRACK):
            self._handle_error(False, MissingLeftBracket)
        if not (match_expression := self._parse_expression()):
            self._handle_error(True, MissingExpression)
            return
        if not self._consume_token_if_type(TokenType.RBRACK):
            self._handle_error(False, MissingRightBracket)
        if not self._consume_token_if_type(TokenType.LCURLBRACK):
            self._handle_error(False, MissingLeftCurlyBracket)
        case_conditions_and_blocks = []
        while self._consume_token_if_type(TokenType.CASE):
            case_conditions_and_blocks.append(self._parse_condition_and_block())
        default_block = (
            self._parse_block()
            if self._consume_token_if_type(TokenType.DEFAULT)
            else None
        )
        if not self._consume_token_if_type(TokenType.RCURLBRACK):
            self._handle_error(False, MissingRightCurlyBracket)
        return MatchStatement(
            position,
            buffer,
            match_expression,
            case_conditions_and_blocks,
            default_block,
        )

    def _parse_assignment_or_function_call(
        self,
    ) -> Optional[Union[Assignment, FunctionCall]]:
        if self._token.token_type != TokenType.IDENTIFIER:
            return
        position, buffer = self._token.position, self._lexer.buffer
        name = self._token.value
        self._consume_token()
        if expression := self._parse_rest_of_fun_call(name, position, buffer):
            if not self._consume_token_if_type(TokenType.SEMICOLON):
                self._handle_error(False, MissingSemicolon)
            return expression
        if not self._consume_token_if_type(TokenType.ASSIGN):
            self._handle_error(False, MissingAssignmentOperator)
        if not (expression := self._parse_expression()):
            self._handle_error(True, MissingExpression)
            return
        if not self._consume_token_if_type(TokenType.SEMICOLON):
            self._handle_error(False, MissingSemicolon)
        return Assignment(position, buffer, name, expression)

    def _parse_declaration(
        self,
    ) -> Optional[Union[VariableDeclaration, ConstantDeclaration]]:
        if var := self._parse_variable_declaration():
            if not self._consume_token_if_type(TokenType.SEMICOLON):
                self._handle_error(False, MissingSemicolon)
            return var
        if const := self._parse_constant_declaration():
            if not self._consume_token_if_type(TokenType.SEMICOLON):
                self._handle_error(False, MissingSemicolon)
            return const

    def _parse_variable_declaration(self) -> Optional[VariableDeclaration]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.VAR):
            return
        if not (name := self._get_identifier()):
            return
        if not self._consume_token_if_type(TokenType.ASSIGN):
            self._handle_error(False, MissingAssignmentOperator)
        if not (exp := self._parse_expression()):
            self._handle_error(True, MissingExpression)
            return
        return VariableDeclaration(position, buffer, name, exp)

    def _parse_constant_declaration(self) -> Optional[ConstantDeclaration]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.CONST):
            return
        if not (name := self._get_identifier()):
            return
        if not self._consume_token_if_type(TokenType.ASSIGN):
            self._handle_error(False, MissingAssignmentOperator)
        if not (exp := self._parse_expression()):
            self._handle_error(True, MissingExpression)
            return
        return ConstantDeclaration(position, buffer, name, exp)

    def _parse_return(self) -> Optional[ReturnStatement]:
        position, buffer = self._token.position, self._lexer.buffer
        if not self._consume_token_if_type(TokenType.RETURN):
            return
        if not (exp := self._parse_expression()):
            self._handle_error(True, MissingReturnExpression)
            return
        if not self._consume_token_if_type(TokenType.SEMICOLON):
            self._handle_error(False, MissingSemicolon)
        return ReturnStatement(position, buffer, exp)
