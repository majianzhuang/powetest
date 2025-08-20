import os
import requests


def getmovieid( ):
    url = os.getenv('domain_url') + os.getenv('movieList')
    body = {'page': 1, 'count': 10}
    r = requests.get(url, params=body).json()
    return r['result'][3]['movieId']
