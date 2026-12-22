"""주문 받기."""


def create(form, today):
    """화면에서 받은 form(글자 dict)으로 주문을 만든다. 잘못되면 ValueError."""
    name = form.get("name", "").strip()
    if not name:
        raise ValueError("받는 분 이름을 적어 주세요.")
    return {"name": name, "ordered_on": today}
