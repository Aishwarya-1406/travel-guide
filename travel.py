print(" VIVRE ET VOYAGE ")
import random

# Travel quotes
quotes = [
    "Cover the earth before it covers you",
    "Sunsets, Palmtrees and forever memories",
    "To travel is to live",
    "Live your life by a compass, not a clock",
    "Your wings already exist all you have to do is fly",
    "BONVOYAGE"
]
print(random.choice(quotes))

# User registration
users = {}
print("To further proceed enter your details")

name = input("Enter your name: ")
email = input("Enter your email id: ")
phone = int(input("Enter phone number: "))
dob = input("Enter date of birth: ")
gender = input("Enter your gender: ")
insurance = input("Do you need travel insurance (yes or no): ")
password = input("Enter password: ")
username = input("Enter username: ")

user_data = [name, email, phone, dob, gender, insurance, password]
users[username] = user_data

print("Welcome", name)

# Main menu
pay = 0
print("\nWhat kind of holiday do you prefer?")
print("1. ADVENTURE")
print("2. WILDLIFE") 
print("3. PILGRIMAGE")
print("4. NATURE")
print("5. BEACH HOLIDAY")
print("6. FESTIVITIES")
print("7. HISTORICAL")

ch = int(input("Please enter your choice: "))

if ch == 1:  # ADVENTURE
    print("\nPLACES FOR ADVENTURE LOVERS:")
    print("1. MOTORCYCLE RIDE - SHIMLA TO LEH")
    print("2. SKYDIVING - MYSORE, KARNATAKA")
    print("3. FLYBOARDING - GOA")
    print("4. MOUNTAIN BIKING - SIKKIM")
    
    ch1 = int(input("Please enter choice: "))
    
    if ch1 == 1:  # Shimla to Leh
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST AND LUNCH + FREE RIDE: ₹50,000 PER PERSON")
        print("2. 7 DAYS + 8 NIGHTS + COMPLIMENTARY BREAKFAST, LUNCH AND DINNER + FREE RIDE + CAMP FIRE: ₹100,000 PER PERSON")
        
        ch11 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch11 == 1:
            pay = k * 50000
        else:
            pay = k * 100000
        print("TOTAL COST:", pay)
        
    elif ch1 == 2:  # Skydiving
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST + FREE TOUR: ₹40,000 PER PERSON")
        print("2. 6 DAYS + 7 NIGHTS + COMPLIMENTARY BREAKFAST + FREE TOUR + FREE GUIDE: ₹120,000 PER PERSON")
        
        ch12 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch12 == 1:
            pay = k * 40000
        else:
            pay = k * 120000
        print("TOTAL COST:", pay)
        
    elif ch1 == 3:  # Flyboarding
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST + FREE TOUR: ₹45,000 PER PERSON")
        print("2. 6 DAYS + 5 NIGHTS + COMPLIMENTARY BREAKFAST + FREE TOUR + BIKE RIDE: ₹130,000 PER PERSON")
        
        ch13 = int(input("Enter your choice: "))
        k = int(input("Enter the number of persons: "))
        
        if ch13 == 1:
            pay = k * 45000
        else:
            pay = k * 130000
        print("TOTAL COST:", pay)
        
    elif ch1 == 4:  # Mountain Biking
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST + FREE SOUVENIRS + FREE HORSE RIDES: ₹50,000 PER PERSON")
        print("2. 6 DAYS + 5 NIGHTS + COMPLIMENTARY BREAKFAST + FREE TOUR + FREE SOUVENIRS + FREE HORSE RIDES: ₹110,000 PER PERSON")
        
        ch14 = int(input("Enter your choice: "))
        k = int(input("Enter the number of persons: "))
        
        if ch14 == 1:
            pay = k * 50000
        else:
            pay = k * 110000
        print("TOTAL COST:", pay)

elif ch == 2:  # WILDLIFE
    print("\nPLACES FOR WILDLIFE LOVERS:")
    print("1. KAZIRANGA NATIONAL PARK, ASSAM")
    print("2. HEMIS NATIONAL PARK, LEH, JAMMU AND KASHMIR")
    print("3. MAHATMA GANDHI MARINE NATIONAL PARK, PORT BLAIR, ANDAMAN ISLANDS")
    
    ch2 = int(input("Please enter your choice: "))
    
    if ch2 == 1:  # Kaziranga
        print("\nAVAILABLE PACKAGES:")
        print("1. 4 DAYS, 3 NIGHTS + COMPLIMENTARY BREAKFAST: ₹25,000 per person")
        print("2. 6 DAYS, 7 NIGHTS + COMPLIMENTARY BREAKFAST: ₹40,000 per person")
        
        ch21 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch21 == 1:
            pay = k * 25000
        else:
            pay = k * 40000
        print("Total cost:", pay)
        
    elif ch2 == 2:  # Hemis
        print("\nAVAILABLE PACKAGES:")
        print("1. 3 DAYS, 4 NIGHTS + COMPLIMENTARY BREAKFAST: ₹40,000 per person")
        print("2. 6 DAYS, 5 NIGHTS + COMPLIMENTARY BREAKFAST: ₹50,000 per person")
        
        ch22 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch22 == 1:
            pay = k * 40000
        else:
            pay = k * 50000
        print("Total cost:", pay)
        
    elif ch2 == 3:  # Marine Park
        print("\nAVAILABLE PACKAGES:")
        print("1. 4 DAYS, 3 NIGHTS + COMPLIMENTARY BREAKFAST: ₹10,000 per person")
        print("2. 6 DAYS, 7 NIGHTS + COMPLIMENTARY BREAKFAST: ₹25,000 per person")
        
        ch23 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch23 == 1:
            pay = k * 10000
        else:
            pay = k * 25000
        print("TOTAL COST:", pay)

elif ch == 3:  # PILGRIMAGE
    print("\nPLACES OF PILGRIMAGE:")
    print("1. CHARDHAM PACKAGE")
    print("2. KASI YATRA")
    print("3. TIRUPATI")
    print("4. RAMESWARAM")
    
    ch3 = int(input("Please enter your choice: "))
    
    print("\nPACKAGES AVAILABLE:")
    print("1. 5 DAYS + 4 NIGHTS + COMPLIMENTARY BREAKFAST: ₹25,000 PER PERSON")
    print("2. 6 DAYS + 5 NIGHTS + COMPLIMENTARY BREAKFAST + BUS RIDES: ₹13,000 PER PERSON")
    
    package_choice = int(input("Which package: "))
    k = int(input("Enter the number of people: "))
    
    if package_choice == 1:
        pay = k * 25000
    else:
        pay = k * 13000
    print("TOTAL COST:", pay)

elif ch == 4:  # NATURE
    print("\nPLACES FOR NATURE LOVERS:")
    print("1. COORG, KARNATAKA")
    print("2. ZIRO, ARUNACHAL PRADESH") 
    print("3. KHAJJIAR, HIMACHAL PRADESH")
    
    ch4 = int(input("Please enter your choice: "))
    
    if ch4 == 1:  # Coorg
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS, 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹10,000 per person")
        print("2. 6 DAYS, 7 NIGHTS + COMPLIMENTARY BREAKFAST: ₹20,000 per person")
        
        ch41 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch41 == 1:
            pay = k * 10000
        else:
            pay = k * 20000
        print("Total cost:", pay)
        
    elif ch4 == 2:  # Ziro
        print("\nPACKAGES AVAILABLE:")
        print("1. 5 DAYS, 6 NIGHTS + COMPLIMENTARY BREAKFAST: ₹30,000 per person")
        print("2. 4 DAYS, 3 NIGHTS + COMPLIMENTARY BREAKFAST: ₹45,000 per person")
        
        ch42 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch42 == 1:
            pay = k * 30000
        else:
            pay = k * 45000
        print("Total cost:", pay)
        
    elif ch4 == 3:  # Khajjiar
        print("\nAVAILABLE PACKAGES:")
        print("1. 4 DAYS, 5 NIGHTS + COMPLIMENTARY BREAKFAST: ₹35,000 per person")
        print("2. 7 DAYS, 6 NIGHTS + COMPLIMENTARY BREAKFAST: ₹50,000 per person")
        
        ch43 = int(input("Enter your choice: "))
        k = int(input("How many people: "))
        
        if ch43 == 1:
            pay = k * 35000
        else:
            pay = k * 50000
        print("TOTAL COST:", pay)

elif ch == 5:  # BEACH HOLIDAY
    print("\nPLACES FOR BEACH HOLIDAY:")
    print("1. GOA")
    print("2. GOKARNA, KARNATAKA")
    print("3. PONDICHERRY")
    print("4. KOVALAM")
    
    ch5 = int(input("Please enter your choice: "))
    
    if ch5 in [1, 2]:  # Goa or Gokarna
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹45,000 PER PERSON")
        print("2. 6 DAYS + 5 NIGHTS + COMPLIMENTARY BREAKFAST + BIKE RIDE: ₹130,000 PER PERSON")
        
    elif ch5 == 3:  # Pondicherry
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST + FREE TOUR: ₹45,000 PER PERSON")
        print("2. 6 DAYS + 5 NIGHTS + COMPLIMENTARY BREAKFAST + FREE TOUR OF AUROVILLE: ₹100,000 PER PERSON")
        
    else:  # Kovalam
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹45,000 PER PERSON")
        print("2. 6 DAYS + 5 NIGHTS + COMPLIMENTARY BREAKFAST + PADMANABHASWAMY TEMPLE: ₹100,000 PER PERSON")
    
    package_choice = int(input("Enter your choice: "))
    k = int(input("Enter the number of persons: "))
    
    if package_choice == 1:
        pay = k * 45000
    else:
        if ch5 in [1, 2]:
            pay = k * 130000
        else:
            pay = k * 100000
    print("TOTAL COST:", pay)

elif ch == 6:  # FESTIVITIES/CULTURE
    print("\nPLACES OF CULTURE:")
    print("1. KHAJURAHO")
    print("2. LUCKNOW")
    print("3. RAJASTHAN")
    print("4. KERALA")
    
    ch6 = int(input("Please enter your choice: "))
    
    if ch6 == 1:  # Khajuraho
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹30,000 PER PERSON")
        print("2. 4 DAYS + 3 NIGHTS + COMPLIMENTARY BREAKFAST + CUISINE TRIALS: ₹50,000 PER PERSON")
        
        ch61 = int(input("Enter your choice: "))
        k = int(input("Enter the number of persons: "))
        
        if ch61 == 1:
            pay = k * 30000
        else:
            pay = k * 50000
        print("TOTAL COST:", pay)
        
    elif ch6 == 2:  # Lucknow
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹29,000 PER PERSON")
        print("2. 4 DAYS + 3 NIGHTS + COMPLIMENTARY BREAKFAST + CUISINE TRIALS: ₹50,000 PER PERSON")
        
        ch62 = int(input("Enter your choice: "))
        k = int(input("Enter the number of persons: "))
        
        if ch62 == 1:
            pay = k * 29000
        else:
            pay = k * 50000
        print("TOTAL COST:", pay)
        
    elif ch6 == 3:  # Rajasthan
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹40,000 PER PERSON")
        print("2. 4 DAYS + 3 NIGHTS + COMPLIMENTARY BREAKFAST + CUISINE TRIALS: ₹60,000 PER PERSON")
        
        ch63 = int(input("Enter your choice: "))
        k = int(input("Enter the number of persons: "))
        
        if ch63 == 1:
            pay = k * 40000
        else:
            pay = k * 60000
        print("TOTAL COST:", pay)
        
    else:  # Kerala
        print("\nPACKAGES AVAILABLE:")
        print("1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹29,000 PER PERSON")
        print("2. 4 DAYS + 3 NIGHTS + COMPLIMENTARY BREAKFAST + CUISINE TRIALS: ₹50,000 PER PERSON")
        
        ch64 = int(input("Enter your choice: "))
        k = int(input("Enter the number of persons: "))
        
        if ch64 == 1:
            pay = k * 29000
        else:
            pay = k * 50000
        print("TOTAL COST:", pay)

elif ch == 7:  # HISTORICAL
    print("\nTOURIST ATTRACTIONS:")
    print("1. AGRA")
    print("2. OOTY")
    print("3. MUMBAI")
    print("4. DELHI")
    print("5. KOLKATA")
    
    ch7 = int(input("Please enter your choice: "))
    
    destinations = {
        1: ("AGRA", "SPECIAL 'HEAVEN ON WHEELS' TRAIN RIDE"),
        2: ("OOTY", "SPECIAL FLOWER GARDEN TRAIN RIDE"),
        3: ("MUMBAI", "SPECIAL MARINE DRIVE TOUR"),
        4: ("DELHI", "PARLIAMENT HOUSE TOUR"),
        5: ("KOLKATA", "HOWRAH BRIDGE TOUR")
    }
    
    if ch7 in destinations:
        dest_name, special_feature = destinations[ch7]
        print(f"\nPACKAGES AVAILABLE:")
        print(f"1. 3 DAYS + 2 NIGHTS + COMPLIMENTARY BREAKFAST: ₹45,000 PER PERSON")
        print(f"2. 4 DAYS + 3 NIGHTS + COMPLIMENTARY BREAKFAST + {special_feature}: ₹70,000 PER PERSON")
        
        package_choice = int(input("Enter your choice: "))
        k = int(input("Enter the number of persons: "))
        
        if package_choice == 1:
            pay = k * 45000
        else:
            pay = k * 70000
        print("TOTAL COST:", pay)

else:
    print("Invalid choice! Please select a valid option.")

print(f"\nThank you for using our travel booking system!")
print(f"Your final booking cost is: ₹{pay}")
