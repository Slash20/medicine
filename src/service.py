from datetime import datetime, timedelta, time

time_start = time(8, 0)
time_end = time(22, 0)


def round_time(value) -> int:
    minutes = value.minute
    rounded = ((minutes + 14) // 15) * 15

    if rounded == 60:
        value += timedelta(hours=1)
        rounded = 0

    return value.replace(
        minute=rounded,
        second=0,
        microsecond=0
    )


def serv_create_schedule(periodicity) -> list:
    now = datetime.now().replace(
        microsecond=0
    )

    start = now.replace(
        hour=time_start.hour,
        minute=0
    )

    end = now.replace(
        hour=time_end.hour,
        minute=0
    )

    interval = (end - start) / periodicity
    result = []

    for i in range(periodicity):
        time = start + interval * i
        result.append(
            round_time(time)
        )

    return result


def get_next_takings(periodicity: int) -> list:

    now = datetime.now()

    takings = serv_create_schedule(periodicity)

    result = []

    for taking in takings:
        if taking >= now:
            result.append(taking)


    return result