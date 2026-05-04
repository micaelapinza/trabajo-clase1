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

    
    print("¡Hola! Soy tu compañero ASCII y estoy listo para enseñarte cosas geniales.")

    
    nombre = input("¿Cómo te llamas?: ")
    edad = int(input("¿Cuántos años tienes?: "))

    
    if edad < 18:
        print(f"¡Qué onda {nombre}! Todavía eres menor de edad, con {edad} añitos llenos de energía y curiosidad.")
        print("Prepárate, porque en el mundo de la programación, los jóvenes como tú son superpoderosos.")
    else:
        print(f"¡Hey {nombre}! Ya eres mayor de edad y tienes {edad} años de pura experiencia y sabiduría.")
        print("El mundo de la programación te espera con retos que solo tú puedes conquistar.")

    
    print(f"Vamos {nombre}, ¡que la aventura de la programación está por comenzar!")

if __name__ == "__main__":
    main()