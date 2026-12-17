# 13. Log System

# Using a+:

# Maintain log entries with timestamps.

# Example:

# [10:30] User Login

import time 

with open("question13.txt","a+")as f:
    t = time.strftime("%I:%M %p")
    f.write(f"{t} user login\n")
    f.seek(0)
    print(f.read())



