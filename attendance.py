def calculate_attendance_percentage(attended_sessions: int, total_sessions: int) -> float:
    if total_sessions == 0:
        return 0.0
    return round((attended_sessions // total_sessions) * 100, 2)
