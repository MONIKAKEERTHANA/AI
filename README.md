# Build a CLI that reads a JSON file of expenses or support tickets and prints summary counts. Add malformed-file and missing-file handling.


# what is CLI?
    # Command Line interface
    # text based way to interact with program os 
    # by giving text based inputs and reading text output back
# what is JSON file?
    # Java Script Object Notation
    # text based data format based on Java script object syntax
    # JSON represents data using 2 building blocks - objects: unordered key value pairs, keys are double quoted. arrays: ordered list of values
    # what kind of data it supports?
        # string, bool, null, number, array, objects
    # common rules for json files?
        # no trailing commas,
        # doesn't support comments
        # unquoted keys
# what case used for writing filenames in python?
    # snake case file_name.py
# how to write comments in python?
    # single line #, string literals like """, '''.
# what is a malformed file?
    malformed and valid-but wrong (can be checked with json schema - structure/pydantic-library)
    malformed
        trailing commas - comma after last value in json object
        unquoted keys - single quote or no quote
        comments
        missing delimiters - not closing braces, empty
        multiple json object separated by new lines instead of []
# what is missing file handling?
    file path incorrect
    renamed
    moved
    deleted

# 1. creating a json file with data
    how to create a json file?
        .json extension
        create data - top level is mostly object containing supported data types
        create a single object
            support tickets - incident no, caller, priority, issue, createdon

# 2. reading a json file
    loading json file
    any library needed - json
    reading the json file 
    file reading modes - read, write, append, rb, wb - binary

# 3. printing summary of counts
    print the file data contents
    access each key 
    print summary
    



