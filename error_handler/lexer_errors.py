from error_handler.base_error import BaseError


class DifferentNewlineError(BaseError):
    pass


class IntOverflowError(BaseError):
    pass


class NumberOverflowError(BaseError):
    pass


class ExponentOverflowError(BaseError):
    pass


class InvalidExponentError(BaseError):
    pass


class StringOverflowError(BaseError):
    pass


class StringEscapingError(BaseError):
    pass


class UnexpectedEndOfFileError(BaseError):
    pass
