import sys
import smtplib
from email.mime.text import MIMEText

if len(sys.argv) < 2:
    print("Error: Debes pasar el mensaje como parámetro.")
    sys.exit(1)

fromaddr = "uo289640@uniovi.es"
toaddr = "uo289640@uniovi.es"
subject = "Prueba Ejercicio 3 - Examen"
mensaje_texto = sys.argv[1]

msg = MIMEText(mensaje_texto)
msg['From'] = fromaddr
msg['To'] = toaddr
msg['Subject'] = subject

try:
    # Entrega directa al servidor MX de la universidad (SIN contraseña)
    server = smtplib.SMTP('uniovi-es.mail.protection.outlook.com', 25)
    server.starttls() # Iniciamos conexión segura
    server.sendmail(fromaddr, [toaddr], msg.as_string())
    server.quit()
    print("Mensaje enviado correctamente a", toaddr)
except Exception as e:
    print("Error al enviar el mensaje:", e)