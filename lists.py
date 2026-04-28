import random


""" print(shopping_list[1])

shopping_list[1] = "bananas" """

""" #len
print(f"We have {len(shopping_list)} items on the list.")
 """
""" #append = lisa
shopping_list.append(["flour", "sugar", "baking powder"]) """

#extend
""" shopping_list.extend(["flour", "sugar", "baking powder"]) """

#remove
""" shopping_list.remove("cheese") """

""" for item in shopping_list.copy( ):
    if item == "cheese":
        shopping_list.remove(item) """

#count
""" n = shopping_list.count("bread")

print(f"There are {n} bread items on the list") """

#asendamine indeksiga #index()
""" 
apple_index = shopping_list.index("apples")
shopping_list[apple_index] = "bananas" """

""" print(f"We have {len(shopping_list)} items on the list.") """
#Sorteerimine sort ()

#random
shopping_list =["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese" ]

random_item = random.choice(shopping_list)

print(random_item)

""" print(shopping_list)

shopping_list.sort(reverse=True)

print(shopping_list) """

#Reverse()
""" 
print(shopping_list)
shopping_list.reverse()
print(shopping_list)
 """


""" found = "milk" in shopping_list """

""" for item in shopping_list:
    if item == "soya milk":
        found = True
        break """

""" if found:
    print("Milk is already in the list.")
else: 
    print("Milk is not in the list.") """



# print(f"We have {len(shopping_list)} items on the list.")

""" for item in shopping_list:
    print(item) """