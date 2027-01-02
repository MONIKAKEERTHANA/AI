# Build a CLI that reads a JSON file of expenses or support tickets and prints summary counts. Add malformed-file and missing-file handling.


# 1. creating a json file with data
# 2. reading a json file
# 3. printing summary of counts

# open is bulit in python function which reads the file on disc and returns file object
# file reading modes - read, write, append, rb, wb - binary
# with is block, when the code in the block finishes it closes the file automatically even if there is any exception
# json.load(file) parses the file, converts to equivalent python structure (json array - list, json object - dict)


import json

with open("support_tickets.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    print(data)

    print(type(data))
    print(data[0]["incidentNumber"])

    print(f"The total number of incidents are {len(data)}")

    counter_p1 = counter_p2 = counter_p3 = counter_p4 = 0
    for ticket in range(len(data)):
        if data[ticket]["priority"] == "p1":
            counter_p1 += 1
        elif data[ticket]["priority"] == "p2":
            counter_p2 += 1
        elif data[ticket]["priority"] == "p3":
            counter_p3 += 1
        else:
            counter_p4 += 1

    print(f"The total number of incident of priority P1 are : {counter_p1}")
    print(f"The total number of incident of priority P2 are : {counter_p2}")
    print(f"The total number of incident of priority P3 are : {counter_p3}")
    print(f"The total number of incident of priority P4 are : {counter_p4}")
