customer = input("Enter customer name: ")

item1 = input("Enter name of item 1: ")
item1_price = float(input("Enter price of item 1 (KZT): "))

item2 = input("Enter name of item 2: ")
item2_price = float(input("Enter price of item 2 (KZT): "))

num = int(input("Enter number of people: "))

subtotal = item1_price + item2_price

tip = subtotal * 0.1

total = subtotal + tip

per_person = total/num

print("="*30)
print("CAFE BILL".center(30))
print("="*30)
print("Customer : ", customer)
print(item1, " : ", item1_price, " KZT")
print(item2, " : ", item2_price, " KZT")
print("-"*30)
print("Subtotal : ", subtotal, " KZT")
print("Tip (10%) : ", tip, " KZT")
print("Total : ", total, " KZT")
print("Per person : ", per_person, " KZT")
print("="*30)
print("Tip included: ", (tip>0))
print("Bill over 5000 KZT: ", (total>5000))
