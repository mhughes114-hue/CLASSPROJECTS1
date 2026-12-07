import csv


myArray = [334, 555, 877, 986]

with open("data.csv", "w") as toFile:
    writer = csv.writer(toFile)
    writer.writerow(myArray)


with open("data.csv", "r") as fromFile:
    reader = csv.reader(fromFile)
    for line in reader:
        print(line)