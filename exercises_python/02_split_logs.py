"""
EXERCISE 02

Goal:
- Take this string:
  "status=OK latency=120"
- Convert it into a dictionary:
  {"status": "OK", "latency": "120"}

Concept:
- split()
- dictionary creation
"""

# You are learning:
# * In real-world technical support, logs contain thousands of lines and fields.
# * You can't search them manually.
# * You need to convert text to a structured format to filter, calculate, or alert.

# TODO:
# 1. Split by space
# 2. Split each pair by "="
# 3. Store in dictionary
# 4. Print dictionary

log = "status=OK latency=120"

## Your code and investigation below this line ##

# My Investigation:
# How to split a string on Python?
# https://www.w3schools.com/python/ref_string_split.asp

def create_dict(log):
  data = {};

  split_space= log.split(" ");

  for part in split_space:
    key, value = part.split("=")
    data[key] = value
  
  return data

print(create_dict(log))
