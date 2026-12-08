cuvinte_romana = ["mama", "tata"]
cuvinte_engleza = ["mother", "father"]

while True:
    rom_eng = input("Alegeti dictionarul: 1 - romano-englez, 2- englezo-roman: ")

    while rom_eng != "1" and rom_eng != "2":
        rom_eng = input("Alegeti dictionarul: 1 - romano-englez, 2- englezo-roman")

    if rom_eng == "1":
        cuvant = input("Introduceti cuvantul in romana: ").lower()
        if cuvant in cuvinte_romana:
            indx = cuvinte_romana.index(cuvant)
            print(f"Traducerea este: {cuvinte_engleza[indx]}")
        else:
            raspuns = input("Nu exista in baza de date, stii traducerea? (Y/N)")
            raspuns = raspuns.lower()
            if raspuns == "y":
                traducere = input("Scrieti traducerea: ")
                cuvinte_romana.append(cuvant)
                cuvinte_engleza.append(traducere)
            else:
                print("Nu exista traducere")
    if rom_eng == "2":
        cuvant_eng = (input("Introduceti cuvantul in engleza: ")).lower()
        if cuvant_eng in cuvinte_engleza:
            indx_eng = cuvinte_romana.index(cuvant_eng)
            print(f"Traducerea este: {cuvinte_romana[indx_eng]}")
        else:
            raspuns_eng = input("Nu exista in baza de date, stii traducerea? (Y/N)")
            if raspuns_eng == "Y":
                traducere_eng = input("Scrieti traducerea: ")
                cuvinte_engleza.append(cuvant_eng)
                cuvinte_romana.append(traducere_eng)
            else:
                print("Nu exista traducere!")

