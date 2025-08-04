# Documentation -> https://smartapi.angelbroking.com/docs

from SmartApi import SmartConnect
import os
import pyotp

key_path = r"C:\Users\shrey\OneDrive\Documents\Algorithmic trading"
os.chdir(key_path)
key_secret = open("cred_file.txt","r").read().split()

api_key = key_secret[0]
username = key_secret[1]
pwd = key_secret[2]
smartApi = SmartConnect(api_key)

try:
    token = key_secret[3]
    totp = pyotp.TOTP(token).now()
except Exception as e:
    logger.error("Invalid Token: The provided token is not valid.")
    raise e
    
data = smartApi.generateSession(username, pwd, totp)
