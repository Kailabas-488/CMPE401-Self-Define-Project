# Held-out test macro-AUC with 95% confidence intervals, headline tier

Patient-level bootstrap (2000 resamples of the 9681 test patients; percentile intervals). The interval reflects the finite test set only; the two seeds show training variability. Per-class values: `auc_ci_headline.csv`.

| Model | Seed 13: AUC (95% CI) | Seed 42: AUC (95% CI) |
|---|---|---|
| Ark+ | 0.809 (0.805–0.813) | 0.803 (0.799–0.807) |
| Swin-L (no pretraining) | 0.782 (0.778–0.787) | 0.784 (0.780–0.789) |
| Swin V2-B | 0.808 (0.805–0.813) | 0.806 (0.802–0.811) |
| DenseNet-121 | 0.788 (0.783–0.792) | 0.789 (0.785–0.793) |
| RAD-DINO | 0.815 (0.811–0.819) | 0.816 (0.812–0.820) |
| ConvNeXt V2-B | 0.790 (0.786–0.794) | 0.807 (0.803–0.811) |

## Paired differences in macro-AUC, same resampled patients for both models

"Seed-mean" averages each model's two seeds. The last two columns use all four pairings of one seed of A with one seed of B: a difference holds across seeds only if all four have the same sign and each 95% interval excludes 0. With two seeds, seed-to-seed variation cannot be estimated, so a seed-mean interval that excludes 0 is not enough on its own.

| Model A | Model B | Seed-mean AUC A − AUC B (95% CI) | Range over the 4 seed pairings | Holds for all 4 pairings |
|---|---|---|---|---|
| Ark+ | Swin-L (no pretraining) | +0.0226 (+0.0208 to +0.0246) | +0.0185 to +0.0268 | yes |
| Ark+ | Swin V2-B | -0.0016 (-0.0028 to -0.0003) | -0.0057 to +0.0026 | no |
| Ark+ | DenseNet-121 | +0.0177 (+0.0158 to +0.0197) | +0.0139 to +0.0214 | yes |
| Ark+ | RAD-DINO | -0.0096 (-0.0113 to -0.0079) | -0.0134 to -0.0059 | yes |
| Ark+ | ConvNeXt V2-B | +0.0074 (+0.0058 to +0.0091) | -0.0043 to +0.0191 | no |
| Swin-L (no pretraining) | Swin V2-B | -0.0242 (-0.0262 to -0.0223) | -0.0263 to -0.0221 | yes |
| Swin-L (no pretraining) | DenseNet-121 | -0.0050 (-0.0069 to -0.0030) | -0.0066 to -0.0033 | yes |
| Swin-L (no pretraining) | RAD-DINO | -0.0323 (-0.0347 to -0.0300) | -0.0340 to -0.0306 | yes |
| Swin-L (no pretraining) | ConvNeXt V2-B | -0.0152 (-0.0171 to -0.0134) | -0.0249 to -0.0056 | yes |
| Swin V2-B | DenseNet-121 | +0.0193 (+0.0175 to +0.0211) | +0.0176 to +0.0209 | yes |
| Swin V2-B | RAD-DINO | -0.0081 (-0.0096 to -0.0065) | -0.0097 to -0.0064 | yes |
| Swin V2-B | ConvNeXt V2-B | +0.0090 (+0.0077 to +0.0104) | -0.0006 to +0.0186 | no |
| DenseNet-121 | RAD-DINO | -0.0273 (-0.0297 to -0.0251) | -0.0286 to -0.0261 | yes |
| DenseNet-121 | ConvNeXt V2-B | -0.0103 (-0.0120 to -0.0087) | -0.0195 to -0.0011 | no |
| RAD-DINO | ConvNeXt V2-B | +0.0171 (+0.0152 to +0.0190) | +0.0078 to +0.0263 | yes |
