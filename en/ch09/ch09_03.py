# Chapter 9 The Automated Check Report — code 3
def send_report(send_mail, beat):
    send_mail()      # if it fails, an exception is raised and we never get below
    beat()           # signal "alive" only after a successful send
