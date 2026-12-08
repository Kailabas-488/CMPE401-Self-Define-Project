# Per-class held-out test metrics, screening tier

Seed 13. F1/Sensitivity/Accuracy/MCC from engine.py: Youden threshold fit on the test labels (same kind as submitted Table 3; not the validation-tuned Figure 1 numbers).

## AUC

| Model | Atelectasis | Cardiomegaly | Consolidation | Edema | Pleural Effusion |
|---|---|---|---|---|---|
| Ark+ | 0.690 | 0.837 | 0.720 | 0.843 | 0.867 |
| Swin-L (no pretraining) | 0.631 | 0.765 | 0.669 | 0.804 | 0.809 |
| Swin V2-B | 0.683 | 0.833 | 0.717 | 0.846 | 0.869 |
| DenseNet-121 | 0.669 | 0.817 | 0.705 | 0.836 | 0.860 |
| RAD-DINO | 0.698 | 0.851 | 0.729 | 0.850 | 0.881 |
| ConvNeXt V2-B | 0.687 | 0.823 | 0.709 | 0.842 | 0.868 |

## F1

| Model | Atelectasis | Cardiomegaly | Consolidation | Edema | Pleural Effusion |
|---|---|---|---|---|---|
| Ark+ | 0.340 | 0.437 | 0.187 | 0.599 | 0.740 |
| Swin-L (no pretraining) | 0.304 | 0.365 | 0.162 | 0.554 | 0.684 |
| Swin V2-B | 0.333 | 0.436 | 0.186 | 0.600 | 0.742 |
| DenseNet-121 | 0.322 | 0.427 | 0.177 | 0.590 | 0.733 |
| RAD-DINO | 0.347 | 0.454 | 0.199 | 0.599 | 0.756 |
| ConvNeXt V2-B | 0.337 | 0.399 | 0.187 | 0.594 | 0.744 |

## Sensitivity

| Model | Atelectasis | Cardiomegaly | Consolidation | Edema | Pleural Effusion |
|---|---|---|---|---|---|
| Ark+ | 0.653 | 0.768 | 0.759 | 0.785 | 0.816 |
| Swin-L (no pretraining) | 0.723 | 0.684 | 0.796 | 0.784 | 0.779 |
| Swin V2-B | 0.715 | 0.765 | 0.749 | 0.796 | 0.813 |
| DenseNet-121 | 0.700 | 0.743 | 0.749 | 0.785 | 0.823 |
| RAD-DINO | 0.645 | 0.797 | 0.699 | 0.818 | 0.822 |
| ConvNeXt V2-B | 0.719 | 0.817 | 0.710 | 0.814 | 0.822 |

## Accuracy

| Model | Atelectasis | Cardiomegaly | Consolidation | Edema | Pleural Effusion |
|---|---|---|---|---|---|
| Ark+ | 0.623 | 0.756 | 0.580 | 0.756 | 0.781 |
| Swin-L (no pretraining) | 0.508 | 0.707 | 0.477 | 0.706 | 0.726 |
| Swin V2-B | 0.573 | 0.756 | 0.582 | 0.753 | 0.785 |
| DenseNet-121 | 0.562 | 0.754 | 0.556 | 0.746 | 0.772 |
| RAD-DINO | 0.638 | 0.764 | 0.641 | 0.745 | 0.798 |
| ConvNeXt V2-B | 0.578 | 0.697 | 0.606 | 0.741 | 0.784 |

## MCC

| Model | Atelectasis | Cardiomegaly | Consolidation | Edema | Pleural Effusion |
|---|---|---|---|---|---|
| Ark+ | 0.195 | 0.372 | 0.161 | 0.463 | 0.561 |
| Swin-L (no pretraining) | 0.139 | 0.274 | 0.124 | 0.398 | 0.459 |
| Swin V2-B | 0.187 | 0.370 | 0.157 | 0.466 | 0.566 |
| DenseNet-121 | 0.169 | 0.356 | 0.143 | 0.450 | 0.547 |
| RAD-DINO | 0.205 | 0.396 | 0.169 | 0.466 | 0.591 |
| ConvNeXt V2-B | 0.194 | 0.336 | 0.153 | 0.459 | 0.568 |

## AP

| Model | Atelectasis | Cardiomegaly | Consolidation | Edema | Pleural Effusion |
|---|---|---|---|---|---|
| Ark+ | 0.267 | 0.475 | 0.150 | 0.599 | 0.792 |
| Swin-L (no pretraining) | 0.209 | 0.333 | 0.111 | 0.523 | 0.709 |
| Swin V2-B | 0.257 | 0.461 | 0.141 | 0.600 | 0.797 |
| DenseNet-121 | 0.246 | 0.436 | 0.133 | 0.580 | 0.780 |
| RAD-DINO | 0.279 | 0.497 | 0.166 | 0.612 | 0.809 |
| ConvNeXt V2-B | 0.263 | 0.450 | 0.141 | 0.596 | 0.793 |

## ECE

| Model | Atelectasis | Cardiomegaly | Consolidation | Edema | Pleural Effusion |
|---|---|---|---|---|---|
| Ark+ | 0.015 | 0.014 | 0.008 | 0.025 | 0.013 |
| Swin-L (no pretraining) | 0.020 | 0.011 | 0.007 | 0.022 | 0.076 |
| Swin V2-B | 0.035 | 0.012 | 0.009 | 0.023 | 0.051 |
| DenseNet-121 | 0.018 | 0.010 | 0.010 | 0.013 | 0.029 |
| RAD-DINO | 0.018 | 0.032 | 0.007 | 0.027 | 0.016 |
| ConvNeXt V2-B | 0.053 | 0.048 | 0.019 | 0.026 | 0.023 |
