import pytest
from string_utils import StringUtils

stringUtils = StringUtils()

# capitilize
@pytest.mark.parametrize('value, result', [
    ("match", "Match"),
    ("white snow","White snow"),
    ("Garnet", "Garnet"),
    ("спичка", "Спичка"),
    (" белый снег в декабре", " Белый снег в декабре"),
    ("2026", "2026"),
    ("pINEAPPLE", "PINEAPPLE"),
    ("$^@", "$^@"),
    ("😄", "😄")
])
def test_capitilize_positive(value, result):
    res = stringUtils.capitilize(value)
    assert res == result

@pytest.mark.parametrize('value, result', [
    ("", ""),
    (" "," ")
])
def test_capitilize_negative(value, result):
    res = stringUtils.capitilize(value)
    assert res == result

@pytest.mark.parametrize('invalid_value', [
    None,
    [],
    [1, 2, 3],
    123,
    True
])
def test_capitilize_negative_invalid_type(invalid_value):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.capitilize(invalid_value)

# trim
@pytest.mark.parametrize('value, result', [
    ("   tiger", "tiger"),
    ("слон", "слон"),
    (" giraffe", "giraffe"),
    ("дельфин ", "дельфин "),
    (" butterfly bee ", "butterfly bee "),
    ("  муравей стрекоза  ", "муравей стрекоза  "),
    ("2026", "2026"),
    ("$^@", "$^@"),
    ("😄", "😄"),
    ("   elephant", "elephant"),
    (" жираф", "жираф")
])
def test_trim_positive(value, result):
    res = stringUtils.trim(value)
    assert res == result

@pytest.mark.parametrize('value, result', [
    ("", ""),
    (" ", ""),
    ("   ", "")
])
def test_trim_negative(value, result):
    res = stringUtils.trim(value)
    assert res == result

@pytest.mark.parametrize('invalid_value', [
    None,
    [],
    [1, 2, 3],
    123,
    True
])
def test_trim_negative_invalid_type(invalid_value):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.trim(invalid_value)

# to_list
@pytest.mark.parametrize('value, delimiter, result', [
    ("a,b,c,d", ",", ["a", "b", "c", "d"]),
    ("1:2:3", ":", ["1", "2", "3"]),
    ("tiger,slon,giraffe", ",", ["tiger", "slon", "giraffe"]),
    ("яблоко;банан;вишня", ";", ["яблоко", "банан", "вишня"]),
    ("apple banana cherry", " ", ["apple", "banana", "cherry"]),
    ("abc", ",", ["abc"]),
    ("a,,b,,c", ",", ["a", "", "b", "", "c"]),
    (",,,", ",", ["", "", "", ""]),
    ("2026,2025,2024", ",", ["2026", "2025", "2024"]),
    ("$^@,#%&,*()!", ",", ["$^@", "#%&", "*()!"])
])
def test_to_list_positive(value, delimiter, result):
    res = stringUtils.to_list(value, delimiter)
    assert res == result

@pytest.mark.parametrize('value, delimiter, result', [
    ("", ",", []),
    (" ", ",", []),
    ("abc", "", ["a", "b", "c"])
])
def test_to_list_negative(value, delimiter, result):
    res = stringUtils.to_list(value, delimiter)
    assert res == result

@pytest.mark.parametrize('invalid_value, delimiter', [
    (None, ","),
    ([], ","),
    ([1, 2, 3], ","),
    (123, ","),
    (True, ",")
])
def test_to_list_negative_invalid_type(invalid_value, delimiter):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.to_list(invalid_value, delimiter)

# contains
@pytest.mark.parametrize('value, symbol, result', [
    ("тигр", "т", True),
    ("elephant", "e", True),
    ("жираф", "а", True),
    ("apple", "l", True),
    ("банан", "н", True),
    ("дельфин", "z", False),
    ("tiger", "T", False),
    ("слон", "с", True),
    ("2026", "2", True),
    ("$^@", "$", True),
    ("😄", "😄", True),
    ("бабочка", "боч", True)
])
def test_contains_positive(value, symbol, result):
    res = stringUtils.contains(value, symbol)
    assert res == result

@pytest.mark.parametrize('value, symbol, result', [
    ("", "a", False),
    ("тигр", "", False)
])
def test_contains_negative(value, symbol, result):
    res = stringUtils.contains(value, symbol)
    assert res == result

@pytest.mark.parametrize('invalid_value, symbol', [
    (None, "a"),
    ("тигр", None),
    (123, "a"),
    ("тигр", 123)
])
def test_contains_negative_invalid_type(invalid_value, symbol):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.contains(invalid_value, symbol)

# delete_symbol
@pytest.mark.parametrize('value, symbol, result', [
    ("тигр", "т", "игр"),
    ("elephant", "e", "lphant"),
    ("жираф", "а", "жирф"),
    ("apple", "l", "appe"),
    ("банан", "н", "баа"),
    ("2026", "2", "06"),
    ("$^@", "$", "^@"),
    ("😄", "😄", ""),
    ("тигр", "z", "тигр"),
    ("тигр", "Т", "тигр"),
    ("Тигр", "Т", "игр"),
    ("бабочка", "боч", "бака")
])
def test_delete_symbol_positive(value, symbol, result):
    res = stringUtils.delete_symbol(value, symbol)
    assert res == result

@pytest.mark.parametrize('value, symbol, result', [
    ("", "a", ""),
    ("тигр", "", "тигр")
])
def test_delete_symbol_negative(value, symbol, result):
    res = stringUtils.delete_symbol(value, symbol)
    assert res == result

@pytest.mark.parametrize('invalid_value, symbol', [
    (None, "a"),
    ("тигр", None),
    (123, "a"),
    ("тигр", 123)
])
def test_delete_symbol_negative_invalid_type(invalid_value, symbol):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.delete_symbol(invalid_value, symbol)

# starts_with
@pytest.mark.parametrize('value, symbol, result', [
    ("тигр", "т", True),
    ("elephant", "e", True),
    ("жираф", "а", False),
    ("apple", "p", False),
    ("тигр", "Т", False),
    ("2026", "2", True),
    ("$^@", "$", True),
    ("😄", "😄", True),
    ("тигр", "ти", True)
])
def test_starts_with_positive(value, symbol, result):
    res = stringUtils.starts_with(value, symbol)
    assert res == result

@pytest.mark.parametrize('value, symbol, result', [
    ("", "a", False),
    ("тигр", "", True)
])
def test_starts_with_negative(value, symbol, result):
    res = stringUtils.starts_with(value, symbol)
    assert res == result

@pytest.mark.parametrize('invalid_value, symbol', [
    (None, "a"),
    ("тигр", None),
    (123, "a"),
    ("тигр", 123)
])
def test_starts_with_negative_invalid_type(invalid_value, symbol):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.starts_with(invalid_value, symbol)

# end_with
@pytest.mark.parametrize('value, symbol, result', [
    ("лев", "в", True),
    ("wolf", "f", True),
    ("2026", "6", True),
    ("!@#", "#", True),
    ("🎉", "🎉", True),
    ("книга", "ига", True),
    ("лев", "л", False),
    ("wolf", "w", False),
    ("лев", "Л", False)
])
def test_end_with_positive(value, symbol, result):
    res = stringUtils.end_with(value, symbol)
    assert res == result

@pytest.mark.parametrize('value, symbol, result', [
    ("", "a", False),
    ("лев", "", True)
])
def test_end_with_negative(value, symbol, result):
    res = stringUtils.end_with(value, symbol)
    assert res == result

@pytest.mark.parametrize('invalid_value, symbol', [
    (None, "a"),
    ("лев", None),
    (123, "a"),
    ("лев", 123)
])
def test_end_with_negative_invalid_type(invalid_value, symbol):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.end_with(invalid_value, symbol)

# is_empty
@pytest.mark.parametrize('value, result', [
    ("", True),
    (" ", True),
    ("   ", True),
    ("кот", False),
    ("cat", False),
    ("123", False),
    ("***", False),
    ("🐱", False),
    (" кот", False),
    ("кот ", False),
    (" кот ", False)
])
def test_is_empty_positive(value, result):
    res = stringUtils.is_empty(value)
    assert res == result

@pytest.mark.parametrize('invalid_value', [
    None,
    [],
    [1, 2, 3],
    123,
    True
])
def test_is_empty_negative_invalid_type(invalid_value):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.is_empty(invalid_value)

# list_to_string
@pytest.mark.parametrize('value, joiner, result', [
    ([], ", ", ""),
    (["mango"], ", ", "mango"),
    (["mango", "persimmon", "grape"], ", ", "mango, persimmon, grape"),
    ([1, 2, 3], ", ", "1, 2, 3"),
    (["fox", "rabbit"], "-", "fox-rabbit"),
    (["красный", "синий", "зелёный"], " | ", "красный | синий | зелёный"),
    ([100, 200, 300], "", "100200300"),
    (["a", "b", "c", "d", "e"], ", ", "a, b, c, d, e"),
    ([None, "test", 42], ", ", "None, test, 42"),
    ([True, False], "; ", "True; False")
])
def test_list_to_string_positive(value, joiner, result):
    res = stringUtils.list_to_string(value, joiner)
    assert res == result

@pytest.mark.parametrize('value, joiner, result', [
    ([], ", ", ""),
    ([], "-", "")
])
def test_list_to_string_negative(value, joiner, result):
    res = stringUtils.list_to_string(value, joiner)
    assert res == result

@pytest.mark.parametrize('invalid_value, joiner', [
    (None, ", "),
    ("строка", ", "),
    (123, ", ")
])
def test_list_to_string_negative_invalid_type(invalid_value, joiner):
    with pytest.raises((TypeError, ValueError, AttributeError)):
        stringUtils.list_to_string(invalid_value, joiner)