#Referencia 
from clases.herencia2.peces import Pez
from clases.herencia2.perros import Perro
from clases.herencia2.gatos import Gato

def main():
    #crear objeto de la clase
    pz = Pez("payaso","nemo","con defecto") #Aqui van los objetos de las propiedades
    #Imprimir el objeto
    print(pz)
    #Llamada a los métodos funcionales 
    pz.respirar()
    pz.nadar()
    
    #crear el objeto 
    pr = Perro("schnauzer","charlie",23)
    print(pr)
    pr.respirar()
    pr.ladrar()
    
    #crear objeto
    gt = Gato("persa","meredith",60)
    print(gt)
    gt.respirar()
    gt.maullar()
    
if __name__ == "__main__":
    main()