# Held-out test metrics, screening tier

Held-out test performance, screening tier (seed 13). F1, Sensitivity, Accuracy and MCC use engine.py's Youden threshold fit on the test labels, as in the submitted Table 3; validation-tuned operating points are reported separately.

| Model | AUC | F1 | Sensitivity | Accuracy | MCC | AP | ECE |
|---|---|---|---|---|---|---|---|
| Ark+ | 0.791 | 0.461 | 0.756 | 0.699 | 0.351 | 0.456 | 0.015 |
| Swin-L (no pretraining) | 0.736 | 0.414 | 0.753 | 0.625 | 0.279 | 0.377 | 0.027 |
| Swin V2-B | 0.790 | 0.460 | 0.768 | 0.690 | 0.349 | 0.451 | 0.026 |
| DenseNet-121 | 0.777 | 0.450 | 0.760 | 0.678 | 0.333 | 0.435 | 0.016 |
| RAD-DINO | 0.802 | 0.471 | 0.756 | 0.717 | 0.365 | 0.473 | 0.020 |
| ConvNeXt V2-B | 0.786 | 0.452 | 0.776 | 0.681 | 0.342 | 0.449 | 0.034 |
