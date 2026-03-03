import utilities


def main():
    # Calculations Program
    # Area of Circle, user to input radius in cm

    radius = float(input('Enter the radius of a circle in cm: '))
    area = utilities.calculate_circle_area(radius)
    print('The area of the circle is', area)

    # Area of a Sphere, user to input radius in cm
    radius = float(input('Enter the radius of sphere in cm: '))
    area = utilities.calculate_sphere_volume(radius)
    print('The volume of the sphere is ', area)

    # Collect the height and the weight (in Kilograms) of the user to
    # Calculate the user's BMI
    bmi = utilities.calculate_bmi()
    print('The Body Mass Index is ', bmi)

    # User enters the two sides of a right triangle to calculate the hypotenuse
    hyp = utilities.calculate_hypotenuse()
    print('The hypotenuse length of the right triangle is ', hyp)


if __name__ == '__main__':
    main()
