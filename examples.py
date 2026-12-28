import math
def calc_circumfrence_area():
    print(math.pi)
    R = int(input("enter a radius "))
    Perimeter = 2 * math.pi * R
    Area = math.pi * R * R
    print(f"the area of the circle is: {Area}")
    print(f"the perimeter of the circle is: {Perimeter}")



def calc_rectangle():
    number1 = 5   
    number2 = 7
    perimeter = (number1 + number2) * 2
    area = number1 * number2
    print(f"the area of the rectangle is: {area}")
    print(f"the perimeter of the rectangle is: {perimeter}")



def day_count():
    year = 365
    week = 7
    day = 1
    user_input = int(input("Choose a amount of days "))
    num_of_year = int(user_input / year)
    remain_day = user_input % year
    num_of_week =  int(remain_day/week)    
    remain_day2 = remain_day % week
    #print(num_of_year)
    #print(num_of_week)
    #print(remain_day2)
#day_count()


def int_sum():
    number1 = int(input("Choose a number "))
    number2 = int(input("Choose a second number "))
    sum = number1 + number2
    #print(sum)
#int_sum() 

def int_product():
    num1 = int(input("Choose a number "))
    num2 = int(input("Choose a second number "))
    product = num1 * num2
    #print(product)
#int_product()


def calc_avarage():
    item1 = int(input("How heavy is this item? "))
    number_of_item_1 = int(input("How much of this item do you have? "))
    item2 = int(input("How heavy is this other item? "))
    number_of_item_2 = int(input("How much of this item do you have? "))
    step1 = item1 * number_of_item_1
    step2 = item2 * number_of_item_2
    step3 = step1 + step2
    step4 = step3/(number_of_item_1 + number_of_item_2)
    print(step4)
#calc_avarage()



def print_salery():
    employee_ID = input("what would you want your ID to be? (10 characters or less, and greater than 3 characters) ")
    character_count = len(employee_ID)
    if  3 > character_count > 10:
        print("your ID is above 10 characters, or less that 3 characters")
        return                          
    employee_work_time = int(input("how much hours do you want to work? "))
    employee_salery = int(input("what is your salery/hr? "))
    salery = employee_work_time * employee_salery
    yearly_monthly = input("would you like your salery monthly or yearly? ")
    print(F"your {yearly_monthly} salery is U$ {salery}!, and your ID is {employee_ID}! ")
#print_salery()


def find_max():
    num1 = int(input("enter a number "))
    num2 = int(input("enter another number "))
    num3 = int(input("enter the last number "))
    maximum = max(num1,num2,num3)
    print(f"the maximum of the 3 numbers you picked is {maximum}!")
#find_max()

def find_max2():
    num1 = int(input("enter a number "))
    num2 = int(input("enter another number "))
    num3 = int(input("enter the last number "))
    maximum = 0
    if num1 > num2:
        maximum = num1
        if maximum < num3:
            maximum = num3
    else:
        maximum = num2
        if maximum < num3:
            maximum = num3
    print(f"the maximum of the 3 numbers you picked is {maximum}!")      
#find_max2()

def avarage_consumpion():
    distance = int(input("how much distance in miles are you going? "))
    fuel = int(input("how much gallons are you using? "))
    avrage_consumption = distance / fuel
    print(f" your avarage consumpsion is {avrage_consumption} miles!")
#avarage_consumpion()

def convert_seconds ():
    seconds = int(input("How much seconds do you want to convert? "))
    minutes = seconds / 60
    hours = minutes / 60
    print(f"you chose {seconds} seconds, and {minutes} minutes. and finally {hours} hours.")
#convert_seconds()
def Bhāskaras_Formula():
    varible_a = int(input("input a number for the A varible " ))
    varible_b = int(int(input("input a number for the B varible " )))
    varible_c = int(input("input a number for the C varible " ))    
    square_root_formula = math.sqrt(abs(varible_b*varible_b - 4*varible_a*varible_c))  
    positive_full_formula = (-varible_b + square_root_formula)/(2*varible_a)
    negative_full_formula = (-varible_b - square_root_formula)/(2*varible_a)
    print(f"the positive answer of the number you chose is {positive_full_formula}, and the negative answer is {negative_full_formula}")
#Bhāskaras_Formula()

def range():
    integer = int(input("please enter a number that is 0-80: "))
    if integer <= 0 or integer > 80:
        print("your number should be between 0-80, please re-enter")
        return
    if integer >= 0 and integer <= 20:
        print(f"{integer} is in the first range(0-20)")
    elif integer >= 21 and integer <= 40:
        print(f"{integer} is in the second range(21-40)")
    elif integer >= 41 and integer <= 61:
        print(f"{integer} is in the third range(41-60)")
    elif integer >= 61 and integer <= 80:
        print(f"{integer}  is in the fourth range(61-80)")
#range()

def sum_odd():
    sum  = 0
    num1 = int(input("enter a number "))
    num2 = int(input("enter another number "))
    num3 = int(input("enter a third number "))
    num4 = int(input("enter the fourth number "))
    num5 = int(input("enter the final number "))
    if num1 % 2 != 0:
        sum = sum + num1
    if num2 % 2 != 0:
        sum = sum + num2
    if num3 % 2 != 0:
        sum = sum + num3
    if num4 % 2 != 0:
        sum = sum + num4
    if num5 % 2 != 0:
        sum = sum + num5
    print(f"the sum of all the odd numbers you chose is {sum}")
#sum_odd()

def sum_even():
    sum = 0
    comma_seperated_input = input("enter numbers seperated with commas ")
    list_of_numbers = comma_seperated_input.split(",")
    for number in list_of_numbers:
        int_number = int(number)
        if int_number % 2 == 0:
            sum = int_number + sum
    print(f"the sum of all the even numbers you picked is {sum}")
#sum_even()

def triangle_perimeter(): 
    first_num = float(input("please enter a first number that can be a whole number or a decimal for your triangles perimeter "))
    second_num = float(input("please enter a second number that can be a whole number or a decimal for your triangles perimeter "))
    third_num = float(input("please enter a third number that can be a whole number or decimal for your triangles perimeter "))
    sum = first_num + second_num + third_num
    total = print(f"the perimeter of your triangle is {sum}!")
#triangle_perimeter()
    
def triangle_area():
    first_num = float(input("please enter a base for your triangle that can be a whole number or a decimal "))
    second_num = float(input("please enter a hight number for your triangle that can be a whole number or a decimal "))    
    area = (first_num*second_num)/2
    total = print(f"the area of your triangle is {area}!")
triangle_area()
