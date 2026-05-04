#----------------------------------------
#Script pýthon para probar Git
#Autor: Micaela Pinza [mpinzar@est.ups.edu.ec]
#Fecha: 04-11-2026
#---------------------------------------


def main():
    
    print(r"""\|||///
 .  ======= 
/ \| O   O |
\ / \`___'/ 
 #   _| |_
(#) (     )  
 #\//|* *|\\ 
 #\/(  *  )/   
 #   =====  
 #   ( U ) 
 #   || ||
.#---'| |`----.
`#----' `-----'""")

    
    nombre = input("¿Cómo te llamas?: ")
    edad = int(input("¿Cuántos años tienes?: "))

    
    if edad < 18:
        print("Hola", nombre, "eres menor de edad y tienes", edad, "años")
    else:
        print("Hola", nombre, "eres mayor de edad y tienes", edad, "años")

    print("Bienvenido al mundo de la programación,", nombre)

if __name__ == "__main__":
    main()