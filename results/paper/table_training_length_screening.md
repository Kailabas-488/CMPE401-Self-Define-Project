# Training length, screening tier

Training length, screening tier: the epoch whose validation macro-AUC was best (the checkpoint kept and tested) and the epoch of lowest validation loss, out of 30.

| Model | Seed | Epochs | Best-AUC epoch | Best val AUC | Lowest val-loss epoch | Lowest val loss | Final train loss | Final val loss |
|---|---|---|---|---|---|---|---|---|
| Ark+ | 13 | 30 | 13 | 0.8612 | 14 | 0.3822 | 0.2565 | 0.4274 |
| Swin-L (no pretraining) | 13 | 30 | 30 | 0.8365 | 27 | 0.4169 | 0.3193 | 0.4354 |
| Swin V2-B | 13 | 30 | 12 | 0.8701 | 5 | 0.3819 | 0.2351 | 0.4455 |
| DenseNet-121 | 13 | 30 | 28 | 0.8741 | 28 | 0.3896 | 0.2774 | 0.4040 |
| RAD-DINO | 13 | 30 | 9 | 0.8704 | 4 | 0.3629 | 0.1384 | 0.5780 |
| ConvNeXt V2-B | 13 | 30 | 5 | 0.8726 | 5 | 0.3674 | 0.1440 | 0.5943 |
