"""Build every table, figure and in-text number of the CMPE401 report from the study's result files.

    python repo/analysis/make_report_assets.py --results ../results --report report

(paths relative to "Self-Defined Project-Dec13/"). Nothing is trained or re-estimated here: every value is read from a
result file (engine.py results/epoch tables, bootstrap outputs, validation-fit outputs) or, where stated, computed
directly from the saved per-image test predictions. Outputs:
    <report>/tables/*.tex     LaTeX tables (booktabs)
    <report>/figures/*.pdf    figures (IEEE single-column width)
    <report>/numbers.tex      \\newcommand macros for every number quoted in the text
    <report>/numbers_sources.csv   macro -> value -> source file
"""
import argparse, csv, json, os, re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import f1_score

MODELS = [  # key, display name, short name, colour (same palette as the study's paper figures)
    ("arkplus", "Ark+", "Ark+", "#2a78d6"),
    ("swinl", "Swin-L (no pretraining)", "Swin-L (scratch)", "#eb6834"),
    ("swinv2b", "Swin V2-B", "Swin V2-B", "#1baf7a"),
    ("densenet121", "DenseNet-121", "DenseNet-121", "#eda100"),
    ("raddino", "RAD-DINO", "RAD-DINO", "#e87ba4"),
    ("convnextv2", "ConvNeXt V2-B", "ConvNeXt V2-B", "#008300"),
]
GAP_NAME = {"Ark+": "Ark+", "SwinL (control)": "Swin-L (no pretraining)", "SwinB (V2)": "Swin V2-B",
            "DenseNet-121": "DenseNet-121", "RadDino": "RAD-DINO", "ConvNeXtV2": "ConvNeXt V2-B"}
CLASSES = ["Atelectasis", "Cardiomegaly", "Consolidation", "Edema", "Pleural Effusion"]
SEEDS = [13, 42]
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#898781", "#e1e0d9"
plt.rcParams.update({"font.size": 7.5, "axes.labelsize": 7.5, "axes.titlesize": 7.5, "legend.fontsize": 6.8,
                     "xtick.labelsize": 6.8, "ytick.labelsize": 6.8, "axes.edgecolor": MUTED, "text.color": INK,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "pdf.fonttype": 42,
                     "font.family": "serif"})
COL_W = 3.45  # IEEE column width, inches

NUM, SRC = {}, {}


def num(name, value, source):
    assert re.fullmatch(r"[A-Za-z]+", name), name
    NUM[name], SRC[name] = value, source


def f3(x):  # round half up on the stored decimal value, as the study's paper_outputs.py does
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal(str(float(x))).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))


def rng(vals, fmt=f3):
    lo, hi = fmt(min(vals)), fmt(max(vals))
    return lo if lo == hi else f"{lo}--{hi}"


def style(ax, grid="y"):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis=grid, color=GRID, lw=0.5)
    ax.set_axisbelow(True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--report", required=True)
    ap.add_argument("--spie-code", default=None, help="SPIE code folder (for the split sizes)")
    ap.add_argument("--train-csv", default=None, help="CheXpert-small train.csv (for the split sizes)")
    ap.add_argument("--save-derived", default=None, help="path to write derived_values.json (full run only)")
    a = ap.parse_args()
    R, OUT = a.results, a.report
    os.makedirs(f"{OUT}/tables", exist_ok=True)
    os.makedirs(f"{OUT}/figures", exist_ok=True)
    P = f"{R}/paper"

    seed_h = pd.read_csv(f"{P}/metrics_per_seed_headline.csv")
    auc_ci = pd.read_csv(f"{P}/uncertainty/auc_ci_headline.csv")
    auc_ci = auc_ci[auc_ci["class"] == "macro"]
    diffs = pd.read_csv(f"{P}/uncertainty/auc_diff_ci_headline.csv")
    ops = pd.read_csv(f"{P}/operating_points/operating_points_headline.csv")
    cal = pd.read_csv(f"{P}/operating_points/calibration_headline.csv")
    cw = pd.read_csv(f"{P}/class_weighted/cw_vs_plain_auc_diff_ci.csv")
    gap_pl = pd.read_csv(f"{R}/gap1/gap1_all_models.csv")
    gap_cw = pd.read_csv(f"{R}/gap1_cw/gap1_cw_all_models.csv")
    for g in (gap_pl, gap_cw):
        g["model"] = g["model"].map(GAP_NAME)

    # ---------------- Table: headline results ----------------
    rows = []
    for key, name, short, _ in MODELS:
        s = seed_h[seed_h["model"] == name].set_index("seed")
        c = auc_ci[auc_ci["model"] == name].set_index("seed")
        k = cal[cal["model"] == name]
        assert len(s) == 2 and len(c) == 2 and len(k) == 2, name
        for sd in SEEDS:  # bootstrap point estimate must equal the engine's logged AUC
            assert abs(c.loc[sd, "AUC"] - s.loc[sd, "AUC"]) < 6e-4, (name, sd)
        aucs = " & ".join(f"{c.loc[sd, 'AUC']:.3f} ({c.loc[sd, 'CI95_low']:.3f}--{c.loc[sd, 'CI95_high']:.3f})" for sd in SEEDS)
        ep = "/".join(str(int(s.loc[sd, "best_val_auc_epoch"])) for sd in SEEDS)
        rows.append(f"{short} & {aucs} & {rng(s['AP'])} & {ep} & {rng(s['ECE'])} & {rng(k['T'], lambda x: str(__import__('decimal').Decimal(str(float(x))).quantize(__import__('decimal').Decimal('0.01'), rounding='ROUND_HALF_UP')))} & {rng(k['ECE_after'])} \\\\")
    hdr = [r"\begin{table*}[t]", r"\centering",
           r"\caption{Held-out test results, headline runs (seeds 13 and 42). AUC is the macro mean over the five "
           r"competition findings, with a patient-level bootstrap 95\% confidence interval (2{,}000 resamples of the "
           r"9{,}681 test patients). AP, ECE and $T$ are min--max over the two seeds. Best epoch: the epoch (of 30) with "
           r"the highest validation macro-AUC, i.e.\ the checkpoint that was tested. $T$: temperature fitted on the "
           r"validation set; ECE after: test ECE after temperature scaling.}",
           r"\label{tab:headline}", r"\small", r"\begin{tabular}{@{}lccccccc@{}}", r"\toprule",
           r" & \multicolumn{2}{c}{Test macro-AUC (95\% CI)} & & Best epoch & \multicolumn{3}{c}{Calibration} \\",
           r"\cmidrule(lr){2-3}\cmidrule(lr){6-8}",
           r"Model & Seed 13 & Seed 42 & AP & (seed 13/42) & ECE & $T$ & ECE after \\", r"\midrule"]
    open(f"{OUT}/tables/headline.tex", "w").write("\n".join(hdr + rows + [r"\bottomrule", r"\end{tabular}", r"\end{table*}", ""]))

    # headline numbers for the text
    num("nTestImages", "33{,}055", f"{P}/uncertainty/method.json")
    num("nTestPatients", "9{,}681", f"{P}/uncertainty/method.json")
    num("aucRangeAll", rng(seed_h["AUC"]), f"{P}/metrics_per_seed_headline.csv")
    d = diffs[(diffs["model_A"] == "Ark+") & (diffs["model_B"] == "Swin-L (no pretraining)")]
    dm = d[d["seeds"] == "seed-mean"].iloc[0]
    four = d[d["seeds"] != "seed-mean"]
    assert len(four) == 4 and four["CI_excludes_0"].all() and (four["diff_A_minus_B"] > 0).all()
    num("arkSwinDiff", f"+{dm['diff_A_minus_B']:.3f}", f"{P}/uncertainty/auc_diff_ci_headline.csv")
    num("arkSwinCI", f"+{dm['CI95_low']:.3f} to +{dm['CI95_high']:.3f}", f"{P}/uncertainty/auc_diff_ci_headline.csv")
    num("arkSwinPairs", f"+{four['diff_A_minus_B'].min():.3f} to +{four['diff_A_minus_B'].max():.3f}", f"{P}/uncertainty/auc_diff_ci_headline.csv")
    holds = {}
    for _, r in diffs[diffs["seeds"] == "seed-mean"].iterrows():
        f4 = diffs[(diffs["model_A"] == r["model_A"]) & (diffs["model_B"] == r["model_B"]) & (diffs["seeds"] != "seed-mean")]
        holds[(r["model_A"], r["model_B"])] = bool(f4["CI_excludes_0"].all() and (f4["diff_A_minus_B"] > 0).nunique() == 1)
    num("nPairsHold", str(sum(holds.values())), f"{P}/uncertainty/auc_diff_ci_headline.csv")
    num("nPairs", str(len(holds)), f"{P}/uncertainty/auc_diff_ci_headline.csv")
    rd = [(A, B) for (A, B), h in holds.items() if "RAD-DINO" in (A, B)]
    assert all(holds[p] for p in rd), "RAD-DINO difference not holding for every pair"
    s_ark = seed_h[seed_h["model"] == "Ark+"]; s_sw = seed_h[seed_h["model"] == "Swin-L (no pretraining)"]
    num("arkBestEpochs", "/".join(str(int(x)) for x in s_ark.sort_values("seed")["best_val_auc_epoch"]), f"{P}/metrics_per_seed_headline.csv")
    num("swinBestEpochs", "/".join(str(int(x)) for x in s_sw.sort_values("seed")["best_val_auc_epoch"]), f"{P}/metrics_per_seed_headline.csv")
    pre = seed_h[~seed_h["model"].isin(["Swin-L (no pretraining)"])]
    num("pretrainedBestEpochMax", str(int(pre["best_val_auc_epoch"].max())), f"{P}/metrics_per_seed_headline.csv")
    num("pretrainedBestEpochMin", str(int(pre["best_val_auc_epoch"].min())), f"{P}/metrics_per_seed_headline.csv")
    num("eceRawRange", rng(cal["ECE_before"]), f"{P}/operating_points/calibration_headline.csv")
    num("eceAfterRange", rng(cal["ECE_after"]), f"{P}/operating_points/calibration_headline.csv")
    num("tempRange", rng(cal["T"], lambda x: str(__import__('decimal').Decimal(str(float(x))).quantize(__import__('decimal').Decimal('0.01'), rounding='ROUND_HALF_UP'))), f"{P}/operating_points/calibration_headline.csv")
    assert (cal["ECE_after"] > cal["ECE_before"]).all()

    # effective learning rate implied by engine.py's lr_scheduler.step(val_loss) under timm 0.5.4:
    # lr = warmup_lr_init + val_loss * (lr - warmup_lr_init) / warmup_epochs = 1e-6 + 4.9e-5 * previous epoch's val loss
    lrs = []
    for key, name, _, _ in MODELS:
        for i in range(2):
            t = pd.read_csv(f"{R}/{key}/_protocol1_{key}_headline/_protocol1_{key}_headline_run_{i}_epoch_table.csv")
            assert len(t) == 30, (key, i, len(t))
            lrs += list(1e-6 + 4.9e-5 * t["val_loss"].iloc[:-1])
    num("lrEffLow", f"{min(lrs) * 1e5:.1f}", "epoch tables (val_loss) + timm 0.5.4 warmup formula")
    num("lrEffHigh", f"{max(lrs) * 1e5:.1f}", "epoch tables (val_loss) + timm 0.5.4 warmup formula")

    # ---------------- Table: operating points ----------------
    pol = {"0.5 default": "0.5", "Youden's J (val-tuned)": "Youden (val)"}
    rows = []
    for _, name, short, _ in MODELS:
        cells = []
        for p in pol:
            o = ops[(ops["model"] == name) & (ops["policy"] == p)]
            assert len(o) == 2
            cells += [rng(o["sensitivity"]), rng(o["specificity"]), rng(o["PPV"])]
        rows.append(f"{short} & " + " & ".join(cells) + r" \\")
    open(f"{OUT}/tables/operating_points.tex", "w").write("\n".join([
        r"\begin{table*}[t]", r"\centering",
        r"\caption{What a threshold choice costs. Held-out test sensitivity, specificity and positive predictive value "
        r"(PPV), macro mean over the five findings, min--max over the two headline seeds. Per-class Youden thresholds "
        r"were fitted on the validation set only and applied once to the test set. False-positive rate = "
        r"1 $-$ specificity.}",
        r"\label{tab:ops}", r"\small", r"\begin{tabular}{@{}lcccccc@{}}", r"\toprule",
        r" & \multicolumn{3}{c}{Fixed threshold 0.5} & \multicolumn{3}{c}{Youden's $J$, fitted on validation} \\",
        r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}",
        r"Model & Sensitivity & Specificity & PPV & Sensitivity & Specificity & PPV \\", r"\midrule"] + rows + [
        r"\bottomrule", r"\end{tabular}", r"\end{table*}", ""]))
    o5, oy = ops[ops["policy"] == "0.5 default"], ops[ops["policy"] == "Youden's J (val-tuned)"]
    num("sensHalfRange", rng(o5["sensitivity"]), f"{P}/operating_points/operating_points_headline.csv")
    num("specHalfRange", rng(o5["specificity"]), f"{P}/operating_points/operating_points_headline.csv")
    num("accHalfRange", rng(o5["accuracy"]), f"{P}/operating_points/operating_points_headline.csv")
    num("sensYoudenRange", rng(oy["sensitivity"]), f"{P}/operating_points/operating_points_headline.csv")
    num("specYoudenRange", rng(oy["specificity"]), f"{P}/operating_points/operating_points_headline.csv")
    num("ppvYoudenRange", rng(oy["PPV"]), f"{P}/operating_points/operating_points_headline.csv")
    num("ppvHalfRange", rng(o5["PPV"]), f"{P}/operating_points/operating_points_headline.csv")
    num("accYoudenRange", rng(oy["accuracy"]), f"{P}/operating_points/operating_points_headline.csv")

    # ---------------- class-weighted vs plain (screening, seed 13) ----------------
    def engine_ece(key, tier):
        line = [l for l in open(f"{R}/{key}/_protocol1_{key}_{tier}_results.txt") if "Mean / STD over All trials" in l][0]
        return float(re.search(r"aECE = ([0-9.]+)", line).group(1))

    derived_path = f"{R}/derived/derived_values.json"
    derived = json.load(open(derived_path)) if os.path.exists(derived_path) else {}

    def f1_half(key, tier):  # F1 at the fixed 0.5 threshold, from the saved test predictions (same rule as gap1: p > t)
        d = f"{R}/{key}/_protocol1_{key}_{tier}"
        if not os.path.exists(f"{d}/gt.csv"):  # public repo: CheXpert labels/predictions are not distributed
            return derived["f1_at_0.5"][f"{key}/{tier}"]
        g = pd.read_csv(f"{d}/gt.csv").to_numpy(); p = pd.read_csv(f"{d}/_protocol1_{key}_{tier}_run_0.csv").to_numpy()
        v = float(np.mean([f1_score(g[:, i], (p[:, i] > 0.5).astype(int)) for i in range(5)]))
        derived.setdefault("f1_at_0.5", {})[f"{key}/{tier}"] = v
        return v

    rows, cwrows = [], []
    for key, name, short, _ in MODELS:
        m = cw[(cw["model"] == name) & (cw["class"] == "macro")].iloc[0]
        e_pl, e_cw = engine_ece(key, "screening"), engine_ece(key, "cw_screening")
        f_pl, f_cw = f1_half(key, "screening"), f1_half(key, "cw_screening")
        gp = gap_pl[(gap_pl["model"] == name) & (gap_pl["tier"] == "screening")]
        gc = gap_cw[gap_cw["model"] == name]
        for g, f in ((gp, f_pl), (gc, f_cw)):  # cross-check against the validation-fit notebook's own 0.5 numbers
            if len(g):
                assert abs(g[g["policy"] == "0.5 default"]["F1"].iloc[0] - f) < 6e-5, (name, f)
        if len(gp) and len(gc):
            yp = gp[gp["policy"] == "Youden's J (val-tuned)"]["F1"].iloc[0]; yc = gc[gc["policy"] == "Youden's J (val-tuned)"]["F1"].iloc[0]
            ycell = f"{yp:.3f} $\\to$ {yc:.3f}"
        else:
            yp = yc = None; ycell = "--"
        cwrows.append(dict(name=name, short=short, auc_pl=m["AUC_plain"], auc_cw=m["AUC_class_weighted"], d=m["diff_cw_minus_plain"],
                           lo=m["CI95_low"], hi=m["CI95_high"], e_pl=e_pl, e_cw=e_cw, f_pl=f_pl, f_cw=f_cw, yp=yp, yc=yc))
        rows.append(f"{short} & {m['AUC_plain']:.3f} $\\to$ {m['AUC_class_weighted']:.3f} & ${m['diff_cw_minus_plain']:+.3f}$ "
                    f"(${m['CI95_low']:+.3f}$, ${m['CI95_high']:+.3f}$) & {e_pl:.3f} $\\to$ {e_cw:.3f} & {f_pl:.3f} $\\to$ {f_cw:.3f} & {ycell} \\\\")
    open(f"{OUT}/tables/class_weighted.tex", "w").write("\n".join([
        r"\begin{table*}[t]", r"\centering",
        r"\caption{Class-weighted BCE vs.\ plain BCE (screening runs: 20\% training subset, seed 13; same held-out test set). "
        r"$\Delta$AUC: class-weighted minus plain, paired patient-level bootstrap 95\% CI (test-set uncertainty only; one "
        r"training run per arm). F1 is the macro mean over the five findings, at the fixed 0.5 threshold and at the "
        r"Youden threshold fitted on validation (not available for Ark+, whose screening checkpoints were not re-run on "
        r"the validation set).}",
        r"\label{tab:cw}", r"\small", r"\begin{tabular}{@{}lccccc@{}}", r"\toprule",
        r"Model & AUC plain $\to$ weighted & $\Delta$AUC (95\% CI) & ECE plain $\to$ weighted & F1 @0.5 & F1 @Youden (val) \\",
        r"\midrule"] + rows + [r"\bottomrule", r"\end{tabular}", r"\end{table*}", ""]))
    cwd = pd.DataFrame(cwrows)
    assert (cwd["hi"] < 0).all()
    _dp = cwd[cwd["name"] != "Swin-L (no pretraining)"]["d"]
    num("cwDeltaPretrained", f"${_dp.min():+.3f}$ to ${_dp.max():+.3f}$", f"{P}/class_weighted/cw_vs_plain_auc_diff_ci.csv")
    num("cwDeltaSwin", f"${cwd[cwd['name'] == 'Swin-L (no pretraining)']['d'].iloc[0]:+.3f}$", f"{P}/class_weighted/cw_vs_plain_auc_diff_ci.csv")
    num("cwEcePlain", rng(cwd["e_pl"]), "results/<model>/_protocol1_<model>_screening_results.txt")
    num("cwEceWeighted", rng(cwd["e_cw"]), "results/<model>/_protocol1_<model>_cw_screening_results.txt")
    num("cwFHalfPlain", rng(cwd["f_pl"]), "test predictions (screening runs)")
    num("cwFHalfWeighted", rng(cwd["f_cw"]), "test predictions (cw screening runs)")
    yy = cwd.dropna(subset=["yp"])
    num("cwFYoudenPlain", rng(yy["yp"]), f"{R}/gap1/gap1_all_models.csv")
    num("cwFYoudenWeighted", rng(yy["yc"]), f"{R}/gap1_cw/gap1_cw_all_models.csv")

    # ---------------- Figure 1: Ark+ vs Swin-L validation AUC per epoch ----------------
    fig, ax = plt.subplots(figsize=(COL_W, 2.15))
    for key, name, short, col in MODELS[:2]:
        for i, (sd, ls) in enumerate(zip(SEEDS, ["-", "--"])):
            t = pd.read_csv(f"{R}/{key}/_protocol1_{key}_headline/_protocol1_{key}_headline_run_{i}_epoch_table.csv")
            ax.plot(t["Epoch"], t["AUC"], color=col, lw=1.2, ls=ls, label=f"{short}, seed {sd}")
            b = t.loc[t["AUC"].idxmax()]
            ax.plot([b["Epoch"]], [b["AUC"]], "o", color=col, ms=4.5, mec="white", mew=0.8, zorder=5)
    ax.set_xlabel("Epoch"); ax.set_ylabel("Validation macro-AUC"); ax.set_xlim(0.5, 30.5); ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
    style(ax); ax.legend(ncol=2, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), columnspacing=1.2, handlelength=2.2)
    fig.tight_layout(pad=0.4); fig.savefig(f"{OUT}/figures/fig_pair_val_auc.pdf"); plt.close(fig)

    # ---------------- Figure 2: best epoch per model ----------------
    fig, ax = plt.subplots(figsize=(COL_W, 1.75))
    for yi, (key, name, short, col) in enumerate(MODELS):
        s = seed_h[seed_h["model"] == name].set_index("seed")
        e = [s.loc[sd, "best_val_auc_epoch"] for sd in SEEDS]
        y = len(MODELS) - 1 - yi
        ax.plot(e, [y + 0.13, y - 0.13], color=col, lw=1.4, alpha=0.5)
        ax.plot([e[0]], [y + 0.13], "o", color=col, ms=4.6, zorder=4)
        ax.plot([e[1]], [y - 0.13], "o", color=col, mfc="white", mew=1.2, ms=4.6, zorder=5)
    ax.set_yticks(range(len(MODELS))); ax.set_yticklabels([m[2] for m in MODELS][::-1])
    ax.set_xlim(0, 31); ax.set_xticks([1, 5, 10, 15, 20, 25, 30]); ax.set_xlabel("Epoch of best validation AUC (of 30)")
    style(ax, "x")
    h = [plt.Line2D([], [], ls="", marker="o", color=INK2, ms=5, label="Seed 13"),
         plt.Line2D([], [], ls="", marker="o", color=INK2, mfc="white", mew=1.3, ms=5, label="Seed 42")]
    ax.legend(handles=h, frameon=False, loc="lower right")
    fig.tight_layout(pad=0.3); fig.savefig(f"{OUT}/figures/fig_best_epochs.pdf"); plt.close(fig)

    # ---------------- Figure 3: sensitivity and specificity, 0.5 vs Youden ----------------
    fig, axes = plt.subplots(1, 2, figsize=(COL_W, 1.9), sharey=True)
    for ax, metric, lab in zip(axes, ["sensitivity", "specificity"], ["Sensitivity", "Specificity"]):
        for yi, (key, name, short, col) in enumerate(MODELS):
            y = len(MODELS) - 1 - yi
            v5 = ops[(ops["model"] == name) & (ops["policy"] == "0.5 default")][metric]
            vy = ops[(ops["model"] == name) & (ops["policy"] == "Youden's J (val-tuned)")][metric]
            ax.annotate("", xy=(vy.mean(), y), xytext=(v5.mean(), y),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=1.0, alpha=0.7, mutation_scale=7))
            ax.plot(v5, [y] * len(v5), "o", mfc="white", mec=col, ms=3.8, mew=1.0, zorder=4)
            ax.plot(vy, [y] * len(vy), "o", color=col, ms=3.8, zorder=5)
        ax.set_xlim(0, 1); ax.set_xlabel(lab); style(ax, "x")
    axes[0].set_yticks(range(len(MODELS))); axes[0].set_yticklabels([m[2] for m in MODELS][::-1])
    h = [plt.Line2D([], [], ls="", marker="o", mfc="white", mec=INK2, ms=4, label="Threshold 0.5"),
         plt.Line2D([], [], ls="", marker="o", color=INK2, ms=4, label="Youden (fitted on validation)")]
    fig.legend(handles=h, frameon=False, loc="lower center", ncol=2, bbox_to_anchor=(0.55, -0.01))
    fig.tight_layout(pad=0.3, rect=(0, 0.07, 1, 1)); fig.savefig(f"{OUT}/figures/fig_operating_points.pdf"); plt.close(fig)

    # ---------------- Figure 4: class weighting, delta AUC and ECE ----------------
    fig, axes = plt.subplots(1, 2, figsize=(COL_W, 1.85), sharey=True, gridspec_kw={"width_ratios": [1.15, 1]})
    for yi, r in cwd.iterrows():
        col = MODELS[yi][3]; y = len(MODELS) - 1 - yi
        axes[0].errorbar([r["d"]], [y], xerr=[[r["d"] - r["lo"]], [r["hi"] - r["d"]]], fmt="o", color=col, ms=4, capsize=2, lw=1)
        axes[1].annotate("", xy=(r["e_cw"], y), xytext=(r["e_pl"], y), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.0, alpha=0.7, mutation_scale=7))
        axes[1].plot([r["e_pl"]], [y], "o", mfc="white", mec=col, ms=3.8, mew=1.0)
        axes[1].plot([r["e_cw"]], [y], "o", color=col, ms=3.8)
    axes[0].axvline(0, color=MUTED, lw=0.8); axes[0].set_title(r"(a) $\Delta$AUC", loc="left"); axes[0].set_xticks([-0.06, -0.03, 0]); axes[0].set_xticklabels(["$-$0.06", "$-$0.03", "0"]); axes[0].set_xlim(-0.08, 0.005)
    axes[1].set_title(r"(b) Test ECE", loc="left"); axes[1].set_xlim(0, 0.28); axes[1].set_xticks([0, 0.1, 0.2])
    axes[0].set_yticks(range(len(MODELS))); axes[0].set_yticklabels([m[2] for m in MODELS][::-1])
    for ax in axes:
        style(ax, "x")
    fig.tight_layout(pad=0.3); fig.savefig(f"{OUT}/figures/fig_class_weighted.pdf"); plt.close(fig)

    # ---------------- dataset split sizes (the protocol's own split code) and class weights ----------------
    if a.spie_code and a.train_csv:
        import sys
        sys.path.insert(0, os.path.join(a.spie_code, "analysis"))
        from uncertainty import protocol_split_code
        ns = protocol_split_code()
        sp = ns["build_protocol_splits"](a.train_csv, CLASSES)
        df = pd.read_csv(a.train_csv)
        pid = df["Path"].apply(ns["_protocol_extract_patient_id"])
        src = "build_protocol_splits() in the training code's dataloader.py, applied to CheXpert-small train.csv"
        for nm, k in [("Pool", "train_pool"), ("Test", "held_out_test"), ("Sub", "ablation_subset")]:
            num(f"split{nm}Images", f"{int(pid.isin(sp[k]).sum()):,}".replace(",", "{,}"), src)
            num(f"split{nm}Patients", f"{len(sp[k]):,}".replace(",", "{,}"), src)
        num("splitAllImages", f"{len(df):,}".replace(",", "{,}"), src)
        num("splitAllPatients", f"{pid.nunique():,}".replace(",", "{,}"), src)
        assert NUM["splitTestImages"] == NUM["nTestImages"] and NUM["splitTestPatients"] == NUM["nTestPatients"]
        derived["split_sizes"] = {k: NUM[k] for k in NUM if k.startswith("split")}
    else:  # public repo: sizes saved from the full run (CheXpert train.csv is not distributed)
        for k, v in derived["split_sizes"].items():
            num(k, v, "results/derived/derived_values.json (computed by build_protocol_splits on CheXpert train.csv)")
    pw = json.load(open(f"{R}/swinl/_protocol1_swinl_cw_screening_pos_weight.json"))
    for key, *_ in MODELS[2:]:
        assert json.load(open(f"{R}/{key}/_protocol1_{key}_cw_screening_pos_weight.json"))["pos_weight"] == pw["pos_weight"], key
    w = dict(zip(pw["classes"], pw["pos_weight"]))
    num("pwMin", f"{min(pw['pos_weight']):.2f}", f"{R}/swinl/_protocol1_swinl_cw_screening_pos_weight.json")
    num("pwMax", f"{max(pw['pos_weight']):.1f}", f"{R}/swinl/_protocol1_swinl_cw_screening_pos_weight.json")
    for c, nm in zip(CLASSES, ["Atel", "Card", "Cons", "Edem", "Effu"]):
        num(f"pw{nm}", f"{w[c]:.2f}", f"{R}/swinl/_protocol1_swinl_cw_screening_pos_weight.json")

    # validation AUC after epoch 2, Ark+ vs the from-scratch control (epoch tables)
    for key, nm in [("arkplus", "arkEpTwo"), ("swinl", "swinEpTwo")]:
        v = [float(pd.read_csv(f"{R}/{key}/_protocol1_{key}_headline/_protocol1_{key}_headline_run_{i}_epoch_table.csv").set_index("Epoch").loc[2, "AUC"]) for i in range(2)]
        num(nm, rng(v), f"{R}/{key}/_protocol1_{key}_headline/*_epoch_table.csv (epoch 2)")

    # derived values that need CheXpert files, saved so the public repo can rebuild everything without them
    if a.save_derived:
        os.makedirs(os.path.dirname(os.path.abspath(a.save_derived)), exist_ok=True)
        json.dump(derived, open(a.save_derived, "w"), indent=1, sort_keys=True)

    # ---------------- numbers ----------------
    with open(f"{OUT}/numbers.tex", "w") as f:
        f.write("% Generated by repo/analysis/make_report_assets.py -- do not edit by hand.\n")
        for k, v in NUM.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    with open(f"{OUT}/numbers_sources.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["macro", "value", "source"])
        for k, v in NUM.items():
            w.writerow([k, v, SRC[k]])
    print(f"{len(NUM)} numbers, 3 tables, 4 figures written to {OUT}")
    for k, v in NUM.items():
        print(f"  \\{k} = {v}")


if __name__ == "__main__":
    main()
