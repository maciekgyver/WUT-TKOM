from typing import Optional

from interpreter.operations.comparator import Comparator
from interpreter.result import Result
from parser.operators import ComparisonOperator
from interpreter.visitation_result.bool_vr import BoolVR


class ComparisonComparator(Comparator):
    def result(self) -> Optional[Result]:
        left, right = self._get_values_to_compare()
        if self._operator == ComparisonOperator.MORE:
            return Result(BoolVR(left > right))
        if self._operator == ComparisonOperator.LESS:
            return Result(BoolVR(left < right))
        if self._operator == ComparisonOperator.MOREEQUAL:
            return Result(BoolVR(left >= right))
        if self._operator == ComparisonOperator.LESSEQUAL:
            return Result(BoolVR(left <= right))
