from colorama import Fore
# Equilateral Triangle
def equilateralTriangle(color=Fore.YELLOW,padding=3, max=2):
    # padding=3
    # max = 2
    for i in range(1, max + 1):
        # for pad in range(padding):
        #     print(" ", end="")
        for j in range(max - i + padding):
            print(" ", end="")
        for k in range(2*i - 1):
            print(color+"*", end="")
        print()
            
# Inverted Equilateral Triangle
def invertedHalfEquilateralTriangle(color=Fore.GREEN, padding=1, max=5):
    
    # max = 5
    for i in range(1, max+1):
        if i == max//2 + 1:
            break
        for j in range(i+padding):
            print(" ", end="")
        for k in range((max-i)*2 -1):
            
            print(color+"*", end="")
        print()
            
# Obtuse angle triangle
def InvertedObtuseAngleTriangle(color=Fore.GREEN,padding=5, max=3):
    # padding = 5
    # max = 3
    for i in range(1,3):
        for j in range(i-1+padding):
            print(" ", end="")
        for k in range(max - i):
            print(color+"*",end="")
        print()

# Two Obtuse Inverted Triangle
def twoinvertedObtuseAngleTriangle(color=Fore.GREEN,padding=2, max=2):
    # padding = 2
    # max = 2
    for i in range(1, max+1):
        for z in range(padding):
            print(" ", end="")
        for j in range(max - i + 1):
            print(color+"*", end="")
        for k in range(2*i-1):
            print(" ", end="")
        for l in range(max - i + 1):
            print(color+"*",end="")
        print()
    
    
# Equilateral Triangle below half
def belowHalfEquilateralTriangle(color=Fore.GREEN, padding=3, max=5):
    # padding=3
    # max = 2
    for i in range(1, max + 1):
        # for pad in range(padding):
        #     print(" ", end="")
        if max // 2 >= i:
            continue
        else:
            for j in range(max - i + padding):
                print(" ", end="")
            for k in range(2*i - 1):
                print(color+"*", end="")
            print()

# rectangle
def rectangle(color=Fore.CYAN, padding=1, width=2, height=2):
    for i in range(height):
        for k in range(padding):
            print(" ", end="")
        for j in range(width):
            print(color+"*", end="")
        print()
    
# star pattern
equilateralTriangle(color=Fore.YELLOW, padding=22)
invertedHalfEquilateralTriangle(color=Fore.YELLOW, padding=19)
twoinvertedObtuseAngleTriangle(color=Fore.YELLOW, padding=21)
equilateralTriangle(color=Fore.GREEN, padding= 17, max=7)
belowHalfEquilateralTriangle(color=Fore.GREEN, padding=15, max=9)
belowHalfEquilateralTriangle(color=Fore.GREEN, padding=13, max=11)
rectangle(color=Fore.MAGENTA,padding=20, width=8, height=11)
print(Fore.WHITE)