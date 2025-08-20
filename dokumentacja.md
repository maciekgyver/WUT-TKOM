# TKOM 23L - Projekt wstępny
Maciej Jan Kowalczyk 310760

## Indywidualne kryteria
- obsługa pattern matching
- typowanie dynamiczne słabe
- zmienne domyślnie mutowalne
- przekazywanie przez referencję
- wartości wymagane

## Obsługiwane typy danych
- int
- float
- string
- bool
- null

## Funkcjonalności języka
- obsługa operacji matematycznych i logicznych
- operacje na zmiennych (tworzenie, przypisywanie wartości, kopiowanie)
- komentarze
- ograniczenia zakresu widoczności zmiennych w blokach
- pętle for, while
- instrukcje warunkowe if
- pattern matching
- definiowanie własnych funkcji, przekazywanie parametrów (domyślnie przez referencję)
- obsługa błędów
- obsługa rekursji

## Funkcje wbudowane
- `print()`
- `input()`
- `type()`

## Przykładowy kod źródłowy
```
$ comment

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
```

## Gramatyka
```
program = { function_declaration } ;

function_declaration = "fun", identifier, "(", [ parameters ], ")", block ;
parameters = ( "const" | "var" ), identifier, { ",", ( "const" | "var" ), identifier } ;

block = "{", { statement }, "}" ;
statement = ( assignment_or_function_call | control | declaration | return_statement ) ;


declaration = ( "const" | "var" ), identifier, "=", expression, ";" ;
assignment_or_function_call = identifier, ("(", [ arguments_list ], ")") | "=", expression, ";" ;
arguments_list = [ expression, { ",", expression } ] ;

control = ( if_statement | for_loop | while_loop | match_statement ) ;

if_statement = "if", "(", condition, ")", block, { "elif", "(", condition, ")", block }, [ "else", block ] ;
for_loop = "for", "(", "var", identifier, "=", expression, ":", expression, ":", expression, ")", block ;
while_loop = "while", "(", condition, ")", block ;
match_statement = "match", "(", expression, ")", "{", { match_case }, "}" ;
match_case = "case", "(", condition, ")", block ;

return_statement = "return", [ expression ], ";" ;

expression = condition ;
condition = logical_or ;

logical_or = logical_and, { "or", logical_and } ;
logical_and = logical_xor, { "and", logical_xor } ;
logical_xor = equality, { "xor", equality } ;

equality = comparison, [ equality_operator, comparison ] ;
comparison = expression_addition, [ comparison_operator, expression_addition ] ;

expression_addition = expression_multiplying, { add_operator, expression_multiplying } ;
expression_multiplying = negated, { mul_operator, negated } ;
term =  identifier | number | string | boolean | "!", condition | ( "(", condition, ")" ) ;
negated = ["-"], term

value_operator = "&"
concat_operator = "@"
match_holder = "#"
mul_operator = "*" | "/" | "%" ;
add_operator = "+" | "-" ;
equality_operator = "==" | "!=" ;
comparison_operator = "<" | "<=" | ">" | ">=" ;

identifier = letter, { letter | digit | "_" } ;

int_number = zero | ( nonzero_digit, { digit } ) ;
float_number = int_number, ".", digit, { digit } ;
string = '"', { ? dowolny znak poza " ? }, '"' ;
boolean = "true" | "false"

number = int_number | float_number

zero = "0" ;
nonzero_digit = "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" ;
digit = zero | nonzero_digit ;

letter = [A-z]| UNICODE_CHARACTER ;

special_character = "\n" | "\t" | "\v" | "\b" | "\r" | "\f" | "\a" | "\\" | "\'" | '\"' | "\0" ;

character = letter | special_character | digit | "'"

type = "int" | "float" | "bool" | "str" | "null" ;
```

## Tokeny
| Nazwa tokenu | typ wartości | przykład      |
|--------------| ------------ |---------------|
| LBRACK       | `null` | `(`           |
| RBRACK       | `null` | `)`           |
| LCURLBRACK   | `null` | `{`           |
| RCURLBRACK   | `null` | `}`           |
| COMMA        | `null` | `,`           |
| DOT          | `null` | `.`           |
| SEMICOLON    | `null` | `;`           |
| COLON        | `null` | `:`           |
| ASSIGN       | `null` | `=`           |
| EQUAL        | `null` | `==`          |
| NOTEQUAL     | `null` | `!=`          |
| LESS         | `null` | `<`           |
| LESSEQUAL    | `null` | `<=`          |
| MORE         | `null` | `>`           |
| MOREEQUAL    | `null` | `>=`          |
| PLUS         | `null` | `+`           |
| MINUS        | `null` | `-`           |
| MUL          | `null` | `*`           |
| DIV          | `null` | `/`           |
| MOD          | `null` | `%`           |
| NEG          | `null` | `!`           |
| VALUE        | `null` | `&`           |
| CONCAT       | `null` | `@`           |
| MATCHHOLDER  | `null` | `#`           |
| OR           | `null` | `or`          |
| AND          | `null` | `and`         |
| XOR          | `null` | `xor`         |
| IDENTIFIER   | `str`  | `sum_numbers` |
| INTEGER      | `int`  | `1410`        |
| FLOAT        | `float`| `4.2`         |
| STRING       | `str`  | `foo`         |
| TRUE         | `null` | `true`        |
| FALSE        | `null` | `false`       |
| NULL         | `null` | `null`        |
| VAR          | `null` | `var`         |
| CONST        | `null` | `const`       |
| IF           | `null` | `if`          |
| ELIF         | `null` | `elif`        |
| ELSE         | `null` | `else`        |
| MATCH        | `null` | `match`       |
| CASE         | `null` | `case`        |
| DEFAULT      | `null` | `default`     |
| WHILE        | `null` | `while`       |
| FOR          | `null` | `for`         |
| BREAK        | `null` | `break`       |
| FUN          | `null` | `fun`         |
| RETURN       | `null` | `return`      |

## Schemat działania

### Analizator leksykalny
- analizator leksykalny zamienia wejściowy strumień danych na strumień tokenów
- w celu uproszczenia działania analizatora leksykalnego do ładowania kolejnych znaków została napisana klasa `Source`, pobierająca dane ze źródła i zwracająca znaki wraz z ich pozycją
- klasa `Source` zajmuje się również obsługą różnych wariantów znaku końca linii

### Analizator składniowy
- analizator składniowy otrzymuje na wejściu strumień tokenów i buduje z nich strukturę obiektów, sprawdzając przy tym poprawność gramatyczną

### Interpreter
- interpreter wykorzystuje wzorzec wizytatora
- odwiedza on kolejne węzły drzewa programu zbudowanego przez parser i wykonuje instrukcje
- przed wizytacją drzewa programu, interpreter parsuje funkcje wbudowane oraz dodaje globalny kontekst ze zmiennymi wbudowanymi (typy danych)

## Obsługa błędów
- do obsługi błędów został stworzony moduł `ErrorHandler`
- poszczególne moduły zgłaszają do niego wystąienie błędu
- błędy są podzielone na krytyczne i niekrytyczne, te pierwsze, po wystąpieniu, powodują przerwanie działania programu, natomiast drugie są zapisywane do listy i wyświetlane po wykonaniu programu

### Przykłady błędów
- przekroczony zakres zmiennej
- zbyt długi identyfikator
- brak średnika
- brak nawiasu / niezamknięty scope

### Oznaczenie miejsca w kodzie
- numer linii i kolumny
- ciąg znaków poprzedzających

## Testy
- wykorzystują ciąg znaków udający kod źródłowy interpretowanego języka
- przeprowadzane dla poprawnych fragmentów kodu, jak również wadliwych (w celu sprawdzenia obsługi błędów)

## Sposób uruchomienia
```bash
python3 main.py <file_name>
```
- interpreter rozpoczyna wykonywanie programu do wywołania funkcji `main`, w przypadku jej braku, kod nie zostanie wykonany
