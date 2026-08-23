import pandas as pd
import sqlite3

# 1. 连接数据库
conn = sqlite3.connect("ab_test.db")

# 2. 读取CSV并导入数据库
df = pd.read_csv('ab_test_data.csv')
df.to_sql("ab_test", conn, if_exists="replace", index=False)

print("✅ 数据已成功导入数据库！")
print(f"📊 共导入 {len(df)} 条记录")

# 3. SQL查询1：各组转化率（注意 group 加了反引号）
print("\n" + "=" * 50)
print("📊 各组转化率对比")
print("=" * 50)
sql1 = """
SELECT 
    `group`,
    COUNT(*) AS user_count,
    SUM(converted) AS conversions,
    ROUND(AVG(converted) * 100, 2) AS conversion_rate_pct
FROM ab_test
GROUP BY `group`;
"""
print(pd.read_sql_query(sql1, conn).to_string())

# 4. SQL查询2：各设备类型转化率
print("\n" + "=" * 50)
print("📱 各设备类型转化率")
print("=" * 50)
sql2 = """
SELECT 
    device,
    COUNT(*) AS user_count,
    ROUND(AVG(converted) * 100, 2) AS conversion_rate_pct
FROM ab_test
GROUP BY device
ORDER BY conversion_rate_pct DESC;
"""
print(pd.read_sql_query(sql2, conn).to_string())

# 5. SQL查询3：各组平均收入（注意 group 加了反引号）
print("\n" + "=" * 50)
print("💰 各组平均收入")
print("=" * 50)
sql3 = """
SELECT 
    `group`,
    ROUND(AVG(revenue), 2) AS avg_revenue
FROM ab_test
GROUP BY `group`;
"""
print(pd.read_sql_query(sql3, conn).to_string())

conn.close()
print("\n✅ SQL分析完成！")