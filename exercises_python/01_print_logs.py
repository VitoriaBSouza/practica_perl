"""
EXERCISE 01

Goal:
- Read the file logs/simple_logs.txt
- Print each log line without extra newline characters

Concept:
- File reading
- Basic loop
"""

# You are learning:

# * How to access data that is not in memory
# * How real-world systems work
# * How production logs work

# Hint: Use the "with open(....) as f" to read files from the disk.


# TODO:
# 1. Open the file
# 2. Read file content
# 3. Print each the contect of the file each in a new line 

## Your code and investigationbelow this line ##

# My Investigation: 
# How to read files in Python? 
# https://www.w3schools.com/python/python_file_open.asp
# How to delete space after or before a string as well as any double spaces? 
# https://lineadecodigo.com/python/eliminar-espacios-en-blanco-con-python/



with open("logs/simple_logs.txt") as f:
  for x in f:
    print(x.strip())


