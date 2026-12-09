# adventure game, id-badge, wordle, word-games, shopping list, data sort
# functions:

# adventure game
def adventure():
    # HINT: try typing in DOG when choosing your character for a suprise!!!

    # Intro Statement
    print(f"\nCheasapeak Manor, Chicago Illinois \nNovember 5th 21h00 \n \nJAMIE, JOHN, JOSIE, BOB, and their dog enter to explore the infamous Cheasapeak Manor\nupon entering the old house they each decide to go their own way. \n")

    # Character Select
    valid = False
    while valid == False:
        character = input('Who would you like to follow? ')
        if character.upper() == 'JAMIE':
            valid = True
            break
        elif character.upper() == 'JOHN':
            valid = True
            break
        elif character.upper() == 'JOSIE':
            valid = True
            break
        elif character.upper() == 'BOB':
            valid = True
            break
        elif character.upper() == 'DOG':
            valid = True
            break
        else:
            print('Error: Please enter a valid choice.')
            valid = False

    # Story Trees:

    # Jamie Story Tree
    if character.upper() == 'JAMIE':
        print(f'\nYou have chosen {character.upper()}\n{character.upper()} looks around, she had never explored a haunted house before. She was doubtfull that it was even real.\nas she looks around she notices that there are two ways that she can go. ')
        # Jamie Tree Branch 1
        valid = False
        # check for valid choice
        while valid == False:
            # Jamie lvl 2
            choice_1 = input('\nDo you want to go to the ATTIC or BASEMENT? ')
            if choice_1.upper() == 'ATTIC':
                valid = True
                break
            elif choice_1.upper() == 'BASEMENT':
                valid = True
                break
            else:
                print('Error: Please enter a valid choice.')
                valid = False
        # Jamie lvl 2.1
        if choice_1.upper() == 'ATTIC':
            print(f'\nYou have chosen to go to the {choice_1.upper()}. \nAs she enters the {choice_1.upper()} she noticed that there were two strange looking items over by the corner. ')
            valid = False
            # check for valid choice
            while valid == False:
                # Jamie lvl 3
                choice_2 = input('\nWhich item do you want to inspect?\nThe old CHEST or the old MIRROR? ')
                if choice_2.upper() == 'CHEST':
                    valid = True
                    break
                elif choice_2.upper() == 'MIRROR':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # Jamie lvl 3.1
            if choice_2.upper() == 'CHEST':
                    print(f'\nYou have chosen to inspect the old {choice_2.upper()}')
                    print(f'\nAs you aproach the old antique {choice_2.upper()} She hears a russeling sound from within. \nShe reached down and opened the lid. \nAs the lid lifts off she notices that the inner lid is lined with what seems to be razor sharp, blood covered, teeth. \nShe jumps back as the lid slams back down on your arm, pulling you back as she disappears into the dark depths of the old, antique chest.\n\nYou have been eaten by an antique.\n\nThe End')
            # Jamie lvl 3.2
            elif choice_2.upper() == 'MIRROR':
                    print(f'\nYou have chosen to inspect the old {choice_2.upper()}')
                    print(f'\nAs she looks into the {choice_2.upper()}. As she looked into the {choice_2.upper()}, what she saw confused her. \nThe her that she saw in the {choice_2.upper()} didnt do what she did. \nShe watched in confused horror as the her in the mirror reached up behind her own head.\nShe shivered as she felt a foreign hand grip the back of her neck with an ice cold intensity.\nShe watched as her reflections hand violently twitched as she felt the same movement on her neck just before everything went black. \n\nYou have been killed by your own mirrored reflection.\n\nThe End')
        # Jamie lvl 2.2
        elif choice_1.upper() == 'BASEMENT': 
            print(f'\nYou have chosen to go to the {choice_1.upper()}. As she enters the {choice_1.upper()} she notices that there are 2 strange things about this room. An odd FURNACE with strange smoke comming from the bottom and a CLOSET hanging off of its hinges.')
            valid = False
            # check for valid choice
            while valid == False:
                # Jamie lvl 3
                choice_2 = input('\nWhich would you like to inspect?\nThe FURNACE or the CLOSET?')
                if choice_2.upper() == 'FURNACE':
                    valid = True
                    break
                elif choice_2.upper() == 'CLOSET':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # Jamie lvl 3.3
            if choice_2.upper() == 'FURNACE':
                print(f'\nYou have chosen to inspect the {choice_2.upper()}')
                print(f'\nAs she looked closer at the {choice_2.upper()} she noticed that the base plate of the furnace was bulging. \nShe noticed that the {choice_2.upper()} had a valve on it to release pressure buildup. She opened it hoping to reduce the bulging.\nAs she pressed the button to open the valve she heard an earshattering pop as everything went bright.\n\nYou have been killed by an old exploding furnace.\n\nThe End')
            # Jamie lvl 3.4
            elif choice_2.upper() == 'CLOSET':
                print(f'\nYou have chosen to inspect the {choice_2.upper()}')
                print(f'\nAs she aproached the {choice_2.upper()} she felt a strange presence eminating from the other side of the half broken door. \nAs she drew nearer to the door, the shaddows seemed to be elongating ever longer as a dark figure emerged from the {choice_2.upper()}. \nAs the figure drew near she felt the air go cold like ice. She stepped back in fright but as she turned to run she found herself face to face with the figure. \nIts dark hand shot out and grabbed her face. When her face came in contact with its hand her skin turned black with frost bite. \n Her vision clouded as her eyes began to freeze. She drew one last icy breath before all became ice. \n\nYou have been killed by the Ghost of Home-zOwners Past\n\nThe End.')
        else:
            print('error in jamie branch')

    # John Story Tree
    if character.upper() == 'JOHN':
        print(f'\nYou have chosen {character.upper()}\nAs {character.upper()} walks into the house he feels an odd sensation as his stomach began to rumble. \nHe relised that you hadent had dinner since yesterday, and began to wonder if there was food anywhere to be found in the house.\nHe reasons that there must be a KITCHEN or PANTRY somewhere in the house.\n')
        # John Tree Branch 1
        valid = False
        # check for valid choice
        while valid == False:
            # John lvl 2
            choice_1 = input('\nDo you wish to look for the KITCHEN or PANTRY? ')
            if choice_1.upper() == 'KITCHEN':
                valid = True
                break
            elif choice_1.upper() == 'PANTRY':
                valid = True
                break
            else:
                print('Error: Please enter a valid choice.')
                valid = False
        # John lvl 2.1
        if choice_1.upper() == 'KITCHEN':
            print(f'\nYou have chosen to search for the {choice_1.upper()}.\n\nSoon after he began his search he quickly located an old {choice_1.upper()} off the main hallway. \nThe {choice_1.upper()} looked like it hadnt been cleaned since the end of the cuban missle crisis. You notice that in this kitchen there is a large FRIDGE and an old OVEN. ')
            valid = False
            # check for valid choice
            while valid == False:
                # John lvl 3
                choice_2 = input('Which would you like to inspect, the FRIDGE or OVEN? ')
                if choice_2.upper() == 'FRIDGE':
                    valid = True
                    break
                elif choice_2.upper() == 'OVEN':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # John lvl 3.1
            if choice_2.upper() == 'FRIDGE':
                    print(f'\nYou have chosen to inpect the {choice_2.upper()}. ')
                    print(f'\nAs {character.upper()} opens the {choice_2.upper()} he looks inside and finds a carton of milk that has been expired since October 28, 1962. \nOut of despiration and pure hunger he drinks it anyways. As he approaches the end of the carton he begins to fell pressure building in his stomach. \nThe spectacular display of digestional, bovine violence that followed changed what was previously thought possible by the human body.\n\n{character.upper()} has died from severe trama to his stomach.\n\nThe End.')
            # John lvl 3.2
            elif choice_2.upper() == 'OVEN':
                    print(f'You have chosen to inspect the {choice_2.upper()}.')
                    print(f'{character.upper()} opens the {choice_2.upper()} and to his horror finds a black charred husk of what he can only assume was once an spple pie. \nThe sight of such an aweful sight was too much for his frail heart and empty stomach to handle as he fell to the ground.\n\n{character.upper()} has died from food borne emotional trama.\n\nThe End.')
        # John lvl 2.2
        elif choice_1.upper() == 'PANTRY': 
            print(f'\nYou have chosen to inspect the {choice_1.upper()}. As {character.upper()} enters the large walking pantry he notices two very promising places. \nHe ponders whether he should check in the BUCKETS or in the CUPBOARDS.')
            valid = False
            # check for valid choice
            while valid == False:
                # John lvl 3
                choice_2 = input('\nWill you look in the BUCKETS or CUPBOARDS? ')
                if choice_2.upper() == 'BUCKETS':
                    valid = True
                    break
                elif choice_2.upper() == 'CUPBOARDS':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # John lvl 3.3
            if choice_2.upper() == 'BUCKETS':
                print(f'\nYou have chosen to look in the {choice_2.upper()}')
                print(f'He opens the {choice_2.upper()} and to his dismay, all he found was some moldy dried fruit. \nUpon seeing this incredibly disheartening sight {character.upper()} began to cry.\nand cry\nand cry\nand cry\nand thus he did until he died of dehydration.\n\nThe End.')
            # John lvl 3.4
            elif choice_2.upper() == 'CUPBOARDS':
                print(f'You have chosen to look in the {choice_2.upper()}')
                print(f'As {character.upper()} looked in the {choice_2.upper()} and to his joy, he found some snacks and ate to his hearts content.\n{character.upper()} has died of happiness and a full stomach.\n\nThe End.')
        else:
            print('error in John branch')

    # JOSIE Story Tree
    if character.upper() == 'JOSIE':
        print(f'\nYou have chosen to follow {character.upper()}.\nUpon entering the house with her friends {character.upper()} was overcome with a painful sensation. That sensation of having a full bladder and needing to releive ones self. \nShe splits off from the group to seek out the nearest bathroom. ')
        # JOSIE Tree Branch 1
        valid = False
        # check for valid choice
        while valid == False:
            # JOSIE lvl 2
            choice_1 = input('\nWhere will you look for the bathroom, down the HALLWAY or in the LIVING ROOM? ')
            if choice_1.upper() == 'HALLWAY':
                valid = True
                break
            elif choice_1.upper() == 'LIVING ROOM':
                valid = True
                break
            else:
                print('Error: Please enter a valid choice.')
                valid = False
        # JOSIE lvl 2.1
        if choice_1.upper() == 'HALLWAY':
            print(f'You have chosen to go down the {choice_1.upper()}.')
            valid = False
            # check for valid choice
            while valid == False:
                # JOSIE lvl 3
                choice_2 = input(f'As {character.upper()} enters the {choice_1.upper()} she sees a BROWN DOOR and a WHITE DOOR.\nWhich will she go in? ')
                if choice_2.upper() == 'BROWN DOOR':
                    valid = True
                    break
                elif choice_2.upper() == 'WHITE DOOR':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # JOSIE lvl 3.1
            if choice_2.upper() == 'BROWN DOOR':
                    print(f'You have chosen to open the {choice_2.upper()}')
                    print(f'As {character.upper()} she relizes that this is a Linen Closet with no bathroom. She begins to shutter, and shake as the pain begins to become overbearing. \nShe cant hold it any longer and in a moment of both weakness and sweet sweet relief, she wets herself as she stands infront of the open linen closet.\nShe turns around and comes face to face with BOB who had appearently witnessed the whole ordeal. \n{character.upper()} has died of embarassment.\n\nThe End.')
            # JOSIE lvl 3.2
            elif choice_2.upper() == 'WHITE DOOR':
                    print(f'\nYou have chosen to open the {choice_2.upper()}')
                    print(f'As {character.upper()} opened the {choice_2.upper()} to find that she had found the utility closet, and not a bathroom. \n{character.upper()} has exploded from too much bladder pressure and died. \n\nThe End.')
        # JOSIE lvl 2.2
        elif choice_1.upper() == 'LIVING ROOM': 
            print(f'You have chosen to go into the {choice_1.upper()}. \n\nAs {character.upper()} entered the room she noticed that there were 2 other rooms that branched off of this one, the MASTER bedroom and the GUEST bedroom')
            valid = False
            # check for valid choice
            while valid == False:
                # JOSIE lvl 3
                choice_2 = input('Which bedroom will you go into, the MASTER or GUEST? ')
                if choice_2.upper() == 'MASTER':
                    valid = True
                    break
                elif choice_2.upper() == 'GUEST':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # JOSIE lvl 3.3
            if choice_2.upper() == 'MASTER':
                print(f'You have chosen to go into the {choice_2.upper()} bedroom.')
                print(f'{character.upper()} walks in and sees the most beautiful sight she had ever seen...a fully furnished bathroom. \nCongradulations, she made it to the bathroom and was able to relieve herself.\n\nThe End.')
            # JOSIE lvl 3.4
            elif choice_2.upper() == 'GUEST':
                print(f'You have chosen to go into the {choice_2.upper()} bedroom')
                print(f'{character.upper()} found a bedroom, but without a bathroom. \n{character.upper()} exploded from too much bladder pressure and died. \n\nThe End.')
        else:
            print('error in JOSIE branch')

    # BOB Story Tree
    if character.upper() == 'BOB':
        print(f'\nYou have chosen to follow {character.upper()}\n')
        # BOB Tree Branch 1
        valid = False
        # check for valid choice
        while valid == False:
            # BOB lvl 2
            choice_1 = input('\nYou can go LEFT or RIGHT. Which way will you go? ')
            if choice_1.upper() == 'LEFT':
                valid = True
                break
            elif choice_1.upper() == 'RIGHT':
                valid = True
                break
            else:
                print('Error: Please enter a valid choice.')
                valid = False
        # BOB lvl 2.1
        if choice_1.upper() == 'LEFT':
            print(f'\nYou have chosen to go {choice_1.upper()}.')
            valid = False
            # check for valid choice
            while valid == False:
                # BOB lvl 3
                choice_2 = input('\nYou can go down the HALLWAY or up the STAIRS. \n\nWhich do you choose? ')
                if choice_2.upper() == 'HALLWAY':
                    valid = True
                    break
                elif choice_2.upper() == 'STAIRS':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # BOB lvl 3.1
            if choice_2.upper() == 'HALLWAY':
                    print(f'You have chosen to go down the {choice_2.upper()}')
                    print(f'As {character.upper()} walks down the hallway he can see Josie futher down the hallway, visbly shaking in pain. \nHe sees her hastily open a brown door off to the side of the {choice_2.upper()}. As she does so she lets out a loud cry that was a mixture of pain and frustrated confusion. \nShe then slams her hands on the wall as she loses control and her trousers become visibly wet. She then turns and sees {character.upper()} standing infront of her. \nUpon seeing hi standing their she then collapses as the shame is too much for her mind to handle. \nYou witnessed your friend Josie die of Piss-induced emotional trauma.\n\nThe End.')
            # BOB lvl 3.2
            elif choice_2.upper() == 'STAIRS':
                    print(f'You have chosen to go up the {choice_2.upper()}')
                    print(f'As {character.upper()} crests the top of the {choice_2.upper()} he could see Jamie slowly opening a large old chest. \nAs she opens the lid you see her jump back in fear as he lid of the chest becomes a large mouth that bites down on her arm before pulling her further into the depths of the chest. \nYou have watched Jamie get eaten by an antique. \n\nThe End.')
        # BOB lvl 2.2
        elif choice_1.upper() == 'RIGHT': 
            print(f'You have chosen to go {choice_1.upper()}')
            valid = False
            # check for valid choice
            while valid == False:
                # BOB lvl 3
                choice_2 = input('You can go into the KITCHEN or out the BACKDOOR? \n\nWhich do you choose? ')
                if choice_2.upper() == 'KITCHEN':
                    valid = True
                    break
                elif choice_2.upper() == 'BACKDOOR':
                    valid = True
                    break
                else:
                    print('Error: Please enter a valid choice.')
                    valid = False
            # BOB lvl 3.3
            if choice_2.upper() == 'KITCHEN':
                print(f'You have chosen to go into the {choice_2.upper()}')
                print(f'As {character.upper()} walkes into the {choice_2.upper()} he can see John searching an old refrigerator. \nThis isnt at all suprising as John is a very snackish person and is always searching for num-nums. John then reaches into the fridge and pull out a carton of milk. John then proceeds to guzzle the entire carton. \nAfter doing so he pauses for a moment before pure and utter pain and horror over takes his face as he begins to violently release the essence of the pits of hell from his mouth before colapsing on the ground. \nYou have just witnessed John die of lactose-induced blunt-force-trauma to his liver.\n\nThe End.')
            # BOB lvl 3.4
            elif choice_2.upper() == 'BACKDOOR':
                print(f'You have chosen to go out the {choice_2.upper()}')
                print(f"As {character.upper()} stepped out the {choice_2.upper()} he can see his dog chasing a cat through the yard. \nAs he is watching he watched in horror as his dog chases the cat into the street right in front of a passing car. \nHank the dog has died from trying to kiss the bumper of a '72 Ford Pinto at 70 mph.\n\nThe End.")
        else:
            print('error in BOB branch')

    # Bonus Story Tree:

    # Dog Story Tree
    if character.upper() == 'DOG':
        print('You see a cat walking in the yard.\n')
        valid = False
        # check for valid choice
            # check for valid choice
        while valid == False:
            # BOB lvl 3
            choice_1 = input('Do you FOLLOW the cat or NOT FOLLOW the cat? ')
            if choice_1.upper() == 'FOLLOW':
                valid = True
                break
            elif choice_1.upper() == 'NOT FOLLOW':
                valid = True
                break
            else:
                print('Error: Please enter a valid choice.')
                valid = False
        # DOG lvl 3.9
        if choice_1.upper() == 'FOLLOW':
            print(f'You have chosen TO {choice_1.upper()} the cat')
            print(f"As the {character.upper()} chases the cat, the cat runs out into the street. The {character.upper()} speedily follows. Very soon after it hears a loud sound and sees bright lights shine in its eyes.\n\nThe dog has died from geting b-slaped by the bumper of a '72 Ford Pinto at 70 mph.\n\nThe End.")
        # BOB DOG 3.A
        elif choice_1.upper() == 'NOT FOLLOW':
                print(f'You have chosen to {choice_1.upper()} the cat')
                print(f'You decide to lay on the porch of the House and take a nice nap.\n\nThe End.')
        else:
            print('error in DOG branch')
# id-badge
def badge():
    # user inputs:
    print('Enter the following as it appears on your ID Card:')
    first = input('first name: ').capitalize()
    last = input('last name: ').upper()
    email = input('Email Address: ').lower()
    phone = input('Phone Number: ')
    job = input('Job Title: ').title()
    id = input('ID Number: ')
    hair = input('Hair Color: ').capitalize()
    eye = input('Eye Color: ').capitalize()
    month = input('Month Started: ').capitalize()
    trained = input('Did you complete your Training? y/n ')
    if trained == 'y': 
        trained = 'Yes'
    else:
        trained = 'no'

    print('')
    #display info
    print('The ID Card is:')
    print('-------------------------------------------------')
    print(f'{last}, {first}')
    print(f'{job}')
    print(f'ID: {id}')
    print('')
    print(f'{email}')
    print(f'{phone}')
    print(f'{'Hair: ':>1}{hair:<1} {'Eyes: ':>15}{eye:<15}')
    print(f'{'Month: ':>1}{month:<1} {'Training: ':>14}{trained:<14}')
    print('-------------------------------------------------')

# wordle
def wordle():
    # ANSI escape codes for colors
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    RESET = "\033[0m"  # Resets the terminal color back to default


    secret_word = 'wrong'
    guess = None
    letters_correct = 0
    letter = None
    valid = False
    correct = False
    guess_number = 0
    print(f'The secret word is _ _ _ _ _')
    while correct ==False:

        # check for word length
        while valid == False:
            guess = input('What is your guess? ')
            guess_number +=1
            if len(guess) != 5:
                print('Guess needs to be a 5 letter word. \n\nPlease guess again.')
                valid = False
            else:
                valid = True

        for i in range(len(secret_word)):
            right_letter = False
            x=0
            while right_letter == False: 
                
                if guess[i]==secret_word[i]:
                    letter = guess[i]
                    print(f"\033[32m{letter.upper()}\033[0m",end='')
                    right_letter = True
                    x+=1
                    letters_correct +=1
                elif guess[i]==secret_word[x]:
                    letter = guess[i]
                    print(f"\033[33m{letter.lower()}\033[0m",end='')
                    right_letter = True
                    x+=1
                else:
                    x+=1
                    if x > 4:
                        print(f"_",end='')
                        right_letter = True
        if letters_correct >= 5:
            correct = True
            
        if correct:
            if guess_number <=1:
                print(f'\nCongradulations! You guessed the word! It was {secret_word} \n\nIt took you {guess_number} guess!')
            else:
                print(f'\nCongradulations! You guessed the word! It was {secret_word} \n\nIt took you {guess_number} guesses!')
        elif correct == False:
            print(f'\n')
        valid = False

# word-games
def words():
    import sys
    go_on = False
    print('Please enter the following:')
    print('')
    adjective = input('adjective: ')
    animal = input('animal: ')
    verb_1 = input('verb: ')
    exclamation = input('exclamation: ')
    verb_2 = input('verb: ')
    verb_3 = input('verb: ')
    print('')
    print('Your story is: ')
    print('')
    print(f'The other day, I was really in trouble. It all started when I saw a very')
    print(f'{adjective} {animal} {verb_1} down the hallway. "{exclamation}" I yelled. But all')
    print(f'I could think to do was to {verb_2} over and over. Miraculously,')
    print(f'that caused it to stop, but not before it tried to {verb_3}')
    print(f'right in front of my family.')

    # check if they want to continue
    prompt = input('Continue reading? y/n ')
    while go_on == False:
        if prompt == 'y':
            go_on = True
            break
        elif prompt == 'n':
            go_on = True
            print('Thank-you for playing my game!')
            sys.exit()
        else:
            print('Error: Please enter a valid character.')
            prompt = input('Continue reading? y/n ')
            go_on = False

    # story second half
    print('')
    print('Alright! Lets keep going!')
    print('')
    print('Please enter the following:')
    print('')
    noun = input('noun: ')
    adjective_ly = input('adjective ending in -ly: ')
    verb_past = input('verb in past tense: ')
    verb_4 = input('verb: ')
    location = input('place or location: ')
    feeling = input('emotion: ')
    adjective_2 = input('adjective: ')
    food = input('food: ')
    print('')
    print('Your story (continued): ')
    print('')
    print(f'Thankfully I had a {noun} in my pocket ready for exactly this type of situation. I whipped it out {adjective_ly} and {verb_past} it at') 
    print(f'the {adjective} {animal}. To my suprise, this caused the {animal} to {verb_4} right towards the {location}. My family and I')
    print(f'were {feeling} at this {adjective_2} sight. So we left and went to get {food} to celebrate.')
    print('')
    print('The End.')

# shopping list
def shopping():
    valid = True
    next_item = True
    new_cart = False
    cart_name = ''
    removed_item = None
    removed = None
    computed_total = None
    cart = []
    cart_prices = []
    options = [
        'add item',
        'view cart',
        'remove item',
        'compute total',
        'quit'
    ]
    cart_name = input('Enter List Name: ')
    while valid:
        taking_action = True
        valid_char = False
        i = 0
        for items in options:
            print(f'{i + 1}.) {options[i]}')
            i += 1
        prompt = int(input("\nPlease choose an action: "))

        while not valid_char:
            if prompt <= (len(options) + 1) and prompt > 0:
                valid_char = True
            else:
                print('Please enter in a valid character')
                i = 0
                for items in cart:
                    print(f'{i + 1} {options[i]}')
                    i += 1
                prompt = int(input("\nPlease choose an action: "))

        # add item
        if prompt == 1:
            new_item = input('New Item Name: ')
            new_price = float(input(f'Price of {new_item}: '))
            cart.append(new_item)
            cart_prices.append(new_price)
            print(f'{new_item} added to {cart_name}.\n')

        # view cart
        elif prompt == 2:
            print(f'\nHere are the items in {cart_name}:')
            i = 0
            for items in cart:                
                print(f'{i + 1}.) {cart[i]} - ${cart_prices[i]:.2f}')
                i += 1
            print('\n')

        # remove item
        elif prompt == 3:
            i = 0
            for items in cart:                
                print(f'{i + 1}.) {cart[i]} - ${cart_prices[i]:.2f}')
                i += 1
            
            removed_item = int(input(f'Choose an item from {cart_name} to remove: ')) - 1
            removed = cart.pop(removed_item)
            cart_prices.pop(removed_item)
            print(f'\nYou have removed {removed} from {cart_name}\n')

        # compute total
        elif prompt == 4:
            computed_total = 0
            i = 0
            for items in cart:                
                print(f'{cart[i]} - ${cart_prices[i]:.2f}')
                computed_total += cart_prices[i]
                i += 1
            print(f'Total: ${computed_total:.2f}\n')

        # quit
        elif prompt == 5:
            print(f'Here is your final cart:\n')
            computed_total = 0
            i = 0
            for items in cart:                
                print(f'{cart[i]} - ${cart_prices[i]:.2f}')
                computed_total += cart_prices[i]
                i += 1
            print(f'\nTotal: ${computed_total:.2f}')
            valid = False

# data sort
def data():
    import csv
    from pyodide.http import open_url

    # Use your full GitHub Pages URL
    url = "https://raw.githubusercontent.com/CWARD-05/My-Portfolio/refs/heads/main/reasources/life-expectancy.csv"

    # Fetch and read the CSV
    # remote_file = open_url(url)


    prompt = input('Enter Year: ')
    highest_age = ''
    highest_country = ''
    lowest_age = 0
    lowest_country = ''
    overall_highest_age = ''
    overall_highest_country = ''
    overall_lowest_age = 0
    overall_lowest_country = ''
    overall_highest_year = ''
    overall_lowest_year = ''
    average_age = 0
    i = 0
    e = 0
    with open_url(url) as file:
        header = file.readline()
        for line in file:
            parts = line.split(',')
            country = parts[0]
            name_short = parts[1]
            year = parts[2]
            age = float(parts[3].strip())
            

            if e == 0:
                overall_highest_country = country
                overall_highest_age = age
                overall_lowest_country = country
                overall_lowest_age = age
            if overall_highest_age < age:
                overall_highest_country = country
                overall_highest_age = age
                overall_highest_year = year
            if overall_lowest_age > age:
                overall_lowest_country = country
                overall_lowest_age = age
                overall_lowest_year = year                    
            e += 1

            if year == prompt:
                if i == 0:
                    highest_country = country
                    highest_age = age
                    lowest_country = country
                    lowest_age = age
                if highest_age < age:
                    highest_country = country
                    highest_age = age
                    current_year = year
                if lowest_age > age:
                    lowest_country = country
                    lowest_age = age
                    current_year = year
                average_age = average_age + age
                i += 1
    print(f'The overall max life expectancy is: {overall_highest_age} from {overall_highest_country} in {overall_highest_year}')
    print(f'The overall min life expectancy is: {overall_lowest_age} from {overall_lowest_country} in {overall_lowest_year}')

    print(f'For the Year {current_year}: ')
    print(f'The average life expectancy across all countries was {(average_age / i):.2f}')
    print(f'The max life expectancy was in {highest_country} with {highest_age}')
    print(f'The min life expectancy was in {lowest_country} with {lowest_age}')


# choice terminal:
options = ['adventure', 'badge', 'wordle', 'words', 'shopping', 'data']
functions = [adventure, badge, wordle, words, shopping, data]

choice = None
print('Choose a function to run: ')
i = 0
for funcs in functions:
    print(f'{i + 1}.) {options[i]}')
    i += 1
choice = int(input('enter function number: ')) - 1
functions[choice]()
