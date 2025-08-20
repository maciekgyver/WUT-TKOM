from io import StringIO

from lexer.lexer import Lexer
from lexer.source import Source
from error_handler.error_handler import ErrorHandler
from lexer.token_type import TokenType


def test_or_token():
    text = "or"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.OR
    assert token.position.col == 1
    assert token.position.line == 1


def test_and_token():
    text = "and"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.AND
    assert token.position.col == 1
    assert token.position.line == 1


def test_xor_token():
    text = "xor"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.XOR
    assert token.position.col == 1
    assert token.position.line == 1


def test_true_token():
    text = "true"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.TRUE
    assert token.position.col == 1
    assert token.position.line == 1


def test_false_token():
    text = "false"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FALSE
    assert token.position.col == 1
    assert token.position.line == 1


def test_null_token():
    text = "null"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.NULL
    assert token.position.col == 1
    assert token.position.line == 1


def test_var_token():
    text = "var"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.VAR
    assert token.position.col == 1
    assert token.position.line == 1


def test_const_token():
    text = "const"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.CONST
    assert token.position.col == 1
    assert token.position.line == 1


def test_if_token():
    text = "if"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.IF
    assert token.position.col == 1
    assert token.position.line == 1


def test_elif_token():
    text = "elif"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.ELIF
    assert token.position.col == 1
    assert token.position.line == 1


def test_else_token():
    text = "else"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.ELSE
    assert token.position.col == 1
    assert token.position.line == 1


def test_match_token():
    text = "match"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.MATCH
    assert token.position.col == 1
    assert token.position.line == 1


def test_case_token():
    text = "case"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.CASE
    assert token.position.col == 1
    assert token.position.line == 1


def test_default_token():
    text = "default"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.DEFAULT
    assert token.position.col == 1
    assert token.position.line == 1


def test_while_token():
    text = "while"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.WHILE
    assert token.position.col == 1
    assert token.position.line == 1


def test_for_token():
    text = "for"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FOR
    assert token.position.col == 1
    assert token.position.line == 1


def test_break_token():
    text = "break"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.BREAK
    assert token.position.col == 1
    assert token.position.line == 1


def test_return_token():
    text = "return"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.RETURN
    assert token.position.col == 1
    assert token.position.line == 1


def test_fun_token():
    text = "fun"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FUN
    assert token.position.col == 1
    assert token.position.line == 1
