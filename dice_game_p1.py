import random

def roll_dice():
    dice_nb = random.randint(1,6)
    return dice_nb

def scores(player, computer):

    print("scores: ")
    print(f"player {player}")
    print(f"computer {computer}")

def play_round(round,player,computer):
    count = 0
    while count <=round:
       user = input("t or T for throwing: ")
       if user == 't' or user=='T':
            player +=roll_dice()
            print(f"player: {player}")
            computer +=roll_dice()
            print(f"computer: {computer}")
            count+=1

            if player > computer:
                print("You win")
            else:
                print("you lose")


    scores(player, computer)




           
                

def main():
    player = 0
    computer = 0
    round = int(input("Enter how many rounds you want: "))
    play_round(round, player, computer)
    
main()

    

    
    
    

        
       

    