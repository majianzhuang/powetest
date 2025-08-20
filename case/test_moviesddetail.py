
import os,requests,json

import pytest

from uiles.getdat import getmovieid

class TestMovieDetail():
    # 正面用例—存在电影id去请求
    @pytest.mark.test
    def test_01(self,getid):
        url = os.getenv('domain_url')+os.getenv('moviesdetail')
        movie = getmovieid()
        bady = {'movieId':movie}
        r = requests.get(url,params=bady,headers=getid).json()
        print(json.dumps(r,indent=4,ensure_ascii=False))