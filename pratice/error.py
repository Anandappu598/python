def error_hand(num1 , num2):
    try:
        add = num1 + num2
        mul = num1 * num2
        div = num1 % num2
        print(add,mul)
    except (ZeroDivisionError,Exception) as e:
        print('error occured', e )
    finally:
        print('atlast executed')

error_hand(1,2)
error_hand(4,0)
error_hand(7 ,'me')

