"""안내 메일."""


def fine_mail(loan):
    return f"{loan.reader_name}님, 벌금 {loan.penalty}원이 있습니다. 다음에 오실 때 내 주세요."
