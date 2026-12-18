import calendar
import datetime as dt
import re
import time
from datetime import timedelta
from functools import wraps
from typing import Tuple, Union


class DateTime:
    """
    Класс для быстрого формирования временных меток
    """
    def __init__(self, ) -> None:
        pass

    def exec_timer(func) -> float:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # print(func.__name__)
            timer_start = time.perf_counter()
            # print("Start time:", timer_start)
            r_func = func(*args, **kwargs)
            timer_stop = time.perf_counter()
            # print("Stop time:", timer_stop)
            timer_exec = timer_stop - timer_start
            print(
                f"Function: '{func.__name__}' "
                f"executed in: {timer_exec:7f} sec")
            return r_func
        return wrapper

    def now(
        self,
        iso: bool = False,
        sformat: str = ""
    ) -> dt.datetime:
        result = dt.datetime.now()
        if sformat != "" and not iso:
            return result.strftime(sformat)
        return result.isoformat() if iso else result

    def date(
        self,
        move: int = 0,
        year: int = 0,
        month: int = 0,
        day: int = 0,
        hour: int = 0,
        minute: int = 0,
        second: int = 0,
        microsecond: int = 0,
        iso: bool = False,
        time: bool = True,
        sformat: str = ""
    ) -> Union[dt.datetime, dt.date]:
        now: dt.datetime = self.now()
        if year == 0:
            year = now.year
        if month == 0:
            month = now.month
        if day == 0:
            day = now.day
        result: dt.datetime = dt.datetime(
            year=year,
            month=month,
            day=day,
            hour=hour,
            minute=minute,
            second=second,
            microsecond=microsecond) + timedelta(days=move)
        if sformat != "" and not iso:
            result = result.strftime(sformat)
        if not time:
            return result.date()
        return result.isoformat() if iso else result

    def split_date(
        self,
        date: Union[dt.datetime, dt.date, str] = dt.datetime.now()
    ) -> Tuple[dt.datetime, int, int, int, int, int, int, int]:
        catch_date = date
        if isinstance(date, str):
            catch_date = catch_date.strip()
            patterns = (
                {
                    "regex": (
                        r"\d{2,4}-\d{1,2}-\d{1,2} "
                        r"\d{1,2}:\d{1,2}:\d{1,2}.\d{1,6}"
                        ),
                    "format": "%Y-%m-%d %H:%M:%S.%f"
                    },
                {
                    "regex": (
                        r"\d{2,4}-\d{1,2}-\d{1,2} \d{1,2}:\d{1,2}:\d{1,2}"),
                    "format": "%Y-%m-%d %H:%M:%S"
                    },
                {
                    "regex": r"\d{2,4}-\d{1,2}-\d{1,2} \d{1,2}:\d{1,2}",
                    "format": "%Y-%m-%d %H:%M"
                    },
                {
                    "regex": r"\d{2,4}-\d{1,2}-\d{1,2} \d{1,2}",
                    "format": "%Y-%m-%d %H"
                    },
                {
                    "regex": r"\d{2,4}-\d{1,2}-\d{1,2}",
                    "format": "%Y-%m-%d"
                    },
                {
                    "regex": (
                        r"\d{1,2}.\d{1,2}.\d{2,4} "
                        r"\d{1,2}:\d{1,2}:\d{1,2}.\d{1,6}"),
                    "format": "%d.%m.%Y %H:%M:%S.%f"
                    },
                {
                    "regex": (
                        r"\d{1,2}.\d{1,2}.\d{2,4} \d{1,2}:\d{1,2}:\d{1,2}"),
                    "format": "%d.%m.%Y %H:%M:%S"
                    },
                {
                    "regex": r"\d{1,2}.\d{1,2}.\d{2,4} \d{1,2}:\d{1,2}",
                    "format": "%d.%m.%Y %H:%M"
                    },
                {
                    "regex": r"\d{1,2}.\d{1,2}.\d{2,4} \d{1,2}",
                    "format": "%d.%m.%Y %H"
                    },
                {
                    "regex": r"\d{1,2}.\d{1,2}.\d{2,4}",
                    "format": "%d.%m.%Y"
                    },
            )
            for pattern in patterns:
                gmatch = re.match(pattern=pattern.get("regex"), string=date)
                if gmatch is not None:
                    try:
                        catch_date = dt.datetime.strptime(
                            gmatch.group(), pattern.get("format"))
                    except Exception:
                        return False
                        # raise Exception
        return (
            catch_date, catch_date.year, catch_date.month, catch_date.day,
            catch_date.hour, catch_date.minute, catch_date.second,
            catch_date.microsecond
            )

    def get_week_period(
        self,
        move: int = 0,
        rdate: Union[dt.datetime, dt.date, str] = dt.datetime.now()
    ) -> Tuple[dt.datetime, dt.datetime]:
        start_week_date = self.date(move=-rdate.weekday())
        end_week_date = self.date(move=6 - rdate.weekday())
        if move != 0:
            start_week_date = start_week_date + timedelta(weeks=move)
            end_week_date = end_week_date + timedelta(weeks=move)
        return start_week_date, end_week_date     

    def get_month_period(
        self,
        move: int = 0,
        year: int = 0,
        month: int = 0,
        iso: bool = False,
    ) -> Tuple[dt.datetime, dt.datetime]:
        _, year_, month_, _, _, _, _, _ = self.split_date()
        if year == 0:
            year = year_
        if month == 0:
            month = month_
        if move != 0:
            month = (month + move) % 12
            if month == 0:
                month = 12
                if move < 0 and month + move == 0:
                    year -= 1
                if move > 0 and month + move == 12:
                    year += 1
            year += (move + month) // 12
        return (
            self.date(
                year=year,
                month=month,
                day=1,
                hour=0,
                minute=0,
                second=0,
                iso=iso),
            self.date(
                year=year,
                month=month,
                day=calendar.monthrange(year=year, month=month)[-1],
                hour=23,
                minute=59,
                second=59,
                iso=iso
                )
            )

    def get_year_period(
        self,
        move: int = 0,
        year: int = 0,
        iso: bool = False,
    ) -> Tuple[dt.datetime, dt.datetime]:
        _, year_, _, _, _, _, _, _ = self.split_date()
        if year == 0:
            year = year_ + move
        return (
            self.date(
                year=year,
                month=1,
                day=1,
                hour=0,
                minute=0,
                second=0,
                iso=iso),
            self.date(
                year=year,
                month=12,
                day=31,
                hour=23,
                minute=59,
                second=59,
                iso=iso
                )
            )


dates = DateTime()
