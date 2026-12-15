"""
MCM Problem C (Data Insights) 通用建模与分析模板
包含：
1. 科研级绘图全局配置（矢量 PDF 输出 + 统一配色）
2. 基础 EDA 与缺失值/异常值检查
3. LightGBM + K 折交叉验证（含 Baseline 对比）
4. SHAP 可解释性分析绘图
5. 噪声扰动灵敏度分析（Sensitivity Analysis）
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import KFold
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import lightgbm as lgb
import shap


# ==========================================
# 1. 科研级绘图全局配置
# ==========================================
def setup_plot_style() -> None:
    """设置接近顶刊风格的 Matplotlib/Seaborn 全局样式。"""
    sns.set_theme(style="whitegrid", context="paper", font_scale=1.2)
    plt.rcParams.update({
        "font.sans-serif": ["DejaVu Sans", "Arial"],
        "axes.unicode_minus": False,
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.8,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "legend.frameon": True,
        "legend.framealpha": 0.9,
    })


# ==========================================
# 2. 快速 EDA 检查
# ==========================================
def quick_eda(df: pd.DataFrame) -> pd.DataFrame:
    """输出字段类型、缺失率、唯一值数量及基础统计量。"""
    summary = pd.DataFrame({
        "dtype": df.dtypes,
        "missing_count": df.isna().sum(),
        "missing_ratio(%)": (df.isna().mean() * 100).round(2),
        "n_unique": df.nunique(),
    })
    print("=== Dataset Shape ===", df.shape)
    print(summary)
    return summary


# ==========================================
# 3. Baseline vs LightGBM 交叉验证
# ==========================================
def evaluate_models_cv(
    X: pd.DataFrame,
    y: pd.Series,
    n_splits: int = 5,
    random_state: int = 42,
) -> tuple[pd.DataFrame, lgb.LGBMRegressor]:
    """对比 Ridge Baseline 与 LightGBM 的 K 折交叉验证表现，并返回末折模型用于示例分析。"""
    kf = KFold(n_splits=n_splits, shuffle=True, random_state=random_state)

    results = []
    last_lgb_model = None

    for fold, (train_idx, val_idx) in enumerate(kf.split(X, y), start=1):
        X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
        y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]

        # Baseline: Ridge（简单填充缺失值）
        baseline = Ridge(alpha=1.0)
        baseline.fit(X_train.fillna(X_train.median()), y_train)
        pred_base = baseline.predict(X_val.fillna(X_train.median()))

        # Main Model: LightGBM
        model = lgb.LGBMRegressor(
            n_estimators=500,
            learning_rate=0.05,
            num_leaves=31,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=random_state,
            verbose=-1,
        )
        model.fit(
            X_train,
            y_train,
            eval_set=[(X_val, y_val)],
            callbacks=[lgb.early_stopping(stopping_rounds=30, verbose=False)],
        )
        pred_lgb = model.predict(X_val)
        last_lgb_model = model

        for name, pred in [("Ridge_Baseline", pred_base), ("LightGBM", pred_lgb)]:
            results.append({
                "fold": fold,
                "model": name,
                "RMSE": float(np.sqrt(mean_squared_error(y_val, pred))),
                "MAE": float(mean_absolute_error(y_val, pred)),
                "R2": float(r2_score(y_val, pred)),
            })

    res_df = pd.DataFrame(results)
    print("\n=== Cross-Validation Summary ===")
    print(res_df.groupby("model")[["RMSE", "MAE", "R2"]].agg(["mean", "std"]).round(4))
    return res_df, last_lgb_model


# ==========================================
# 4. SHAP 可解释性绘图
# ==========================================
def plot_shap_summary(model: lgb.LGBMRegressor, X_sample: pd.DataFrame, out_path: Path) -> None:
    """生成 SHAP 蜂群图并导出为矢量 PDF。"""
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_sample)

    plt.figure(figsize=(8, 5))
    shap.summary_plot(shap_values, X_sample, show=False)
    plt.tight_layout()
    plt.savefig(out_path, format="pdf")
    plt.close()


# ==========================================
# 5. 特征噪声扰动灵敏度分析
# ==========================================
def sensitivity_noise_test(
    model: lgb.LGBMRegressor,
    X_val: pd.DataFrame,
    y_val: pd.Series,
    noise_levels: tuple[float, ...] = (0.0, 0.02, 0.05, 0.10, 0.15, 0.20),
    n_repeats: int = 20,
    out_path: Path | None = None,
) -> pd.DataFrame:
    """向数值特征注入不同比例高斯噪声，评估模型预测误差的稳定性。"""
    rng = np.random.default_rng(42)
    stds = X_val.std(numeric_only=True)
    num_cols = stds.index.tolist()

    records = []
    for level in noise_levels:
        rmses = []
        for _ in range(n_repeats):
            X_noisy = X_val.copy()
            if level > 0:
                for col in num_cols:
                    X_noisy[col] = X_noisy[col] + rng.normal(0, level * stds[col], size=len(X_noisy))
            pred = model.predict(X_noisy)
            rmses.append(float(np.sqrt(mean_squared_error(y_val, pred))))
        records.append({
            "noise_level": level,
            "rmse_mean": np.mean(rmses),
            "rmse_std": np.std(rmses),
        })

    sens_df = pd.DataFrame(records)
    if out_path is not None:
        plt.figure(figsize=(7, 4.2))
        plt.errorbar(
            sens_df["noise_level"] * 100,
            sens_df["rmse_mean"],
            yerr=sens_df["rmse_std"],
            marker="o",
            capsize=4,
            color="#1f77b4",
            linewidth=2,
        )
        plt.xlabel("Gaussian Noise Level (% of Feature Std)")
        plt.ylabel("Validation RMSE")
        plt.title("Model Robustness Under Feature Perturbation")
        plt.savefig(out_path, format="pdf")
        plt.close()

    return sens_df


if __name__ == "__main__":
    setup_plot_style()
    print("MCM Problem C starter template loaded successfully.")
