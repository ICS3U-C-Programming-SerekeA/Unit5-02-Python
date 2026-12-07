#!/usr/bin/env python3
# created by: Sereke Asfeday
# created on: 05, December, 2026
# This program calculates the area of a triangle using the formula (base * height) / 2


def calc_area(base, height):
    # calculate area
    area = (base * height) / 2

    # output
    print("The area of the triangle is {} cm²".format(area))


def main():
    # input
    base_from_user = input("Enter the base (cm): ")
    height_from_user = input("Enter the height (cm): ")

    try:
        # convert to numbers
        base_from_user = float(base_from_user)
        height_from_user = float(height_from_user)

        # validation
        if base_from_user <= 0 or height_from_user <= 0:
            print("Base and height must be greater than 0.")
        else:
            calc_area(base_from_user, height_from_user)

    except ValueError:
        print("Invalid input. Please enter whole or decimal numbers.")

    # Finally block to thank the user for using the program>
    finally:
        print("Thank you for using the triangle area calculator!")


if __name__ == "__main__":
    main()
