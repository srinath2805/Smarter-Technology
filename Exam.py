def sort ():
    width=int(input("Enter the width in cm: \n"))
    height=int(input("Enter the height in cm:\n"))
    length=int(input("Enter the length in cm: \n"))
    mass=int(input("Enter the mass in kg: \n"))
    volume=width*height*length
    bulked=(volume>=1000000) or (width>=150 or height>=150 or length>=150)
    heavy=mass>=20
    if bulked and heavy:
        print("REJECTED")
    elif bulked and heavy:
        print("SPECIAL")
    else:
        print("STANDARD")
sort()