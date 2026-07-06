import numpy as np
from scipy.ndimage import center_of_mass

UNDERSKIN = 2
BONE = 3


def calc_slice_max_thickness(
    underskin_mask,
    bone_mask,
    dx,
    dz,
    n_angles=360,
):
    """
    单个XZ切片：
    骨中心 -> 发散射线
    返回最大皮下厚度(mm)
    """

    if np.sum(underskin_mask) == 0:
        return 0.0

    if np.sum(bone_mask) == 0:
        return 0.0

    # 骨中心
    cx, cz = center_of_mass(bone_mask)

    max_thickness = 0.0

    max_r = int(
        np.sqrt(
            underskin_mask.shape[0]**2 +
            underskin_mask.shape[1]**2
        )
    )

    for theta in np.linspace(
        0,
        2 * np.pi,
        n_angles,
        endpoint=False,
    ):

        cos_t = np.cos(theta)
        sin_t = np.sin(theta)

        inside = False
        start_x = None
        start_z = None

        for r in range(max_r):

            x = int(round(cx + r * cos_t))
            z = int(round(cz + r * sin_t))

            if (
                x < 0 or
                x >= underskin_mask.shape[0] or
                z < 0 or
                z >= underskin_mask.shape[1]
            ):
                break

            val = underskin_mask[x, z]

            # 进入皮下组织
            if val and not inside:

                inside = True
                start_x = x
                start_z = z

            # 离开皮下组织
            elif inside and not val:

                dx_mm = (x - start_x) * dx
                dz_mm = (z - start_z) * dz

                thickness = np.sqrt(
                    dx_mm**2 +
                    dz_mm**2
                )

                if thickness > max_thickness:
                    max_thickness = thickness

                break

    return float(max_thickness)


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