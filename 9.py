one=input("Собака короткошерстной породы?").lower()
if one=="да":
    two=input("Рост собаки менее 50 см?").lower()
    if two=="да":
        three=input("У собаки короткий хвост?").lower()
        if three=="да":
            print("английский бульдог")
        else:
            four=input("У собаки длинные уши?").lower()
            if four=="да":
                print("гончая")
            else:
                five=input("У собаки короткое тело?").lower()
                if five=="да":
                    print("мопс")
                else:
                    print("чихуахуа")
    else:
        three=input("Собака весит более 50кг?").lower()
        if three=="да":
            print("датский дог")
        else:
                print("фоксхаунд")
else:
    two=input("Рост собаки менее 50 см?").lower()
    if two=="да":
        three=input("У собаки доброжелательеый характер?").lower()
        if three=="да":
            print("кокер-спаниэль")
        else:
            print("ирландский сеттер")
    else:
        three=input("У собаки рост менее 70 см?").lower()
        if three=="да":
            four=input("У собаки длинные уши?").lower()
            if four=="да":
                print("большой вандейский грифон")
            else:
                print("колли")
        else:
            four=input("Окрас рыжий с белыми отметинами?").lower()
            if four=="да":
                print("сенбернар")
            else:
                five=input("Белоснежный окрас?").lower()
                if five=="да":
                    print("ирландский волкодав")
                else:
                    print("ньюфаундленд")