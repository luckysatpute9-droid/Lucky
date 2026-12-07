leftovers = 0
pairs = 0
for i in range(1, 11):
    leftovers += i % 2
    pairs += i // 2
print(pairs, leftovers)    