import hmac,hashlib
def signature(secret,order,payment):return hmac.new(secret.encode(),f"{order}|{payment}".encode(),hashlib.sha256).hexdigest()
