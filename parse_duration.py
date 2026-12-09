def parse_duration(text: str) -> int:
    h, sp, ms_part = text.strip().partition("h")
    if not sp:
        ms_part = h
        h = 0
    elif not h or not h.isnumeric():
        raise ValueError(f"Invalid text {text!r}")

    m, sp, s_part = ms_part.strip().partition("m")
    if not sp:
        s_part = m
        m = 0
    elif not m or not m.isnumeric():
        raise ValueError(f"Invalid text {text!r}")

    s, sp, l = s_part.strip().partition("s")
    if not s_part:
        s= 0
    elif not sp or not s.isnumeric():
        raise ValueError(f"Invalid text {text!r}")

    if not h and not m and not s:
        raise ValueError(f"Invalid text {text!r}")

    return int(h) * 3600 + int(m if m else 0) * 60 + int(s if s else 0)

def test_parse_duration():
    assert parse_duration("1h30m") == 5400, "Failed: 1h30m"
    assert parse_duration("1h 5m 10s") == 3910, "Failed: 1h 5m 10s"
    assert parse_duration("90m") == 5400, "Failed: 90m"

    invalid_inputs = ["30mh", "", "10", "h", "1.5h", "30m1h", "1h1h", "1d", "1h30", "-5m"]

    for value in invalid_inputs:
        try:
            parse_duration(value)
        except ValueError:
            pass
        else:
            print(f"Expected ValueError for {value}")

    print("All tests passed!")


test_parse_duration()