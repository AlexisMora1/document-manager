from datetime import timezone, timedelta, datetime


def get_current_time():
    utc_minus_6 = timezone(timedelta(hours=-6))
    return datetime.now(utc_minus_6).replace(tzinfo=None).isoformat()
