shopping_list = ["Milk", "Bread", "Eggs"]

print(shopping_list[0])

shopping_list[1] = "Butter"

shopping_list.append("Cheese")

shopping_list.remove("Milk")

print("Number of items:", len(shopping_list))

print("Shopping list:")

for item in shopping_list:
    print(item)