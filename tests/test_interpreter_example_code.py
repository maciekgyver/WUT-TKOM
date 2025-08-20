from io import StringIO

from error_handler.error_handler import ErrorHandler
from lexer.lexer import Lexer
from lexer.source import Source
from parser.parser import Parser
from visitors.interpreter_visitor import InterpreterVisitor


def test_interpreter_logic():
    text = """
    fun main() {
        const x = 1;
        const y = 2;
    
        var a = true;
        var b = false;
    
        $ comparison operators
        if (x > y) {
            print("x > y ");
        }
        elif (y > x) {
            print("x < y ");
        }
        else {
            print("x == y ");
        }
    
        $ and or operators
        if (x > y or (x < y or x == y)) {
            print("or works ");
        }
        if (x > 0 and !(y > 0 and !(x != y))) {
            print("and works ");
        }
    
        $ xor
        if (x xor y) {
            print("xor works ");
        }
    
        $ first de morgan law
        if (!(a or b) == (!a and !b)) {
            print("logic works");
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
    program.accept(interpreter)

    expected_result = "x < y or works and works xor works logic works"
    assert output.getvalue() == expected_result


def test_interpreter_for_loop():
    text = """
    fun main() {
        for (var i = 0 : 10 : 2) {
            print("iter num: " @ i, " ");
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
    program.accept(interpreter)

    expected_result = "iter num: 0 iter num: 2 iter num: 4 iter num: 6 iter num: 8 "
    print(output.getvalue())
    assert output.getvalue() == expected_result


def test_interpreter_while_loop():
    text = """
    fun main() {
        var i = 0;
        while (i < 5) {
            print("iter num: " @ i, " ");
            i = i + 1;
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
    program.accept(interpreter)

    expected_result = "iter num: 0 iter num: 1 iter num: 2 iter num: 3 iter num: 4 "
    assert output.getvalue() == expected_result


def test_interpreter_build_in_functions():
    text = """
    fun main() {
        $ input, print, type
        var x = 1;
        var y = &x;     $ operator kopiowania
        var z = x;
        x = x + 1
        var text = "x=: " @ x @ " y=" @ y @ " z=" @ z;
        print(text, " ");
        print(type(x));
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

    expected_result = "x=: 2 y=1 z=2 <class 'int'>"
    assert output.getvalue() == expected_result


def test_interpreter_parsing():
    text = """
    fun increment_num(var num) {
        num = num + 1;
    }
    
    fun double_num(var num) {
        num = num * 2;
        return num;
    }
    
    fun main() {
        var x = 1;
    
        $ default by reference
        print(x, " ");
        increment_num(x);
        print(x, " ");
    
        $ by value
        var y = double_num(&x);
        print(x, " ");
        print(y, " ");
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

    expected_result = "1 2 2 4 "
    assert output.getvalue() == expected_result


def test_interpreter_types_operations():
    text = """
    fun main() {
        const a = 10;
        const b = 0.5;
        var x = 1;
    
        print("x + a = " @ x + a, " ");
        print("x - a = " @ x - a, " ");
    
        $ int to float
        print("x + b = ", x + b, " ");
        print("a / b = ", a / b, " ");
    
        $ operators priorities
        print("x + a * b = " @ x + a * b, " ");
        print("(x + a) * b = " @ (x + a) * b, " ");
    
        x = (x + "2") / 3;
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

    expected_result = "x + a = 11 x - a = -9 x + b = 1.5 a / b = 20.0 x + a * b = 6.0 (x + a) * b = 5.5 1.0"
    assert output.getvalue() == expected_result


def test_interpreter_recursion():
    text = """
    fun calculate_fib_recursive(const num) {
        if (num == 0 or num == 1) {
            return num;
        }
        return calculate_fib_recursive(num - 1) + calculate_fib_recursive(num - 2);
    }

    fun main() {
        const a = calculate_fib_recursive(10);
        print(a);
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

    expected_result = "55"
    assert output.getvalue() == expected_result


def test_interpreter_pattern_matching():
    text = """
    fun main() {
        var value = "RKS pany";
        match (value) {
            case (type(#) == int) {
                print(x, " is int");
            }
            case (type(#) == float) {
                print(x, " is float");
            }
            case (# == "RKS pany") {
                print("Na wieki wieków huwdu");
            }
            default {
                print("Unknown");
            }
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
    program.accept(interpreter)

    expected_result = "Na wieki wieków huwdu"
    assert output.getvalue() == expected_result


def test_interpreter_all_example():
    text = """
    fun logic_test() {
        const x = 1;
        const y = 2;
    
        var a = true;
        var b = false;
    
        $ comparison operators
        if (x > y) {
            print("x > y ");
        }
        elif (y > x) {
            print("x < y ");
        }
        else {
            print("x == y ");
        }
    
        $ and or operators
        if (x > y or (x < y or x == y)) {
            print("or works ");
        }
        if (x > 0 and !(y > 0 and !(x != y))) {
            print("and works ");
        }
    
        $ xor
        if (x xor y) {
            print("xor works ");
        }
    
        $ first de morgan law
        if (!(a or b) == (!a and !b)) {
            print("logic works ");
        }
    
    }
    
    fun for_loop(const stop) {
        for (var i = 0 : 10 : 2) {
            print("iter num: " @ i, " ");
        }
    }
    
    fun while_loop(const stop) {
        var i = 0;
        while (i < 5) {
            print("iter num: " @ i, " ");
            i = i + 1;
        }
    }
    
    fun build_in_functions() {
        $ input, print, type
        var x = 1;
        var y = &x;     $ operator kopiowania
        var z = x;
        x = x + 1
        var text = "x=: " @ x @ " y=" @ y @ " z=" @ z;
        print(text, " ");
        print(type(x), " ");
    }
    
    fun increment_num(var num) {
        num = num + 1;
    }
    
    fun double_num(var num) {
        num = num * 2;
        return num;
    }
    
    fun passing_args() {
        var x = 1;
    
        $ default by reference
        print(x, " ");
        increment_num(x);
        print(x, " ");
    
        $ by value
        var y = double_num(&x);
        print(x, " ");
        print(y, " ");
    }
    
    fun numeric_types_operations() {
        const a = 10;
        const b = 0.5;
        var x = 1;
    
        print("x + a = " @ x + a, " ");
        print("x - a = " @ x - a, " ");
    
        $ int to float
        print("x + b = ", x + b, " ");
        print("a / b = ", a / b, " ");
    
        $ operators priorities
        print("x + a * b = " @ x + a * b, " ");
        print("(x + a) * b = " @ (x + a) * b, " ");
    
        x = (x + "2") / 3;
        print(x, " ");
    }
    
    fun calculate_fib_recursive(const num) {
        if (num == 0 or num == 1) {
            return num;
        }
        return calculate_fib_recursive(num - 1) + calculate_fib_recursive(num - 2);
    }
    
    fun pattern_matching() {
        var value = "RKS pany";
        match (value) {
            case (type(#) == int) {
                print(x, " is int ");
            }
            case (type(#) == float) {
                print(x, " is float ");
            }
            case (# == "RKS pany") {
                print("Na wieki wieków huwdu ");
            }
            default {
                print("Unknown ");
            }
        }
    }
    
    fun main() {
        logic_test();
        for_loop(5);
        while_loop(7);
        passing_args();
        numeric_types_operations();
        print(calculate_fib_recursive(10), " ");
        pattern_matching();
        build_in_functions();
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

    expected_result = "x < y or works and works xor works logic works iter num: 0 iter num: 2 iter num: 4 iter num: 6 iter num: 8 iter num: 0 iter num: 1 iter num: 2 iter num: 3 iter num: 4 1 2 2 4 x + a = 11 x - a = -9 x + b = 1.5 a / b = 20.0 x + a * b = 6.0 (x + a) * b = 5.5 1.0 55 Na wieki wieków huwdu x=: 2 y=1 z=2 <class 'int'> "
    assert output.getvalue() == expected_result
