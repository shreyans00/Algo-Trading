import connection
from logzero import logger
import urllib
import json

try:
    instrument_url="https://margincalculator.angelbroking.com/OpenAPI_File/files/OpenAPIScripMaster.json"
    response=urllib.request.urlopen(instrument_url)
    instrument_list = json.loads(response.read())
except Exception as e:
    logger.error("Invalid url")
    raise e
    
# ticker is the stock symbol
def token_lookup(ticker, instrument_list, exchange="NSE"):
    for instrument in instrument_list:
        if instrument["name"] == ticker and instrument["exch_seg"]==exchange and instrument["symbol"].split('-')[-1]=="EQ":
            return instrument["token"]
        
def symbol_lookup(token, instrument_list, exchange="NSE"):
    for instrument in instrument_list:
        if instrument["token"] == token and instrument["exch_seg"]==exchange and instrument["symbol"].split('-')[-1]=="EQ":
            return instrument["name"]

# api json: {"token":"1594","symbol":"INFY-EQ","name":"INFY","expiry":"","strike":"-1.000000","lotsize":"1","instrumenttype":"","exch_seg":"NSE","tick_size":"10.000000"}

token_lookup("INFY", instrument_list)
symbol_lookup("1594", instrument_list)
