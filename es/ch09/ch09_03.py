# Capítulo 9 El informe de verificación automática — code 3
def send_report(send_mail, beat):
    send_mail()      # si falla, lanza una excepción y no sigue hacia abajo
    beat()           # avisa que "está vivo" solo después de un envío exitoso
