from models import Workout, Event, ScheduledWorkout, UserProfile
from constraints import is_valid_schedule
from fitness import evaluate_schedule


push = Workout("Push Day", "push", 8, 60)
pull = Workout("Pull Day", "pull", 8, 60)
legs = Workout("Leg Day", "legs", 9, 60)

fixed_events = [
    Event("Class", "Mon", 10, 12),
    Event("Meeting", "Wed", 14, 15),
]

user = UserProfile(
    goal="muscle_gain",
    available_days=["Mon", "Wed", "Fri"],
    fixed_events=fixed_events,
    preferred_split="PPL"
)

schedule = [
    ScheduledWorkout(push, "Mon", 18, 19),
    ScheduledWorkout(pull, "Wed", 18, 19),
    ScheduledWorkout(legs, "Fri", 18, 19),
]

print("Schedule valid:", is_valid_schedule(schedule, user))
print("Schedule score:", evaluate_schedule(schedule, user))

for item in schedule:
    print(item.day, item.start, "-", item.end, item.workout.name)