with open("../logs/simple_logs.txt") as f:
    logs = f.readlines()

for log in logs:
    data = {}

    for part in log.strip().split(" "):
        key, value = part.split("=")
        data[key] = value

    if data.get("status") == "ERROR":
        print(data)