import math


def calculate_circle_area(radius):
    """Calculate the area of the circle
    :param: radius Get the radius of the circle from user in cm
    :return: area of the circle"""
    pi = math.pi
    area = pi * radius ** 2
    return area


def calculate_sphere_volume(radius):
    """Calculate the area of the circle
    :param: radius Get the radius of the sphere from user in cm
    :return: volume of the sphere"""
    pi = math.pi
    area = 4/3 * pi * radius ** 3
    return area


def calculate_bmi():
    """Calculate the BMI of user by collecting the user weight and height
    :return: Calculates the BMI of user"""
    weight = float(input('Enter the weight in kilograms: '))
    height = float(input('Enter the height in meters: '))
    bmi = weight / (height * height)
    return bmi


def calculate_hypotenuse():
    """Calculate the Hypotenuse of a right triangle by collecting
    the length of side a and b from the user
    :return: Gives the user the value of the """
    a = int(input('Enter the length of side A in cm: '))
    b = int(input('Enter the length of side B in cm: '))
    hyp = math.hypot(a, b)
    return hyp

 
