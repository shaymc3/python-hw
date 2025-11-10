

is_on = 1

while is_on == 1:
    user_input = input('enter a Browser name: ')

    user_input = user_input.lower()
    if user_input == "chrome":
        browser = "Chrome - Red"

    elif user_input == "firefox":
        browser = "FireFox - Blue"

    elif user_input == "edge":
        browser = "Edge - Yellow"
        
    else:
        browser = "Other - Green"

    print(browser)