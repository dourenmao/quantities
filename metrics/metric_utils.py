BASE_COLUMNS = ["原ID", "ID", "侧别", "左右腿ID"]

# ==========================
# AREA
# ==========================
AREA_COLUMNS = [
    "上三分之一肌肉面积（mm²）",
    "中三分之一肌肉面积（mm²）",
    "下三分之一肌肉面积（mm²）",

    "上三分之一皮下面积（mm²）",
    "中三分之一皮下面积（mm²）",
    "下三分之一皮下面积（mm²）",

    "上三分之一骨面积（mm²）",
    "中三分之一骨面积（mm²）",
    "下三分之一骨面积（mm²）"
]

# ==========================
# VOLUME
# ==========================
VOLUME_COLUMNS = [
    "肌肉总体积（mm³）",
    "皮下总体积（mm³）",
    "骨总体积（mm³）",

    "肌肉上1/3体积（mm³）",
    "肌肉中1/3体积（mm³）",
    "肌肉下1/3体积（mm³）",

    "皮下上1/3体积（mm³）",
    "皮下中1/3体积（mm³）",
    "皮下下1/3体积（mm³）",

    "骨上1/3体积（mm³）",
    "骨中1/3体积（mm³）",
    "骨下1/3体积（mm³）",
]

# ==========================
# MAX CSA
# ==========================
MAX_AREA_COLUMNS = [
    "肌肉最大横断面积（mm²）",
    "皮下最大横断面积（mm²）",
    "骨最大横断面积（mm²）"
]

# ==========================
# THICKNESS
# ==========================
THICKNESS_COLUMNS = [
    "皮下组织最大厚度（mm）"
]

# ==========================
# COVERAGE
# ==========================
COVERAGE_COLUMNS = [
    "肌肉出现层数（层）",
    "皮下组织出现层数（层）",
    "胫腓骨出现层数（层）"
]

# ==========================
# RATIO
# ==========================
RATIO_COLUMNS = [
    "骨/肌肉比",
    "肌肉/骨比",
    "皮下/骨比",
    "骨/软组织比",
    "肌肉/皮下比"
]

# ==========================
# DISTRIBUTION
# ==========================
VOLUME_DIST_COLUMNS = [
    "肌肉上1/3占比",
    "肌肉中1/3占比",
    "肌肉下1/3占比",

    "皮下上1/3占比",
    "皮下中1/3占比",
    "皮下下1/3占比",

    "骨上1/3占比",
    "骨中1/3占比",
    "骨下1/3占比"
]

# ==========================
# COMPOSITION
# ==========================
COMPOSITION_COLUMNS = [
    "肌肉总体积占比",
    "皮下总体积占比",
    "骨总体积占比"
]


# ==========================
# HEADER
# ==========================
def get_csv_header():
    return (
        BASE_COLUMNS +
        AREA_COLUMNS +
        VOLUME_COLUMNS +
        MAX_AREA_COLUMNS +
        THICKNESS_COLUMNS +
        COVERAGE_COLUMNS +
        RATIO_COLUMNS +
        VOLUME_DIST_COLUMNS +
        COMPOSITION_COLUMNS
    )


# ==========================
# ROW
# ==========================
def build_row(original_id, case_id, side, metrics):

    if side == "L":
        lr_id = f"{case_id}0"
    elif side == "R":
        lr_id = f"{case_id}1"
    else:
        lr_id = f"{case_id}9"

    values = [

        # AREA
        metrics["muscle_upper_mm2"],
        metrics["muscle_middle_mm2"],
        metrics["muscle_lower_mm2"],

        metrics["underskin_upper_mm2"],
        metrics["underskin_middle_mm2"],
        metrics["underskin_lower_mm2"],

        metrics["bone_upper_mm2"],
        metrics["bone_middle_mm2"],
        metrics["bone_lower_mm2"],

        # VOLUME total
        metrics["muscle_volume_mm3"],
        metrics["underskin_volume_mm3"],
        metrics["bone_volume_mm3"],

        # VOLUME split
        metrics["muscle_upper_mm3"],
        metrics["muscle_middle_mm3"],
        metrics["muscle_lower_mm3"],

        metrics["underskin_upper_mm3"],
        metrics["underskin_middle_mm3"],
        metrics["underskin_lower_mm3"],

        metrics["bone_upper_mm3"],
        metrics["bone_middle_mm3"],
        metrics["bone_lower_mm3"],

        # MAX
        metrics["muscle_max_area_mm2"],
        metrics["underskin_max_area_mm2"],
        metrics["bone_max_area_mm2"],

        # THICKNESS
        metrics["skin_max_thickness_mm"],

        # COVERAGE
        metrics["muscle_slice_count"],
        metrics["underskin_slice_count"],
        metrics["bone_slice_count"],

        # RATIO
        metrics["bone_muscle_ratio"],
        metrics["muscle_bone_ratio"],
        metrics["subcut_bone_ratio"],
        metrics["bone_soft_ratio"],
        metrics["muscle_subcut_ratio"],

        # DISTRIBUTION
        metrics["muscle_upper_ratio"],
        metrics["muscle_mid_ratio"],
        metrics["muscle_lower_ratio"],

        metrics["underskin_upper_ratio"],
        metrics["underskin_mid_ratio"],
        metrics["underskin_lower_ratio"],

        metrics["bone_upper_ratio"],
        metrics["bone_mid_ratio"],
        metrics["bone_lower_ratio"],

        # COMPOSITION
        metrics["muscle_volume_fraction"],
        metrics["underskin_volume_fraction"],
        metrics["bone_volume_fraction"],
    ]

    return [original_id, case_id, side, lr_id] + values


# ==========================
# filename parser
# ==========================
def parse_filename(fname, folder):

    name = fname.replace(".nii.gz", "")
    case_id = name.replace("vein_", "")   # 去掉前缀

    original_id = case_id[:4]

    if "labels_L" in folder:
        side = "L"
    elif "labels_R" in folder:
        side = "R"
    else:
        side = "Unknown"

    return original_id, case_id, side