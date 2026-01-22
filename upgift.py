import os
os.system('cls')

# 1. Skapa din första funktion som kan plussa två tal och returnera svar med return-kommandot

def nåt():
    return 1 + 4
print(nåt())


# 2. Gör en def-funktion som skriver ut ditt namn

def isak():
     return "isak"
      
print(isak())

   
# 3. Skapa ett program som tar emot namn och lägger i lista - använd funktioner för lägg till, 
# ta bort och ändra namn (OBS! inga print eller input i funktioner)


def lagg_till_namn(lista, namn):
        lista.append(namn)
        return lista

def ta_bort_namn(lista, namn):
        if namn in lista:
            lista.remove(namn)
        return lista
    

def andra_namn(lista, gammalt_namn, nytt_namn):
        if gammalt_namn in lista:
            index = lista.index(gammalt_namn)
            lista[index] = nytt_namn
        return lista


min_lista = []

while True:


    print("Nuvarande lista:", min_lista)


    val = input("skriv (+) för att lägga till \n skriv (-) för att ta bort \n skriv (Ä) för att ändra\n skriv (X) för att gå ut \n : ").upper

    if val == "+":
        namn_in = input("Ange ett namn att lägga till: ")
        min_lista = lagg_till_namn(min_lista, namn_in)

    elif val == "-":
        namn_bort = input("Ange ett namn att ta bort: ")
        min_lista = ta_bort_namn(min_lista, namn_bort)

    elif val == "Ä":
        gammalt = input("Vilket namn vill du byta ut? ")
        nytt = input("Vad ska det nya namnet vara? ")
        min_lista = andra_namn(min_lista, gammalt, nytt)

    elif val == "X":
        break

# 4. Koda en miniräknare (med fyra räknesätt) så den använder en funktion som gör alla sorts beräkningar och ger tillbaka svar med return



def plus(tal_1, tal_2):
    return tal_1 + tal_2

def minus(tal_1, tal_2):
    return tal_1 - tal_2 

def delat(tal_1, tal_2):
    return tal_1 / tal_2 

def gånger(tal_1, tal_2):
    return tal_1 * tal_2 

tal_1  = int(input("skriv ett numer : "))
tal_2  = int(input("skriv ett till numer : "))

print(plus(tal_1, tal_2), minus(tal_1, tal_2), delat(tal_1, tal_2), gånger(tal_1, tal_2))



# 5. ÖVERKURS: gör en funktion som tar emot oändligt många namn som argument och skriver ut dem i en numrerad lista