import sys

def grid(l):
    for i in range(0,len(l),3):#(1,4,7)
        print(f" {l[i]} ",f" {l[i+1]} ",f" {l[i+2]} ",sep = "|",end = "\n")
        if i<6:
            print("---","---","---",sep = "+")

def game():
    win = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    tie = True
    while tie == True:
        l = [1,2,3,4,5,6,7,8,9]
        grid(l)
        n = 0
        while tie == True:
            if n<=9:
                while True:
                    entry = input("Enter the position where you want to place your mark(1-9): ")
                    if not entry.isdigit(): 
                            print("Enter a appropriate position from 1-9")
                    elif int(entry.strip()) not in [1,2,3,4,5,6,7,8,9]:
                            print("Enter a appropriate position from 1-9")
                    else:break
                choice = True
                entry = int(entry.strip())
                while choice == True:
                    if l[entry-1] not in ['x','o']:
                        choice = False
                        if n%2 == 0:
                            l[entry-1] = "x"
                            n+=1
                        else:
                            l[entry-1] = "o"
                            n+=1
                    else: 
                        print("Position already occupies try another one")
                        break

                grid(l)

                for i in range(len(win)):
                    if l[(win[i][0])]==l[(win[i][1])]==l[(win[i][2])]=='x':
                        print("Player 1 won")
                        sys.exit()
                    elif l[(win[i][0])]==l[(win[i][1])]==l[(win[i][2])]=='o':
                        print("Player 2 won")
                        sys.exit()
                if set(l) == {'x','o'} :
                    print("It's a tie")
                    sys.exit()
game()