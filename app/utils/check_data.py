def  check_total_cost(input_data:int)->float:
    """
    
    """
    try:
        int(input_data)
    except:
        raise ValueError("Введено не числовое значение")
    if isinstance(input_data, float):
        raise ValueError("Неккоректное значение")
    if input_data == "":
        raise ValueError("Введено не числовое значение")
    if input_data<=0:
        if input_data == 0:
            raise ValueError("Количество должно быть больше 0")
        else:
            raise ValueError("Количество должно быть больше 0")
    if 1 <= input_data <= 100:
        return input_data * 10
    elif 101 <= input_data <=200:
        return input_data * 9
    elif 201<= input_data <=300:
        return input_data * 8
    else:
        return input_data * 7
