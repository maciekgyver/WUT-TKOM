from dataclasses import dataclass

from interpreter.visitation_result.value_vr import ValueVR


@dataclass
class IntVR(ValueVR):
    type = int
    value: int
