"""Compare resting systolic blood pressure by disease evidence in the HW05 data."""

import argparse
from pathlib import Path
import platform

import matplotlib
import numpy as np
import pandas as pd
import scipy
from scipy import stats
import statsmodels
import statsmodels.formula.api as smf

matplotlib.use("Agg")
import matplotlib.pyplot as plt


GROUP_LABELS = {0: "无疾病证据", 1: "有疾病证据"}
DATA_PATH = (
    Path(__file__).resolve().parents[3]
    / "assignments/hw05/resources/data/heart-disease-hypothesis.csv"
)


def save_diagnostics(groups, adjusted, destination):
    figure, (distribution, residuals) = plt.subplots(
        1, 2, figsize=(10.8, 4.2), layout="constrained"
    )
    maximum = max(group.max() for group in groups.values())
    minimum = min(group.min() for group in groups.values())
    edges = np.arange(10 * np.floor(minimum / 10), 10 * np.ceil(maximum / 10) + 1, 10)
    for label, style, values in (
        ("No disease evidence", {"color": "#17637b", "linestyle": "--"}, groups[0]),
        ("Disease evidence", {"color": "#a34b26", "linestyle": "-"}, groups[1]),
    ):
        distribution.hist(
            values, bins=edges, density=True, histtype="step",
            linewidth=1.8, label=f"{label} (n={len(values)})", **style,
        )
    distribution.set(
        title="A. Blood pressure by disease group",
        xlabel="Resting systolic blood pressure (mmHg)", ylabel="Density (1/mmHg)",
    )
    distribution.legend(frameon=False, fontsize=9)

    residuals.scatter(
        adjusted.fittedvalues, adjusted.resid, color="#17637b",
        alpha=0.36, s=13, linewidths=0, rasterized=True,
    )
    residuals.axhline(0, color="#4a5458", linewidth=1, linestyle="--")
    residuals.set(
        title="B. Adjusted model residuals",
        xlabel="Fitted blood pressure (mmHg)", ylabel="Residual (mmHg)",
    )
    for axis in (distribution, residuals):
        axis.spines[["top", "right"]].set_visible(False)
    figure.savefig(destination, dpi=170, facecolor="white")
    plt.close(figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    output_dir = parser.parse_args().output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "analysis-report.md"
    figure_path = output_dir / "diagnostics.png"
    if report_path.exists() or figure_path.exists():
        parser.error("Choose an output directory without existing HW05 analysis results.")

    source = pd.read_csv(DATA_PATH)
    blank = source["trestbps"].isna()
    nonpositive = source["trestbps"].le(0)
    audit = source.assign(blank_bp=blank, nonpositive_bp=nonpositive, usable_bp=~(blank | nonpositive))
    usable = audit.loc[audit["usable_bp"] & audit["disease"].isin([0, 1])]
    groups = {
        code: usable.loc[usable["disease"].eq(code), "trestbps"]
        for code in GROUP_LABELS
    }

    welch = stats.ttest_ind(groups[1], groups[0], equal_var=False, alternative="two-sided")
    difference = groups[1].mean() - groups[0].mean()
    interval = welch.confidence_interval(confidence_level=0.95)
    model_formula = "trestbps ~ disease + age + C(sex) + C(site)"
    adjusted = smf.ols(model_formula, data=usable, missing="raise").fit(cov_type="HC3", use_t=True)
    adjusted_low, adjusted_high = adjusted.conf_int().loc["disease"]
    most_incomplete_site = audit.groupby("site")["usable_bp"].mean().idxmin()
    other_sites = usable.loc[usable["site"].ne(most_incomplete_site)]
    adjusted_other_sites = smf.ols(model_formula, data=other_sites, missing="raise").fit(
        cov_type="HC3", use_t=True
    )
    other_low, other_high = adjusted_other_sites.conf_int().loc["disease"]

    lines = [
        "# 静息收缩压与心脏病证据的课堂数据分析",
        "",
        f"有疾病证据组减无疾病证据组的粗均值差为 **{difference:+.2f} mmHg**"
        f"（95% CI [{interval.low:+.2f}, {interval.high:+.2f}]，双侧 p = {welch.pvalue:.4g}）。"
        f"调整年龄、性别和来源中心后，组间均值差为 **{adjusted.params['disease']:+.2f} mmHg**"
        f"（95% CI [{adjusted_low:+.2f}, {adjusted_high:+.2f}]）。",
        "",
        "## 数据纳入与缺失",
        "",
        f"课堂 CSV 含 {len(source)} 条记录与 {source['record_id'].nunique()} 个不同的受试者 ID。"
        f"静息收缩压有 {blank.sum()} 个空值、{nonpositive.sum()} 个非正值，"
        f"两类均排除后纳入 {len(usable)} 人。"
        "年龄、性别与中心用于调整模型，模型纳入人数见下表。",
        "",
        "| 来源中心 | 疾病证据 | 总人数 | 空值 | 非正值 | 有效人数 | 血压不可用率 |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for (site, code), rows in audit.groupby(["site", "disease"], sort=True):
        invalid_count = len(rows) - rows["usable_bp"].sum()
        lines.append(
            f"| {site} | {GROUP_LABELS[code]} | {len(rows)} | {rows['blank_bp'].sum()} "
            f"| {rows['nonpositive_bp'].sum()} | {rows['usable_bp'].sum()} "
            f"| {invalid_count / len(rows):.1%} |"
        )

    lines.extend([
        "",
        "## 组间描述统计",
        "",
        "| 疾病证据 | 原始 n | 有效 n | 不可用率 | 均值（SD） | 中位数［Q1，Q3］ | 最小–最大 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for code, label in GROUP_LABELS.items():
        values = groups[code]
        total = source["disease"].eq(code).sum()
        q1, q3 = values.quantile([0.25, 0.75])
        lines.append(
            f"| {label} | {total} | {len(values)} | {(total - len(values)) / total:.1%} "
            f"| {values.mean():.2f}（{values.std(ddof=1):.2f}） "
            f"| {values.median():.1f}［{q1:.1f}，{q3:.1f}］ "
            f"| {values.min():.0f}–{values.max():.0f} |"
        )

    lines.extend([
        "",
        "血压、SD 和四分位数的单位为 mmHg。两组样本互不配对。",
        "",
        "## 主要检验与调整分析",
        "",
        "| 分析 | 有效 n | 均值差（mmHg） | 95% CI（mmHg） | t | 自由度 | 双侧 p |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        f"| Welch 独立样本 t 检验 | {len(usable)} | {difference:+.2f} "
        f"| [{interval.low:+.2f}, {interval.high:+.2f}] | {welch.statistic:.3f} "
        f"| {welch.df:.2f} | {welch.pvalue:.4g} |",
        f"| 调整模型（年龄、性别、中心，HC3） | {int(adjusted.nobs)} "
        f"| {adjusted.params['disease']:+.2f} | [{adjusted_low:+.2f}, {adjusted_high:+.2f}] "
        f"| {adjusted.tvalues['disease']:.3f} | {adjusted.df_resid:.0f} "
        f"| {adjusted.pvalues['disease']:.4g} |",
        "",
        "差值方向为有疾病证据组减无疾病证据组。主要检验按双侧 α = 0.05 判断。"
        "调整模型以 trestbps 为结局，年龄为连续协变量，性别和中心为分类协变量，"
        "其 p 值和区间仅用于描述调整后关联。两个模型均使用有效血压记录。",
        "",
        f"以血压不可用比例最高的 {most_incomplete_site} 为中心敏感性分析对象。"
        f"去掉该中心并重拟合同一调整模型后，剩余 {int(adjusted_other_sites.nobs)} 人，"
        f"估计均值差为 {adjusted_other_sites.params['disease']:+.2f} mmHg"
        f"（95% CI [{other_low:+.2f}, {other_high:+.2f}]）。"
        "该比较用于观察估计对中心构成的敏感程度。",
        "",
        "## 分布与模型诊断",
        "",
        "![两组静息收缩压密度直方图和调整模型残差对拟合值散点图](diagnostics.png)",
        "",
        "图 A 以相同的 10 mmHg 组距比较两组分布，各组分别标准化为密度。"
        "图 B 显示调整模型残差，虚线表示残差为零。来源为 HW05 四中心课堂数据。",
        "",
        "## 复现",
        "",
        "输入为课程目录中的 assignments/hw05/resources/data/heart-disease-hypothesis.csv。"
        "运行方法见个人目录的 README.md。",
        "",
        f"运行环境为 Python {platform.python_version()}、pandas {pd.__version__}、"
        f"NumPy {np.__version__}、SciPy {scipy.__version__}、"
        f"statsmodels {statsmodels.__version__}、Matplotlib {matplotlib.__version__}。",
        "",
    ])
    save_diagnostics(groups, adjusted, figure_path)
    report_path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
