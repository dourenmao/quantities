import numpy as np


def safe_div(a, b, eps=1e-8):
    return a / (b + eps)


def calc_volume_distribution_metrics(volume_3d):

    def safe_div(a, b, eps=1e-8):
        return a / (b + eps)

    return {

        # muscle
        "muscle_upper_ratio": safe_div(volume_3d["muscle_upper_mm3"], volume_3d["muscle_volume_mm3"]),
        "muscle_mid_ratio": safe_div(volume_3d["muscle_middle_mm3"], volume_3d["muscle_volume_mm3"]),
        "muscle_lower_ratio": safe_div(volume_3d["muscle_lower_mm3"], volume_3d["muscle_volume_mm3"]),

        # underskin
        "underskin_upper_ratio": safe_div(volume_3d["underskin_upper_mm3"], volume_3d["underskin_volume_mm3"]),
        "underskin_mid_ratio": safe_div(volume_3d["underskin_middle_mm3"], volume_3d["underskin_volume_mm3"]),
        "underskin_lower_ratio": safe_div(volume_3d["underskin_lower_mm3"], volume_3d["underskin_volume_mm3"]),

        # bone
        "bone_upper_ratio": safe_div(volume_3d["bone_upper_mm3"], volume_3d["bone_volume_mm3"]),
        "bone_mid_ratio": safe_div(volume_3d["bone_middle_mm3"], volume_3d["bone_volume_mm3"]),
        "bone_lower_ratio": safe_div(volume_3d["bone_lower_mm3"], volume_3d["bone_volume_mm3"]),
    }