from utils.input_reader import *


def main():
    input = sorted(read_input(1))

    last = 0
    count = 0

    pairs = []

    for d in input:
        if d != last:
            if count > 0:
                pairs.append((count+1, last))
            count = 0
            last = d
       
        count = count + 1
    pairs.append((count,last))


    pairs.sort(key=lambda x: x[0], reverse=False)

    result = 1
    for i in range(3):
        result *= pairs[i][1]

    print(result)
        

if __name__ == "__main__":
    main()