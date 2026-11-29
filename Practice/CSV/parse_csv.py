import csv


with open('people.csv', 'r') as csv_file:
    csv_reader = csv.DictReader(csv_file)

    with open('new_people.csv', 'w') as new_file:
        fieldnames = ['first_name', 'last_name']
        csv_writer = csv.DictWriter(
            new_file, fieldnames=fieldnames, delimiter='\t')

        csv_writer.writeheader()

        for line in csv_reader:
            del line['email']
            csv_writer.writerow(line)

# with open('new_people.csv', 'r') as file:
#     csv_reader = csv.DictReader(file)

#     for line in csv_reader:
#         print(line)
