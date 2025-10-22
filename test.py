#script 1

#nom=input("quel est votre nom?")
#prenom=input("quel est votre prenom?")
#print(nom, prenom)

#################################################
#script 2    #Essaye avec while

# entier=[1,2,3,4,12]
# for i in entier:
# print("il est paire"%i)
# pour commenter un bloc ⌘ + /

#####################################################
#script 3

# entier=int(input("Saisir un entier : "))
# if entier==0:
#     print("null")
# elif entier>0:
#     print("l'entier est un nombre positif")
# else :
#     print("l'entier est un nombre negatif")

#######################################################

#script 4 

# nom=input("quel est votre nom ? ")
# for i in nom:
#     print(i)
#########################################################

#script 5

# for i in range (0,15): #0 start 10 stop 10 étant non inclut 
#     i+=1
#     print(i-1)

#########################################################

#script 6

# i=0
# while (i>=0):
#     i+=1
#     if i==8:continue #permet de sauter de 8 dcp
#     elif i > 10: break
#     else: print(i)

##########################################################

#script 7 
# def detecter_lettre():
#     chaine="sara"
#     lettre="a"

#     for char in chaine:
#         if char==lettre:
#             return True
#         else:
#             return False

# print(detecter_lettre())

#########################################################

# #script 8   #utilisation de cont()

# lettre="e"
# mot="jenesaispas"
# i=0
# # print(len(mot))  #dit la longeur d'une chaine de car
# for chat in mot:     #on peut utiliser if ou for
#         if chat==lettre:
#               i+=1

# print(i)

#########################################################
#version2 script 8 

# lettre="e"
# mot="jenesaispas"
# #print(len(mot))  #dit la longeur d'une chaine de car
# if lettre in mot:
#     print("il y a ",mot.count(lettre))  #cequejecherche.count(en parametre la lettre)
# else:
#     print("il y a pas la lettre recherché")
            

############################################################

#script 9 

# def carre(a):
#     print(a**2)

# carre(2)

##############################################################

#script 10

# def somme(a,b,c):
#     print(a+b+c)

# somme(1,1,2)


###############################################################

#script 11

# def conversion_dollar():
#     dollar=1.18
#     conversion=0

#     for i in range(100,201):
#         conversion=dollar*i
#         # print(f"Pour {i} euros on a {conversion:.2f} dollars") #:.f deux chiffres après la virgule
#         print(f"Pour {i} euros on a {round(conversion,2)} dollars") #round(variable,2) pour avoir 2 chiffres apres la virgule
# conversion_dollar()

        
        

################################################################

#script 12 

# def boucle(cara):
#     for i in range (7):
#             print(cara*i) 


# mot=input("saisir un mot : ")
# print(boucle(mot)) 

