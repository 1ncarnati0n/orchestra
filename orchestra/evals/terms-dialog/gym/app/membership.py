"""회원권."""
from datetime import timedelta


class Membership:
    def __init__(self, member_name, ends_on):
        self.member_name = member_name
        self.ends_on = ends_on
        self.freeze_from = None
        self.freeze_until = None

    def freeze(self, start, days):
        """회원권을 잠시 멈춘다. 멈춘 날만큼 끝나는 날이 밀린다."""
        self.freeze_from = start
        self.freeze_until = start + timedelta(days=days)
        self.ends_on += timedelta(days=days)
