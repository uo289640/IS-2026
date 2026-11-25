import sys
import smtplib
import getpass
import email.message
import email.utils

if len(sys.argv) < 2:
    print("Error: Debes pasar el mensaje como parámetro.")
    sys.exit(1)

# Variables obligatorias según el enunciado
fromaddr = "raquelmglez16@gmail.com"  
toaddr = "uo289640@uniovi.es"                
subject = "Prueba Ejercicio 3 - Examen"
mensaje_texto = sys.argv[1]

# Construcción del mensaje usando la librería email
mensaje = email.message.EmailMessage()
mensaje['To'] = toaddr
mensaje['From'] = fromaddr
mensaje['Subject'] = subject
mensaje['Date'] = email.utils.formatdate(localtime=True)
mensaje['Message-ID'] = email.utils.make_msgid()
mensaje.set_content(mensaje_texto)

try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    
    # Contraseña por terminal para no manchar el código del examen
    password = getpass.getpass("Contraseña de aplicación de Gmail: ")
    
    server.login(fromaddr, password)
    server.sendmail(fromaddr, [toaddr], mensaje.as_bytes())
    server.quit()
    print("Mensaje enviado correctamente a", toaddr)
except Exception as e:
    print("Error al enviar el mensaje:", e)