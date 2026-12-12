import re

text = "Wlazl kotek na plotek i mruga, ladna to bajka nie dluga"
pattern = r"[aeiouyAEIOUY]"

vowels = re.findall(pattern, text)
count = len(vowels)

print(count)