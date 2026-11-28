# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
ciutats=("Barcelona","Bilbao","Madrid","Valencia","Sabadell")
print(ciutats[1])
print(ciutats[4])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
numeros=(1,2,3,4,3,6)
print(numeros.count(3))

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def tupla_num(tupla):
    nova=sorted(tupla)
    return nova

numeros=(3,5,2,34,12)
print(tupla_num(numeros))
