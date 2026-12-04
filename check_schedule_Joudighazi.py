
# Owner: Joudi Ghazi
# Week 49 - testing and schedule validation

# read the competetion schedule
def read_schedule(filename):
    schedule = []

    # Open the CSV file
    with open(filename, "r", encoding="utf-8") as file:
        # skip the header line
        file.readline()

        # read each line in the file
        for line in file:
            # split the values
            entry = line.strip().split(",")

            # Add the entry to schedule list
            schedule.append(entry)

    # Return the complete schedule
    return schedule


# Read the schedule file
schedule = read_schedule("schedule.csv")

# Print the total number of scheduled events
print("Scheduled events:", len(schedule))


# Check 1 - for athelete conflicts
def check_athlete_conflicts(schedule):
    bookings = []
    errors = 0

    # Go through every scheduled event
    for entry in schedule:
        # Get the time slot and athlete ID
        # Indes 0 contains the time slot
        slot = entry[0]
        # Index 3 contains the unique athlete ID
        athlete_id = entry[3]

        # Check if the athlete is already booked
        if [slot, athlete_id] in bookings:
            print("Athlete conflict:", athlete_id, slot)
            # Increase the error count by one
            errors = errors + 1

        # Save the booking
        bookings.append([slot, athlete_id])

    # Return the total number of conflicts
    return errors


# Run the athlete conflict check
athlete_errors = check_athlete_conflicts(schedule)

print("Athlete conflicts:", athlete_errors)


# Check 2 - Station conflicts
def check_station_conflicts(schedule):
    bookings = []
    errors = 0

    # Go through every scheduled event
    for entry in schedule:
        # Index 0 contains the time slot
        slot = entry [0]

        # Index 1 contains the station
        station = entry[1]

        # Check if the station is already booked
        if [slot, station] in bookings:
            print("station conflict:", station, slot)
            # Increase the error count by one
            errors = errors + 1

        # Save the booking
        bookings.append([slot, station])

    # Return the total number of conflicts
    return errors


# Run the station conflict check
station_errors = check_station_conflicts(schedule)

print("station conflicts:", station_errors)


# Check 3 - Invalid stations
def check_invalid_stations(schedule):
    errors = 0

    # Define allowed ststions for each discipline
    stations = {
        "LJ": ["LJ1", "LJ2"],
        "TJ": ["LJ1", "LJ2"],
        "HJ": ["HJ1", "HJ2"],
        "PV": ["PV1"],
        "100m": ["TRACK"],
        "200m": ["TRACK"],
        "400m": ["TRACK"],
        "800m": ["TRACK"],
        "1600m": ["TRACK"]
        }

    # Go through every scheduled event
    for entry in schedule:
        # Index 1 contains the station
        station = entry [1]

        # Index 2 contains the discipline
        discipline = entry [2]

        # Check if the station is allowed for the discipline
        if discipline not in stations or station not in stations[discipline]:
            print("invalid station:", discipline, station)
            # Increase the error count by one
            errors = errors + 1

    # Return the total number of invalid station
    return errors


# Run the invalid station check
invalid_station_errors = check_invalid_stations(schedule)

print("invalid stations:", invalid_station_errors)


# Check 4 - Missing and duplicate events
def read_expected_events(filename):
    # Create a list of expected events
    expected_events = []

    # Athlete IDs start at zero
    athlete_id = 0

    # Open the athlete data file
    with open(filename, "r", encoding="utf-8") as file:
        # Read the column names
        header = file.readline().strip().split(",")

        # Read each athlete
        for line in file:
            # Split the athlete data
            athlete_data = line.strip().split(",")

            # Event columns start at index 4
            for i in range(4, len(header)):
                # a non-empty PR means the athlete entered the event
                if athlete_data[i] != "":
                    # Save the athelete ID and discipline
                    expected_events.append([str(athlete_id), header[i]])

            # Move to the next athlete ID
            athlete_id = athlete_id + 1

    # Return all expected events
    return expected_events


# Read the expected events
expected_events = read_expected_events("athletes.csv")

print("Expected events:", len(expected_events))


# compare expected and scheduled events
def check_events(expected_events, schedule):
    scheduled_events = []
    errors = 0

    # Go through every scheduled event
    for entry in schedule:
        # Index 3 contains the athlete ID
        athlete_id = entry[3]

        # Index 2 contains the discpline
        discipline = entry[2]

        # Save the scheduled event
        scheduled_events.append([athlete_id, discipline])

    # Check each expected event
    for event in expected_events:
         # Cound how many times the event is scheduled
         count = scheduled_events.count(event)

         # Check for missing events
         if count == 0:
             print("Missing event:", event)
             errors = errors + 1

         # Check for duplicate events
         elif count > 1:
            print("Duplicate event:", event)
            errors = errors + 1

    # Check for unexpected events
    for event in scheduled_events:
        if event not in expected_events:
            print("Unexpected event:", event)
            errors = errors + 1

    # Return the total number of event errors
    return errors


# Run the event check
event_errors = check_events(expected_events, schedule)

print("Event errors:", event_errors)


# Final result - schedule validation
total_errors = athlete_errors + station_errors + invalid_station_errors + event_errors

print("Total errors:", total_errors)

# Check if the schedule is valid
if total_errors == 0:
    print("schedule is valid")
else:
    print("schedule is invalid")
