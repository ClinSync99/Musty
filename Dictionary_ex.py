import string

fname = input("Enter the file name: ")
try:
    fhand = open(fname)
except:
    print("File cannot be opened:", fname)
    exit()
counts = dict()
for line in fhand:
    line = line.rstrip()
    # First two parameters are empty strings
    line = line.translate(line.maketrans("", "", string.punctuation))
    line = line.lower()
    words = line.split()
    for word in words:
        if word not in counts:
            counts[word] = 1
        else:
            counts[word] += 1
print(counts)
#EXEXRCISE 2
fname = input("Enter the file name: ")
days_count = dict()
try:
    fhand = open(fname)
except:
    print("File cannot be opened:", fname)
    exit()
for line in fhand:
    line = line.rstrip()
    words = line.split()
    for word in words:
        if words[0] == 'From':
            day = words[2]
            days_count[day] = days_count.get(day, 0) + 1
print(days_count)