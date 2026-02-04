# Student Marks Data Processor
# Filters students based on marks and exports results to CSV

import csv

input_file = "data/students.csv"
output_file = "data/top_students.csv"

file = open(input_file, "r")
reader = csv.reader(file)

out = open(output_file, "w", newline="")
writer = csv.writer(out)

header = next(reader)
writer.writerow(header)

for row in reader:
    if int(row[2]) > 80:
        writer.writerow(row)

file.close()
out.close()

print("Top students file created successfully.")
