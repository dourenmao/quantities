import numpy as np
from scipy.ndimage import (
    center_of_mass,
    distance_transform_edt,
    binary_erosion,
    binary_dilation
)

UNDERSKIN = 2
BONE = 3


def calc_slice_max_thickness(
    underskin_mask,
    bone_mask,
    dx,
    dz,
    n_angles=360,   # 保留参数（不再使用）
):
    """
    单个XZ切片：
    肌肉-皮下接触边界 -> 皮下外边界
    返回最大皮下厚度(mm)
    """

    # ==========================
    # 空判断
    # ==========================
    if np.sum(underskin_mask) == 0:
        return 0.0

    # ==========================
    # 皮下外轮廓（本层结构）
    # ==========================
    full_region = underskin_mask.copy()

    dist_map = distance_transform_edt(
        full_region,
        sampling=(dx, dz)
    )

    # ==========================
    # 外边界
    # ==========================
    outer_boundary = (
        full_region &
        (~binary_erosion(full_region))
    )

    # ==========================
    # 内边界（肌肉-皮下接触边界）
    # bone_mask 在这里用来排除错误接触区域
    # ==========================
    valid_inner = (
        underskin_mask &
        (~bone_mask)
    )

    inner_boundary = (
        valid_inner &
        (~binary_erosion(valid_inner))
    )

    contact = inner_boundary

    if np.sum(contact) == 0:
        return 0.0

    values = dist_map[contact]

    max_thickness = float(np.max(values))

    return max_thickness


def calc_max_skin_thickness(
    label_data,
    spacing,
):
    """
    返回皮下组织最大厚度(mm)
    """

    dx, dy, dz = spacing

    max_thk = 0.0

    y_size = label_data.shape[1]

    for y in range(y_size):

        underskin_mask = (
            label_data[:, y, :] == UNDERSKIN
        )

        bone_mask = (
            label_data[:, y, :] == BONE
        )

        thk = calc_slice_max_thickness(
            underskin_mask,
            bone_mask,
            dx,
            dz,
        )

        if thk > max_thk:
            max_thk = thk

    return float(max_thk)