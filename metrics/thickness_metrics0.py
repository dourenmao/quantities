import numpy as np
from scipy.ndimage import distance_transform_edt

underskin = 2


# ==========================
# 单slice最大厚度
# ==========================
def calc_slice_thickness(slice_mask, spacing_x, spacing_z):
    """
    使用距离变换估计最大厚度（2D）

    thickness ≈ 2 * max distance to boundary
    """

    if np.sum(slice_mask) == 0:
        return 0.0

    # distance transform（到背景的距离）
    dist = distance_transform_edt(slice_mask)

    max_radius = np.max(dist)

    # 转 mm（考虑像素间距）
    max_thickness = 2 * max_radius * np.sqrt((spacing_x**2 + spacing_z**2) / 2)

    return float(max_thickness)


# ==========================
# 最大2D厚度（皮下）
# ==========================
def calc_max_skin_thickness(label_data, spacing):
    """
    返回皮下组织最大2D厚度（mm）
    """

    dx, dy, dz = spacing

    mask = (label_data == underskin)

    y_size = mask.shape[1]

    max_thk = 0.0

    for y in range(y_size):

        slice_mask = mask[:, y, :]

        thk = calc_slice_thickness(slice_mask, dx, dz)

        if thk > max_thk:
            max_thk = thk

    return float(max_thk)