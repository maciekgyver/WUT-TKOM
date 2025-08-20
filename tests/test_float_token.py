from io import StringIO

from error_handler.error_handler import ErrorHandler
from lexer.lexer import Lexer
from lexer.source import Source
from lexer.token_type import TokenType


def test_float_token_int_point_int_digit():
    text = "1.1"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 1.1
    assert token.position.col == 1
    assert token.position.line == 1


def test_float_token_zero_point_int_digit():
    text = "0.1"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 0.1
    assert token.position.col == 1
    assert token.position.line == 1


def test_float_token_zero_point_zeros_int_digit():
    text = "0.001"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 0.001
    assert token.position.col == 1
    assert token.position.line == 1


def test_float_token_int_point_zeros_int_digit():
    text = "123.001"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 123.001
    assert token.position.col == 1
    assert token.position.line == 1


def test_float_token_int_point_int_science_format_positive():
    text = "1.23e2"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 123.0
    assert token.position.col == 1
    assert token.position.line == 1


def test_float_token_int_point_int_science_format_negative():
    text = "1.23e-1"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 0.123
    assert token.position.col == 1
    assert token.position.line == 1


def test_float_token_int_science_format_negative():
    text = "123e-2"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 1.23
    assert token.position.col == 1
    assert token.position.line == 1


def test_float_token_whitespace_before():
    text = " 1.1"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 1.1
    assert token.position.col == 2
    assert token.position.line == 1


def test_float_token_whitespace_after():
    text = "1.1 "
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.FLOAT
    assert token.value == 1.1
    assert token.position.col == 1
    assert token.position.line == 1
