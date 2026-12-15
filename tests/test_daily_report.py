from daily_report import to_float

def test_valid_number():
    assert to_float("0.16") == 0.16


def test_blank_returns_none():
    assert to_float("") is None


def test_text_returns_none():
    assert to_float("abc") is None

def test_spaces_around_number():
    assert to_float(" 2.5 ") == 2.5
    
def test_number_with_comma():
    assert to_float("1,200") == 1200
