from error_handler.interpreter_errors import InvalidOperationError
from interpreter.result import Result
from interpreter.visitation_result.float_vr import FloatVR
from interpreter.visitation_result.int_vr import IntVR
from interpreter.visitation_result.value_vr import ValueVR


class MinusOperator:
    def __init__(self, value: ValueVR):
        self._value = value

    def result(self):
        if self._value.type in (int, bool):
            return Result(IntVR(-self._value.value))
        elif self._value.type == float:
            return Result(FloatVR(-self._value.value))
