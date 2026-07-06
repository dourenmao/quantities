import numpy as np

# ==========================
# 标签值
# ==========================
MUSCLE = 1
UNDERSKIN = 2
BONE = 3


def calc_area_at_y(mask, y_idx, spacing):
    """
    计算指定y切片的XZ面积 (mm²)

    Parameters
    ----------
    mask : ndarray
        二值mask
    y_idx : int
        y切片索引
    spacing : tuple
        (dx, dy, dz)

    Returns
    -------
    area_mm2 : float
    """

    dx, dy, dz = spacing

    slice_mask = mask[:, y_idx, :]

    voxel_num = np.sum(slice_mask)

    area_mm2 = voxel_num * dx * dz

    return float(area_mm2)


def calc_thirds_area(label_data, label_value, spacing):
    """
    计算单个标签上/中/下1/3面积

    Parameters
    ----------
    label_data : ndarray
    label_value : int
        1 muscle
        2 underskin
        3 bone
    spacing : tuple

    Returns
    -------
    dict
        包含上/中/下1/3面积和对应的y切片索引
    """

    mask = (label_data == label_value)

    y_size = label_data.shape[1]

    upper_y = int(y_size * 0.25)
    middle_y = int(y_size * 0.5)
    lower_y = int(y_size * 0.75)

    return {
        "upper_area_mm2": calc_area_at_y(mask, upper_y, spacing),
        "middle_area_mm2": calc_area_at_y(mask, middle_y, spacing),
        "lower_area_mm2": calc_area_at_y(mask, lower_y, spacing),
        "upper_y": upper_y,
        "middle_y": middle_y,
        "lower_y": lower_y
    }


def calc_all_area_metrics(label_data, spacing):
    """
    一次性计算所有组织的上/中/下1/3面积

    Parameters
    ----------
    label_data : ndarray
    spacing : tuple

    Returns
    -------
    dict
        包含 muscle / underskin / bone 上/中/下1/3面积
    """

    muscle = calc_thirds_area(label_data, MUSCLE, spacing)
    underskin = calc_thirds_area(label_data, UNDERSKIN, spacing)
    bone = calc_thirds_area(label_data, BONE, spacing)

    return {
        # muscle
        "muscle_upper_mm2": muscle["upper_area_mm2"],
        "muscle_middle_mm2": muscle["middle_area_mm2"],
        "muscle_lower_mm2": muscle["lower_area_mm2"],
        # underskin
        "underskin_upper_mm2": underskin["upper_area_mm2"],
        "underskin_middle_mm2": underskin["middle_area_mm2"],
        "underskin_lower_mm2": underskin["lower_area_mm2"],
        # bone
        "bone_upper_mm2": bone["upper_area_mm2"],
        "bone_middle_mm2": bone["middle_area_mm2"],
        "bone_lower_mm2": bone["lower_area_mm2"],
    }