from io import StringIO

from error_handler.error_handler import ErrorHandler
from lexer.lexer import Lexer
from lexer.source import Source
from parser.parser import Parser
from visitors.printer_visitor import PrinterVisitor


def test_parse_logic_expressions():
    text = """
        fun logic_test() {
            const x = 1;
            const y = 2;

            var a = true;
            var b = false;

            $ comparison operators
            if (x > y) {
                print("x > y");
            }
            elif (y > x) {
                print("x < y>");
            }
            else {
                print("x == y");
            }

            $ and or operators
            if (x > y or (x < y or x == y)) {
                print("or works");
            }
            if (x > 0 and !(y > 0 and !(x != y))) {
                print("and works");
            }

            $ xor
            if (x xor y) {
                print("xor works");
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
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=logic_test)
    BlockStatement
      ConstantDeclaration(name=x)
        IntType(value=1)
      ConstantDeclaration(name=y)
        IntType(value=2)
      VariableDeclaration(name=a)
        BooleanType(value=True)
      VariableDeclaration(name=b)
        BooleanType(value=False)
      IfStatement
        ConditionAndBlock
          Comparison(operator=ComparisonOperator.MORE)
            Identifier(name=x)
            Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='x > y')
        ConditionAndBlock
          Comparison(operator=ComparisonOperator.MORE)
            Identifier(name=y)
            Identifier(name=x)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='x < y>')
        BlockStatement
          FunctionCall(name=print)
            Argument
              StringType(value='x == y')
      IfStatement
        ConditionAndBlock
          OrCondition
            Comparison(operator=ComparisonOperator.MORE)
              Identifier(name=x)
              Identifier(name=y)
            Bracket
              OrCondition
                Comparison(operator=ComparisonOperator.LESS)
                  Identifier(name=x)
                  Identifier(name=y)
                Equality(operator=EqualityOperator.EQUAL)
                  Identifier(name=x)
                  Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='or works')
      IfStatement
        ConditionAndBlock
          AndCondition
            Comparison(operator=ComparisonOperator.MORE)
              Identifier(name=x)
              IntType(value=0)
            Negation
              Bracket
                AndCondition
                  Comparison(operator=ComparisonOperator.MORE)
                    Identifier(name=y)
                    IntType(value=0)
                  Negation
                    Bracket
                      Equality(operator=EqualityOperator.NOTEQUAL)
                        Identifier(name=x)
                        Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='and works')
      IfStatement
        ConditionAndBlock
          XorCondition
            Identifier(name=x)
            Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='xor works')
      IfStatement
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            Negation
              Bracket
                OrCondition
                  Identifier(name=a)
                  Identifier(name=b)
            Bracket
              AndCondition
                Negation
                  Identifier(name=a)
                Negation
                  Identifier(name=b)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='logic works')
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_for():
    text = """
    fun for_loop(const stop) {
        for (var i = 0 : stop : 2) {
            print("iter num: " @ i);
        }
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=for_loop)
    Parameter(name=stop, mutable=False)
    BlockStatement
      ForLoop
        VariableDeclaration(name=i)
          IntType(value=0)
        Identifier(name=stop)
        IntType(value=2)
        BlockStatement
          FunctionCall(name=print)
            Argument
              Concatenation
                StringType(value='iter num: ')
                Identifier(name=i)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_while():
    text = """
    fun while_loop(const stop) {
        var i = 0;
        while (i < 5) {
            print("iter num: " @ i);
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
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=while_loop)
    Parameter(name=stop, mutable=False)
    BlockStatement
      VariableDeclaration(name=i)
        IntType(value=0)
      WhileLoop
        ConditionAndBlock
          Comparison(operator=ComparisonOperator.LESS)
            Identifier(name=i)
            IntType(value=5)
          BlockStatement
            FunctionCall(name=print)
              Argument
                Concatenation
                  StringType(value='iter num: ')
                  Identifier(name=i)
            Assignment(var_name=i)
              Addition(operator=AdditionOperator.PLUS)
                Identifier(name=i)
                IntType(value=1)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_build_in_functions():
    text = """
        fun build_in() {
            $ input, print, type
            var x = input("Enter value: ");
            var y = &x;     $ operator kopiowania
            var text = "Your value is: " @ x @ ".";
            print(text);
        }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=build_in)
    BlockStatement
      VariableDeclaration(name=x)
        FunctionCall(name=input)
          Argument
            StringType(value='Enter value: ')
      VariableDeclaration(name=y)
        Value
          Identifier(name=x)
      VariableDeclaration(name=text)
        Concatenation
          Concatenation
            StringType(value='Your value is: ')
            Identifier(name=x)
          StringType(value='.')
      FunctionCall(name=print)
        Argument
          Identifier(name=text)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_two_functions():
    text = """
    fun increment_num(var num) {
        num = num + 1;
    }
    
    fun double_num(var num) {
        num = num * 2;
        return num;
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=increment_num)
    Parameter(name=num, mutable=True)
    BlockStatement
      Assignment(var_name=num)
        Addition(operator=AdditionOperator.PLUS)
          Identifier(name=num)
          IntType(value=1)
  FunctionDefinition(name=double_num)
    Parameter(name=num, mutable=True)
    BlockStatement
      Assignment(var_name=num)
        Multiplication(operator=MultiplicationOperator.MUL)
          Identifier(name=num)
          IntType(value=2)
      ReturnStatement
        Identifier(name=num)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_passing_args():
    text = """
    fun passing_args() {
        var x = 1;
    
        $ default by reference
        print(x);
        increment_num(x);
        print(x);
    
        $ by value
        var y = double_num(&x);
        print(x);
        print(y);
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=passing_args)
    BlockStatement
      VariableDeclaration(name=x)
        IntType(value=1)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
      FunctionCall(name=increment_num)
        Argument
          Identifier(name=x)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
      VariableDeclaration(name=y)
        FunctionCall(name=double_num)
          Argument
            Value
              Identifier(name=x)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
      FunctionCall(name=print)
        Argument
          Identifier(name=y)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_numeric_types_operations():
    text = """
    fun numeric_types_operations() {
        const a = 10;
        const b = 0.5;
        var x = 1;
    
        print("x + a = " @ x + a);
        print("x - a = " @ x - a);
    
        $ int to float
        print("x + b = ", x + b);
        print("a / b = ", a / b);
    
        $ operators priorities
        print("x + a * b = " @ x + a * b);
        print("(x + a) * b = " @ (x + a) * b);
    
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
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=numeric_types_operations)
    BlockStatement
      ConstantDeclaration(name=a)
        IntType(value=10)
      ConstantDeclaration(name=b)
        FloatType(value=0.5)
      VariableDeclaration(name=x)
        IntType(value=1)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='x + a = ')
            Addition(operator=AdditionOperator.PLUS)
              Identifier(name=x)
              Identifier(name=a)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='x - a = ')
            Addition(operator=AdditionOperator.MINUS)
              Identifier(name=x)
              Identifier(name=a)
      FunctionCall(name=print)
        Argument
          StringType(value='x + b = ')
        Argument
          Addition(operator=AdditionOperator.PLUS)
            Identifier(name=x)
            Identifier(name=b)
      FunctionCall(name=print)
        Argument
          StringType(value='a / b = ')
        Argument
          Multiplication(operator=MultiplicationOperator.DIV)
            Identifier(name=a)
            Identifier(name=b)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='x + a * b = ')
            Addition(operator=AdditionOperator.PLUS)
              Identifier(name=x)
              Multiplication(operator=MultiplicationOperator.MUL)
                Identifier(name=a)
                Identifier(name=b)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='(x + a) * b = ')
            Multiplication(operator=MultiplicationOperator.MUL)
              Bracket
                Addition(operator=AdditionOperator.PLUS)
                  Identifier(name=x)
                  Identifier(name=a)
              Identifier(name=b)
      Assignment(var_name=x)
        Multiplication(operator=MultiplicationOperator.DIV)
          Bracket
            Addition(operator=AdditionOperator.PLUS)
              Identifier(name=x)
              StringType(value='2')
          IntType(value=3)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_recursion():
    text = """
    fun calculate_fib_recursive(const num) {
        if (num == 0 or num == 1) {
            return num;
        }
        return calculate_fib_recursive(num - 1) + calculate_fib_recursive(num - 2);
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=calculate_fib_recursive)
    Parameter(name=num, mutable=False)
    BlockStatement
      IfStatement
        ConditionAndBlock
          OrCondition
            Equality(operator=EqualityOperator.EQUAL)
              Identifier(name=num)
              IntType(value=0)
            Equality(operator=EqualityOperator.EQUAL)
              Identifier(name=num)
              IntType(value=1)
          BlockStatement
            ReturnStatement
              Identifier(name=num)
      ReturnStatement
        Addition(operator=AdditionOperator.PLUS)
          FunctionCall(name=calculate_fib_recursive)
            Argument
              Addition(operator=AdditionOperator.MINUS)
                Identifier(name=num)
                IntType(value=1)
          FunctionCall(name=calculate_fib_recursive)
            Argument
              Addition(operator=AdditionOperator.MINUS)
                Identifier(name=num)
                IntType(value=2)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_pattern_matching():
    text = """
    fun pattern_matching() {
        var value = input("Enter something: ");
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
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=pattern_matching)
    BlockStatement
      VariableDeclaration(name=value)
        FunctionCall(name=input)
          Argument
            StringType(value='Enter something: ')
      MatchStatement
        Identifier(name=value)
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            FunctionCall(name=type)
              Argument
                MatchExpHolder
            Identifier(name=int)
          BlockStatement
            FunctionCall(name=print)
              Argument
                Identifier(name=x)
              Argument
                StringType(value=' is int')
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            FunctionCall(name=type)
              Argument
                MatchExpHolder
            Identifier(name=float)
          BlockStatement
            FunctionCall(name=print)
              Argument
                Identifier(name=x)
              Argument
                StringType(value=' is float')
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            MatchExpHolder
            StringType(value='RKS pany')
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='Na wieki wieków huwdu')
        BlockStatement
          FunctionCall(name=print)
            Argument
              StringType(value='Unknown')
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_main():
    text = """
    fun main() {
        logic_test();
        for_loop(5);
        while_loop(7);
        passing_args();
        numeric_types_operations();
        print(calculate_fib_recursive(7));
        pattern_matching();
        build_in();
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=main)
    BlockStatement
      FunctionCall(name=logic_test)
      FunctionCall(name=for_loop)
        Argument
          IntType(value=5)
      FunctionCall(name=while_loop)
        Argument
          IntType(value=7)
      FunctionCall(name=passing_args)
      FunctionCall(name=numeric_types_operations)
      FunctionCall(name=print)
        Argument
          FunctionCall(name=calculate_fib_recursive)
            Argument
              IntType(value=7)
      FunctionCall(name=pattern_matching)
      FunctionCall(name=build_in)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []


def test_parse_all():
    text = """
    fun logic_test() {
        const x = 1;
        const y = 2;
    
        var a = true;
        var b = false;
    
        $ comparison operators
        if (x > y) {
            print("x > y");
        }
        elif (y > x) {
            print("x < y>");
        }
        else {
            print("x == y");
        }
    
        $ and or operators
        if (x > y or (x < y or x == y)) {
            print("or works");
        }
        if (x > 0 and !(y > 0 and !(x != y))) {
            print("and works");
        }
    
        $ xor
        if (x xor y) {
            print("xor works");
        }
    
        $ first de morgan law
        if (!(a or b) == (!a and !b)) {
            print("logic works");
        }
    
    }
    
    fun for_loop(const stop) {
        for (var i = 0 : stop : 2) {
            print("iter num: " @ i);
        }
    }
    
    fun while_loop(const stop) {
        var i = 0;
        while (i < 5) {
            print("iter num: " @ i);
            i = i + 1;
        }
    }
    
    fun build_in() {
        $ input, print, type
        var x = input("Enter value: ");
        var y = &x;     $ operator kopiowania
        var text = "Your value is: " @ x @ ".";
        print(text);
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
        print(x);
        increment_num(x);
        print(x);
    
        $ by value
        var y = double_num(&x);
        print(x);
        print(y);
    }
    
    fun numeric_types_operations() {
        const a = 10;
        const b = 0.5;
        var x = 1;
    
        print("x + a = " @ x + a);
        print("x - a = " @ x - a);
    
        $ int to float
        print("x + b = ", x + b);
        print("a / b = ", a / b);
    
        $ operators priorities
        print("x + a * b = " @ x + a * b);
        print("(x + a) * b = " @ (x + a) * b);
    
        x = (x + "2") / 3;
        print(x);
    }
    
    fun calculate_fib_recursive(const num) {
        if (num == 0 or num == 1) {
            return num;
        }
        return calculate_fib_recursive(num - 1) + calculate_fib_recursive(num - 2);
    }
    
    fun pattern_matching() {
        var value = input("Enter something: ");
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
    
    fun main() {
        logic_test();
        for_loop(5);
        while_loop(7);
        passing_args();
        numeric_types_operations();
        print(calculate_fib_recursive(7));
        pattern_matching();
        build_in();
    }
    """
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()
    printer = PrinterVisitor()
    program.accept(printer)
    expected = """Program
  FunctionDefinition(name=logic_test)
    BlockStatement
      ConstantDeclaration(name=x)
        IntType(value=1)
      ConstantDeclaration(name=y)
        IntType(value=2)
      VariableDeclaration(name=a)
        BooleanType(value=True)
      VariableDeclaration(name=b)
        BooleanType(value=False)
      IfStatement
        ConditionAndBlock
          Comparison(operator=ComparisonOperator.MORE)
            Identifier(name=x)
            Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='x > y')
        ConditionAndBlock
          Comparison(operator=ComparisonOperator.MORE)
            Identifier(name=y)
            Identifier(name=x)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='x < y>')
        BlockStatement
          FunctionCall(name=print)
            Argument
              StringType(value='x == y')
      IfStatement
        ConditionAndBlock
          OrCondition
            Comparison(operator=ComparisonOperator.MORE)
              Identifier(name=x)
              Identifier(name=y)
            Bracket
              OrCondition
                Comparison(operator=ComparisonOperator.LESS)
                  Identifier(name=x)
                  Identifier(name=y)
                Equality(operator=EqualityOperator.EQUAL)
                  Identifier(name=x)
                  Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='or works')
      IfStatement
        ConditionAndBlock
          AndCondition
            Comparison(operator=ComparisonOperator.MORE)
              Identifier(name=x)
              IntType(value=0)
            Negation
              Bracket
                AndCondition
                  Comparison(operator=ComparisonOperator.MORE)
                    Identifier(name=y)
                    IntType(value=0)
                  Negation
                    Bracket
                      Equality(operator=EqualityOperator.NOTEQUAL)
                        Identifier(name=x)
                        Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='and works')
      IfStatement
        ConditionAndBlock
          XorCondition
            Identifier(name=x)
            Identifier(name=y)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='xor works')
      IfStatement
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            Negation
              Bracket
                OrCondition
                  Identifier(name=a)
                  Identifier(name=b)
            Bracket
              AndCondition
                Negation
                  Identifier(name=a)
                Negation
                  Identifier(name=b)
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='logic works')
  FunctionDefinition(name=for_loop)
    Parameter(name=stop, mutable=False)
    BlockStatement
      ForLoop
        VariableDeclaration(name=i)
          IntType(value=0)
        Identifier(name=stop)
        IntType(value=2)
        BlockStatement
          FunctionCall(name=print)
            Argument
              Concatenation
                StringType(value='iter num: ')
                Identifier(name=i)
  FunctionDefinition(name=while_loop)
    Parameter(name=stop, mutable=False)
    BlockStatement
      VariableDeclaration(name=i)
        IntType(value=0)
      WhileLoop
        ConditionAndBlock
          Comparison(operator=ComparisonOperator.LESS)
            Identifier(name=i)
            IntType(value=5)
          BlockStatement
            FunctionCall(name=print)
              Argument
                Concatenation
                  StringType(value='iter num: ')
                  Identifier(name=i)
            Assignment(var_name=i)
              Addition(operator=AdditionOperator.PLUS)
                Identifier(name=i)
                IntType(value=1)
  FunctionDefinition(name=build_in)
    BlockStatement
      VariableDeclaration(name=x)
        FunctionCall(name=input)
          Argument
            StringType(value='Enter value: ')
      VariableDeclaration(name=y)
        Value
          Identifier(name=x)
      VariableDeclaration(name=text)
        Concatenation
          Concatenation
            StringType(value='Your value is: ')
            Identifier(name=x)
          StringType(value='.')
      FunctionCall(name=print)
        Argument
          Identifier(name=text)
  FunctionDefinition(name=increment_num)
    Parameter(name=num, mutable=True)
    BlockStatement
      Assignment(var_name=num)
        Addition(operator=AdditionOperator.PLUS)
          Identifier(name=num)
          IntType(value=1)
  FunctionDefinition(name=double_num)
    Parameter(name=num, mutable=True)
    BlockStatement
      Assignment(var_name=num)
        Multiplication(operator=MultiplicationOperator.MUL)
          Identifier(name=num)
          IntType(value=2)
      ReturnStatement
        Identifier(name=num)
  FunctionDefinition(name=passing_args)
    BlockStatement
      VariableDeclaration(name=x)
        IntType(value=1)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
      FunctionCall(name=increment_num)
        Argument
          Identifier(name=x)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
      VariableDeclaration(name=y)
        FunctionCall(name=double_num)
          Argument
            Value
              Identifier(name=x)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
      FunctionCall(name=print)
        Argument
          Identifier(name=y)
  FunctionDefinition(name=numeric_types_operations)
    BlockStatement
      ConstantDeclaration(name=a)
        IntType(value=10)
      ConstantDeclaration(name=b)
        FloatType(value=0.5)
      VariableDeclaration(name=x)
        IntType(value=1)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='x + a = ')
            Addition(operator=AdditionOperator.PLUS)
              Identifier(name=x)
              Identifier(name=a)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='x - a = ')
            Addition(operator=AdditionOperator.MINUS)
              Identifier(name=x)
              Identifier(name=a)
      FunctionCall(name=print)
        Argument
          StringType(value='x + b = ')
        Argument
          Addition(operator=AdditionOperator.PLUS)
            Identifier(name=x)
            Identifier(name=b)
      FunctionCall(name=print)
        Argument
          StringType(value='a / b = ')
        Argument
          Multiplication(operator=MultiplicationOperator.DIV)
            Identifier(name=a)
            Identifier(name=b)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='x + a * b = ')
            Addition(operator=AdditionOperator.PLUS)
              Identifier(name=x)
              Multiplication(operator=MultiplicationOperator.MUL)
                Identifier(name=a)
                Identifier(name=b)
      FunctionCall(name=print)
        Argument
          Concatenation
            StringType(value='(x + a) * b = ')
            Multiplication(operator=MultiplicationOperator.MUL)
              Bracket
                Addition(operator=AdditionOperator.PLUS)
                  Identifier(name=x)
                  Identifier(name=a)
              Identifier(name=b)
      Assignment(var_name=x)
        Multiplication(operator=MultiplicationOperator.DIV)
          Bracket
            Addition(operator=AdditionOperator.PLUS)
              Identifier(name=x)
              StringType(value='2')
          IntType(value=3)
      FunctionCall(name=print)
        Argument
          Identifier(name=x)
  FunctionDefinition(name=calculate_fib_recursive)
    Parameter(name=num, mutable=False)
    BlockStatement
      IfStatement
        ConditionAndBlock
          OrCondition
            Equality(operator=EqualityOperator.EQUAL)
              Identifier(name=num)
              IntType(value=0)
            Equality(operator=EqualityOperator.EQUAL)
              Identifier(name=num)
              IntType(value=1)
          BlockStatement
            ReturnStatement
              Identifier(name=num)
      ReturnStatement
        Addition(operator=AdditionOperator.PLUS)
          FunctionCall(name=calculate_fib_recursive)
            Argument
              Addition(operator=AdditionOperator.MINUS)
                Identifier(name=num)
                IntType(value=1)
          FunctionCall(name=calculate_fib_recursive)
            Argument
              Addition(operator=AdditionOperator.MINUS)
                Identifier(name=num)
                IntType(value=2)
  FunctionDefinition(name=pattern_matching)
    BlockStatement
      VariableDeclaration(name=value)
        FunctionCall(name=input)
          Argument
            StringType(value='Enter something: ')
      MatchStatement
        Identifier(name=value)
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            FunctionCall(name=type)
              Argument
                MatchExpHolder
            Identifier(name=int)
          BlockStatement
            FunctionCall(name=print)
              Argument
                Identifier(name=x)
              Argument
                StringType(value=' is int')
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            FunctionCall(name=type)
              Argument
                MatchExpHolder
            Identifier(name=float)
          BlockStatement
            FunctionCall(name=print)
              Argument
                Identifier(name=x)
              Argument
                StringType(value=' is float')
        ConditionAndBlock
          Equality(operator=EqualityOperator.EQUAL)
            MatchExpHolder
            StringType(value='RKS pany')
          BlockStatement
            FunctionCall(name=print)
              Argument
                StringType(value='Na wieki wieków huwdu')
        BlockStatement
          FunctionCall(name=print)
            Argument
              StringType(value='Unknown')
  FunctionDefinition(name=main)
    BlockStatement
      FunctionCall(name=logic_test)
      FunctionCall(name=for_loop)
        Argument
          IntType(value=5)
      FunctionCall(name=while_loop)
        Argument
          IntType(value=7)
      FunctionCall(name=passing_args)
      FunctionCall(name=numeric_types_operations)
      FunctionCall(name=print)
        Argument
          FunctionCall(name=calculate_fib_recursive)
            Argument
              IntType(value=7)
      FunctionCall(name=pattern_matching)
      FunctionCall(name=build_in)
"""
    assert printer.object_tree == expected
    assert error_handler.lexer_errors == []
    assert error_handler.parser_errors == []
