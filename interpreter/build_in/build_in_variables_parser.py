from typing import Dict

from interpreter.variable import Variable
from interpreter.visitation_result.type_vr import TypeVR


class BuildInVariablesParser:
    @staticmethod
    def get_build_in_variables() -> Dict[str, Variable]:
        int_type_var = Variable(is_mutable=False, value_vr=TypeVR(int))
        float_type_var = Variable(is_mutable=False, value_vr=TypeVR(float))
        str_type_var = Variable(is_mutable=False, value_vr=TypeVR(str))
        null_type_var = Variable(is_mutable=False, value_vr=TypeVR(None))
        bool_type_var = Variable(is_mutable=False, value_vr=TypeVR(bool))
        return {
            "int": int_type_var,
            "float": float_type_var,
            "str": str_type_var,
            "null": null_type_var,
            "bool": bool_type_var,
        }
