import math

def base_func():
    global result
    if selection == 0 or selection == 2:
        length = float(input(f'What is the lenght of the {value_needed}? '))
        result = functions[selection](length)
    elif selection == 1:
        length1 = float(input(f'What is the length of the first side? '))
        length2 = float(input(f'What is the length of the second side? '))
        result = functions[selection](length1, length2)
    else:
        result = functions[selection]()
    
def compute_area_square(side):
    # side = float(input('What is the length of the side of the square? '))
    area = side**2
    return 'The area of the circle is ' + str(area)

def compute_area_rectangle(side1, side2):
    # side1 = float(input('What is the length of the first side? '))
    # side2 = float(input('What is the length of the second side? '))
    area = side1 * side2
    return 'The area of the rectangle is ' + str(area)

def compute_area_circle(radius):
    # radius = float(input('What is the radius of the circle? '))
    area = math.pi * radius ** 2
    return 'The area of the circle is ' + str(area)

def quit_program():
    global valid
    valid = True
    return 'End of Line'
    
valid = False
invalid = True
result = None
values = ['side', 'sides', 'radius', 'nothing']
options = ['Square', 'Rectangle', 'Circle', 'Quit']
functions = [compute_area_square, compute_area_rectangle, compute_area_circle, quit_program]
while not valid:
    i = 0
    print('Which shape type do you have?\n')
    for item in options:
        i += 1
        print(f'{i}.) {item}')
    selection = int(input('Enter shape number: ')) - 1
    while invalid:
        if selection > (len(options)-1) or selection < 0:
            invalid = True
            print('please enter a correct value')
            selection = int(input('Enter shape number: ')) - 1
        else:
            invalid = False
    value_needed = values[selection]
    base_func()
    # result = functions[selection]()
    print(result)