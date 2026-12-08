# Operating points on the held-out test set, headline tier

Thresholds fitted on the official validation set (234 images) per class and policy, applied once to the held-out test set (33,055 images, 9,681 patients). Macro mean over the 5 competition classes; min–max over seeds 13 and 42. Accuracy = mean over classes of (TP + TN) / N. FPR = 1 − specificity. PPV = TP / (TP + FP). Per-seed 95% CIs (patient bootstrap, thresholds fixed): `operating_points_headline.csv`. Per class: `operating_points_per_class_headline.csv`.

## 0.5 default

| Model | Sensitivity | Specificity | FPR | PPV | F1 | Accuracy |
|---|---|---|---|---|---|---|
| Ark+ | 0.286–0.319 | 0.945–0.951 | 0.049–0.056 | 0.608–0.614 | 0.329–0.356 | 0.859–0.860 |
| Swin-L (no pretraining) | 0.243–0.256 | 0.952–0.954 | 0.046–0.048 | 0.395–0.410 | 0.285–0.300 | 0.852–0.853 |
| Swin V2-B | 0.248–0.339 | 0.935–0.961 | 0.039–0.065 | 0.565–0.663 | 0.300–0.356 | 0.858–0.859 |
| DenseNet-121 | 0.249–0.280 | 0.948–0.956 | 0.044–0.052 | 0.574–0.797 | 0.297–0.318 | 0.854–0.856 |
| RAD-DINO | 0.306–0.308 | 0.950 | 0.050 | 0.628–0.657 | 0.350–0.352 | 0.861–0.863 |
| ConvNeXt V2-B | 0.219–0.319 | 0.931–0.966 | 0.034–0.069 | 0.628–0.636 | 0.273–0.336 | 0.854–0.858 |

## Youden's J (val-tuned)

| Model | Sensitivity | Specificity | FPR | PPV | F1 | Accuracy |
|---|---|---|---|---|---|---|
| Ark+ | 0.811–0.835 | 0.619–0.651 | 0.349–0.381 | 0.334–0.356 | 0.455–0.461 | 0.663–0.673 |
| Swin-L (no pretraining) | 0.792–0.817 | 0.602–0.607 | 0.393–0.398 | 0.322–0.334 | 0.430–0.436 | 0.632–0.641 |
| Swin V2-B | 0.840–0.841 | 0.605–0.608 | 0.392–0.395 | 0.329–0.339 | 0.447–0.451 | 0.645–0.649 |
| DenseNet-121 | 0.791–0.812 | 0.606 | 0.394 | 0.307–0.325 | 0.431–0.442 | 0.648–0.658 |
| RAD-DINO | 0.838–0.846 | 0.605–0.629 | 0.371–0.396 | 0.336–0.339 | 0.451–0.461 | 0.645–0.674 |
| ConvNeXt V2-B | 0.748–0.794 | 0.654–0.660 | 0.340–0.346 | 0.341–0.355 | 0.436–0.458 | 0.674–0.681 |

## F1-optimal (val-tuned)

| Model | Sensitivity | Specificity | FPR | PPV | F1 | Accuracy |
|---|---|---|---|---|---|---|
| Ark+ | 0.733 | 0.716–0.717 | 0.283–0.284 | 0.372–0.380 | 0.466–0.469 | 0.717–0.724 |
| Swin-L (no pretraining) | 0.713–0.773 | 0.624–0.693 | 0.307–0.376 | 0.336–0.356 | 0.432–0.442 | 0.646–0.697 |
| Swin V2-B | 0.757–0.819 | 0.634–0.688 | 0.312–0.366 | 0.345–0.370 | 0.453–0.457 | 0.663–0.693 |
| DenseNet-121 | 0.667–0.728 | 0.675–0.746 | 0.255–0.325 | 0.351–0.384 | 0.441–0.450 | 0.684–0.729 |
| RAD-DINO | 0.755–0.792 | 0.665–0.720 | 0.280–0.335 | 0.360–0.383 | 0.460–0.475 | 0.684–0.722 |
| ConvNeXt V2-B | 0.759–0.801 | 0.646–0.651 | 0.349–0.354 | 0.342–0.351 | 0.439–0.453 | 0.670–0.671 |

## Calibration (single temperature fitted on validation, applied to test)

| Model | T | ECE before | ECE after |
|---|---|---|---|
| Ark+ | 1.588–1.634 | 0.011–0.014 | 0.070–0.071 |
| Swin-L (no pretraining) | 1.563–1.745 | 0.014–0.021 | 0.072–0.080 |
| Swin V2-B | 1.572–1.829 | 0.023–0.025 | 0.080 |
| DenseNet-121 | 1.489–1.562 | 0.009–0.011 | 0.066–0.070 |
| RAD-DINO | 1.554–1.584 | 0.009–0.013 | 0.067–0.073 |
| ConvNeXt V2-B | 1.487–1.686 | 0.025–0.028 | 0.076–0.078 |
