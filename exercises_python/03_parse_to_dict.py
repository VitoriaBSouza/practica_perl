"""
EXERCISE 03

Goal:
- Read logs/simple_logs.txt
- Print only logs where status == ERROR

Concept:
- Reuse parsing logic
- Conditionals
"""

#You are learning:
# * In live support, you don't review everything manually.
# * Logs contain thousands of entries.
# * You need to detect errors automatically.
# * This prepares you to generate alerts, reports, or dashboards.

# TODO:
# 1. Read file
# 2. Parse each log into dictionary
# 3. If status is ERROR, print it

## Your code and investigation below this line ##

# My Investigation:
# Make use of exce. 1 and 2 to read file and parse a dictionary from it
# Use conditions to filter logs: https://www.w3schools.com/python/python_conditions.asp

def create_logs():
  logs = []
  with open("logs/simple_logs.txt") as f:
    for x in f:
      logs.append(x.strip())
  return logs

logs = create_logs();

def create_dict(logs):

  for log in logs:
    data = {};
    split_space = log.split(" ");
    for part in split_space:
        key, value = part.split("=")
        data[key] = value
            
    if data.get("status") == "ERROR":
        print(data)
  
create_dict(logs)