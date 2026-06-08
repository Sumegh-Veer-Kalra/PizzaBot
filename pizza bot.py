print(" ")
print("Bot: Hello welcome to pizza zone! Here's some options please select first one to continue. Enjoy! You can only select one at a time. and once you selected your all items please say     'order' for ordering!!")

options = ["Menu" , "Cart" , "Leave"]

cart = []

bill = 0

print("Bot: " , options)

while True:
    pizza = ["classic pizza for ₹70" , "extra cheese pizza for ₹99" , "onion, tomato and capsicum pizza for ₹199" , "ultimate cheese pizza with coke for ₹349" , "small coke for ₹20" , "large coke for ₹60" , "medium coke for ₹35"]
    
    msg = input("You: ").lower()
    if "leave" in msg:
        print("Bot: Well..... OK bye enjoy ur day")
        break

    elif "menu" in msg:
        print("bot: " , pizza)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
    elif "cart" in msg:
        print("Bot: Here's your cart-" , cart , "Worth-" , bill)

    elif "order" in msg:
        print("Bot: order has been placed and here's what you ordered" , cart)
        print("And your bill is ₹" , bill)
        break

    elif "classic pizza" in msg or "classic" in msg:
        cart.append("Classic Pizza")
        print("Bot: classic pizza added to cart")
        bill += 70

    elif "extra cheese pizza" in msg or "extra cheese" in msg:
        cart.append("Extra cheese pizza")
        print("Bot: Extra cheese pizza added to cart")
        bill += 99

    elif "onion, tomato and capsicum pizza" in msg or "onion tomato and capsicum pizza" in msg or "onion tomato" in msg:
        cart.append("onion, tomato and capsicum pizza")
        print("Bot: Onion , tomato and capsicum pizza added to cart")
        bill += 199

    elif "ultimate cheese pizza with coke" in msg or "ultimate cheese" in msg:
        cart.append("ultimate cheese pizza with coke")
        print("Bot: Ultimate cheese pizza with coke added to cart")
        bill += 349

    elif "small coke" in msg:
        cart.append("small coke")
        print("Bot: Small coke added to cart")
        bill += 20

    elif "medium coke" in msg:
        cart.append("medium coke")
        print("Bot: Medium coke added to cart")
        bill += 35

    elif "large coke" in msg:
        cart.append("large coke")
        print("Bot: Large coke added to cart")
        bill += 60

    else:
        print("Bot: this option is not available please select from the given options")
        print("Bot: " , options)
