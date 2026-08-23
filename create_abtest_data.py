import pandas as pd
import numpy as np

np.random.seed(42)

n = 40000
data = {
    'user_id': range(1, n+1),
    'group': np.random.choice(['control', 'treatment'], n, p=[0.5, 0.5]),
    'converted': 0,
    'revenue': 0,
    'session_duration': np.random.randint(30, 600, n),
    'device': np.random.choice(['mobile', 'desktop', 'tablet'], n, p=[0.5, 0.35, 0.15])
}
df = pd.DataFrame(data)

control_mask = df['group'] == 'control'
df.loc[control_mask, 'converted'] = np.random.binomial(1, 0.10, sum(control_mask))
df.loc[control_mask, 'revenue'] = np.random.uniform(0, 100, sum(control_mask)) * df.loc[control_mask, 'converted']

treatment_mask = df['group'] == 'treatment'
df.loc[treatment_mask, 'converted'] = np.random.binomial(1, 0.13, sum(treatment_mask))
df.loc[treatment_mask, 'revenue'] = np.random.uniform(0, 120, sum(treatment_mask)) * df.loc[treatment_mask, 'converted']

df.to_csv('ab_test_data.csv', index=False)
print("A/B测试数据已生成！共40000条")
print(df.head())