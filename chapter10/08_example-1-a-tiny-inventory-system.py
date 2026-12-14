"""Chapter 10: Dictionaries — Data with Labels
Example 1: A Tiny Inventory System

Example from "Python from Absolute Zero".
"""

stock = {"tea": 50, "sugar": 20, "rice": 35}

def sell(item, qty):
    if stock.get(item, 0) >= qty:
        stock[item] -= qty
        print(f"Sold {qty} {item}. Left: {stock[item]}")
    else:
        have = stock.get(item, 0)
        print(f"Cannot sell {qty} {item} - only {have} left!")

def restock(item, qty):
    stock[item] = stock.get(item, 0) + qty

sell("tea", 10)
sell("sugar", 25)
restock("coffee", 15)      # a brand-new product
sell("coffee", 5)
print(stock)
