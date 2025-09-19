import pytest
from app.utils.check_data import check_total_cost

def test_check_total_cost_1():
    """
    Проверка для граниченых значений 1-100шт (1шт)
    :return:
    """
    input_data = 1
    expected_result = 10
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_65():
    """
    Проверка для диапазона значений 1-100шт
    :return:
    """
    input_data = 65
    expected_result = 650
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result
    

def test_check_total_cost_100():
    """
    Проверка для граниченых значений 1-100шт (100шт)
    :return:
    """
    input_data = 100
    expected_result = 1000
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_101():
    """
    Проверка для граниченых значений 101-200шт (101шт)
    :return:
    """
    input_data = 101
    expected_result = 909
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_135():
    """
    Проверка для диапазона значений 101-200шт
    :return:
    """
    input_data = 135
    expected_result = 1215
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result


def test_check_total_cost_200():
    """
    Проверка для граниченых значений 101-200шт (200шт)
    :return:
    """
    input_data = 200
    expected_result = 1800
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_201():
    """
    Проверка для граниченых значений 201-300шт (201шт)
    :return:
    """
    input_data = 201
    expected_result = 1608
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_240():
    """
    Проверка для диапазона значений 201-300шт
    :return:
    """
    input_data = 240
    expected_result = 1920
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_300():
    """
    Проверка для граниченых значений 201-300шт (300шт)
    :return:
    """
    input_data = 300
    expected_result = 2400
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_301():
    """
    Проверка для граниченых значений 301шт и больше (301шт)
    :return:
    """
    input_data = 301
    expected_result = 2107
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_350():
    """
    Проверка для диапазона значений 301шт и больше
    :return:
    """
    input_data = 350
    expected_result = 2450
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_check_total_cost_0():
    """
    Проверка числа введеного меньше 1 (0)
    :return:
    """
    input_data = 0
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    assert str(exc_info.value) == "Количество должно быть больше 0"

def test_check_total_cost_min1():
    """
    Проверка числа введеного меньше 1 (-1)
    :return:
    """
    input_data = -1
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    assert str(exc_info.value) == "Количество должно быть больше 0"

def test_check_total_cost_letters():
    """
    Проверка со строкой в качестве количества
    :return:
    """
    input_data = "fgu"
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    assert str(exc_info.value) == "Введено не числовое значение"

def test_check_total_cost_letters():
    """
    Проверка пустой строки в качестве количества
    :return:
    """
    input_data = " "
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    assert str(exc_info.value) == "Введено не числовое значение"

def test_check_total_cost_letters():
    """
    Проверка пустой строки в качестве количества
    :return:
    """
    input_data = ""
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    assert str(exc_info.value) == "Введено не числовое значение"

def test_check_total_cost_float():
    """
    Проверка дробного числа в качестве количества
    :return:
    """
    input_data = 2.5 
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    assert str(exc_info.value) == "Неккоректное значение"
    
    test_cases

test_cases = [
    (1, 10), # минимальное количество в первом диапазоне (1–100), 1*10=10
    (65, 650), # среднее значение в первом диапазоне, 50*10=500
    (100, 1000), # максимальное количество первого диапазона, 100*10=1000
    (101, 909), # минимальное значение второго диапазона (101–200), 101*9=909
    (135, 1215), # среднее значение второго диапазона, 150*9=1350
    (200, 1800), # максимальное количество первого диапазона, 200*9=1800
    (201, 1608), # минимальное значение второго диапазона (201–300), 201*8=1608
    (240, 1920), # среднее значение второго диапазона, 240*8=1920
    (300, 2400), # максимальное количество первого диапазона, 300*7=2400
    (301, 2107), # минимальное значение второго диапазона (301), 301*7=1920
    (350, 2450)# среднее значение второго диапазона, 350*7=2450
]

@pytest.mark.parametrize("input_data, expected_result", test_cases)
def test_check_total_cost_pr(input_data, expected_result):

    # Act
    actual_result = check_total_cost(input_data)
    
    # Assert
    assert actual_result == expected_result
    
    
expected_message= [
    (0, "Количество должно быть больше 0"),
    (-1, "Количество должно быть больше 0"),
    ("fgu", "Введено не числовое значение"),
    (" ", "Введено не числовое значение"),
    ("", "Введено не числовое значение"),
    (2.5, "Неккоректное значение")
]

@pytest.mark.parametrize("input_data, expected_message", expected_message)
def test_check_total_cost_no(input_data, expected_message):

    # Act
    with pytest.raises(ValueError) as excinfo:
        check_total_cost(input_data)

    # Assert
    # Проверяем, что текст ошибки совпадает с ожидаемым полностью
    assert str(excinfo.value) == expected_message
