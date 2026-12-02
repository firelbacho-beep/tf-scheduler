# Week 48 - Build the compentition schedule
# Owners: Firel Bacho och Jizel Al Khouri

from read_athletes import read_athletes

#Which stations each discipline can use
STATIONS = {
    "LJ": ["LJ1", "LJ2"],
    "TJ": ["LJ1", "LJ2"],
    "HJ": ["HJ1", "HJ2"],
    "PV": ["PV1"],
    "100m": ["TRACK"],
    "200m": ["TRACK"],
    "400m": ["TRACK"],
    "800m": ["TRACK"],
    "1600m": ["TRACK"],
}

#Return the stations that support a discipline
def stations_for(discipline):
    if discipline in STATIONS:
        return STATIONS[discipline]
    return[]

#True if the station is free in this time slot
def station_is_free(schedule, slot, station):
    for entry in schedule:
        if entry[0] == slot and entry[1] == station:
            return False
    return True

#True if the athlete is free in this time slot
def athlete_is_free(schedule, slot, athlete_id):
    for entry in schedule:
        if entry[0] == slot and entry[3] == athlete_id:
            return False
    return True

#Find the first slot where both the athlete and a station are free
def find_slot(schedule, athlete_id, discipline):
    stations = stations_for(discipline)
    if len(stations) == 0:
        return None

    slot = 0
    while True:
        if athlete_is_free(schedule, slot, athlete_id):
            for station in stations:
                if station_is_free(schedule, slot, station):
                    return [slot, station]
        slot = slot + 1

#Give every athlete a slot and station for each discipline
def build_schedule(athletes):
    schedule = []
    for athlete_id in range(len(athletes)):
        athlete = athletes[athlete_id]
        name = athlete[0]
        country = athlete[3]
        event_results = athlete[4]
        for event in event_results:
            discipline = event[0]
            pr = event[1]
            result = find_slot(schedule, athlete_id, discipline)
            if result is None:
                print("Warning: no station for", discipline, "- skipped", name)
            else:
                slot = result[0]
                station = result[1]
                schedule.append([slot, station, discipline, athlete_id, name, country, pr])
    schedule.sort()
    return schedule

#Count how many times slots the schedule uses
def count_time_slots(schedule):
    if len(schedule) == 0:
         return 0
    last_slot = 0
    for entry in schedule:
         if entry[0] > last_slot:
                 last_slot = entry[0]
    return last_slot + 1

# write the schedule to a csv file
def write_schedule(schedule, filename):
    with open(filename, "w", encoding="utf-8") as out_file:
        out_file.write("TimeSlot,Station,Discipline,AthleteID,Athlete,Country,PR\n")
        for entry in schedule:
            slot, station, discipline, athlete_id, name, country, pr = entry
            line = str(slot) + "," + station + "," + discipline + "," + str(athlete_id) + "," + name + "," + country + "," + str(pr)
            out_file.write(line + "\n")

def main():
    athletes = read_athletes("athletes.csv")
    schedule = build_schedule(athletes)
    write_schedule(schedule, "schedule.csv")
    print("Athletes read:", len(athletes))
    print("Events scheduled:", len(schedule))
    print("Time slots used:", count_time_slots(schedule))
    print("Schedule written to schedule.csv")

if __name__ == "__main__":
    main()
          
                    
                                  

                
