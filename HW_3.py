sentence = "Python is an interesting programming language"
print(len(sentence))
print(sentence[:10])
print(sentence[-10:])
print(sentence.replace("interesting", "powerful"))
text = sentence.replace("interesting", "powerful")
print(text.upper())
print(text.lower())
                        

name = input("name:")
surname = input("surname:")
age = int(input("age:"))
city = input("city:")
fav_lan = input("favourite language:")
hobby = input("hobby")

print("========= MY Profile =========")
print("")
print(f"name: {name} {surname}")
print(f"age: {age}")
print(f"city: {city}")
print(f"Favorite programming language: {fav_lan}")
print(f"Hobby: {hobby}")
print("")
print("==============================")

