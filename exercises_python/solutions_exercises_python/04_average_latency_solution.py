with open("../logs/simple_logs.txt") as f:
    logs = f.readlines()

total = 0
count = 0

for log in logs:
    data = {}

    for part in log.strip().split(" "):
        key, value = part.split("=")
        data[key] = value

    latency = int(data["latency"])
    total += latency
    count += 1

average = total / count if count > 0 else 0

print("Average latency:", average)