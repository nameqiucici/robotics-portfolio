counts = {}
salary_sum = {}
avg = 0
with open("jobs.csv", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        city = line.split(",")[0]
        dalo = float(line.split(",")[2])
        counts[city] = counts.get(city, 0) + 1
        salary_sum[city] = salary_sum.get(city, 0) + dalo
for city in counts:
    avg = salary_sum[city] / counts[city]
    print(f"{city}: {counts[city]} 个岗位，平均 {avg:.0f}")

for city, n in counts.items():
    print(city, n)
