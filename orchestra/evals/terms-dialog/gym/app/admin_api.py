"""관리자 화면용 API."""


def hold_list(memberships, today):
    """지금 쉬고 있는 회원 목록."""
    return [
        {"name": m.member_name, "hold_until": m.freeze_until.isoformat()}
        for m in memberships
        if m.freeze_until and m.freeze_from <= today < m.freeze_until
    ]
