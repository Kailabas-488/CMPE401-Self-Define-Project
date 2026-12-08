# Class-weighted BCE vs plain BCE, screening tier (seed 13, 20% training subset)

Held-out test, 5 competition classes. AUC difference = class-weighted − plain, paired patient-level bootstrap (2000 resamples of the 9681 test patients; percentile 95% intervals). One seed per arm: the interval covers the finite test set only, not training variability. AP, F1 (engine test-fit Youden threshold) and ECE are the engine's logged means. Per-class AUC differences: `cw_vs_plain_auc_diff_ci.csv`.

| Model | Mean AUC plain | Mean AUC class-weighted | Difference (95% CI) | AP plain → CW | F1 plain → CW | ECE plain → CW |
|---|---|---|---|---|---|---|
| Ark+ | 0.7914 | 0.7824 | -0.0090 (-0.0107 to -0.0073) | 0.4564 → 0.4444 | 0.4607 → 0.4520 | 0.0150 → 0.2157 |
| Swin-L (no pretraining) | 0.7355 | 0.6630 | -0.0725 (-0.0761 to -0.0685) | 0.3768 → 0.2948 | 0.4138 → 0.3636 | 0.0271 → 0.2506 |
| Swin V2-B | 0.7895 | 0.7762 | -0.0134 (-0.0151 to -0.0116) | 0.4513 → 0.4291 | 0.4595 → 0.4487 | 0.0263 → 0.2275 |
| DenseNet-121 | 0.7774 | 0.7691 | -0.0083 (-0.0106 to -0.0062) | 0.4348 → 0.4216 | 0.4497 → 0.4429 | 0.0159 → 0.2135 |
| RAD-DINO | 0.8015 | 0.7879 | -0.0137 (-0.0159 to -0.0114) | 0.4727 → 0.4514 | 0.4710 → 0.4594 | 0.0200 → 0.1747 |
| ConvNeXt V2-B | 0.7856 | 0.7788 | -0.0069 (-0.0085 to -0.0052) | 0.4486 → 0.4367 | 0.4520 → 0.4489 | 0.0338 → 0.2519 |

## Threshold policies fitted on validation (Figure 1's method), held-out test, mean over the 5 classes

Thresholds fitted on the official validation set (234 images) and applied once to the test set. Plain runs: `results/gap1/`; class-weighted runs: `results/gap1_cw/` (same notebook code, run on Verda 8 Dec 2026; validation AUC matched each checkpoint). Ark+ has no screening-tier validation fit in either, so it is not in this table.

| Model | Policy | F1 plain → CW | Sensitivity plain → CW | Accuracy plain → CW |
|---|---|---|---|---|
| Swin-L (no pretraining) | 0.5 default | 0.190 → 0.348 | 0.142 → 0.537 | 0.837 → 0.654 |
| Swin-L (no pretraining) | Youden's J (val-tuned) | 0.401 → 0.359 | 0.741 → 0.712 | 0.620 → 0.553 |
| Swin-L (no pretraining) | F1-optimal (val-tuned) | 0.407 → 0.362 | 0.709 → 0.647 | 0.635 → 0.602 |
| Swin V2-B | 0.5 default | 0.304 → 0.448 | 0.265 → 0.733 | 0.855 → 0.693 |
| Swin V2-B | Youden's J (val-tuned) | 0.431 → 0.425 | 0.827 → 0.815 | 0.630 → 0.619 |
| Swin V2-B | F1-optimal (val-tuned) | 0.441 → 0.419 | 0.747 → 0.718 | 0.676 → 0.650 |
| DenseNet-121 | 0.5 default | 0.313 → 0.446 | 0.269 → 0.669 | 0.852 → 0.724 |
| DenseNet-121 | Youden's J (val-tuned) | 0.425 → 0.420 | 0.807 → 0.789 | 0.632 → 0.628 |
| DenseNet-121 | F1-optimal (val-tuned) | 0.444 → 0.424 | 0.723 → 0.731 | 0.695 → 0.669 |
| RAD-DINO | 0.5 default | 0.336 → 0.473 | 0.291 → 0.661 | 0.859 → 0.753 |
| RAD-DINO | Youden's J (val-tuned) | 0.440 → 0.450 | 0.869 → 0.804 | 0.611 → 0.659 |
| RAD-DINO | F1-optimal (val-tuned) | 0.447 → 0.452 | 0.789 → 0.778 | 0.662 → 0.679 |
| ConvNeXt V2-B | 0.5 default | 0.347 → 0.438 | 0.319 → 0.761 | 0.854 → 0.673 |
| ConvNeXt V2-B | Youden's J (val-tuned) | 0.431 → 0.431 | 0.827 → 0.818 | 0.625 → 0.633 |
| ConvNeXt V2-B | F1-optimal (val-tuned) | 0.435 → 0.440 | 0.818 → 0.764 | 0.637 → 0.672 |
