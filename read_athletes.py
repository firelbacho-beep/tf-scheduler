# Owner: Lin Aljeat
# Week 47 - Read athletes.csv
# This program reads athlete information from a csv file.

def read_athletes(filename):
    athletes = []

    # Open the csv file to read the athlete data
    with open(filename, "r", encoding="utf-8") as csv_file:
        header = csv_file.readline().strip().split(",")

        for line in csv_file:
            athlete_data = line.strip().split(",")
            # Gey the athlete´s personal information
            name = athlete_data[0]
            sex = athlete_data[1]
            age = int(athlete_data[2])
            country = athlete_data[3]
            event_results = []
            #Read the results for each event
            for i in range(4, len(header)):
                if athlete_data[i] != "":
                    resultat = float(athlete_data[i])
                    event_results.append([header[i], resultat])

            athlete = [name, sex, age, country, event_results]
            athletes.append(athlete)

    return athletes

# Print the number of athletes and their information
def main():
    athletes = read_athletes("athletes.csv")
    print("Number of athletes:", len(athletes))
    for athlete in athletes:
        print(athlete)

main()


