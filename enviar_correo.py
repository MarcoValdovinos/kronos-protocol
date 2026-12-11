# ARKHE-ZERO - CC BY-NC-ND 4.0 - (c) ARKHE-ZERO - 51% Humano / 49% IA - https://github.com/MarcoValdovinos/kronos-protocol
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# --- CONFIGURACIÓN ---
remitente = "TU_CORREO@gmail.com"        # <--- CAMBIA ESTO
password = "TU_APP_PASSWORD"             # <--- CAMBIA ESTO (las 16 letras sin espacios)
destinatario = "diana.barragan@congresocdmx.gob.mx" # Destino 1

# --- MENSAJE ---
msg = MIMEMultipart()
msg['From'] = remitente
msg['To'] = destinatario
msg['Subject'] = "Iniciativa: Blindaje Post-Cuantico para el Congreso (NOM-151)"

cuerpo = """
Estimada Diputada Barragan,

Le escribo para presentarle SYCRO, un protocolo de certificacion post-cuantica publicado en el CERN.

Me gustaria ofrecerle una auditoria gratuita de las firmas electronicas de su Congreso.

Demo: https://sycro-valdovinos.vercel.app
Paper: https://doi.org/10.5281/zenodo.24182537

Atentamente,
Marco Valdovinos
"""

msg.attach(MIMEText(cuerpo, 'plain'))

# --- ENVÍO ---
try:
    print("Conectando a Gmail...")
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls() # Inicia la conexión segura (TLS)
    server.login(remitente, password)
    
    print("Enviando correo...")
    server.sendmail(remitente, destinatario, msg.as_string())
    server.quit()
    print("✅ ¡Correo enviado con éxito!")
except Exception as e:
    print(f"❌ Error: {e}")
