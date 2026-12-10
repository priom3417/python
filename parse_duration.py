def parse_duration(text: str) -> int:

    text = text.replace(" ", "")
    if not text:
        raise ValueError(f"Invalid text {text!r}")

    h, sp, ms_part = text.partition("h")
    if not sp:
        ms_part = h
        h = "0"
    elif not h or not h.isdigit():
        raise ValueError(f"Invalid text {text!r}")

    m, sp, s_part = ms_part.partition("m")
    if not sp:
        s_part = m
        m = "0"
    elif not m or not m.isdigit():
        raise ValueError(f"Invalid text {text!r}")

    s, sp, last = s_part.partition("s")
    if not s_part:
        s= "0"
    elif not sp or not s.isdigit():
        raise ValueError(f"Invalid text {text!r}")

    if (not h and not m and not s) or last:
        raise ValueError(f"Invalid text {text!r}")

    return int(h) * 3600 + int(m) * 60 + int(s)



def test_parse_duration():

    valid_inputs, flag = {
            "1h30m": 5400, 
            "1h 5m 10s": 3910, 
            "90m": 5400, 
            "  1  h 30 m ": 5400, 
            "01h0s": 3600, 
            "01h1s": 3601, 
            "0h": 0, 
            "1m001s": 61, 
            "1h": 3600
        }, 1

    for key, value in valid_inputs.items():
        try:
            assert parse_duration(key) == value, f"Wrong Output {key!r}"
        except AssertionError as e:
            print(f"Assertion Error: {e}")
            flag = 0
        except ValueError as e:
            print(f"Value Error: {e}")
            flag = 0

    invalid_inputs = ["30mh", "", "10", "h", "1.5h", "30m1h", "1h1h", "1d", "1h30", "-5m", "10s45", "²h", "1h2m3s4h"]

    for value in invalid_inputs:
        try:
            parse_duration(value)
        except ValueError:
            pass
        else:
            print(f"Expected ValueError for {value}")
            flag = 0

    if flag:
        print("Test passed!")

test_parse_duration()