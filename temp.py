import numpy as np
temps=[36,24,31,29,32]
print("Temperatures:",temps)
dimen=np.array(temps)
print("Temperatures in array:", dimen)
print("dimension", dimen.ndim)
print("Highest temperature:", np.max(dimen))
print("Lowest temperature:", np.min(dimen))
print("Average temperature:", np.mean(dimen))
print(np. where(dimen>=25,"HOT", "COOL"))
#indexing
print("Indexing")
print("First day temperature:", dimen[0])
print("Last day temperature:", dimen[-1])
#slicing
print("Slicing")
print("First 3 days:", dimen[0:3])
print("All except first day:", dimen[1:])
print("Every other day:", dimen[::2])
print("Days where temperature > 30:", dimen[dimen > 30])
