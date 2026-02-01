
d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

keys = (1, 2, 3, 4, 5, 6)

user_key = int(input("Enter the key: "))

if user_key in keys:
    print("Value:", d[user_key])
else:
    print("Key not found")
5
