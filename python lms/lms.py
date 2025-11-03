print("==================================================================================================")
print("LIBRARY MANAGEMENT SYSTEM")
print("==================================================================================================")
print("WELCOME TO THE LIBRARY MANAGEMENT SYSTEM OF OUR UNIVERSITY")
print("==================================================================================================")
def ahead():
    print("Press 1 for 101 Book Information")
    print("Press 2 for 102 Book Information")
    print("Press 3 for 103 Book Information")
    print("Press 4 for 104 Book Information")        
    print("Press 5 for 105 Book Information")
    print("==============================================================================================")
    a=int(input("Enter your choice:"))
    print("==============================================================================================")
    def book1():
            print("1. The Silent Horizon")
            print("Author: Amelia Brooks")
            print("Description: A thrilling sci-fi adventure that follows a lone astronaut trapped between galaxies, uncovering secrets of time and existence.")
            print("Price: ₹499")
            print("Launch Date: 14 February 2023")
    def book2():
            print("2. Whispers of the Banyan Tree")
            print("Author: Arjun Mehta")
            print("Description: A heartwarming tale set in rural India, exploring love, loss, and the timeless connection between humans and nature.")
            print("Price: ₹349")
            print("Launch Date: 21 August 2021")
    def book3():
            print("3. Code of Shadows")
            print("Author: Elena Carter")
            print("Description: A gripping techno-thriller where a hacker uncovers a government AI project that can rewrite human memories.")
            print("Price: ₹599")
            print("Launch Date: 9 May 2024")
    def book4():
            print("4. Beneath Crimson Waves")
            print("Author: Daniel Reyes")
            print("Description: A mysterious underwater expedition leads a group of scientists to a forgotten civilization buried beneath the ocean.")
            print("Price: ₹425")
            print("Launch Date: 3 November 2022")
    def book5():
            print("5. Letters to the Moon")
            print("Author: Kavya Sharma")
            print("Description: A poetic collection of letters written to the moon, expressing emotions of solitude, love, and healing through words.")
            print("Price: ₹299")
            print("Launch Date: 12 January 2020")
    if(a==1):
          book1()
    elif(a==2):
          book2()
    elif(a==3):
          book3()
    elif(a==4):
          book4()
    elif(a==5):
          book5()
    else:
          print("wrong choice")
    print("==============================================================================================")
    print("Would you like to Continue OR Exit")
    print("1. YES")
    print("2. NO")
    print("==============================================================================================")
    b=int(input("Enter your choice:"))
    print("==============================================================================================")
    if(b==1):
        ahead()
    elif(b==2):
        print("THANK YOU SO MUCH FOR VISITING THE LIBRARY")
        print("==========================================================================================")
    else:
        print("Wrong Choice")
ahead()