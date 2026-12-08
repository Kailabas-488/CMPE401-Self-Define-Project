# Training length, headline tier

Training length, headline tier: the epoch whose validation macro-AUC was best (the checkpoint kept and tested) and the epoch of lowest validation loss, out of 30.

| Model | Seed | Epochs | Best-AUC epoch | Best val AUC | Lowest val-loss epoch | Lowest val loss | Final train loss | Final val loss |
|---|---|---|---|---|---|---|---|---|
| Ark+ | 13 | 30 | 13 | 0.8667 | 13 | 0.3805 | 0.2516 | 0.4191 |
| Ark+ | 42 | 30 | 5 | 0.8721 | 21 | 0.3852 | 0.2507 | 0.4081 |
| Swin-L (no pretraining) | 13 | 30 | 23 | 0.8647 | 19 | 0.4064 | 0.2955 | 0.4203 |
| Swin-L (no pretraining) | 42 | 30 | 29 | 0.8625 | 26 | 0.4080 | 0.2957 | 0.4110 |
| Swin V2-B | 13 | 30 | 6 | 0.8657 | 9 | 0.3666 | 0.2413 | 0.4048 |
| Swin V2-B | 42 | 30 | 6 | 0.8678 | 8 | 0.3746 | 0.2386 | 0.4305 |
| DenseNet-121 | 13 | 30 | 6 | 0.8676 | 22 | 0.3777 | 0.2683 | 0.3914 |
| DenseNet-121 | 42 | 30 | 6 | 0.8715 | 17 | 0.3776 | 0.2676 | 0.3942 |
| RAD-DINO | 13 | 30 | 4 | 0.8803 | 4 | 0.3664 | 0.1404 | 0.7164 |
| RAD-DINO | 42 | 30 | 4 | 0.8733 | 3 | 0.3638 | 0.1407 | 0.7223 |
| ConvNeXt V2-B | 13 | 30 | 2 | 0.8697 | 7 | 0.3684 | 0.1462 | 0.7200 |
| ConvNeXt V2-B | 42 | 30 | 4 | 0.8737 | 10 | 0.3710 | 0.1474 | 0.6779 |
