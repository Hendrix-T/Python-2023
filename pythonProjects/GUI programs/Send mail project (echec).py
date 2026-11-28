#Sending a mail using python
#Using the smtplib module (SMTPlibary)
import smtplib
sender = "sender@gmail.com"
reciever = 'reciever@gmail.com'
password = 'Password55'
subject = 'This is an email'
body = 'I wrote an email'

message = f""" From: {sender}
To: {reciever}
Subject: {subject}/n
{body}
""" # """~~""" used to write bulky strings

#create sever object and start transport layer security
sever = smtplib.SMTP("smtp.gmail.com", 587) #587 is the default port num
sever.starttls() #start tls
try:
    #Login
    sever.login(sender, password)  # .login(from-address, password)
    print("You logged in")

    #Send mail
    sever.sendmail(sender, reciever, message) #.sendmail(from-address, to-address, message)
    print('You sent an email')
except smtplib.SMTPAuthenticationError:
    #This error occurs when the username/password cobo was wron RO
    #Or you have to turn on 'Less secure app acces' on browser(Chrome) [forget not to turn this back off]
    print()
    print()
    print("Unable to sign in")
except smtplib.SMTPServerDisconnected:
    print()
    print()
    print("Server disconnected, I don't know why")