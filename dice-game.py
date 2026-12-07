## DICE GAME
import random
import sys

start_game = input("Doriti să jucati zaruri? (Y/N): ")
start_game = start_game.strip().upper()

while start_game != "Y" and start_game != "N":
    start_game = input("Doriti să jucati zaruri? (Y/N): ").strip().upper()


if start_game == "N":
    print("Stopam jocul!")
    sys.exit()

verificare_varsta = int(input("Va rugam introduceti-va varsta: "))
if verificare_varsta < 18:
    print("Acces interzis!")
    sys.exit()

jucatorul_unu_scor = 0
jucatorul_doi_scor = 0

while True:
    jucatorul_unu = random.randint(1, 6) + random.randint(1, 6)
    jucatorul_doi = random.randint(1, 6) + random.randint(1, 6)


    print("Zarurile sunt aruncate!")
    print(f"Rezultat jucator 1: {jucatorul_unu}.")
    print(f"Rezultat jucator 2 :{jucatorul_doi}.")

    if jucatorul_unu == jucatorul_doi:
        print("Remiza!")
    elif jucatorul_unu > jucatorul_doi:
        print("Jucatorul 1 este castigator!")
        jucatorul_unu_scor += 1
    else:
        print("Jucatorul 2 este castigator")
        jucatorul_doi_scor += 1

    continua = input("Doriti sa mai continuati? (Y/N): ").strip().upper()
    if continua == "N":
        print("Jocul s-a terminat")
        print(f"Scor jucator 1 {jucatorul_unu_scor}")
        print(f"Scor jucator 2 {jucatorul_doi_scor}")
        if jucatorul_unu_scor > jucatorul_doi_scor:
            print("Jucatorul 1 este castigatorul partidei!")
        elif jucatorul_unu_scor == jucatorul_doi_scor:
            print("Remiza!")
        else:
            print("Jucatorul 2  este castigatorul partidei!")

    if jucatorul_unu_scor == 5 or jucatorul_doi_scor == 5:
        print("Jocul s-a terminat")
        print(f"Scor jucator 1 {jucatorul_unu_scor}")
        print(f"Scor jucator 2 {jucatorul_doi_scor}")
        if jucatorul_unu_scor > jucatorul_doi_scor:
            print("Jucatorul 1 este castigatorul partidei!")
        elif jucatorul_unu_scor == jucatorul_doi_scor:
            print("Remiza!")
        else:
            print("Jucatorul 2  este castigatorul partidei!")
        break








