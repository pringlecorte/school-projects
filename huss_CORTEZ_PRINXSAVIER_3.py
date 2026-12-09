import random
import time

     

DOUGH = 500
CHEESE = 500
TOMATO = 500
MEAT = 500
DRINKS = 500
POTATO = 500
MONEY = 50000

# renovation multiplier
STORE_LEVEL = 1

build_messages = [
    "someone bulldozed the wrong house",
    "Tim stole Frank's lunch",
    "Someone started playing project sekai",
    "someone started an amongus match (i joined)",
    "someone decided it was a great idea to try to jump into drying cement (he's alive)",
    "what happens when u link hands with another person when u touch a live wire (dont try it at home)",
    "someone shouted that Miku Nakano was in town so he hussed hussed hussed out of here"
]

# to make pizzas
def pizza(dough, cheese, tomato, meat):
    global MONEY
    typer("----------------------------------------- \nPizza Maker \n-----------------------------------------", 0.05)

    pizzas = False
    
    while not pizzas:
        typer("What kind of pizza? (Cheese or Pepperoni): ", 0.05, False)
        pizzas = input("")

        if pizzas.lower() == 'cheese':
            typer("PRINX THE DEV: lowk my favorite", 0.05)
            

        elif pizzas.lower() == 'pepperoni':
            typer("Tomoe: :P", 0.05)

            if meat >= 5 and dough >= 5 and cheese >= 5 and tomato >= 5:
                meat -= 5
                MONEY += money_add(120)
            else:
                forgot("MEAT")
                return dough, cheese, tomato, meat

        else:
            print("Unknown recipe")
            pizzas = False
    
    if dough >= 5 and cheese >= 5 and tomato >= 5:
        dough -= 5
        cheese -= 5
        tomato -= 5
        
        if pizzas.lower() == 'cheese':
            MONEY += money_add(100)
    else:
        if dough < 5:
            forgot("DOUGH")
        if cheese < 5:
            forgot("CHEESE")
        if tomato < 5:
            forgot("TOMATO")
        return dough, cheese, tomato, meat

    typer(f"You walk up to Jacob Bartoli to ask him to make a {pizzas.upper()} pizza", 0.05)
    typer("He pulls up his phone and starts recording and talking to it.", 0.05)
    typer("It seems he's recording a new video (go watch Doughtoli guys)", 0.05)
    typer("Woahh he's got the moves with swinging the pizza around", 0.05)
    typer("Into the oven it goes", 0.05)

    typer("""                                                                                                                                                                                                                                  
                                                           ░▒▓▓▓▓▒▒▒░▒░▒░▒▓▒▒▒▒▒▒▒▒▒▓▓░                                                                
                                                     ░█▓█▓▒▒░░░░▓▓▓█▓░▒▓█▓█████░░░░░░░░▒▒▒▒▒░                                                          
                                                  ▓███▓▒▓░▒▓░░░ ░▓▓▓▒▒▒██▒░█▒▓█▒▒▒▓██░░░░░▒▒▒▓▓▓▓░                                                     
                                               ▓█▓█▓▓▒█▓█▒▒░░▒▓░░▓███▓░░░▒░░░▓░░░█▓█▓░░▓█▒██▓█▒░▓▓░▒▓                                                  
                                            ░██▓▓▒░█▒▓▓░░░░▒░░░░░▒███▒░░░█████████░▒░▒▒░ ▓▒░▒▒▒░░▒▓▓▓▒░░                                               
                                           █▓▓▓▒░░▒█▓▓▓░░▒░  ▒░░░ ░░▒░▒▓███████████▒▒▒█░░▒ ░░░▒░█▓█░▓▒▒▓░▒                                             
                                         ▒▓▓▒░░░▓██░░▒██████▒▓▓▓▓▓▓▒▓░░▓█████▓██████▓▒▒░░▒░░░░░░░▒▒▓▒█▓▒░▒░░                                           
                                        ▓▒▒▒▓░▒▓█▒░▒██████████░░▒▓██▒█▒██████████▓███▓▓▓░▒████████▓░░░██▒░░░░                                          
                                      ░▒▒░▓█▒░░▒▓█░████████████░░░░░░░▒▓▓█▓████████▒▒█▒▒▒███████▓█▓█ ▒ ▒▒▓▒▒░░░                                        
                                     ▓▓▒░░▒▒▓░░▒▒▓█▓███▒███████░▒░▒▒░ ░▒▒▓▓███████▓▓█▓██▓███████████▒▒░░░▒▒▒░░░▒                                       
                                    █▓▒▓▓▓░░▒░░▒▓▓░███████████▓▓░░░░░░░░▒▒░▓░▒█░░░░▒█░▒░████▒▓████████▒░▒░▒░░░░▓▓░                                     
                                   ▓▓░▒░██░  ▒▒▒░░▒▒██████████▒▒▒░░▒███████▓░▓▓░░░░  ░░░▓▓██████████▓▒▒▒█▓░▒░░▒░░░▓                                    
                                  ▓▒░█░░▒▒░░░░░▓░░ ░▒░█████▒░▒▒░░░███████████░▒░ ░▒▓▓▓▓▒▒▓██████▒█▒░░▓░░▒░░▓▓░░░▒▓▒▓                                   
                                 ▓▒░█▒ ░  ░░░░░ ░▓▓▒▒█▒▓█▓▒▓░▓▒░░▓███▓████████░░▒▓▓▓▓▒▓▓▓▒░ ░▒░▓▒░░ ░░░░ ░░█▓░▒▒▒▒▓▓▓                                  
                                ▓█▒▒▓░░░░█▓█████▓▒▓▓░░░▒███░░░░░▒▓███████████▓░░░▒▓█▓█░ ░▒░░░ ░▓▓▓██░▒▓░░░   ░░▓▓▒▒▒▒▓                                 
                               ▓▒▓░▓▓░░▒▓██████████▒░░░░░▓░░░░▒▓░▒▓██████████▒▒▒▒░░▒█▒░░█████░░░░░░░░░░░░░▓░░░░█▓█▓▓▒▒░                                
                              ▓▒░░░░▓▒░▓▓████▓██████░░░░▓▒▓▒░░░░░▓▓█████████▒░▓▓▒▓▒░░░█████████░░░░░▒████████ ░  ▒█▓▓▒▒                                
                             ▒▓░░ ▒░░▒▒▓▓███████████▒░░████████░░░░░░░████▒▓█▒░▓▓░░░▒█▓████▓████░░░███████████▒░▓░▒█▒█▓▓                               
                            ░▓▓▒░ ░░▓█▒▒████████████▒███████████░ █▒▒▓▓▒░░░░░░░▒███░▒█▓▓█████████▒▓████████████▓░▓▒█▓▒░▒                               
                            ▓▓▒▒▒░▒▓▓▒░░███████████▒▒███████████▓░▓▓▓▒███▓░▒░ ░░░▒▒▒░████████████▒████████████▓█░░░█░▒▓▒▓                              
                            ▓▓▒███▓▒▓▓▓░░▒████████▓▒▓████████████▒░░▒▓██░▓▓▒▒▒▒░░▒░░▒▓▓███▓█████▒░█████████████▒▒▓░█▓░▓▓▓                              
                            █▓█▒▒░█▓▒▒ ░▒▒░▒░ ▓▒░░░▓▓███▓████████░▒░░░▒▒▒██████▒▒░░░░▓▒███████▓▓▒░▒█▓███▓█████▒░▓██▒░░░▒▒                              
                            █▓▒▓██▓▒▓▓▓▓▒░▓▓▓▓▓▓░▒█▓▒▓███████████░ ░░▒▒██████████▓▓▓░▒▒▒▓▒▓▓▓░░░▒░░░ ░█████▓▒▒▒░░▒▒░▒░░░░▒                             
                            ▓▓▒█▓▒▒▒▒░░░░░░░▒▓█▓▓▓░▒▓▓▒▓██████▒░░░▒░░███████████████▒░░░  ░▓▒░░░▒░░░░░ ░░█▓▒░░░▓░▒▓▒▓░░░░░                             
                            ▓▓▒██▓▓▒░░▒▒███████▓░▓▓▒▒▓░░░▒▒░▒░░▒▒░▒▒░█████████████░░░░░▓░███████░░▒▓█░ ▓▒█▒▒░░░░░░░█▓▒░░░▒                             
                            ░▓░█▒▒░░ ▒███████▓██▓▒░░░▓░░░░▒▓▒▓▓▒▒░░▒▒█████████████▒▓░ ░██████▒████░░▒░░░ ░▓▓███▒░█▓██▓▒▒░░                             
                             ▓▒▓███▓▒████████▓███░▓░ ░ ░▒▒█████████░░░█████████▓█▒██▒▓█████████████▒▒▒░▓█████████▓▒█▓█▓▓▒                              
                             █▒█▒██░░████████▓███▓░░░░░░▓██████████▓▒░▒▒████████▒▓░░░██████████████▓░░▓█████████████▒▓▓▓░                              
                             ██▒▓▓██▓████████▓████░░░░░░████████████▓░░░▒▒▒▒░░░░░░▒▒░█████████████▓▓▒▒█████▓█▓█████▒▓█▓▓                               
                              █░█▓▓█▒░██████████▒▓░█▓░░░████████████░▒░░░ ░░▒▒░░▒▓▒▓▒░░██████████▓▒▒███▓███████████▓▒▒▒▓                               
                              █▒▓▓░░░▒▒░▓██████░░▓▒░▒▒▓▓████████████░░▒▒░▓██████░▓█▒░░░▒██▓█████▒▒░░░▓████████████▒█▒▓▓                                
                              ▓█▓█░ ▓▓▓░░░░░▒▓▒▓▓██▒░▒▓▒▓█████████▓▒▓██▓█▓██▒████▓░░▒░░███▒░░░▓▒░░▒█▒██░█▓▓██████▒▒█▓▓▓                                
                               █▓░▒▓▒██▒▒▒░░▒████████▒░░░░░▒██████▓▒▓█▓████████████▒▓▓████▓▒█▓░▓░░▒█▓▓▓██▓█░  ░  ▒██░▓                                 
                                █▒▒▒▓█▒▓░▓▒▒██████████▒▓▒▒▒▒▒░▒▒▓▓▓██▒█████████████░█▓▒▒███░░░▒██████▓ ███▒▒▓▒▓█▓░█▒▒                                  
                                ░█▓░▓▒░░░░███████████▓████▓█▒░░░ ░█▓▒▓█████████████▒░▓▒▓░░▒░▓▓█████████▓████▓▒▓█▒█▒▒▒                                  
                                 ▓▓▒░░▓▒░░██████████████░▒▒▓█▒░░▓▒░ ░░▓▓██████████░▒▒▒▓█▓░▒▒▓████████████████▒███░▒▓                                   
                                  ██▓▓█▓░▒█████████████▓░██▓▓█▒▓░▒█▒█░░░█████████▓░░░░░▒░░░██████▓███████▓░▒▓█░░▓▒░                                    
                                   ██▒░▒░░▒██████████▒█▓░░░ ▒████▓▒░░░░░░▒██▒▒░▓░▒▓▓▒░▒▒░░▒▒▓████████████▓▓███▓░▒                                      
                                    █▓▓▓▒░▒░▓████████▓░░▒▒▓█████████ ░▒░░░▓░▒▓███████████▒▒▒░██▓████████▒█▒▒░░▒▓                                       
                                     █▓█▓░▒▓▓▒▓▓▒▒▒░░░░▓░▓███████████▒▓▒░░░░▒████████████▒░░░░▓██▓▓███▓▓▓▓░░▒▓▓                                        
                                      ▓███▓▒▒▒█░▒░░▒▓▓░█▓█████████████░▒▒░░░██████████████▒▒░░▓▒▒▓▓▒░███░░░▒▓                                          
                                        ░███▓▒▒▒░▒▓███▓░▒██████████▓██▒░▒▒░▒▒█████████████ ░░▓▓▓▓█▒▓█▓░░░░▓▓                                           
                                          ███▓░▒████▒░░███████████████▒░▓█▒░░██████▓█████▒ ░░░▒░ ░▒▓▒▓▓██▓                                             
                                            ░██▓░▒▓█▓█░░▓█▓██████▓█▓▓▒░▒▒░░▓▒███████████▓▒░▒▓░▒█▓░ ░░▒▓▓▓                                              
                                               ██▓░░░▒▓█████▓▓▓▓▓▒▒▒▒░░░██▓▓░░░░░▒█▓▒▓░▒░▓███▓░░░░▒▓█▓░                                                
                                                  ███▓░░░░▓█▒▓▒▒▒░▒▒░░░░░▓█▒▒░░▒█░░▓░▒▒▒██▒░░▓▒▒▓███                                                   
                                                    ░██▓▓▓░░▒░░███▓███▓▓▓░▓▒▓████▓▒▒▓░░░░▒▓▓█████                                                      
                                                        ██▓▓▓▒░░░░░░░▒▒▒░░░░░░ ░░▒▒▒▓▓███████                                                          
                                                            ████▓▓▓▓▓▓▒░▓▒▓▓▓▓▓▓███████▒                                                               
                                                                    ░████▓▒░                                                                                                                                                  
""", 0.005)
    typer("You hear a small ding and before you can grab it, Jacob grabs it, shows it to the camera while cutting and says", 0.05)
    typer("'Thats just another way, we do it BETTER'", 0.05)
    return dough, cheese, tomato, meat


# buying action (depends on what u are buying)
def buying(item, price, quantity, money):
    if (money - (price * quantity)) < 0:
        typer("Shoko: Not enough money!!", 0.05)
        return money, item
    print("")
    typer("---------------------------", 0.05)
    money -= price * quantity
    item += 100 * quantity

    typer(f"Receipt:"
        f"\nTotal Price: {price * quantity}"
        f"\n---------------------------", 0.05)
    typer("Shoko finishes putting everything in the bag", 0.05)
    return money, item


# generic warning for lack of item when u are lacking
def forgot(item):
    typer(f"Tomoe: Senpai!! Did Sara not tell you?? You forgot to restock the {item} again!!", 0.05)

# income adder
def money_add(price):
    global STORE_LEVEL
    money = (5*((STORE_LEVEL) - 1))**2 + price
    return money

# delay depending if you want it cinematic or not
def sleep(timer):
    if rush_time.upper() == 'N':
        timer = 0

    time.sleep(timer)

# typing animation if you want it cinematic or not
def typer(phrase, timer, end=True):
    if rush_time.upper() == 'N':
        timer = 0
    
    # for each letter in a word, there will be a delay before it prints the next letter
    for letter in phrase:
        print(letter, end='', flush=True)
        time.sleep(timer)
    
    if end:
        print("")
    

# cinematic!!!
print("")
rush_time = input("Would you like to experience the full CINEMATIC experience? This option exists for those who are in a rush."
"\nInput Y if you would like to experience, input N if you are a chud and you don't want to experience [Y/N]: ")

# introduction
sleep(1)
typer("ReDreamingRascal Studio Presents...", 0.08)
sleep(0.5)
typer(".....", 0.2)
sleep(1)
typer("HUSS HUSS HUSS ", 0.05, False)
typer("BOX THOSE PIZZAS", 0.1)
sleep(1)
typer("Helpy: When a text is printing, PLEASE PLEASE PLEASE do not type anything or you will have to type it again", 0.05)
print("")
sleep(2)  
typer("Kaede: Welcome Sa-, I mean, Ricky Gervais!!", 0.05)

# main loop!!
while True:
    typer("[1] Sell", 0.05)
    typer("[2] Buy", 0.05)
    typer("[3] Renovate", 0.05)
    typer("-----------------------", 0.05)
    typer("What are we going to do?: ", 0.03, False)
    choice = input("")

    if choice == '1':
        sell = 'son'
        typer("$$$$$$$$$$$$$$$$$$$$$$ \nChoices:\n[1] Pizza \n[2] Soda \n[3] Fries \n----------------------", 0.05)
        
        
        while sell == 'son':
            typer("Tomoe: Se-senpai! You need to sell something!!: ", 0.05, False)
            sell = input("")


            if sell == '1' or sell.upper() == 'PIZZA':
                # check pizza function
                DOUGH, CHEESE, TOMATO, MEAT = pizza(DOUGH, CHEESE, TOMATO, MEAT)
            
            # sell drinks
            elif sell == '2' or sell.upper() == 'SODA':
                if DRINKS >= 1:
                    # subtracts drink, adds money
                    DRINKS -= 1
                    MONEY += money_add(20)

                    typer("Nino Nakano:...\nUesugi: Did you see Nino near that drink?", 0.04)
                    sleep(1)

                else:
                    # error message
                    forgot("DRINKS")
            

            elif sell == '3' or sell.upper() == 'FRIES':
                if POTATO >= 5 and TOMATO >= 2:
                    # subtracts potato and tomato stocks, adds money
                    POTATO -= 5
                    TOMATO -= 2
                    MONEY += money_add(50)

                    typer("Sara: Oishi!!! These fries smell real good, senpai!!", 0.05)
                    sleep(1)

                else:
                    forgot("POTATO")
                    forgot("TOMATO")
            # if they refuse to comply or accidentally press a diff key        
            else:
                typer("Tomoe: Senpai!! What are you saying??", 0.04)
                sell = 'son'

        

            
    if choice == '2':
        sleep(2)
        done_shopping = False

        while not done_shopping:
            quantity = -1
            choice_2 = "son"
            checkout = ''

            typer(
                f"Shoko Makinohara's Shopping Mall!!"
                f"\n----------------------"
                f"\nCatalog (100 for each pack!!):"
                f"\n[1] Dough   - $1000 (Your Current stock: {DOUGH})"
                f"\n[2] Cheese  - $1500 (Your Current stock: {CHEESE})"
                f"\n[3] Tomato  - $1000 (Your Current stock: {TOMATO})"
                f"\n[4] Meat    - $2500 (Your Current stock: {MEAT})"
                f"\n[5] Drinks  - $500  (Your Current stock: {DRINKS})"
                f"\n[6] Potato  - $1000 (Your Current stock: {POTATO})"

                f"\nCurrent Balance: ${MONEY}"
                f"\n-----------------------------------------------", 0.05
            )

            while checkout == '':
                sleep(1)
                typer(":D Shoko: What do you want to buy?: ", 0.06, False)
                checkout = input("")
                
                # checks if u even put a digit in the first place
                if not checkout.isdigit():
                    typer("Rio Futaba: and I thought Sakuta was the idiot", 0.03)
                    checkout = ''
                else:
                    #converts if it is
                    checkout = int(checkout)

                    # if its outside the range, u get rejected
                    if checkout < 1 or checkout > 6:
                        typer("Shoko: You can see into the past and future too..??", 0.05)
                        checkout = ''

            while quantity < 0:
                # how many of the item
                typer("Shoko: How many??: ", 0.05, False)
                quantity = input("")

                if not quantity.isdigit():
                    typer("Rio Futaba: and I thought Sakuta was the idiot", 0.03)
                    quantity = -1
                else:
                    quantity = int(quantity)

                    if quantity == 0:
                        typer("Shoko: You aren't going to buy anything? :(", 0.06)
                        break
            
            if quantity == 0:
                break

            # checks out based on the chosen product and quantity
            if checkout == 1:
                MONEY, DOUGH = buying(DOUGH, 1000, quantity, MONEY)

            elif checkout == 2:
                MONEY, CHEESE = buying(CHEESE, 1500, quantity, MONEY)

            elif checkout == 3:
                MONEY, TOMATO = buying(TOMATO, 1000, quantity, MONEY)

            elif checkout == 4:
                MONEY, MEAT = buying(MEAT, 2500, quantity, MONEY)

            elif checkout == 5:
                MONEY, DRINKS = buying(DRINKS, 500, quantity, MONEY)
        
            elif checkout == 6:
                MONEY, POTATO = buying(POTATO, 1000, quantity, MONEY)

            
            typer(f"Current Balance: ${MONEY}", 0.06)

            sleep(1)
            
            while choice_2 == 'son':
                sleep(0.5)
                typer("Shoko: Will that be it? [Y/N]: ", 0.04, False)
            
                choice_2 = input("")
            
                if choice_2.upper() == 'N':
                    continue

                elif choice_2.upper() == 'Y':
                    sleep(0.5)

                    typer("Shoko: Come back again!!!", 0.03)
                    done_shopping = True

                else:
                    choice_2 = 'son'

    if choice == '3':
        choice_3 = 'son'

        while choice_3 == 'son':
            sleep(1)
            
            typer("Mai: Hello! I am Mai!! I believe you booked a renovation from KuruKuruKuru Co.? [Y/N]: ", 0.05, False)
            choice_3 = input("")

            if choice_3.upper() == 'Y':
                choice_3_5 = 'son'

                while choice_3_5 == 'son':
                    sleep(1)
                    typer(f"Mai: The total due is ${10000*STORE_LEVEL}! Would you like to continue? [Y/N]: ", 0.05, False)
            
                    choice_3_5 = input("")

                    if choice_3_5.upper() == 'N':
                        typer("Mai: Right. See you again soon then!!", 0.05)
                        break

                    elif choice_3_5.upper() == 'Y':
                        pass

                    else:
                        typer("Mai: ???", 0.05)
                        choice_3_5 = 'son'

                if choice_3_5.upper() == 'N':
                    
                    break        
                sleep(0.5)
                if 10000 * STORE_LEVEL > MONEY:
                    typer("Mai: You don't have enough money to start the renovation!! :(", 0.05)
                    break

                typer("Mai: Alright!! Let's get started!!", 0.05)

                typer("Store is renovating...", 0.05)
                
                # subtracts the amount and increases store level
                MONEY -= 10000 * STORE_LEVEL
                STORE_LEVEL += 1

                sleep(1)
                typer("Driller: ", 0.1, False)
                typer("Bwaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", 0.01)
                typer(f"*{random.choice(build_messages)}*", 0.07)

                typer("""                                                     ___
                                             ___..--'  .`.
                                    ___...--'     -  .` `.`.
                           ___...--' _      -  _   .` -   `.`.
                  ___...--'  -       _   -       .`  `. - _ `.`.
           __..--'_______________ -         _  .`  _   `.   - `.`.
        .`    _ /\    -        .`      _     .`__________`. _  -`.`.
      .` -   _ /  \_     -   .`  _         .` |Freddy Faz |`.   - `.`.
    .`-    _  /   /\   -   .`        _   .`   |bear Pizza |  `. _   `.`.
  .`________ /__ /_ \____.`____________.`     ___       ___  - `._____`|
    |   -  __  -|    | - |  ____  |   | | _  |   |  _  |   |  _ |
    | _   |  |  | -  |   | |.--.| |___| |    |___|     |___|    |
    |     |--|  |    | _ | |'--'| |---| |   _|---|     |---|_   |
    |   - |__| _|  - |   | |.--.| |   | |    |   |_  _ |   |    |
 ---``--._      |    |   |=|'--'|=|___|=|====|___|=====|___|====|
 -- . ''  ``--._| _  |  -|_|.--.|_______|_______________________|
`--._           '--- |_  |:|'--'|:::::::|:::::::::::::::::::::::|
_____`--._ ''      . '---'``--._|:::::::|:::::::::::::::::::::::|
----------`--._          ''      ``--.._|:::::::::::::::::::::::|
`--._ _________`--._'        --     .   ''-----..............LGB'
     `--._----------`--._.  _           -- . :''           -    ''
          `--._ _________`--._ :'              -- . :''      -- . ''
 -- . ''       `--._ ---------`--._   -- . :''
          :'        `--._ _________`--._:'  -- . ''      -- . ''
  -- . ''     -- . ''    `--._----------`--._      -- . ''     -- . ''
                              `--._ _________`--._
 -- . ''           :'              `--._ ---------`--._-- . ''    -- . ''
          -- . ''       -- . ''         `--._ _________`--._   -- . ''
:'                 -- . ''          -- . ''  `--._----------`--._
""", 0.04)

                typer("Mai: The renovation is finished!! I hope our services were a perfect fit for your vision", 0.05)
                
            elif choice_3.upper() == 'N':
                typer("Mai:...ahhhh are you here to browse our catalogs? I believe Nodoka can assist you over there!!", 0.05)
                break

            else: 
                typer("Mai: *smiles while nodding her head in confusion* We'll be right back!!", 0.05)
                choice_3 = 'son'
        



    sleep(2)   
    typer(f"\n----------------- \nRemaining: \nMoney: ${MONEY} \nDough stock: {DOUGH} \nCheese stock: {CHEESE} \nTomato stock: {TOMATO} \nPotato stock: {POTATO} \nMeat stock: {MEAT} \nDrinks stock: {DRINKS} \nShop Level: {STORE_LEVEL} \n------------------------", 0.05)
