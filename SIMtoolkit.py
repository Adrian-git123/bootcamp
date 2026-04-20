
#Write a python script that does the following:
    #Takes three inputs - angle1, angle2,  angle3
    #assertain that the three angles add up to 180 degrees
    #categorizes them into one of the following types of triangles:
        #Equilateral triangle - all angles are equal
        #Isosceles triangle - two angles are equal
        #Scalene triangle - all angles are different
        #Right-angled triangle - one angle is 90 degrees
    #Returns the type of triangle based on the angles provided(Returns to the user)

print("This is a program to categorize triangles based on the angles you input.")

angle1 = int(input("Angle 1: "))
angle2 = int(input("Angle 2: "))
angle3 = int(input("Angle 3: "))
sumof__angles = angle1 + angle2 + angle3
print(sumof__angles)

if sumof__angles != 180:
    print("Please input the correct dimensions")
else:
    if angle1 == angle2 == angle3:
        print("This is an equilateral triangle")
    elif angle1 == angle2 or angle1 == angle3 or angle2 == angle3:
        print("This is an isosceles triangle")
    elif angle1 == 90 or angle2 == 90 or angle3 == 90:
        print("The triangle is a right-angled triangle")
    else:
        print("The triangle is a scalene triangle")
        