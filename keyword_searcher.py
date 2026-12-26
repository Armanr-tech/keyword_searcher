import sys

path = sys.argv[1]
keyword = input('Search a word: ')

with open(path) as file:
    line_number = 1  # more pythonic would be to use: for line_number, line in enumerate(file, start=1)
    for line in file:
        if '# STOP SEARCH' in line:  # Crucial that this is checked BEFORE the general hashtag-rule; see why?
            break
        if line.startswith('#'):
            continue
        if keyword in line:
            print(line_number, line)
        line_number += 1
