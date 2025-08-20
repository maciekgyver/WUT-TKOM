from io import StringIO

import pytest

from error_handler.error_handler import ErrorHandler
from error_handler.parser_errors import (
    MultipleFunctionsWithSameName,
    UnexpectedText,
    InvalidBlockStatement,
    MissingIdentifier,
    MultipleParametersWithSameName,
    InvalidParameter,
    MissingCondition,
    InvalidCondition,
    InvalidExpression,
    NoTermAfterNegation,
    NoTermAfterMinus,
    MissingTermAfterValueOperator,
    MissingIteratorVariable,
    MissingStopExpression,
    MissingStepExpression,
    MissingExpression,
    MissingReturnExpression,
)
from lexer.lexer import Lexer
from lexer.source import Source
from parser.parser import Parser


def test_multiple_functions_with_same_name_error():
    text = """
    fun while_loop(const stop) {
    }
    fun while_loop(const stop) {
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MultipleFunctionsWithSameName):
        parser.parse()


def test_unexpected_text_error():
    text = """
    fun while_loop(const stop) {
    }
    abc
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(UnexpectedText):
        parser.parse()


def test_invalid_block_error():
    text = """
    fun while_loop(const stop) 
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidBlockStatement):
        parser.parse()


def test_missing_identifier_error():
    text = """
    fun (const stop) {
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingIdentifier):
        parser.parse()


def test_multiple_parameters_with_same_name_error():
    text = """
    fun test(const stop, var stop) {
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MultipleParametersWithSameName):
        parser.parse()


def test_invalid_parameter_error():
    text = """
    fun test(stop) {
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidParameter):
        parser.parse()


def test_missing_if_condition_error():
    text = """
    fun test() {
        if(){
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingCondition):
        parser.parse()


def test_invalid_if_block_condition_error():
    text = """
    fun test() {
        if(true)
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidBlockStatement):
        parser.parse()


def test_invalid_or_condition_error():
    text = """
    fun test() {
        if(true or) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidCondition):
        parser.parse()


def test_invalid_and_condition_error():
    text = """
    fun test() {
        if(true and @) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidCondition):
        parser.parse()


def test_invalid_xor_condition_error():
    text = """
    fun test() {
        if(false xor) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidCondition):
        parser.parse()


def test_equality_condition_error():
    text = """
    fun test() {
        if(false == ) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidCondition):
        parser.parse()


def test_comparison_condition_error():
    text = """
    fun test() {
        if(false > ) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidCondition):
        parser.parse()


def test_concatenation_error():
    text = """
    fun test() {
        if("sample" @ ) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidExpression):
        parser.parse()


def test_addition_error():
    text = """
    fun test() {
        if("sample" + ) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidExpression):
        parser.parse()


def test_mul_error():
    text = """
    fun test() {
        if("sample" / ) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidExpression):
        parser.parse()


def test_no_term_after_negation_error():
    text = """
    fun test() {
        if(!) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(NoTermAfterNegation):
        parser.parse()


def test_no_term_after_minus_error():
    text = """
    fun test() {
        if(-) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(NoTermAfterMinus):
        parser.parse()


def test_invalid_expression_in_bracket_error():
    text = """
    fun test() {
        if( () ) {
        print("abc");
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidExpression):
        parser.parse()


def test_missing_term_after_value_operator_error():
    text = """
    fun test() {
        var a = &;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingTermAfterValueOperator):
        parser.parse()


def test_missing_iterator_variable_error():
    text = """
    fun test() {
        for( : 1)
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingIteratorVariable):
        parser.parse()


def test_missing_stop_expression_error():
    text = """
    fun test() {
        for(var i = 0 :)
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingStopExpression):
        parser.parse()


def test_missing_step_expression_error():
    text = """
    fun test() {
        for(var i = 0 : 10 :)
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingStepExpression):
        parser.parse()


def test_for_invalid_block_error():
    text = """
    fun test() {
        for(var i = 0 : 10)
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(InvalidBlockStatement):
        parser.parse()


def test_match_missing_expression_error():
    text = """
    fun test() {
        match(){
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingExpression):
        parser.parse()


def test_assignment_missing_expression_error():
    text = """
    fun test() {
        var a = 0;
        a = ;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingExpression):
        parser.parse()


def test_var_declaration_missing_expression_error():
    text = """
    fun test() {
        var a = ;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingExpression):
        parser.parse()


def test_const_declaration_missing_expression_error():
    text = """
    fun test() {
        const a = ;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingExpression):
        parser.parse()


def test_return_missing_expression_error():
    text = """
    fun test() {
        return;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    with pytest.raises(MissingReturnExpression):
        parser.parse()
