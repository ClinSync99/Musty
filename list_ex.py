shakes= open("romeo.txt")
unique_codes= list()
for ln in shakes:
    words= ln.split()
    for word in words:
        if word in unique_codes:
            continue
        unique_codes.append(word)
        x = unique_codes.sort()
print(unique_codes)

