import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 加载数据
df = pd.read_csv('ab_test_data.csv')

# ==========================================
# 1. 计算各组指标
# ==========================================
control = df[df['group'] == 'control']
treatment = df[df['group'] == 'treatment']

p_control = control['converted'].mean()
p_treatment = treatment['converted'].mean()
lift = (p_treatment - p_control) / p_control

n_control = len(control)
n_treatment = len(treatment)
conv_control = control['converted'].sum()
conv_treatment = treatment['converted'].sum()

print("=" * 55)
print("A/B测试分析结果")
print("=" * 55)
print(f"对照组样本量: {n_control}")
print(f"对照组转化率: {p_control:.4f} ({p_control*100:.2f}%)")
print(f"实验组样本量: {n_treatment}")
print(f"实验组转化率: {p_treatment:.4f} ({p_treatment*100:.2f}%)")
print(f"相对提升: {lift*100:.2f}%")

# ==========================================
# 2. Z检验（比例检验）
# ==========================================
count = [conv_treatment, conv_control]
nobs = [n_treatment, n_control]
z_score, p_value = proportions_ztest(count, nobs)

print("\n" + "=" * 55)
print("统计检验结果")
print("=" * 55)
print(f"Z值: {z_score:.4f}")
print(f"p值: {p_value:.4f}")

if p_value < 0.05:
    print("✅ p < 0.05，实验组和对照组的转化率有显著差异！")
else:
    print("❌ p >= 0.05，转化率差异不显著")

# ==========================================
# 3. T检验（收入差异）
# ==========================================
t_stat, t_pvalue = stats.ttest_ind(
    treatment['revenue'].dropna(),
    control['revenue'].dropna()
)
print(f"\n收入T检验 p值: {t_pvalue:.4f}")

# ==========================================
# 4. 生成图表
# ==========================================

# 图1：转化率对比
plt.figure(figsize=(8, 5))
plt.bar(['对照组', '实验组'], [p_control, p_treatment], 
        color=['#E74C3C', '#2ECC71'])
plt.axhline(y=p_control, color='#E74C3C', linestyle='--', alpha=0.5, label='对照组基准')
plt.title('A/B测试转化率对比', fontsize=14)
plt.ylabel('转化率')
plt.ylim(0, max(p_control, p_treatment) * 1.3)
plt.legend()
plt.tight_layout()
plt.savefig('ab_conversion_chart.png', dpi=150)
print("\n转化率图已保存: ab_conversion_chart.png")

# 图2：各设备转化率
device_rate = df.groupby('device')['converted'].mean()
plt.figure(figsize=(8, 5))
device_rate.sort_values().plot(kind='barh', color=['#3498DB', '#2ECC71', '#F39C12'])
plt.title('各设备类型转化率', fontsize=14)
plt.xlabel('转化率')
plt.tight_layout()
plt.savefig('ab_device_chart.png', dpi=150)
print("设备图已保存: ab_device_chart.png")

# 图3：收入分布
plt.figure(figsize=(10, 5))
control_revenue = control['revenue'][control['revenue'] > 0]
treatment_revenue = treatment['revenue'][treatment['revenue'] > 0]
plt.hist(control_revenue, alpha=0.5, label='对照组', bins=30)
plt.hist(treatment_revenue, alpha=0.5, label='实验组', bins=30)
plt.title('各组收入分布对比', fontsize=14)
plt.xlabel('收入')
plt.ylabel('频次')
plt.legend()
plt.tight_layout()
plt.savefig('ab_revenue_chart.png', dpi=150)
print("收入图已保存: ab_revenue_chart.png")

print("\n" + "=" * 55)
print("分析完成！共生成3张图表")
print("=" * 55)