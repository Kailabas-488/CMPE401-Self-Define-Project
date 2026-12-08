# Held-out test metrics, headline tier

Held-out test performance, headline tier (min–max over seeds 13, 42). F1, Sensitivity, Accuracy and MCC use engine.py's Youden threshold fit on the test labels, as in the submitted Table 3; validation-tuned operating points are reported separately.

| Model | AUC | F1 | Sensitivity | Accuracy | MCC | AP | ECE |
|---|---|---|---|---|---|---|---|
| Ark+ | 0.803–0.809 | 0.467–0.477 | 0.779–0.787 | 0.697–0.713 | 0.363–0.374 | 0.476–0.484 | 0.011–0.014 |
| Swin-L (no pretraining) | 0.782–0.784 | 0.452–0.456 | 0.760–0.784 | 0.673–0.688 | 0.338–0.343 | 0.441–0.444 | 0.014–0.021 |
| Swin V2-B | 0.806–0.809 | 0.471–0.476 | 0.778–0.782 | 0.704–0.709 | 0.368–0.374 | 0.477–0.481 | 0.023–0.025 |
| DenseNet-121 | 0.788–0.789 | 0.459–0.460 | 0.741–0.767 | 0.687–0.709 | 0.347–0.348 | 0.449–0.450 | 0.009–0.011 |
| RAD-DINO | 0.815–0.816 | 0.484 | 0.782–0.784 | 0.716–0.718 | 0.385–0.386 | 0.491–0.497 | 0.009–0.013 |
| ConvNeXt V2-B | 0.790–0.807 | 0.463–0.472 | 0.749–0.785 | 0.705–0.707 | 0.351–0.369 | 0.453–0.479 | 0.025–0.028 |
