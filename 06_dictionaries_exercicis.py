###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.
estudiant={
    "nom":"Patricia",
    "edat":19,
    "assignatures":["CiCe","Fes","SiSde"]
}

print(estudiant["nom"])
print(estudiant["edat"])
print(estudiant["assignatures"])

# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.
print(estudiant["assignatures"][1])
estudiant["edat"]=20
print(estudiant["edat"])


# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.
estudiant["grau"]="enginyieria de telecomunicacions"
del estudiant["edat"]
print(estudiant)

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.
print("nom" in estudiant)
print("email" in estudiant)

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".
for clau,valor in estudiant.items():
    print(f"{clau}:{valor}")


# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
comptador1=0
comptador2=0
comptador3=0
for paraula in paraules:
    if paraula=="sol":
        comptador1+=1
    elif paraula=="lluna":
        comptador2+=1
    elif paraula=="estrella":
        comptador3+=1
comptador_paraules={
    "sol":{comptador1},
    "lluna":{comptador2},
    "estrella":{comptador3}
}
print(comptador_paraules)

