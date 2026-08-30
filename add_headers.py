import csv

# Read column names from the feature file
with open("UNSW-NB15_features.csv", encoding="latin-1") as feature_file:
    reader = csv.reader(feature_file)
    columns = [row[1] for i, row in enumerate(reader) if i > 0]


# Add the column names to the dataset
with open("UNSW-NB15_1.csv", encoding="latin-1") as data_file, \
     open("UNSW-NB15_1_with_header.csv", "w", newline="") as output_file:

    writer = csv.writer(output_file)

    writer.writerow(columns)
    writer.writerows(csv.reader(data_file))


print("File created: UNSW-NB15_1_with_header.csv")
