import numpy as np

# ==========================
# 标签
# ==========================
MUSCLE = 1
UNDERSKIN = 2
BONE = 3


# ==========================
# 单组织出现层数
# ==========================
def calc_slice_coverage(mask):
    """
    返回含该mask的slice数量
    """

    y_size = mask.shape[1]

    count = 0

    for y in range(y_size):
        if np.any(mask[:, y, :]):
            count += 1

    return int(count)


# ==========================
# 三组织 coverage
# ==========================
def calc_all_coverage_metrics(label_data):
    """
    muscle / underskin / bone slice counts
    """

    muscle_mask = (label_data == MUSCLE)
    underskin_mask = (label_data == UNDERSKIN)
    bone_mask = (label_data == BONE)

    return {
        "muscle_slice_count": calc_slice_coverage(muscle_mask),
        "underskin_slice_count": calc_slice_coverage(underskin_mask),
        "bone_slice_count": calc_slice_coverage(bone_mask),
    }