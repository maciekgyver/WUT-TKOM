from error_handler.base_error import BaseError


class VariableAlreadyExistsError(BaseError):
    pass


class VariableIsNotMutableError(BaseError):
    pass


class VariableDoesNotExistError(BaseError):
    pass


class NoSuchFunctionError(BaseError):
    pass


class InvalidArgumentsNumber(BaseError):
    pass


class MaxStackSizeExceeded(Exception):
    pass


class ArgumentNotExecutedError(BaseError):
    pass


class InvalidOperationError(BaseError):
    pass


class InvalidIteratorType(BaseError):
    pass


class InvalidStopExpType(BaseError):
    pass


class InvalidStepExpType(BaseError):
    pass


class CannotDivideByZeroError(BaseError):
    pass
