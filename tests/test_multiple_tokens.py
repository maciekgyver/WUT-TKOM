from io import StringIO

from lexer.lexer import Lexer
from lexer.source import Source
from error_handler.error_handler import ErrorHandler
from lexer.token_type import TokenType


def test_create_int_variable_token_sequence():
    text = "var a = 5;"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.VAR
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.IDENTIFIER
    assert token.position.col == 5
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.ASSIGN
    assert token.position.col == 7
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.position.col == 9
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.SEMICOLON
    assert token.position.col == 10
    assert token.position.line == 1


def test_create_string_variable_token_sequence():
    text = 'var a = "test";'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.VAR
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.IDENTIFIER
    assert token.position.col == 5
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.ASSIGN
    assert token.position.col == 7
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.STRING
    assert token.position.col == 9
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.SEMICOLON
    assert token.position.col == 15
    assert token.position.line == 1
