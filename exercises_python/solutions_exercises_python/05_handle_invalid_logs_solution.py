with open("../logs/advanced_logs.txt") as f:
    logs = f.readlines()

for log in logs:
    data = {}

    for part in log.strip().split(" "):
        if "=" in part:
            key, value = part.split("=", 1)
            data[key] = value

    try:
        latency = int(data["latency"])
        print("Latency:", latency)
    except KeyError:
        print("Invalid log:", log.strip())