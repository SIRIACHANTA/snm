import smtplib
from email.message import EmailMessage
def sendmail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('anssiri2004@gmail.com','vzqp tonj bfyy fqgm')
    msg=EmailMessage()
    msg['FROM']='anssiri2004@gmail.com'
    msg['SUBJECT']=subject
    msg['TO']=to
    msg.set_content(body)
    server.send_message(msg)
    server.close()