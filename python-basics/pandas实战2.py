import pandas as pd

df = pd.read_csv("jobs.csv", header=None, names=["城市", "岗位", "薪资"])
"""print(df.head())
print(df.shape)
print(df.info())
print(df["薪资"].describe())
print(df.groupby("城市")["薪资"].mean().sort_values(ascending=False))
#打印「薪资 > 9000」的所有行（城市+岗位+薪资）
print(df[df["薪资"] > 9000])
#打印「城市在成都或重庆」的所有行
print(df[df["城市"].isin(["重庆","成都"])])

#给每个岗位加一列“档次”：薪资 ≥ 10000 记“高薪”，否则记“普通”
df["档次"] = "普通"
df.loc[df["薪资"] >= 10000, "档次"] = "高薪"
print(df)
"""
#每个城市算三项——岗位数、平均薪资、最高薪资
summary = df.groupby("城市")["薪资"].agg(["count", "mean", "max"])
summary.columns = ["岗位数", "平均薪资", "最高薪资"]
print(summary)
#任务 6 · 排序 + 导出（接着写）
summary = summary.sort_values("平均薪资", ascending=False)
print(summary)
summary.to_csv("city_summary.csv", encoding="utf-8-sig")