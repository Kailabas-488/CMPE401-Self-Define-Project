# Does Medical Pretraining Change What a Chest X-Ray Classifier Needs?

**A controlled six-model study on CheXpert.** CMPE 401 self-defined project, Yi-An Su, School of Engineering, The University of British Columbia, Okanagan.

📄 **Report:** [`report/CMPE401_Report.pdf`](report/CMPE401_Report.pdf) (IEEE conference format) · 🎞️ **Presentation:** [`presentation/CMPE401_presentation.pptx`](presentation/CMPE401_presentation.pptx) (7 slides with recorded narration)

Chest X-ray classifiers are usually ranked by AUC. AUC does not tell you:
- how long a model needs to train,
- whether its probabilities can be trusted,
- whether it misses most positive findings at its default threshold.

This project asks whether **large-scale medical pretraining changes any of these needs**. Six classifiers were fine-tuned on CheXpert with one identical recipe, then evaluated once on a patient-disjoint test set of 33,055 images (9,681 patients). One of the six is the same architecture as the medical foundation model Ark+, trained from scratch, so it isolates the effect of pretraining.

> **Short answer:** pretraining changes *how long* a model needs to train. It does not change *how the model should be deployed*.

## Key findings

| Question | Finding |
|---|---|
| **(a) Training length** | Ark+ beat the same Swin-Large trained from scratch by **+0.023 test macro-AUC** (95% CI +0.021 to +0.025; all four seed pairings agree). It peaked at epoch 13/5 (seed 13/42); the from-scratch control peaked at epoch 23/29. Every pretrained model, medical or ImageNet, peaked by epoch 13. |
| **(b) Thresholds** | At the default 0.5 threshold, mean sensitivity was only **0.219–0.339**, so the models missed most positives. Youden thresholds fitted on validation raised it to **0.748–0.846**. The cost was specificity, which fell from 0.931–0.966 to 0.602–0.660, and PPV, which fell to 0.308–0.356. All six models showed this, medically pretrained or not. |
| **(b) Calibration** | Raw outputs were already well calibrated (ECE 0.009–0.028). Temperature scaling on the 234-image validation set made **every** model worse (ECE 0.066–0.080). |
| **(c) Class-weighted loss** | Weighted BCE **lowered** test AUC for all six models: by −0.014 to −0.007 for the five pretrained ones and by −0.072 for the from-scratch control. It also worsened ECE (0.015–0.034 → 0.175–0.252). F1 at threshold 0.5 rose (0.190–0.347 → 0.348–0.473), but plain models with validation-fitted thresholds already reached F1 0.401–0.440. Threshold tuning gives the same gain without retraining. |

All ranges are min–max over the two training seeds (13 and 42) unless stated otherwise. CIs come from a patient-level bootstrap with 2,000 resamples. Every number above is generated from a file in [`results/`](results/); [`report/numbers_sources.csv`](report/numbers_sources.csv) maps each number to its source.

<p align="center">
  <img src="report/figures/fig_pair_val_auc.png" width="48%" alt="Validation AUC per epoch, Ark+ vs Swin-L from scratch">
  <img src="report/figures/fig_operating_points.png" width="48%" alt="Sensitivity and specificity at threshold 0.5 vs Youden threshold">
</p>

## Study design

| Model | Architecture | Initialization |
|---|---|---|
| Ark+ | Swin-Large | Chest X-rays, supervised (medical foundation model) |
| Swin-L (scratch) | Swin-Large | Random: the matched control for Ark+ |
| Swin V2-B | Swin Transformer V2 Base | ImageNet-22k |
| DenseNet-121 | DenseNet-121 | ImageNet-1k |
| RAD-DINO | ViT-B/14 (DINOv2) | Chest X-rays, self-supervised |
| ConvNeXt V2-B | ConvNeXt V2 Base | ImageNet-22k |

**Recipe**, identical for all six models:
- 320×320 input, binary cross-entropy on 14 labels, AdamW (lr 5×10⁻⁵, weight decay 0.05), 64 images per step, 30 epochs.
- The kept checkpoint is the epoch with the best validation macro-AUC.
- Uncertain labels count as negative (U-Zeros).
- Results are reported on the five CheXpert competition findings.

**Data split:**
- Test set: a patient-disjoint 15% of the CheXpert-small training set, evaluated once.
- Validation set: the official CheXpert validation set (234 images), used only for checkpoint selection, threshold fitting and calibration.

**Runs:**
- Headline runs: the full training pool, seeds 13 and 42.
- Class-weighted comparison: screening runs on a 20% patient subset, seed 13, plain vs. weighted, same test set.

**Learning rate:** the configured schedule is cosine with one warm-up epoch. The training code passes the validation loss to the scheduler, so the schedule never leaves warm-up. In effect, the learning rate is 1.9–3.5×10⁻⁵ after epoch 1. All six models share this, so the comparison stays controlled. See the report, Section III-C.

## Repository layout

```
report/              The report: CMPE401_Report.pdf, LaTeX source, generated tables/, figures/, numbers.tex
presentation/        Presentation slides with narration (PowerPoint)
analysis/
  make_report_assets.py   Builds every report table, figure and in-text number from results/
  study/                  The study's analysis scripts (bootstrap CIs, operating points, class-weighted
                          comparison, paper tables), as used in the training repository
results/
  <model>/           Per run: engine results file, per-epoch table, env (software/GPU) records, class weights
  paper/             Aggregate tables and figures; uncertainty/ (bootstrap CIs), operating_points/,
                     class_weighted/
  gap1/, gap1_cw/    Validation-fitted thresholds and temperatures per run (plain / class-weighted)
  derived/           Values that need CheXpert files (split sizes, F1 at 0.5), saved for rebuilding
NOTICE.md            Third-party code, data and model licences
```

## Reproduce

### 1. Rebuild the report from the result files (no GPU, no dataset)

```bash
pip install -r requirements.txt
python analysis/make_report_assets.py --results results --report report
cd report && latexmk -pdf main.tex
```

This regenerates `report/tables/*.tex`, `report/figures/*.pdf` and `report/numbers.tex` from `results/`. It checks numbers against each other along the way, for example the bootstrap AUC against the logged AUC, and F1 at 0.5 against the validation-fit outputs.

### 2. Re-run the statistics from per-image predictions (needs CheXpert)

The per-image test predictions and labels are **not** in this repository, because the CheXpert agreement forbids redistributing the data (see `NOTICE.md`). With your own CheXpert-small copy and the training code below, the scripts in `analysis/study/` recompute the patient-level bootstrap (`uncertainty.py`), the operating points (`operating_points.py`) and the class-weighted comparison (`cw_comparison.py`).

### 3. Retrain the models

Training repository: [`fei7fei/chexpert-baselines`](https://github.com/fei7fei/chexpert-baselines). Each model has its own Colab notebook in `Colab_Training_Notebooks/`; `Run_All_Baselines_Colab.ipynb` and `Run_All_ClassWeighted_Colab.ipynb` run the queue. The notebooks load the training code (built on the Ark+ fine-tuning code) from tag **`protocol1-baselines-v1`**. The notebooks check that the code (md5) and the data split (fingerprints) are identical before training.

- **Hardware:** all models were trained on an NVIDIA RTX PRO 6000 Blackwell (96 GB).
- **Trained weights** (about 0.1–2.3 GB each) are not distributed here; retrain them with the notebooks.

## Limitations

- **Seeds:** two seeds per headline model and one per class-weighted run. The CIs cover test-set sampling, not training variability.
- **Validation set:** thresholds and temperatures were fitted on a small validation set (234 images, single-crop predictions). Test predictions average ten crops.
- **Pretraining overlap:** Ark+'s supervised pretraining used the official CheXpert training list, and RAD-DINO lists CheXpert among its self-supervised pretraining data. Both had seen images of the test patients, so their absolute AUCs may be optimistic.
- **Learning rate:** constant after epoch 1 (see above).
- **Scope:** one dataset, one label policy, no external validation.

## Acknowledgment

This is the course version of a study accepted as a poster at **SPIE Medical Imaging 2027** (paper 14519-136); its use for this project was approved by the instructor. Pei Lin (Michael) Xie, co-author of the SPIE paper, ran the Ark+ fine-tuning.

## License

The code in this repository is released under the MIT License (see [`LICENSE`](LICENSE)). The training code, the CheXpert data and the pretrained models have their own terms; see [`NOTICE.md`](NOTICE.md).
