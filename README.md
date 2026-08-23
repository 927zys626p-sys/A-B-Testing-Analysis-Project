# A/B测试效果评估与显著性检验项目

## 项目简介
基于合成数据集的A/B测试分析项目，涵盖实验设计、统计检验、可视化全流程。

## 技术栈
- Python (pandas, scipy, statsmodels, matplotlib)
- SQL (SQLite)

## 分析结论
- 对照组转化率：10.0%
- 实验组转化率：13.0%
- 相对提升：30%
- p值 < 0.05，结果具有统计显著性

## 文件说明
| 文件 | 说明 |
|------|------|
| create_abtest_data.py | 生成A/B测试模拟数据 |
| sql_abtest.py | SQL数据导入与查询 |
| analysis_abtest.py | 统计分析 + 可视化 |
| ab_conversion_chart.png | 转化率对比图 |
| ab_device_chart.png | 设备类型转化率 |
| ab_revenue_chart.png | 收入分布对比图 |

## 运行方法
```bash
python create_abtest_data.py
python sql_abtest.py
python analysis_abtest.py
