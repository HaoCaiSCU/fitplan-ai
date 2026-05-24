from constraints import check_event_conflicts, check_availability, check_recovery


def evaluate_schedule(schedule, user_profile):
    score = 100

    if not check_availability(schedule, user_profile):
        score -= 30

    if not check_event_conflicts(schedule, user_profile):
        score -= 40

    if not check_recovery(schedule):
        score -= 30

    score += workload_balance_score(schedule)
    score += goal_alignment_score(schedule, user_profile)

    return score


def workload_balance_score(schedule):
    if not schedule:
        return 0

    training_days = set(item.day for item in schedule)

    if len(training_days) >= 3:
        return 20
    elif len(training_days) == 2:
        return 10
    else:
        return 0


def goal_alignment_score(schedule, user_profile):
    if user_profile.goal == "muscle_gain":
        strength_workouts = [
            item for item in schedule
            if item.workout.intensity >= 7
        ]
        return len(strength_workouts) * 5

    return 5