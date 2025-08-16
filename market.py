
def calculate_bill(produce, shopping_list):
  total_cost = 0
  for item in shopping_list:
    if item in produce:
        item_price = produce[item]["price"]
        item_stock = produce[item]["stock"]
        
        if item_stock > 0:
            total_cost += item_price
            produce[item]["stock"] -= 1
            print(f"Adding {item} to the cart at price {item_price}.")
        else:
            print(f"Sorry, we are out of stock for {item} ")
    else:
        print(f"{item} is not available in the market.")

  return total_cost

produce = {
    "mango": {
        "price": 2500,
        "stock": 15
    },
    "orange": {
        "price": 1500,
        "stock": 20
    },
    "banana": {
        "price": 1000,
        "stock": 25
    }
}

shopping_list = ["mango", "orange"]

total_cost = 0

total_cost = calculate_bill(produce, shopping_list)

print(f"Your total bill is: UGX {total_cost}")

     