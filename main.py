import os
import csv
import nibabel as nib

from metrics.area_metrics import calc_all_area_metrics
from metrics.volume_metrics import calc_all_volume_metrics
from metrics.max_area_metrics import calc_all_max_area_metrics
from metrics.thickness_metrics import calc_max_skin_thickness
from metrics.coverage_metrics import calc_all_coverage_metrics

from metrics.ratio_metrics import calc_all_ratio_metrics
from metrics.volume_distribution_metrics import calc_volume_distribution_metrics
from metrics.composition_metrics import calc_composition_metrics

from metrics.metric_utils import get_csv_header, build_row, parse_filename


# ==========================
# 数据路径
# ==========================
label_dirs = [
    "/home/huawei/project/maodou/BMU_workflow/prepare/cut/ces/labels_L",
    "/home/huawei/project/maodou/BMU_workflow/prepare/cut/ces/labels_R"
]

# ==========================
# 输出路径
# ==========================
save_csv = "/home/huawei/project/maodou/BMU_workflow/quantities/mm3.csv"
os.makedirs(os.path.dirname(save_csv), exist_ok=True)


# ==========================
# 初始化CSV
# ==========================
with open(save_csv, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(get_csv_header())


# ==========================
# 主循环
# ==========================
for label_dir in label_dirs:

    files = sorted([
        f for f in os.listdir(label_dir)
        if f.endswith(".nii.gz")
    ])

    print(f"\nProcessing {label_dir} ({len(files)} files)")

    for idx, fname in enumerate(files, start=1):

        try:
            path = os.path.join(label_dir, fname)

            nii = nib.load(path)
            data = nii.get_fdata()
            spacing = nii.header.get_zooms()[:3]

            # ==========================
            # ID
            # ==========================
            original_id, case_id, side = parse_filename(fname, label_dir)

            # ==========================
            # metrics
            # ==========================
            area_metrics = calc_all_area_metrics(data, spacing)
            volume_metrics = calc_all_volume_metrics(data, spacing)
            max_area_metrics = calc_all_max_area_metrics(data, spacing)

            thickness_metrics = {
                "skin_max_thickness_mm": calc_max_skin_thickness(data, spacing)
            }

            coverage_metrics = calc_all_coverage_metrics(data)

            ratio_metrics = calc_all_ratio_metrics(volume_metrics)

            dist_metrics = calc_volume_distribution_metrics(volume_metrics)

            composition_metrics = calc_composition_metrics(volume_metrics)

            # ==========================
            # merge
            # ==========================
            metrics = {
                **area_metrics,
                **volume_metrics,
                **max_area_metrics,
                **thickness_metrics,
                **coverage_metrics,
                **ratio_metrics,
                **dist_metrics,
                **composition_metrics
            }

            # ==========================
            # write
            # ==========================
            row = build_row(original_id, case_id, side, metrics)

            with open(save_csv, "a", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(row)

            print(f"[{idx}/{len(files)}] {fname} done")

        except Exception as e:
            print(f"ERROR: {fname}")
            print(e)
            continue


print("\n================================")
print("DONE")
print(save_csv)
print("================================")