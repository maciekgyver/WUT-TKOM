from io import StringIO

import pytest

from error_handler.error_handler import ErrorHandler
from error_handler.interpreter_errors import VariableAlreadyExistsError, VariableIsNotMutableError, \
    VariableDoesNotExistError, NoSuchFunctionError, InvalidArgumentsNumber, MaxStackSizeExceeded, InvalidOperationError, \
    InvalidIteratorType, InvalidStopExpType, InvalidStepExpType, CannotDivideByZeroError
from lexer.lexer import Lexer
from lexer.source import Source
from parser.parser import Parser
from visitors.interpreter_visitor import InterpreterVisitor


def test_interpreter_variable_already_exists():
    text = """
    fun main() {
        var x = 1;
        var x = 5;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(VariableAlreadyExistsError):
        program.accept(interpreter)


def test_interpreter_variable_is_not_mutable():
    text = """
    fun main() {
        const x = 1;
        x = 5;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(VariableIsNotMutableError):
        program.accept(interpreter)


def test_interpreter_variable_does_not_exist():
    text = """
    fun main() {
        x = 5;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(VariableDoesNotExistError):
        program.accept(interpreter)


def test_interpreter_no_such_function():
    text = """
    fun main() {
        foo();
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(NoSuchFunctionError):
        program.accept(interpreter)


def test_interpreter_invalid_arguments_number():
    text = """
    fun foo() {
        return null;
    }
    fun main() {
        foo(1);
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(InvalidArgumentsNumber):
        program.accept(interpreter)


def test_interpreter_max_stack_size_exceeded():
    text = """
    fun foo() {
        foo();
    }
    fun main() {
        foo();
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(MaxStackSizeExceeded):
        program.accept(interpreter)


def test_interpreter_invalid_operation():
    text = """
    fun main() {
        const a = "foo" - 1;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(InvalidOperationError):
        program.accept(interpreter)


def test_interpreter_invalid_operation2():
    text = """
    fun main() {
        const a = -"foo";
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(InvalidOperationError):
        program.accept(interpreter)


def test_interpreter_invalid_iterator_type():
    text = """
    fun main() {
        for (var i = 1.5 : 10) {
            
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(InvalidIteratorType):
        program.accept(interpreter)


def test_interpreter_invalid_stop_exp_type():
    text = """
    fun main() {
        for (var i = 1 : 3.14) {

        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(InvalidStopExpType):
        program.accept(interpreter)


def test_interpreter_invalid_step_exp_type():
    text = """
    fun main() {
        for (var i = 1 : 3 : 0.1) {

        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(InvalidStepExpType):
        program.accept(interpreter)


def test_interpreter_cannot_divide_by_zero():
    text = """
    fun main() {
        const x = 1 / 0;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(CannotDivideByZeroError):
        program.accept(interpreter)


def test_interpreter_cannot_divide_by_zero2():
    text = """
    fun main() {
        const x = 1 % 0;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    with pytest.raises(CannotDivideByZeroError):
        program.accept(interpreter)
