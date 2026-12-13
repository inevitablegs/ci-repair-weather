from weather import c_to_f, summary

MUMBAI = {"id": "MUM", "city": "Mumbai", "readings_c": [28.0, 29.5, 30.1, 30.4]}


def test_c_to_f():
    assert c_to_f(30) == 86.0


def test_summary():
    s = summary(MUMBAI)
    assert (s["min_c"], s["max_c"], s["avg_c"]) == (28.0, 30.4, 29.5)
