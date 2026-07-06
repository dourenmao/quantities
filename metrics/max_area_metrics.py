import numpy as np

# ==========================
# 标签定义
# ==========================
MUSCLE = 1
UNDERSKIN = 2
BONE = 3


# ==========================
# 单组织最大横断面积
# ==========================
def calc_max_area(mask, spacing):
    """
    计算某组织在所有y-slice中的最大横断面积（mm²）

    Parameters
    ----------
    mask : bool ndarray
        3D binary mask (x, y, z)
    spacing : tuple
        (dx, dy, dz)

    Returns
    -------
    float
        max cross-sectional area (mm²)
    """

    dx, dy, dz = spacing

    y_size = mask.shape[1]

    max_area = 0.0

    for y in range(y_size):
        slice_mask = mask[:, y, :]
        area = np.sum(slice_mask) * dx * dz

        if area > max_area:
            max_area = area

    return float(max_area)


# ==========================
# 三组织最大横断面积
# ==========================
def calc_all_max_area_metrics(label_data, spacing):
    """
    muscle / underskin / bone max CSA
    """

    muscle_mask = (label_data == MUSCLE)
    underskin_mask = (label_data == UNDERSKIN)
    bone_mask = (label_data == BONE)

    return {
        "muscle_max_area_mm2": calc_max_area(muscle_mask, spacing),
        "underskin_max_area_mm2": calc_max_area(underskin_mask, spacing),
        "bone_max_area_mm2": calc_max_area(bone_mask, spacing),
    }