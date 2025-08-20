from error_handler.base_error import BaseError


class MissingIdentifier(BaseError):
    pass


class MissingLeftBracket(BaseError):
    pass


class MissingFunctionParameterAfterComma(BaseError):
    pass


class MultipleParametersWithSameName(BaseError):
    pass


class MissingRightBracket(BaseError):
    pass


class InvalidBlockStatement(BaseError):
    pass


class MissingClosingBracket(BaseError):
    pass


class MissingCondition(BaseError):
    pass


class MissingVarKeyword(BaseError):
    pass


class MissingAssignmentOperator(BaseError):
    pass


class MissingIteratorVariable(BaseError):
    pass


class MissingColon(BaseError):
    pass


class MissingStopExpression(BaseError):
    pass


class MissingStepExpression(BaseError):
    pass


class InvalidCondition(BaseError):
    pass


class NoTermAfterNegation(BaseError):
    pass


class InvalidExpression(BaseError):
    pass


class NoTermAfterMinus(BaseError):
    pass


class UnexpectedText(BaseError):
    pass


class InvalidParameter(BaseError):
    pass


class MissingExpression(BaseError):
    pass


class MissingFunctionArgumentAfterComma(BaseError):
    pass


class MissingSemicolon(BaseError):
    pass


class MissingReturnExpression(BaseError):
    pass


class MissingIdentifierAfterValueOperator(BaseError):
    pass


class MissingLeftCurlyBracket(BaseError):
    pass


class MissingTermAfterValueOperator(BaseError):
    pass


class MultipleFunctionsWithSameName(BaseError):
    pass


class MissingRightCurlyBracket(BaseError):
    pass
