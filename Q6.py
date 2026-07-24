#email notification
#smtplib = simple main transfer protocol

import smtplib                                         #python che module
from email.message import EmailMessage                 #class
import sys
import os

def SendMail(Receiver):

    Sender = "sanika@gmail.com"
    Password = "abc06"

    Msg = EmailMessage()

    Msg["Subject"] = "Duplicate File Removal Report"
    Msg["From"] = Sender
    Msg["To"] = Receiver

    Msg.set_content("""
Duplicate File Removal Completed

Please find attached log file.

Thank You
""")

    LogFile = "Marvellous\\DuplicateRemovalLog.log"

    if not os.path.exists(LogFile):
        print("Log File Not Found")
        return

    with open(LogFile, "rb") as f:
        Data = f.read()

    Msg.add_attachment(
        Data,
        maintype="application",
        subtype="octet-stream",
        filename="DuplicateRemovalLog.log"
    )

    Server = smtplib.SMTP("smtp.gmail.com", 587)
    Server.starttls()

    Server.login(Sender, Password)

    Server.send_message(Msg)

    Server.quit()

    print("Mail Sent Successfully")


def main():

    if len(sys.argv) != 2:
        print("Usage : py Q6.py <ReceiverEmail>")
        return

    Receiver = sys.argv[1]

    SendMail(Receiver)


if __name__ == "__main__":
    main()