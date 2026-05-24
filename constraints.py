def has_time_conflict(start1, end1, start2, end2):
    return start1 < end2 and start2 < end1


def check_availability(schedule, user_profile):
    for item in schedule:
        if item.day not in user_profile.available_days:
            return False
    return True


def check_event_conflicts(schedule, user_profile):
    for workout in schedule:
        for event in user_profile.fixed_events:
            if workout.day == event.day:
                if has_time_conflict(workout.start, workout.end, event.start, event.end):
                    return False
    return True


def check_recovery(schedule, min_gap_days=1):
    day_order = {
        "Mon": 0, "Tue": 1, "Wed": 2,
        "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6
    }

    for i in range(len(schedule)):
        for j in range(i + 1, len(schedule)):
            w1 = schedule[i]
            w2 = schedule[j]

            if w1.workout.muscle_group == w2.workout.muscle_group:
                gap = abs(day_order[w1.day] - day_order[w2.day])
                if gap <= min_gap_days:
                    return False

    return True


def is_valid_schedule(schedule, user_profile):
    return (
        check_availability(schedule, user_profile)
        and check_event_conflicts(schedule, user_profile)
        and check_recovery(schedule)
    )