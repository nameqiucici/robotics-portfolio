import pandas as pd
"""
读 jobs.csv（无表头三列）
加“档次”列（≥10000 → 高薪，否则普通）
按城市聚合：岗位数、平均薪资、最高薪资，按平均薪资降序
打印完整汇总表
导出 city_summary.csv
额外打印一行：岗位总数：15，高薪岗位：7
"""

df = pd.read_csv("jobs.csv", header=None, names=["城市", "岗位", "薪资","档次"])

df["档次"] = "普通"
df.loc[df["薪资"] >= 10000, "档次"] = "高薪"

sco = df.groupby("城市")["薪资"].agg(["count", "mean", "max"])
sco.columns = ["岗位数", "平均薪资", "最高薪资"]
sco = sco.sort_values("平均薪资", ascending=False)
print(sco)

sco.to_csv("city_summary.csv", encoding="utf-8-sig")

total = len(df)
high = (df["档次"] == "高薪").sum()
print(f"岗位总数：{total}，高薪岗位：{high}")