# tf-scheduler
Track-and-field competition scheduler - Python course project

Group Oscar: Firel Bacho, Jizel Al Khouri, Joudi Ghazi, Lin Aljeat.

The program reads a list of athletes and gives every athlete a time slot and a station for each discipline they have entered. It uses a simple algorithm: for each event it picks the first time slot where both the athlete and a suitable station are free.

## How to run

Requires Python 3. Keep all files in the same folder.

```
python scheduler.py
```
Reads `athletes.csv` and writes the schedule to `schedule.csv`.

To check that the schedule is valid:

```
python check_schedule_Joudighazi.py
```

The checker reads `schedule.csv` and `athletes.csv`. To check a test file,
change these file names in the code.

## Input format (`athletes.csv`)

One header line, then one line per athlete. Values are separated by commas.
Columns: Name, Sex, Age, Country, then one column per discipline 
(LJ, TJ, HJ, PV, 100m, 200m, 400m, 800m, 1600m).
A number is the athlete's personal record (PR). An empty field means the athlete has not entered that discipline.

```
Name,Sex,Age,Country,LJ,TJ,HJ,PV,100m,200m,400m,800m,1600m
Elijah Smith,M,35,Spain,,,1.49,2.02,10.9,,58.0,,
```
## Output format (`schedule.csv`)

One line per scheduled event, sorted by time slot and station. 
Columns: TimeSlot, Station, Discipline, AthleteID, Athlete, Country, PR.
AthleteID is included because several athletes have the same name. 

```
TimeSlot,Station,Discipline,AthleteID,Athlete,Country,PR
0,HJ1,HJ,0,Elijah Smith,Spain,1.49
0,LJ1,LJ,1,Maria Karlsson,UK,5.9
0,TRACK,800m,3,Sophia Williams,USA,135.45
```

## Program structure

| File | Owner | Purpose |
|---|---|---|
| `read_athletes.py` | Lin | Reads the athlete file into lists |
| `scheduler.py`| Firel, Jizel | Builds the schedule and writes `schedule.csv` |
| `check_schedule_Joudighazi.py` | Joudi | Checks that the schedule follows the rules |
| `test_inputs.py` | Lin | Counts the athletes in a test file |

Functions in `scheduler.py`:

- `stations_for` - returns the stations a discipline can use
- `station_is_free` - checks if a station is free in a time slot
- `athlete_is_free` - checks if an athlete is free in a time slot
- `find_slot` - finds the first free time slot and station for an event
- `build_schedule` - schedules all events for all athletes
- `count_time_slots` - counts how many time slots the schedule uses
- `write_schedule` - writes the schedule to a CSV file
- `main` - runs the whole program

## Tests

| Test file | Made by | What it tests | Result |
|---|---|---|---|
| `test_athletes_Lin.csv` | Lin | 5 athletes, different events | Passes the checker|
| `test_1_Joudi_Ghazi.csv` | Joudi | One athlete in all nine disciplines | Passes the checker |
| `test_2_Joudi_Ghazi.csv` | Joudi | Five athletes in pole vault only | Passes the checker |
| `test_same_name.csv` | Firel | Two athletes with the same name | 4 events in 3 time slots |
| `test_bad_input.csv` | Jizel | A PR that is not a number | Program stops with ValueError | 

To run the scheduler on a test file, change `"athletes.csv"` in `main()` to the test file's name, and change it back afterwards. 

## Results

- 100 athletes, 304 events, 175 time slots
- The checker reports 0 errors
- 175 is the minimum, since there are 175 running events and only one track

## Optional features 

None.
