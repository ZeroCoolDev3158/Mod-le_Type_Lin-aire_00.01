# print ("3 = 2 * 1 + 1") 
# print ("5 = 2 * 2 + 1") 
# print ("7 = 2 * 3 + 1") 
# print ("9 = 2 * 4 + 1") 
# print ("11 = 2 * 5 + 1")


#Déduction de (f)y = 2x + 1

# On attribut à X un chiffre (Remplacer par input)
X = 1

#On boucle avec une incrémentation  
for cpt in range(10):
    Y = 2 * X +1
    print (f"x = {X:.1f}  y = {Y:.1f}\n")
    
    result = Y
    X = X +1
    #print (result)
else: 
      print(f"FALSE = {cpt}\n")

#/////////////////////////////////////////////////////////////////////////////////////////////////

#Induction de (f)y = 2x + 1

#Dataset 
x = [1, 2, 3, 4, 5]
y = [3, 5, 7, 9, 11]

#Résultat d'une fonction linéaire de type affine (y = 2x + 1)
print (x)
print (y,"\n")

#Poids = w et b = Biais, définis au hasard  
w = 0.0 
b = 0.0

#Learning Rate, taux d'apprentissage (taille du petit pas = alpha)
lr = 0.01


#Boucle d'apprentissage 
for epoch in range (10):
        total_error = 0 
        for i in range(len(x)):
            #Prédiction, Fonction d'activation
            y_pred = w * x[i] + b 

            print("epoch = ",epoch)
            print("Prédiction, Fonction d'activation :")
            print(f"(Prédiction : {y_pred}) <--- (Poids : {w}) * (x{x[i]}) + (Biais : {b})\n")
            #print(epoch)

            #Erreur, Fontion de coût 
            error = y_pred - y[i]

            print("Erreur, Fontion de coût :")
            print(f"(Erreur : {error}) <--- (Prédiction : {y_pred}) -  (y{y[i]})\n")

            # Fonction exponentielle
            total_error += error  ** 2

            print("Fonction exponentielle :")
            print(f"(Somme des erreurs : {total_error}) += (error :{error})\n")
            
            #Descente de gradient et ajustement des poids 
            w -= lr * error * x[i]
            b -= lr * error

            
            print("Descente de gradient et ajustement des poids :")
            print(f"(Poids (w) :{w:.5f}) -= (Learning Rate : {lr:.5f}) * (error : {error:.5f}) * (x{x[i]})\n")

            print(f"(Biais (b) :{b:.5f}) -= (Learning Rate : {lr:.5f}) * (error : {error:.5f})\n")
            print(f">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>\n")



            #print(w, lr, error, x)
            #print(w)
            #print(x)
            #print(b)
            #print(error)

        if epoch % 100 == 0: 
              print(f"-----------------------------------------------------------------------------------\n")
              print(f"Epoch {epoch}, (Poids) w = {w:.3f}, (Biais) b={b:.3f} -> Erreur = {total_error:.3f}\n")
              #print(lr)
              #print(error)
