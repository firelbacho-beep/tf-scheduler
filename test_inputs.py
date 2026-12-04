# Owner: Lin Aljeat
def check_test_file(filename):
    count = 0
    with open(filename, "r") as file:
        file.readline()
        for line in file:
            if line.strip() != "":
                count = count + 1
    print("Number of athletes:", count)
    

check_test_file("test_athletes_Lin_Aljeat.csv")
