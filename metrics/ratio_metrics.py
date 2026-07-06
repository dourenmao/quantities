import numpy as np


def safe_div(a, b, eps=1e-8):
    return a / (b + eps)


def calc_all_ratio_metrics(volume_metrics):

    V_muscle = volume_metrics["muscle_volume_mm3"]
    V_subcut = volume_metrics["underskin_volume_mm3"]
    V_bone   = volume_metrics["bone_volume_mm3"]

    return {
        # ⭐ 主推荐
        "bone_muscle_ratio": safe_div(V_bone, V_muscle),

        # ⭐ 新增
        "muscle_bone_ratio": safe_div(V_muscle, V_bone),
        "subcut_bone_ratio": safe_div(V_subcut, V_bone),

        # ⭐ 原有核心
        "bone_soft_ratio": safe_div(V_bone, V_muscle + V_subcut),

        # ⭐ 软组织结构
        "muscle_subcut_ratio": safe_div(V_muscle, V_subcut),
    }