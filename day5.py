# PART ONE

button = ['oct', '0->7', '1->9', 'bksp', '*9', '/2', '4', '9', '*8']
# i'm not going to use a test input because i would have to change my code and add new features, so it wouldn't be helpful anyway

# make a list of all possible combinations of one button, two buttons, and three buttons
    # i'm ignoring the case where no buttons are pushed, because zero would not add to the sum at the end

from itertools import product

all_combos = []

for combo in list(product(button, repeat = 1)):
    all_combos.append(combo)

for combo in list(product(button, repeat = 2)):
    all_combos.append(combo)

for combo in list(product(button, repeat = 3)):
    all_combos.append(combo)

# iterate through each combo and then each button in the combo
    # use if statements to determine what number should be added to the total

combo_set = set()

for combo in all_combos:
    screen_display = '0'

    # butt is each button because it's funnier
    for butt in combo:
        if butt == 'oct':
            screen_display = int(screen_display)
            oct_format = format(screen_display, 'o')
            screen_display = oct_format
        
        elif butt == '0->7':
            for char in screen_display:
                if char == '0':
                    screen_display = screen_display.replace('0', '7')
            
        elif butt == '1->9':
            for char in screen_display:
                if char == '1':
                    screen_display = screen_display.replace('1', '9')
        
        elif butt == 'bksp':
            if screen_display == '0':
                screen_display = '0'
            elif len(screen_display) == 1:
                screen_display = '0'
            else:
                screen_display = screen_display[:-1]
        
        elif butt == '*9':
            screen_display = int(screen_display)
            screen_display *= 9
            screen_display = str(screen_display)
        
        elif butt == '/2':
            screen_display = int(screen_display)
            screen_display = screen_display // 2
            screen_display = str(screen_display)
        
        elif butt == '4':
            if screen_display == '0':
                screen_display = '4'
            else:
                screen_display += '4'
        
        elif butt == '9':
            if screen_display == '0':
                screen_display = '9'
            else:
                screen_display += '9'
        
        elif butt == '*8':
            screen_display = int(screen_display)
            screen_display *= 8
            screen_display = str(screen_display)

        combo_set.add(int(screen_display))

print(sum(combo_set))

# PART TWO

button = ['oct', '0->7', '1->9', 'bksp', '*9', '/2', '4', '9', '*8']

seen_nums = {'0'} # to keep track of the numbers we've already seen, since we can only count them once
not_seen = ['0'] # the screens still waiting for their turn

while not_seen:
    next_not_seen = []

    for screen in not_seen:
        for butt in button:
            screen_display = screen
            if butt == 'oct':
                screen_display = int(screen_display)
                oct_format = format(screen_display, 'o')
                screen_display = oct_format
        
            elif butt == '0->7':
                for char in screen_display:
                    if char == '0':
                        screen_display = screen_display.replace('0', '7')
                
            elif butt == '1->9':
                for char in screen_display:
                    if char == '1':
                        screen_display = screen_display.replace('1', '9')
        
            elif butt == 'bksp':
                if screen_display == '0':
                    screen_display = '0'
                elif len(screen_display) == 1:
                    screen_display = '0'
                else:
                    screen_display = screen_display[:-1]
        
            elif butt == '*9':
                screen_display = int(screen_display)
                screen_display *= 9
                screen_display = str(screen_display)
        
            elif butt == '/2':
                screen_display = int(screen_display)
                screen_display = screen_display // 2
                screen_display = str(screen_display)
        
            elif butt == '4':
                if screen_display == '0':
                    screen_display = '4'
                else:
                    screen_display += '4'
            
            elif butt == '9':
                if screen_display == '0':
                    screen_display = '9'
                else:
                    screen_display += '9'
        
            elif butt == '*8':
                screen_display = int(screen_display)
                screen_display *= 8
                screen_display = str(screen_display)

          # check that the screen displays at most four numbers
          # if it is over four numbers, we do not add it to seen_nums or next_not_seen
            if len(screen_display) > 4: 
                continue

            if screen_display not in seen_nums:
                seen_nums.add(screen_display)
                next_not_seen.append(screen_display)

    not_seen = next_not_seen

print(sum({int(s) for s in seen_nums}))
