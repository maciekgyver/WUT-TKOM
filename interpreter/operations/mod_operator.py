from typing import Optional, Union

from interpreter.operations.divider import Divider
from interpreter.result import Result
from interpreter.visitation_result.float_vr import FloatVR
from interpreter.visitation_result.int_vr import IntVR


class ModOperator(Divider):
    @staticmethod
    def _execute_division(
        left: Union[int, float],
        right: Union[int, float],
        result_type: Union[type(IntVR), type(FloatVR)],
    ) -> Optional[Result]:
        if right == 0:
            raise ZeroDivisionError
        return Result(result_type(left % right))
