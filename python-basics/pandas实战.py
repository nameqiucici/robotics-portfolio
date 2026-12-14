import pandas as pd
#1
df = pd.DataFrame({
    "城市": ["成都", "成都", "重庆", "上海", "成都"],
    "岗位": ["机器人调试", "机器视觉", "数据采集", "机器人调试", "机器视觉"],
    "薪资": [5500, 8000, 6000, 10000, 9000],
})
#1
mask_1 = df["城市"] == "重庆"
print(df[mask_1])

#2
mask_2 = df["岗位"]== "机器视觉"
df1 = df[mask_2]
print(df1["薪资"].to_string())

#3
print(df["薪资"].mean())

#4
print(df.groupby(["城市","岗位"])["薪资"].mean())

