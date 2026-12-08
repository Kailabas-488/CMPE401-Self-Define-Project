# Third-party code, data and models

This repository contains only original analysis code, aggregate result files and the report. The items below are **not included**, each for its own licensing reason.

| Item | Where it is | Terms |
|---|---|---|
| Training code (Ark+ fine-tuning code, adapted) | [`fei7fei/chexpert-baselines`](https://github.com/fei7fei/chexpert-baselines), tag `protocol1-baselines-v1` | Based on the Ark+ code by Arizona State University, licensed for academic and non-commercial research only (the ASU license included in that repository). |
| Ark+ pretrained weights | Released by the Ark+ authors (Ma et al., *Nature* 2025) | Ark+ / ASU terms, non-commercial. |
| RAD-DINO, Swin V2, ConvNeXt V2, DenseNet-121 pretrained weights | Hugging Face (`microsoft/rad-dino`, `microsoft/swinv2-base-patch4-window12-192-22k`, `facebook/convnextv2-base-22k-224`) and `timm` | Each model's own license. |
| CheXpert dataset (images, labels) | Stanford ML Group (CheXpert-small) | CheXpert Dataset Research Use Agreement: no redistribution. For this reason, per-image labels and predictions are not distributed here. Only aggregate metrics are included. |
| `report/IEEEtran.cls`, `report/IEEEtran.bst` | CTAN | LaTeX Project Public License. |

The fine-tuned model weights produced in this study derive from the pretrained weights above and are not distributed.
