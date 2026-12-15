#find duplicate characters

#The standard library's collections.Counter makes finding duplicates straightforward and efficient:

from collections import Counter
text = "programming"
counts = Counter(text)
duplicates = [char for char , count in counts.items() if count > 1]
print(duplicates)