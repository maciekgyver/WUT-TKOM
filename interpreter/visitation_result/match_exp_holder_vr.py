from dataclasses import dataclass

from parser.terms.value import Value
from interpreter.visitation_result.value_vr import ValueVR


@dataclass
class MatchExpHolderVR(ValueVR):
    type = Value
    value: Value
