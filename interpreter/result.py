from dataclasses import dataclass
from typing import Optional

from interpreter.variable import Variable
from interpreter.visitation_result.value_vr import ValueVR


@dataclass
class Result:
    is_returned = False
    value_vr: ValueVR
    reference: Optional[Variable] = None
