#card number verification system by Luhn algorithm @DevoBytes

# BEFORE you code, REMEMBER the following steps of Luhn Algo:

     # STEP 1: from RIGHT to LEFT, Double every 2nd digit (starting with the digit before the last one).
               #  it should be like eg 1254, starting from 4-> 1st digit, 5->2nd digit, 2-> next 1st digit, 1->last 2nd digit.
     # STEP 2: double every 2nd digit, from prev eg: 1254->[2] 2 [10] 4
                #IF doubled digit >9 (i.e 10,11,12..), ADD the digits to get a single-digit number (for eg:[10]-> 1+0 = 1).
     # STEP 3: Add all numbers(i.e 2+2+1+4), IF sum= 10's Multiple(eg:40 or 50 or 20..etc)--->VALID CARD NUMBER! :D 
                # else, INVALID...( T-T)

def verify_card_number(card_number):

    sum_of_odd_digits=0
    card_number_reversed=card_number[::-1] #4111111145551142--> 2411555411111114
    odd_digits=card_number_reversed[::2]   #2411555411111114-->  4 1 5 4 1 1 1 4
                                                                  
    for digit in odd_digits:
        sum_of_odd_digits+=int(digit) #since the values are kinda <class:'str'> since its derived from card_number which had string format('') value
                                                                    
    sum_of_even_digits=0
    even_digits=card_number_reversed[1::2] #2411555411111114--> 2 1 5 5 1 1 1 1
    for digit in even_digits:
        number=int(digit)*2
        if number>=10:
            number=(number//10)+(number%10) #Extraction of digits and then sum it in the format 10= 1(tenth digit)+0(oneth digit)-> 1
        sum_of_even_digits+=number
    total=sum_of_odd_digits+sum_of_even_digits

    return total%10==0 #checks whether total sum is 10's Multiple    


def main():
    card_number='4111-1111-4555-1142' #fictional card no: ;)
    card_translation=card_number.maketrans({'-':'',' ':''})
    translated_card_number=card_number.translate(card_translation) # stores 4111111145551142 (after removing all dashes and spaces)

    if verify_card_number(translated_card_number):
        print(f'\nYour Card Number: {card_number} is Valid.')
    else:
        print(f'\nYour Card Number: {card_number} is INVALID, Please Try Again!')
main()