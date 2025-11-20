#Pet Dogs Wiki

print("Welcome to the Pet Dogs Wiki!")
print("Here you can find information about my pet dogs and their infividual profiles.")

dogs_info = [
    {
        "name": "Buddy",
        "breed": "Golden Retriever",
        "age": 3,
        "favorite_toy": "Rubber Ball"
    },
    {
        "name": "Max",
        "breed": "German Shepherd",
        "age": 5,
        "favorite_toy": "Frisbee"
    },
    {
        "name": "Bella",
        "breed": "Labrador Retriever",
        "age": 2,
        "favorite_toy": "Squeaky Toy"
    }
]

#This section displays the profiles of inputed dog name by the user.
dog_name = input("Enter the name of the dog you want to know about: ")
print(breakline := "-" * 40)
found = False
for dog in dogs_info:
    if dog["name"].lower() == dog_name.lower():
        found = True
        print(f"Profile of {dog['name']}:")
        print(breakline := "-" * 40)
        print(f"Breed: {dog['breed']}")
        print(f"Age: {dog['age']} years")
        print(f"Favorite Toy: {dog['favorite_toy']}")
        break
if not found:
    print("Sorry, no information available for that dog.")
print(breakline := "-" * 40)
print("Thank you for visiting the Pet Dogs Wiki!")
