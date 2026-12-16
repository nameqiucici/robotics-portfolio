import argparse
import pandas as pd
"""a = argparse.ArgumentParser(description="奶茶点单小工具")
a.add_argument("--name",default="路人",help="顾客名")
a.add_argument("--cups",type=int,default=1,help="几杯，默认1")
a.add_argument("--sugar",default="正常唐",help="甜度")
args = a.parse_args()
print(f"{args.name},点了{args.cups}杯奶茶，甜度{args.sugar},总价{args.cups * 8}元")


"""
df = pd.read_csv("jobs.csv", header=None, names=["城市", "岗位", "薪资","档次"],encoding="utf-8")
df["档次"] = "普通"
df["档次"] = df["薪资"].apply(lambda x: "高薪" if x >= 10000 else "普通")

pearst = argparse.ArgumentParser(description="城市查询工具")
pearst.add_argument("--city",help="城市名")
pearst.add_argument("--min-salary", type=float, default=0, help="薪资筛选")
args = pearst.parse_args()
if args.city is not None:
    df = df[df["城市"] == args.city]

if args.min_salary is not None:
    df = df[df["薪资"] >= args.min_salary]

sco = df.groupby("城市")["薪资"].agg(["count", "mean", "max"])
sco.columns = ["岗位数", "平均薪资", "最高薪资"]
sco = sco.sort_values("平均薪资", ascending=False)
print(sco)
sco.to_csv("city_summary.csv", encoding="utf-8-sig")

total = len(df)
high = (df["档次"] == "高薪").sum()
print(f"岗位总数：{total}，高薪岗位：{high}")