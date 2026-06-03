#Binary bit counter @DevoBytes

def getOneBits(n):
    # Convert integer to a binary string (ignoring leading zeros and '0b')
    binary_str = bin(n)[2:]
    
    positions = []
    
    # Enumerate starting at 1 for left-to-right 1-indexed counting
    for index, bit in enumerate(binary_str, 1):
        if bit == '1':
            positions.append(index)
            
    # The first element must be the total count of 1-bits
    total_ones = len(positions)
    
    return [total_ones] + positions
def main():
    print(getOneBits(13))  #OUTPUT : [3,1,2,4] hwee 3->Total 1 bits &  1,2,4 are the Position of 1-bit from Left-Right

main()