with open('barcodes.txt') as file:
    barcodes = [line.strip() for line in file]

test_barcode = ['??bg?v??']
# should get an answer of four instructions
# ??b????? - should give 1
# o??v???y - should give 5

# once the pattern repeats, the position of each element will be position*2, position*3, and so on
# how can you find the pattern, and then repeat it with each repetition position lining up? 

# this code will loop through each barcode, then loop through each possible number of instructions 
    # then, the program will loop through the index and color in the barcode, using this to build the pattern


total_instructions = 0

for barcode in barcodes:
    for num_instructions in range(1, len(barcode) + 1): # test num_instructions from 1 to all characters in barcode
        pattern = [None] * num_instructions # to keep track of the pattern and its repetition
        checker = True # will be used to check if each element of the pattern is in the right spot
        for i, char in enumerate(barcode): # i is position in the barcode and char is color in that position
            if char == '?':
                continue 
# if you divide the position in the barcode by the number of instructions that you are testing, instructions_index is the index for 
    # where each pattern repetition should go  
    # this part is the most confusing I think, and i did need assistance with understanding it
            instruction_index = i % num_instructions 

            if pattern[instruction_index] is None: # if no color has claimed this index yet, set the index equal to the color on this iteration
                pattern[instruction_index] = char
            elif pattern[instruction_index] != char: # if the color in this index does not align with what it should be based on the pattern, 
                checker = False # these instructions will not work
                break
                
        if checker:
            total_instructions += num_instructions
            break
print(total_instructions)

# PART TWO - basically the same as part one, except read the text file as one line 

with open('barcodes.txt') as file:
    barcode = [''.join(line.strip() for line in file)]

total_instructions = 0

for barcode in barcode:
    for num_instructions in range(1, len(barcode) + 1): 
        pattern = [None] * num_instructions 
        checker = True 
        for i, char in enumerate(barcode): 
            if char == '?':
                continue 

            instruction_index = i % num_instructions 

            if pattern[instruction_index] is None: 
                pattern[instruction_index] = char
            elif pattern[instruction_index] != char: 
                checker = False
                break
                
        if checker:
            total_instructions += num_instructions
            break
print(total_instructions)
