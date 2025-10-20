import requests
import sys

try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=2650240f2ffe11cc8650ecfc43dcf42503268d0c45cf5545e2076a669b15906a") #return json response
    n=float(sys.argv[1])        #n is a float
    amount=float(response.json()['data']['priceUsd'])*n     #extract the value of a bitcoin and multiply it by the number of bitcoin wanted
    print(f"${amount:,.4f}")        #print the value of n bitcoin with 4 decimal
except requests.RequestException:       #stop the program if the requests.get don't work
    sys.exit('Request failed')



