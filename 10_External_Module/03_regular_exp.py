# Regular expression in python aer powerful tool sfor pattern matching in 
# strings python's re module provides support for regex

import re
text = "The quick brown fox jumps over the lazy dog, brown"
# search for a pattern 
match = re.search("brown", text)
print(match)

if match:
    print("match found")
    print("Start index:", match.start())
    print("End index: ",match.end())

# find all occurrence of a pattern
matches = re.findall("the", text, re.IGNORECASE) # case-insensit
print("Matches:", matches)

# replace all occurrences of a pattern
new_text = re.sub("fox", "car", text)
print("New text: ", new_text)