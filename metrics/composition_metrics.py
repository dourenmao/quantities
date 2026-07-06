def safe_div(a, b, eps=1e-8):
    return a / (b + eps)


def calc_composition_metrics(volume_metrics):

    muscle = volume_metrics["muscle_volume_mm3"]
    subcut = volume_metrics["underskin_volume_mm3"]
    bone = volume_metrics["bone_volume_mm3"]

    total = muscle + subcut + bone

    return {
        "muscle_volume_fraction": safe_div(muscle, total),
        "underskin_volume_fraction": safe_div(subcut, total),
        "bone_volume_fraction": safe_div(bone, total),
    }