from datetime import datetime, timedelta


class DateHelper:

    @staticmethod
    def datetime_for_input(days=1):
        """
        Returns datetime in HTML datetime-local format.

        Example:
        2026-07-01T10:30
        """
        dt = datetime.now() + timedelta(days=days)

        return dt.strftime("%Y-%m-%dT10:30")

    @staticmethod
    def current_date():
        return datetime.now().strftime("%Y-%m-%d")

    @staticmethod
    def current_time():
        return datetime.now().strftime("%H:%M")