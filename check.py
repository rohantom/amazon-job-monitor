import requests
import smtplib
import os
from email.mime.text import MIMEText

#url="https://www.jobsatamazon.co.uk/app#/jobDetail?jobId=JOB-UK-0000000489&locale=en-GB&cmpid=CGRIEU51H16"
url ="https://www.jobsatamazon.co.uk/app#/jobDetail?jobId=a0Rar000002kD17EAE&locale=en-GB&query=Fulfilment%20Centre%20Warehouse%20Associate"

headers={
"User-Agent":"Mozilla/5.0"
}

r=requests.get(url,headers=headers)

page=r.text.lower()

if "apply now" in page:

    sender=os.environ["EMAIL"]
    password=os.environ["PASSWORD"]

    msg=MIMEText("Amazon Job is OPEN!\n\nApply immediately!\n\n"+url)

    msg["Subject"]="Amazon Job Opened"
    msg["From"]=sender
    msg["To"]=sender

    server=smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(sender,password)
    server.send_message(msg)
    server.quit()

    print("Email sent")

else:
    print("Still Closed")
