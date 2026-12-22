"""안내 메일."""


def pause_mail(m):
    return f"{m.member_name}님, 휴회 신청이 처리되었습니다. {m.freeze_until}부터 다시 이용하실 수 있습니다."
