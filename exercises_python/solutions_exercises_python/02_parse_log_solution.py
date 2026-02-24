log = "status=OK latency=120"

data = {}

parts = log.split(" ")

for part in parts:
    key, value = part.split("=")
    data[key] = value

print(data)