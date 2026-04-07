from time_booking import validate_bookings


def test_valid_booking():
    bookings = [
        {"start": "09:00", 
         "end": "17:00", 
         "break_minutes": 30}
    ]
    
    # Act
    results = validate_bookings(bookings)
    
    assert len(results) == 1
    single_result = results[0]
    
    assert single_result.is_valid is True
    assert single_result.error_message is None


def test_end_before_start_is_invalid():
    bookings = [
        {"start": "16:00", "end": "08:00", "break_minutes": 30}
    ]
    results = validate_bookings(bookings)
    assert results[0].is_valid is False
    assert results[0].error_message == "End must be after start"


def test_break_exceeds_duration_is_invalid():
    bookings = [
        {"start": "08:00", "end": "09:00", "break_minutes": 90}
    ]
    results = validate_bookings(bookings)
    assert results[0].is_valid is False
    assert results[0].error_message == "Break exceeds total duration"


def test_returns_one_result_per_booking():
    bookings = [
        {"start": "08:00", "end": "16:00", "break_minutes": 30},
        {"start": "16:00", "end": "08:00", "break_minutes": 0},
    ]
    results = validate_bookings(bookings)
    assert len(results) == 2
