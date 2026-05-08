# dogrescue.py

dogs = []


def main():
    menu()


def menu():
    while True:
        print("\nDog Rescue")
        print("-----------")
        print("1. Add a Dog")
        print("2. View Dogs")
        print("3. Find Dog")
        print("4. Quit")

        choice = input("\nSelect a choice: ")

        if choice == "1":
            addDog()

        elif choice == "2":
            viewDogs()

        elif choice == "3":
            findDog()

        elif choice == "4":
            print("Goodbye")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


def addDog():
    print("\nAdd a Dog")

    name = input("Dog Name: ")
    breed = input("Dog Breed: ")
    age = input("Age: ")
    weight = input("Weight: ")

    dog = {
        "name": name,
        "breed": breed,
        "age": age,
        "weight": weight
    }

    dogs.append(dog)

    print("Dog added successfully")


def viewDogs():
    print("\nRescue Dogs")
    print("-----------------------------------------------------------------")
    print(f"{'Dog':<15}{'Breed':<30}{'Age':<10}{'Weight':<10}")
    print("-----------------------------------------------------------------")

    for dog in dogs:
        print(f"{dog['name']:<15}{dog['breed']:<30}{dog['age']:<10}{dog['weight']:<10}")


def findDog():
    search_name = input("\nEnter dog name to search: ")

    found = False

    for dog in dogs:
        if dog["name"].lower() == search_name.lower():
            print("\nFound", dog["name"])
            print("Breed:", dog["breed"])
            print("Age:", dog["age"])
            print("Weight:", dog["weight"])
            found = True

    if found == False:
        print("Sorry, unable to find", search_name)


main()
