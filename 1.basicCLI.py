# Build a CLI that reads a JSON file of expenses or support tickets and prints summary counts. Add malformed-file and missing-file handling.


# 1. creating a json file with data
# 2. reading a json file
# 3. printing summary of counts


import json

with open("support_tickets.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    print(data)

# open is bulit in python function which reads the file on disc and returns file object
# with is block, when the code in the block finishes it closes the file automatically
# json.load(file) streams file data, parses json grammar, converts to equivalent python structure (objects - dict)
