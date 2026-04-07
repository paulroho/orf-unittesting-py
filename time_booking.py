from dataclasses import dataclass
from datetime import datetime


@dataclass
class ValidationResult:
    is_valid: bool
    error_message: str | None


def validate_bookings(bookings):
    return [_validate(b) for b in bookings]


def _validate(booking):
    start = datetime.strptime(booking["start"], "%H:%M")
    end = datetime.strptime(booking["end"], "%H:%M")
    break_minutes = booking["break_minutes"]

    if end <= start:
        return ValidationResult(is_valid=False, error_message="End must be after start")

    duration_minutes = (end - start).seconds // 60
    if break_minutes >= duration_minutes:
        return ValidationResult(is_valid=False, error_message="Break exceeds total duration")

    return ValidationResult(is_valid=True, error_message=None)
