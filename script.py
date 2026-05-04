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

    
    print("¡Hey! Soy tu amig@ ASCII y estoy feliz de conocerte.")

    
    nombre = input("¿Cómo te llamas?: ")
    edad = int(input("¿Cuántos años tienes?: "))

    
    if edad < 18:
        print(f"¡Qué onda {nombre}! Todavía eres menor de edad, con tus {edad} añitos llenos de energía.")
    else:
        print(f"¡Hey {nombre}! Ya eres mayor de edad y tienes {edad} años de pura sabiduría.")

    
    print(f"Prepárate, {nombre}, porque el mundo de la programación te está esperando para aventuras increíbles!")

if __name__ == "__main__":
    main()