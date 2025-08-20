import os

import requests
from uiles.md5encode import md5

class TestBuycket():
    cinemasid=None
    movieId=None
    scheduleld = None
    # 查看我的电影票
    def test_01(self,getid):
        print(getid)

        url = os.getenv('domain_url')+os.getenv('mymovieticket_url')
        r = requests.get(url,headers=getid).json()
        print(r)
        assert '0000'== r['status']
    # 影院id
    def test_02(self,getid):
        url = os.getenv('domain_url') + os.getenv('commendCinemas')
        body = {'page':1,'count':10}
        r = requests.get(url,params=body,headers=getid).json()
        print(r)
        TestBuycket.cinemasid=r['result'][5]['id']
        print(TestBuycket.cinemasid)
    # 电影id
    def test_03(self,getid):
        url = os.getenv('domain_url') + os.getenv('movieList')
        body = {'page': 1, 'count': 10}
        r = requests.get(url, params=body, headers=getid).json()
        print(r)
        TestBuycket.movieId=r['result'][3]['movieId']
        print(TestBuycket.movieId)

    # 根据影院id和电影id查询电影排期列表
    def test_04(self,getid):
        url = os.getenv('domain_url') + os.getenv('movieschedule')
        body = {'movieId':TestBuycket.movieId, 'cinemaId': TestBuycket.cinemasid}
        r = requests.get(url, params=body).json()
        print(r)
        TestBuycket.scheduleld=r['result'][0]['id']


    # 支付下单
    def test_05(self,getid):
        url = os.getenv('domain_url')+os.getenv('movieTickets')
        hx = getid.get('userId')+str(TestBuycket.scheduleld)+'movie'
        print('加密后的:',md5(hx))
        body = {'scheduleId':TestBuycket.scheduleld,'seat':['3-7'],'sign':md5(hx)}
        r = requests.post(url,headers=getid,json=body).json()
        print(r)


