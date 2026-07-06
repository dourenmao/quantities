import numpy as np

# ==========================
# 标签定义
# ==========================
MUSCLE = 1
UNDERSKIN = 2
BONE = 3


# ==========================
# 单个组织体积
# ==========================
def calc_volume(mask, spacing):
    dx, dy, dz = spacing
    return float(np.sum(mask) * dx * dy * dz)


# ==========================
# 按 z 轴 1/3 切分
# ==========================
def split_3d(mask):
    h = mask.shape[1]

    y1 = h // 3
    y2 = 2 * h // 3

    return (
        mask[:, :y1, :],
        mask[:, y1:y2, :],
        mask[:, y2:, :]
    )


# ==========================
# 三个组织 + 上中下体积
# ==========================
def calc_all_volume_metrics(label_data, spacing):

    muscle_mask = (label_data == MUSCLE)
    underskin_mask = (label_data == UNDERSKIN)
    bone_mask = (label_data == BONE)

    # split
    m_u, m_m, m_l = split_3d(muscle_mask)
    s_u, s_m, s_l = split_3d(underskin_mask)
    b_u, b_m, b_l = split_3d(bone_mask)

    return {

        # ======================
        # MUSCLE
        # ======================
        "muscle_volume_mm3": calc_volume(muscle_mask, spacing),
        "muscle_upper_mm3": calc_volume(m_u, spacing),
        "muscle_middle_mm3": calc_volume(m_m, spacing),
        "muscle_lower_mm3": calc_volume(m_l, spacing),

        # ======================
        # SUBCUT
        # ======================
        "underskin_volume_mm3": calc_volume(underskin_mask, spacing),
        "underskin_upper_mm3": calc_volume(s_u, spacing),
        "underskin_middle_mm3": calc_volume(s_m, spacing),
        "underskin_lower_mm3": calc_volume(s_l, spacing),

        # ======================
        # BONE
        # ======================
        "bone_volume_mm3": calc_volume(bone_mask, spacing),
        "bone_upper_mm3": calc_volume(b_u, spacing),
        "bone_middle_mm3": calc_volume(b_m, spacing),
        "bone_lower_mm3": calc_volume(b_l, spacing),
    }