from random import randint

class Gestion_data:
    def __init__(self):
        pass
 
# cree ou supprimer et ajouter text
    def ecrir(file, text):              
        with open(file, "w") as file:
            file.write(text)
            file.close()
# ajouter au fichier
    def ajouter(file, text):            
        with open(file, "a") as file:
            file.seek(text)
            file.close()
#lire le fichier
    def lire(file):                     
        with open(file, "r") as file:
            return file.read()
#cree vecteur pour simplifier le traitement
    def create_vecteur(text):          
        return [int(text[i]) for i in range(len(text))]
#cree vecteur avec des 0,1
    def rand_data(lengh):               
        return [randint(0,1) for _ in range(lengh)]
 #cree fichier avec random data
    def rand_data_file(file, lengh):   
        a = Gestion_data.rand_data(lengh)
        r = ""
        for i in range(len(a)):
            r = r + str(a[i])
        Gestion_data.ecrir(file, r)





































