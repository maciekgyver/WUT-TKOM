from io import StringIO

from error_handler.error_handler import ErrorHandler
from lexer.lexer import Lexer
from lexer.source import Source
from parser.parser import Parser
from visitors.interpreter_visitor import InterpreterVisitor


def test_interpreter_return_cleaning():
    text = """
    fun foo() {
        return 5;
    }
    fun boo() {
        print("test");
        for(var i = 0 : 5) {
            print(foo());
        }
    }
    fun main() {
        boo();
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
    program.accept(interpreter)

    expected_result = "test55555"
    assert output.getvalue() == expected_result


def test_interpreter_return_not_captured():
    text = """
    fun foo() {
        return 5;
    }
    fun boo() {
        print("test");
    }
    fun main() {
        foo();
        const x = boo();  
        print(x);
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
    program.accept(interpreter)

    expected_result = "testNone"
    assert output.getvalue() == expected_result


def test_interpreter_return_not_captured2():
    text = """
    fun foo() {
        return 5;
    }
    fun boo() {
        foo();
    }
    fun main() {
        const x = boo();  
        print(x);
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
    program.accept(interpreter)

    expected_result = "None"
    assert output.getvalue() == expected_result
