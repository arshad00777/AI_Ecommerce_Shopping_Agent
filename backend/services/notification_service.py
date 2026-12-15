from email.message import EmailMessage
def message(sender,recipient,body):
 m=EmailMessage();m["From"]=sender;m["To"]=recipient;m["Subject"]="ShopAgent price alert";m.set_content(body);return m
