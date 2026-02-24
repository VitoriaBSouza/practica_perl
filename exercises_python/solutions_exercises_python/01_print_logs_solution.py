with open("logs/simple_logs.txt") as f:
    logs = f.readlines()

for log in logs:
    print(log.strip())