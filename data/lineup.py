"""후보 30인 라인업 (분류·이름·연도·한 줄 소개). 발행된 인물은 build_site.py가 href를 채운다."""

LINEUP = [
 {
  "id": "biz",
  "icon": "<path d=\"M9 2.2c2.5 1.9 3.4 4.4 3.4 6.7 0 1.2-.3 2.2-.9 3.1H6.5a6.2 6.2 0 0 1-.9-3.1c0-2.3.9-4.8 3.4-6.7Z\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linejoin=\"round\"/><circle cx=\"9\" cy=\"6.5\" r=\"1.4\" stroke=\"currentColor\" stroke-width=\"1.1\"/><path d=\"M6.5 14h5M7.4 16h3.2\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linecap=\"round\"/>",
  "title": "창업·도전",
  "people": [
   {
    "name": "앤드루 카네기",
    "years": "1835 — 1919",
    "hook": "보일러실 소년, 첫 투자에서 전 재산을 잃다"
   },
   {
    "name": "헨리 포드",
    "years": "1863 — 1947",
    "hook": "2번 문 닫은 회사, 3번째는 자동차였다"
   },
   {
    "name": "밀턴 허쉬",
    "years": "1857 — 1945",
    "hook": "2번 문 닫은 사탕가게, 3번째에서 초콜릿"
   },
   {
    "name": "찰스 굿이어",
    "years": "1800 — 1860",
    "hook": "빚과 감옥, 그래도 고무를 놓지 않았다"
   },
   {
    "name": "코노스케 마쓰시타",
    "years": "1894 — 1989",
    "hook": "폐병과 가난, 대학 대신 공장"
   },
   {
    "name": "혼다 소이치로",
    "years": "1906 — 1991",
    "hook": "공장이 사라진 뒤, 엔진부터 다시"
   },
   {
    "name": "정주영",
    "years": "1915 — 2001",
    "hook": "소 판 70원을 품고 4번째 가출"
   },
   {
    "name": "이병철",
    "years": "1910 — 1987",
    "hook": "3번의 실패 끝에 연 가게"
   },
   {
    "name": "앙리 네슬레",
    "years": "1814 — 1890",
    "hook": "의사가 만든 분유, 처음엔 아무도 사지 않았다"
   },
   {
    "name": "레비 스트라우스",
    "years": "1829 — 1902",
    "hook": "금을 캐러 간 청년이 판 것은 바지였다"
   },
   {
    "name": "월트 디즈니",
    "years": "1901 — 1966",
    "hook": "판권도 사람도 잃은 기차에서 그린 쥐"
   },
   {
    "name": "레이 크록",
    "years": "1902 — 1984",
    "hook": "52세까지 남의 물건을 팔다, 1호점을 열다"
   },
   {
    "name": "커널 샌더스",
    "years": "1890 — 1980",
    "hook": "월 105달러로 남은 66세, 차에 압력솥을 싣다"
   },
   {
    "name": "에스티 로더",
    "years": "1908 — 2004",
    "hook": "거절당한 크림, 립스틱 80자루로 줄을 세우다"
   },
   {
    "name": "코코 샤넬",
    "years": "1883 — 1971",
    "hook": "고아원 재봉사가 코르셋을 벗기다"
   },
   {
    "name": "모리타 아키오",
    "years": "1921 — 1999",
    "hook": "불탄 백화점 3층, 밥솥부터 실패한 회사"
   },
   {
    "name": "유일한",
    "years": "1895 — 1971",
    "hook": "9세에 떠나, 전 재산을 남기고 떠나다"
   },
   {
    "name": "스티브 잡스",
    "years": "1955 — 2011",
    "hook": "30세에 쫓겨난 회사로 42세에 돌아오다"
   },
   {
    "name": "잉바르 캄프라드",
    "years": "1926 — 2018",
    "hook": "끊긴 가구를 납작한 상자로 뚫다"
   },
   {
    "name": "안도 모모후쿠",
    "years": "1910 — 2007",
    "hook": "47세의 파산, 오두막의 1년, 마법의 라멘"
   },
   {
    "name": "샘 월턴",
    "years": "1918 — 1992",
    "hook": "갱신 조항이 없던 계약서, 220마일 밖에서 다시"
   },
   {
    "name": "조지 이스트먼",
    "years": "1854 — 1932",
    "hook": "은행원이 밤마다 어머니 부엌에서 실험한 것"
   },
   {
    "name": "메리 케이 애시",
    "years": "1918 — 2001",
    "hook": "45세의 퇴직, 1개월 뒤의 창업"
   },
   {
    "name": "미키모토 고키치",
    "years": "1858 — 1954",
    "hook": "적조가 조개를 죽인 이듬해, 5알이 남았다"
   },
   {
    "name": "제임스 다이슨",
    "years": "1947 — ",
    "hook": "5,126번의 실패, 5,127번째 시제품"
   },
   {
    "name": "하워드 슐츠",
    "years": "1953 — ",
    "hook": "242명 가운데 217명이 거절한 계획"
   },
   {
    "name": "엔초 페라리",
    "years": "1898 — 1988",
    "hook": "2번 불탄 공장에서 49세에 만든 첫 차"
   },
   {
    "name": "필 나이트",
    "years": "1938 — ",
    "hook": "50달러 샘플에서 차 트렁크의 신발가게, 그리고 나이키"
   },
   {
    "name": "구인회",
    "years": "1907 — 1969",
    "hook": "잘 팔린 크림의 뚜껑이 자꾸 깨져서"
   },
   {
    "name": "도요다 기이치로",
    "years": "1894 — 1952",
    "hook": "엔진 주물 500개를 버리고 만든 첫 승용차"
   },
   {
    "name": "C. J. 워커 부인",
    "years": "1867 — 1919",
    "hook": "세탁부에서 2만 명의 판매원을 둔 회사까지"
   },
   {
    "name": "킹 질레트",
    "years": "1855 — 1932",
    "hook": "만들 수 없다던 면도날, 첫해 판매 51개"
   },
   {
    "name": "헨리 하인즈",
    "years": "1844 — 1919",
    "hook": "파산 두 달 뒤, 이름을 뺀 회사로 다시"
   },
   {
    "name": "존 D. 록펠러",
    "years": "1839 — 1937",
    "hook": "6주 동안 같은 거리를 다시 걸은 16세"
   },
   {
    "name": "J. P. 모건",
    "years": "1837 — 1913",
    "hook": "새벽 4시 45분, 서명이 끝나야 열린 문"
   },
   {
    "name": "시부사와 에이이치",
    "years": "1840 — 1931",
    "hook": "관청을 나온 해에 세운 일본 첫 은행"
   },
   {
    "name": "코넬리어스 밴더빌트",
    "years": "1794 — 1877",
    "hook": "물을 탄 주식에 진 74세가 지은 역"
   },
   {
    "name": "윌리엄 보잉",
    "years": "1881 — 1956",
    "hook": "부품을 몇 달 기다리라는 말에 공장을 세웠다"
   },
   {
    "name": "조지프 퓰리처",
    "years": "1847 — 1911",
    "hook": "연 4만 달러를 잃던 신문을 15,000부에서 60만 부로"
   },
   {
    "name": "릴리안 길브레스",
    "years": "1878 — 1972",
    "hook": "남편의 전화가 끊긴 뒤 11명의 아이와 회사를 떠안았다"
   },
   {
    "name": "윌리스 캐리어",
    "years": "1876 — 1950",
    "hook": "종이가 늘어난 여름, 물을 뿌려 공기를 말렸다"
   },
   {
    "name": "페르디난트 포르쉐",
    "years": "1875 — 1951",
    "hook": "55세, 생명보험을 담보로 아무도 주문하지 않은 차를 그렸다"
   },
   {
    "name": "앙드레 시트로엥",
    "years": "1878 — 1935",
    "hook": "신차를 내놓은 4월과 회사를 잃은 12월 사이, 8개월"
   },
   {
    "name": "토머스 J. 왓슨",
    "years": "1874 — 1956",
    "hook": "감옥에 갈 수도 있던 40세, 사장 자리 대신 총무를 받았다"
   },
   {
    "name": "에드윈 H. 랜드",
    "years": "1909 — 1991",
    "hook": "매출이 200만 달러 아래로 떨어진 해, 1분짜리 사진"
   },
   {
    "name": "아서 기네스",
    "years": "1725 — 1803",
    "hook": "34세에 버려진 양조장을 9,000년 빌렸다"
   },
   {
    "name": "알프레드 노벨",
    "years": "1833 — 1896",
    "hook": "동생이 죽은 작업장 폭발, 3년 뒤 다이너마이트"
   },
   {
    "name": "칼 벤츠",
    "years": "1844 — 1929",
    "hook": "공구를 압류당한 회사, 지분 5%로 나온 회사, 3번째 공장에서 첫 차"
   },
   {
    "name": "조지 웨스팅하우스",
    "years": "1846 — 1914",
    "hook": "공기관이 끊어지면 멈추는 브레이크, 1907년 회사를 잃어도 특허는 계속"
   },
   {
    "name": "크리스티안 디올",
    "years": "1905 — 1957",
    "hook": "재산도 어머니도 잃은 해, 침대에서 옷 그림을 그렸다"
   },
   {
    "name": "존 로지 베어드",
    "years": "1888 — 1946",
    "hook": "모자 상자와 뜨개 바늘로 만든 화면, 1,000볼트 감전과 퇴거"
   },
   {
    "name": "이브 생 로랑",
    "years": "1936 — 2008",
    "hook": "병실로 온 해고 통지, 1년 뒤 세운 자기 하우스"
   },
   {
    "name": "뤼미에르 형제",
    "years": "1862 — 1954",
    "hook": "“영화는 미래가 없는 발명”이라 말한 두 형제가 연 어두운 방"
   },
   {
    "name": "구스타브 에펠",
    "years": "1832 — 1923",
    "hook": "이름을 회사에서 뗀 61세, 70세에 풍동을 세우다"
   },
   {
    "name": "토머스 쿡",
    "years": "1808 — 1892",
    "hook": "15마일을 걸으며 떠올린 1실링짜리 기차"
   },
   {
    "name": "루이 비통",
    "years": "1821 — 1892",
    "hook": "13세에 470킬로미터를 걸어 파리에 닿은 소년"
   },
   {
    "name": "고트프리트 다임러",
    "years": "1834 — 1900",
    "hook": "위조범으로 신고된 정원에서 엔진을 만들다"
   },
   {
    "name": "로알드 아문센",
    "years": "1872 — 1928",
    "hook": "얼음에 갇힌 2년이 13년 뒤 남극점을 만들었다"
   },
   {
    "name": "조르주 멜리에스",
    "years": "1861 — 1938",
    "hook": "필름 400편이 녹아내린 뒤 기차역에서 장난감을 팔다"
   },
   {
    "name": "아멜리아 에어하트",
    "years": "1897 — 1937",
    "hook": "짐이라고 불린 사람이 4년 뒤 혼자 대서양을 건넜다"
   },
   {
    "name": "줄리어스 로젠월드",
    "years": "1862 — 1932",
    "hook": "이름을 새기지 않은 사람이 5,388개의 학교를 남겼다"
   },
   {
    "name": "존 보글",
    "years": "1929 — 2019",
    "hook": "해고된 사람이 만든 펀드를 아무도 사지 않았다"
   },
   {
    "name": "헤르만 홀러리스",
    "years": "1860 — 1929",
    "hook": "윤년에 태어난 기술자가 8년 걸리던 인구조사를 6년으로 줄였다"
   },
   {
    "name": "존 워너메이커",
    "years": "1838 — 1922",
    "hook": "벽돌공의 아들이 버려진 기차역에서 필라델피아 첫 백화점을 열었다"
   },
   {
    "name": "해리 고든 셀프리지",
    "years": "1858 — 1947",
    "hook": "아무도 가게를 열지 않던 거리에서 시작해 80대에 모든 것을 잃었다"
   },
   {
    "name": "윌 키스 켈로그",
    "years": "1860 — 1951",
    "hook": "눈이 나빠 바보라 불린 소년이 45세에 형의 회사를 나와 아침을 바꿨다"
   },
   {
    "name": "클라렌스 버즈아이",
    "years": "1886 — 1956",
    "hook": "회사가 파산한 해에 상자째 얼리는 방식을 만들어 다시 일어섰다"
   },
   {
    "name": "피터 쿠퍼",
    "years": "1791 — 1883",
    "hook": "말에게 진 기관차가 30년 뒤 무료 학교가 됐다"
   },
   {
    "name": "롤런드 허시 메이시",
    "years": "1822 — 1877",
    "hook": "가게 4곳이 문을 닫은 뒤 연 6번가 가게, 첫날 매출 $11.08"
   },
   {
    "name": "헨리 로이스",
    "years": "1863 — 1933",
    "hook": "신문팔이 소년이 40세에 뜯어고친 차가 롤스로이스가 됐다"
   },
   {
    "name": "리처드 워런 시어스",
    "years": "1863 — 1914",
    "hook": "보석상이 거절한 금시계를 14달러에 팔아 6개월에 5,000달러를 남겼다"
   },
   {
    "name": "아마데오 잔니니",
    "years": "1870 — 1949",
    "hook": "대지진 뒤 통나무 두 개에 판자를 얹고 악수로 대출했다"
   },
   {
    "name": "프랭크 W. 울워스",
    "years": "1852 — 1919",
    "hook": "5전 가게가 몇 주 만에 문을 닫았고, 34년 뒤 586개 점이 됐다"
   },
   {
    "name": "토머스 리프턴",
    "years": "1848 — 1931",
    "hook": "아메리카스컵에 5번 도전해 5번 지고, 그 패배로 차를 팔았다"
   },
   {
    "name": "윌리엄 리글리 주니어",
    "years": "1861 — 1932",
    "hook": "공황에 광고값이 떨어지자 빚을 내 150만 달러어치를 샀다"
   },
   {
    "name": "아이작 메릿 싱어",
    "years": "1811 — 1875",
    "hook": "무일푼 배우가 40달러와 11일로 재봉틀을 만들다"
   },
   {
    "name": "엘리샤 그레이브스 오티스",
    "years": "1811 — 1861",
    "hook": "사업이 무너질 때마다 기계를 만들던 정비공, 밧줄을 자르다"
   },
   {
    "name": "제임스 루이스 크래프트",
    "years": "1874 — 1953",
    "hook": "동업자에게 버려진 65달러로 마차를 빌려 치즈를 팔다"
   },
   {
    "name": "에르네스트 솔베이",
    "years": "1838 — 1922",
    "hook": "흉막염으로 대학을 놓친 청년, 가스 공장에서 소다회를 바꾸다"
   },
   {
    "name": "로버트 보쉬",
    "years": "1861 — 1942",
    "hook": "25세의 뒷골목 작업장이 세계의 점화장치가 되다"
   },
   {
    "name": "월터 크라이슬러",
    "years": "1875 — 1940",
    "hook": "44세에 밀려나 50세에 자기 이름의 회사를 세우다"
   },
   {
    "name": "찰스 다우",
    "years": "1851 — 1902",
    "hook": "마을 학교 1칸만 다닌 소년이 11개 종목의 평균을 만들다"
   },
   {
    "name": "사이러스 맥코믹",
    "years": "1809 — 1884",
    "hook": "특허를 받고도 7년 동안 거의 팔리지 않았다"
   },
   {
    "name": "밀턴 브래들리",
    "years": "1836 — 1911",
    "hook": "링컨이 수염을 기르자 재고를 태워야 했다"
   },
   {
    "name": "윌리엄 듀랜트",
    "years": "1861 — 1947",
    "hook": "마차로 백만장자가 되고 자동차 회사를 2번 세우고 2번 잃었다"
   },
   {
    "name": "조지 풀먼",
    "years": "1831 — 1897",
    "hook": "건물을 통째로 들어 올리던 기술자가 기차에 침대를 들였다"
   },
   {
    "name": "찰스 케터링",
    "years": "1876 — 1958",
    "hook": "눈이 나빠 학교를 그만둔 소년이 손 크랭크를 없앴다"
   },
   {
    "name": "프레드릭 튜더",
    "years": "1783 — 1864",
    "hook": "농담이라 불린 얼음 배가 4,500달러를 잃었다"
   },
   {
    "name": "매기 레나 워커",
    "years": "1864 — 1934",
    "hook": "노예의 딸이 31센트를 받는 은행을 세웠다"
   },
   {
    "name": "존 디어",
    "years": "1804 — 1886",
    "hook": "대장간이 2번 불탄 끝에 흙이 붙지 않는 쟁기를 만들었다"
   },
   {
    "name": "아르망 푸조",
    "years": "1849 — 1915",
    "hook": "사촌이 자동차 투자를 거절하자 회사를 갈라 세웠다"
   },
   {
    "name": "루돌프 디젤",
    "years": "1858 — 1913",
    "hook": "폭발 사고와 소송 끝에 26.2퍼센트의 엔진을 만들었다"
   },
   {
    "name": "에른스트 아베",
    "years": "1840 — 1905",
    "hook": "아버지의 14시간을 기억해 1900년 8시간 노동제를 도입했다"
   },
 {
    "name": "일라이 휘트니",
    "years": "1765 — 1825",
    "hook": "하루 1파운드를 55파운드로 바꾸고 빚을 남겼다"
   },
 {
    "name": "리처드 아크라이트",
    "years": "1732 — 1792",
    "hook": "글을 배우지 못한 이발사가 물레방아 옆에 공장을 세웠다"
   },
 {
    "name": "조지 스티븐슨",
    "years": "1781 — 1848",
    "hook": "17살까지 글을 몰랐던 소년이 450명을 태운 기차를 몰았다"
   },
 {
    "name": "제임스 J. 힐",
    "years": "1838 — 1916",
    "hook": "한쪽 눈이 멀고 14살에 학교를 떠난 소년이 1,700마일을 놓았다"
   },
 {
    "name": "조시아 웨지우드",
    "years": "1730 — 1795",
    "hook": "다리를 잃은 이듬해 왕과 황후의 식기를 만들었다"
   },
   {
    "name": "존 제이콥 애스터",
    "years": "1763 — 1848",
    "hook": "전쟁에 잃은 모피 왕국, 4년 뒤 법 1줄로 되찾다"
   },
   {
    "name": "사이러스 필드",
    "years": "1819 — 1892",
    "hook": "3번 끊어진 케이블, 4번째에 대서양을 이었다"
   },
   {
    "name": "조세프 마리 자카드",
    "years": "1752 — 1834",
    "hook": "노동자를 덜어 주려 만든 직기를 노동자들이 광장에서 부쉈다"
   },
   {
    "name": "루이 다게르",
    "years": "1787 — 1851",
    "hook": "불이 난 밤, 5층의 사진판을 지켜 달라고 소리쳤다"
   },
  ]
 },
 {
  "id": "sci",
  "icon": "<path d=\"M7.2 2.5h3.6M8 2.5v4.2L4.4 14a1.4 1.4 0 0 0 1.2 2h6.8a1.4 1.4 0 0 0 1.2-2L10 6.7V2.5\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M6.3 11.6h5.4\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linecap=\"round\"/>",
  "title": "과학·발명",
  "people": [
   {
    "name": "토머스 에디슨",
    "years": "1847 — 1931",
    "hook": "67세, 연구소가 타버린 다음 날",
    "href": "../stories/edison-1914.html"
   },
   {
    "name": "니콜라 테슬라",
    "years": "1856 — 1943",
    "hook": "1895, 실험실이 재가 된 새벽",
    "href": "../stories/tesla-1895.html"
   },
   {
    "name": "마리 퀴리",
    "years": "1867 — 1934",
    "hook": "라듐을 찾기까지, 창고 실험실의 4년"
   },
   {
    "name": "라이트 형제",
    "years": "1867 — 1948",
    "hook": "자전거 가게에서 날개를 만들다"
   },
   {
    "name": "마이클 패러데이",
    "years": "1791 — 1867",
    "hook": "제본공의 노트가 왕립연구소로"
   },
   {
    "name": "루이 파스퇴르",
    "years": "1822 — 1895",
    "hook": "개 50마리에서 멈춘 백신, 사람에게 처음"
   },
   {
    "name": "찰스 다윈",
    "years": "1809 — 1882",
    "hook": "20년 동안 출판하지 못한 이론"
   },
   {
    "name": "조지 워싱턴 카버",
    "years": "1864 — 1943",
    "hook": "노예의 아들, 땅에서 쓰임을 찾다"
   },
   {
    "name": "장영실",
    "years": "1390? — 1450?",
    "hook": "노비에서 정3품까지, 측우기를 만든 손"
   },
   {
    "name": "알렉산더 그레이엄 벨",
    "years": "1847 — 1922",
    "hook": "청각장애인을 가르치던 교사가 전화를 만들다"
   },
   {
    "name": "알베르트 아인슈타인",
    "years": "1879 — 1955",
    "hook": "교수가 되지 못한 특허청 직원의 1905년"
   },
   {
    "name": "갈릴레오 갈릴레이",
    "years": "1564 — 1642",
    "hook": "눈이 먼 채로 끝낸 마지막 책"
   },
   {
    "name": "요하네스 케플러",
    "years": "1571 — 1630",
    "hook": "같은 계산 70번, 원을 버리다"
   },
   {
    "name": "알렉산더 플레밍",
    "years": "1881 — 1955",
    "hook": "아무도 믿지 않은 곰팡이, 10년"
   },
   {
    "name": "로절린드 프랭클린",
    "years": "1920 — 1958",
    "hook": "그녀의 51번째 사진, 그녀 이름 없는 논문"
   },
   {
    "name": "에이다 러브레이스",
    "years": "1815 — 1852",
    "hook": "기계가 음악을 다룰 수 있다고 적은 1843년"
   },
   {
    "name": "석주명",
    "years": "1908 — 1950",
    "hook": "나비 75만 마리로 844개 이름을 지우다"
   },
   {
    "name": "리제 마이트너",
    "years": "1878 — 1968",
    "hook": "핵분열을 계산하고 노벨상에서 빠지다"
   },
   {
    "name": "이그나츠 제멜바이스",
    "years": "1818 — 1865",
    "hook": "18%를 2%로 만든 손, 믿지 않은 의학계"
   },
   {
    "name": "앨런 튜링",
    "years": "1912 — 1954",
    "hook": "전쟁을 2년 줄인 계산, 유죄가 된 사랑"
   },
   {
    "name": "우장춘",
    "years": "1898 — 1959",
    "hook": "이름을 바꾸지 않은 채 씨앗 없던 나라로"
   },
   {
    "name": "존 내시",
    "years": "1928 — 2015",
    "hook": "30세의 진단, 30여 년의 침묵"
   },
   {
    "name": "캐서린 존슨",
    "years": "1918 — 2020",
    "hook": "손으로 다시 계산한 궤도, 우주인은 그 숫자를 믿었다"
   },
   {
    "name": "스티븐 호킹",
    "years": "1942 — 2018",
    "hook": "2년이라던 진단, 55년의 계산"
   },
   {
    "name": "장기려",
    "years": "1911 — 1995",
    "hook": "진료비를 먼저 묻지 않은 병원"
   },
   {
    "name": "그레이스 호퍼",
    "years": "1906 — 1992",
    "hook": "산수만 한다던 기계에게 영어를 가르쳤다"
   },
   {
    "name": "카탈린 카리코",
    "years": "1955 — ",
    "hook": "강등된 해에도 남은 실험실의 mRNA"
   },
   {
    "name": "조너스 솔크",
    "years": "1914 — 1995",
    "hook": "7년의 의심, 그리고 특허를 내지 않은 백신"
   },
   {
    "name": "리처드 파인먼",
    "years": "1918 — 1988",
    "hook": "아내를 잃은 뒤 봉해 둔 편지 한 장"
   },
   {
    "name": "바버라 매클린톡",
    "years": "1902 — 1992",
    "hook": "아무도 믿지 않은 유전자, 32년 뒤의 노벨상"
   },
   {
    "name": "S. 찬드라세카르",
    "years": "1910 — 1995",
    "hook": "24세의 계산을 세계적 권위가 웃어넘겼다"
   },
   {
    "name": "이휘소",
    "years": "1935 — 1977",
    "hook": "물리학과로 못 간 학생이 표준모형의 계산을 남겼다"
   },
   {
    "name": "로버트 고다드",
    "years": "1882 — 1945",
    "hook": "조롱받은 논문 8줄, 6년 뒤 41피트"
   },
   {
    "name": "알프레드 베게너",
    "years": "1880 — 1930",
    "hook": "대륙이 움직인다고 했다가 30년 뒤에 옳았던 사람"
   },
   {
    "name": "제임스 클러크 맥스웰",
    "years": "1831 — 1879",
    "hook": "자리가 사라진 해에 계산한 빛의 속도"
   },
   {
    "name": "굴리엘모 마르코니",
    "years": "1874 — 1937",
    "hook": "답장 없는 편지, 세관에서 부순 장비"
   },
   {
    "name": "찰스 배비지",
    "years": "1791 — 1871",
    "hook": "정부가 멈춘 기계를 28년 더 그렸다"
   },
   {
    "name": "로베르트 코흐",
    "years": "1843 — 1910",
    "hook": "진찰실 절반을 커튼으로 가른 실험실"
   },
   {
    "name": "레이첼 카슨",
    "years": "1907 — 1964",
    "hook": "전이된 암을 숨기고 새가 없는 봄을 썼다"
   },
   {
    "name": "에드윈 허블",
    "years": "1889 — 1953",
    "hook": "판 위의 N 하나를 지우고 VAR!이라고 적었다"
   },
   {
    "name": "알렉산더 폰 훔볼트",
    "years": "1769 — 1859",
    "hook": "정상 377미터 아래에서 산을 재기 시작했다"
   },
   {
    "name": "앙리 베크렐",
    "years": "1852 — 1908",
    "hook": "흐린 이틀, 서랍 속 감광판이 자기 가설을 뒤집었다"
   },
   {
    "name": "에드워드 제너",
    "years": "1749 — 1823",
    "hook": "8살의 팔에 두 번 그은 상처, 그리고 23건의 증명"
   },
   {
    "name": "헤디 라마르",
    "years": "1914 — 2000",
    "hook": "가장 유명한 얼굴이 88개 주파수로 특허를 냈다"
   },
   {
    "name": "리타 레비몬탈치니",
    "years": "1909 — 2012",
    "hook": "대학에서 쫓겨난 해, 침실에 현미경을 놓았다"
   },
   {
    "name": "존 바딘",
    "years": "1908 — 1991",
    "hook": "트랜지스터를 만든 뒤 쫓겨나 46년 된 문제를 풀었다"
   },
   {
    "name": "막스 플랑크",
    "years": "1858 — 1947",
    "hook": "실험값을 맞추려고 1900년 자기 물리학을 버렸다"
   },
   {
    "name": "라이너스 폴링",
    "years": "1901 — 1994",
    "hook": "DNA를 틀리게 그린 해, 그는 52세였다"
   },
   {
    "name": "빌헬름 뢴트겐",
    "years": "1845 — 1923",
    "hook": "누명으로 퇴학당한 학생이 첫 노벨 물리학상을 받았다"
   },
   {
    "name": "엔리코 페르미",
    "years": "1901 — 1954",
    "hook": "틀린 노벨상 뒤에 스쿼시 코트에서 처음 불을 붙였다"
   },
   {
    "name": "닐스 보어",
    "years": "1885 — 1962",
    "hook": "어선으로 국경을 넘고 폭격기 폭탄창에 누워 영국으로 갔다"
   },
   {
    "name": "J. 로버트 오펜하이머",
    "years": "1904 — 1967",
    "hook": "폭탄을 만든 정부가 9년 뒤 그를 심문대에 세웠다"
   },
   {
    "name": "윌리엄 톰슨",
    "years": "1824 — 1907",
    "hook": "바다 밑에서 2번 끊긴 선, 3번째 시도에 오른 교수"
   },
   {
    "name": "루트비히 볼츠만",
    "years": "1844 — 1906",
    "hook": "눈에 보이지 않는 입자를 세어 남은 식, 그리고 혼자 남은 사람"
   },
   {
    "name": "카를 란트슈타이너",
    "years": "1868 — 1943",
    "hook": "수혈이 도박이던 시대에 찾아낸 세 무리의 피"
   },
   {
    "name": "루이 브라유",
    "years": "1809 — 1852",
    "hook": "3세에 눈을 잃고 16세에 6개의 점을 남겼다"
   },
   {
    "name": "카를 프리드리히 가우스",
    "years": "1777 — 1855",
    "hook": "24세의 계산이 하늘에서 잃어버린 별을 찾았다"
   },
   {
    "name": "레온하르트 오일러",
    "years": "1707 — 1783",
    "hook": "왼쪽 눈을 잃은 뒤 1주일에 논문 1편을 썼다"
   },
   {
    "name": "조지프 리스터",
    "years": "1827 — 1912",
    "hook": "46%의 병동을 15%의 병동으로 바꾼 석탄산"
   },
   {
    "name": "에미 뇌터",
    "years": "1882 — 1935",
    "hook": "남의 이름으로 4년을 강의하고 물리학의 법칙을 남겼다"
   },
   {
    "name": "파울 에를리히",
    "years": "1854 — 1915",
    "hook": "606번째 화합물이 매독균을 죽였다"
   },
   {
    "name": "그레고어 멘델",
    "years": "1822 — 1884",
    "hook": "28,000그루를 세었지만 35년 동안 잊혔다"
   },
   {
    "name": "클로드 섀넌",
    "years": "1916 — 2001",
    "hook": "잡음을 막연한 방해에서 계산되는 숫자로 바꾼 1948년의 논문"
   },
   {
    "name": "스리니바사 라마누잔",
    "years": "1887 — 1920",
    "hook": "졸업장 없는 서기가 보낸 수학 9장이 케임브리지를 이겼다"
   },
   {
    "name": "알프레드 러셀 월리스",
    "years": "1823 — 1913",
    "hook": "불탄 배에서 표본을 잃고 8년을 더 모아 다윈의 책을 앞당겼다"
   },
   {
    "name": "이렌 졸리오퀴리",
    "years": "1897 — 1956",
    "hook": "2번 놓친 발견을 3번째 실험에서 잡은 노벨 화학상 부부"
   },
   {
    "name": "도러시 호지킨",
    "years": "1910 — 1994",
    "hook": "굳은 손으로 지렛대를 달아 페니실린과 B12의 구조를 그렸다"
   },
   {
    "name": "우젠슝",
    "years": "1912 — 1997",
    "hook": "노벨상이 건너뛴 실험을 18명이 23번 추천했다"
   },
   {
    "name": "프레더릭 밴팅",
    "years": "1891 — 1941",
    "hook": "환자가 없어 문을 닫은 의사가 32세에 노벨상을 받았다"
   },
   {
    "name": "존 스노",
    "years": "1813 — 1858",
    "hook": "죽은 사람의 주소를 지도에 찍어 펌프 하나를 지목했다"
   },
   {
    "name": "조지프 헨리",
    "years": "1797 — 1878",
    "hook": "먼저 알아내고도 특허 대신 강의와 논문으로 남겼다"
   },
   {
    "name": "조지 불",
    "years": "1815 — 1864",
    "hook": "구두수선공의 아들이 논리를 0과 1의 대수로 바꿨다"
   },
   {
    "name": "찰스 라이엘",
    "years": "1797 — 1875",
    "hook": "시력이 나빠 법을 버리고, 지구의 나이를 수억 년으로 늘렸다"
   },
   {
    "name": "플로렌스 R. 사빈",
    "years": "1871 — 1953",
    "hook": "미국 의과대학 첫 여성 정교수가 73세에 주의 보건을 다시 짰다"
   },
   {
    "name": "게르티 코리",
    "years": "1896 — 1957",
    "hook": "봉급 10분의 1로 13년을 일하고 노벨상을 받았다"
   },
   {
    "name": "윌리엄 하비",
    "years": "1578 — 1657",
    "hook": "1,400년 학설을 72쪽 계산으로 뒤집다"
   },
   {
    "name": "에르빈 슈뢰딩거",
    "years": "1887 — 1961",
    "hook": "요양원에서 쓴 방정식이 양자역학의 언어가 되다"
   },
   {
    "name": "에밀 폰 베링",
    "years": "1854 — 1917",
    "hook": "13남매의 가난한 교사 아들, 디프테리아 항독소를 만들다"
   },
   {
    "name": "하인리히 헤르츠",
    "years": "1857 — 1894",
    "hook": "쓸모없다던 파동이 라디오가 되다"
   },
   {
    "name": "니콜라우스 오토",
    "years": "1832 — 1891",
    "hook": "3분 만에 부서진 엔진을 15년 뒤 완성하다"
   },
   {
    "name": "조지프 스완",
    "years": "1828 — 1914",
    "hook": "19년의 실패 끝에 700명 앞에서 전구를 켜다"
   },
   {
    "name": "세실리아 페인",
    "years": "1900 — 1979",
    "hook": "별은 수소라는 결론을 '거의 사실이 아닐 것'이라고 적어야 했다"
   },
   {
    "name": "아서 에딩턴",
    "years": "1882 — 1944",
    "hook": "구름 사이 사진 16장으로 1.75각초를 쟀다"
   },
   {
    "name": "에드윈 하워드 암스트롱",
    "years": "1890 — 1954",
    "hook": "잡음을 지운 파장이 20년 소송 끝에 그의 이름을 되찾았다"
   },
   {
    "name": "어니스트 러더퍼드",
    "years": "1871 — 1937",
    "hook": "화장지에 쏜 포탄이 되돌아온 것 같은 결과로 원자핵을 찾았다"
   },
   {
    "name": "더글러스 엥겔바트",
    "years": "1925 — 2013",
    "hook": "나무 상자와 바퀴 2개, 90분의 시연"
   },
   {
    "name": "찰스 타운스",
    "years": "1915 — 2015",
    "hook": "답 없는 1년 반 끝의 벤치 위 15분"
   },
   {
    "name": "제임스 와트",
    "years": "1736 — 1819",
    "hook": "열의 4분의 3을 버리던 기관을 풀밭에서 고쳤다"
   },
   {
    "name": "클라이드 톰보",
    "years": "1906 — 1997",
    "hook": "우박이 앗아간 대학 대신 삽으로 24피트 구덩이를 팠다"
   },
   {
    "name": "헨리에타 스완 레빗",
    "years": "1868 — 1921",
    "hook": "귀가 들리지 않던 계산원이 별의 주기로 우주의 자를 만들었다"
   },
   {
    "name": "드미트리 멘델레예프",
    "years": "1834 — 1907",
    "hook": "아직 없는 원소 3개의 자리를 비워 두고 주기율표를 완성했다"
   },
   {
    "name": "스반테 아레니우스",
    "years": "1859 — 1927",
    "hook": "4등급 박사논문이 19년 뒤 노벨 화학상이 됐다"
   },
   {
    "name": "앨리스 해밀턴",
    "years": "1869 — 1970",
    "hook": "납 중독 공정 70가지를 밝혀내고 하버드 첫 여성 교수가 됐다"
   },
   {
    "name": "올리버 헤비사이드",
    "years": "1850 — 1925",
    "hook": "학교를 16세에 그만두고 맥스웰의 방정식 20개를 4개로 줄였다"
   },
 {
    "name": "소피 제르맹",
    "years": "1776 — 1831",
    "hook": "여자라는 이유로 학교 대신 남학생의 이름으로 편지를 썼다"
   },
 {
    "name": "로버트 밀리컨",
    "years": "1868 — 1953",
    "hook": "희랍어 전공자가 기름 방울로 전자의 전하를 쟀다"
   },
 {
    "name": "앙리 푸앵카레",
    "years": "1854 — 1912",
    "hook": "상을 받은 논문이 틀렸다는 것을 스스로 찾아냈다"
   },
 {
    "name": "조지프 프리스틀리",
    "years": "1733 — 1804",
    "hook": "1791년 사흘 동안 교회와 집과 실험실이 탔다"
   },
 {
    "name": "윌리엄 허셜",
    "years": "1738 — 1822",
    "hook": "거울이 두 번 깨진 해에 천왕성을 찾았다"
   },
   {
    "name": "앙드레 마리 앙페르",
    "years": "1775 — 1836",
    "hook": "18살에 아버지를 잃고, 27년 뒤 1주일의 전기역학"
   },
   {
    "name": "앙투안 라부아지에",
    "years": "1743 — 1794",
    "hook": "산소를 이름 붙인 사람, 청부인이라는 이유로 50살에 단두대에 올랐다"
   },
   {
    "name": "메리 어닝",
    "years": "1799 — 1847",
    "hook": "12살에 첫 골격을 캐고, 학회 문 앞에서 멈췄다"
   },
  ]
 },
 {
  "id": "lead",
  "icon": "<circle cx=\"9\" cy=\"9\" r=\"7\" stroke=\"currentColor\" stroke-width=\"1.1\"/><path d=\"M11.8 6.2l-1.6 4-4 1.6 1.6-4z\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linejoin=\"round\"/>",
  "title": "리더·역경",
  "people": [
   {
    "name": "에이브러햄 링컨",
    "years": "1809 — 1865",
    "hook": "1858, 표는 이겼지만 의석은 잃었다",
    "href": "../stories/lincoln-1858.html"
   },
   {
    "name": "윈스턴 처칠",
    "years": "1874 — 1965",
    "hook": "아무도 그를 원하지 않던 10년"
   },
   {
    "name": "넬슨 만델라",
    "years": "1918 — 2013",
    "hook": "감옥 27년, 그가 배운 것"
   },
   {
    "name": "마틴 루터 킹",
    "years": "1929 — 1968",
    "hook": "좌절한 행진이 만든 다음 행진"
   },
   {
    "name": "마하트마 간디",
    "years": "1869 — 1948",
    "hook": "식민지 법정에서 쫓겨난 변호사"
   },
   {
    "name": "헬렌 켈러",
    "years": "1880 — 1968",
    "hook": "말을 잃은 아이가 세상과 말을 트기까지"
   },
   {
    "name": "이순신",
    "years": "1545 — 1598",
    "hook": "백의종군, 다시 배를 탄 사람"
   },
   {
    "name": "세종",
    "years": "1397 — 1450",
    "hook": "반대를 뚫고 만든 28자의 문자"
   },
   {
    "name": "유관순",
    "years": "1902 — 1920",
    "hook": "17세의 목소리"
   },
   {
    "name": "프랭클린 루스벨트",
    "years": "1882 — 1945",
    "hook": "39세에 다리를 잃고 대통령이 되다"
   },
   {
    "name": "어니스트 섀클턴",
    "years": "1874 — 1922",
    "hook": "배를 잃고도 28명 전원을 데리고"
   },
   {
    "name": "존 F. 케네디",
    "years": "1917 — 1963",
    "hook": "두 동강 난 배에서 11명을 데리고 헤엄쳐"
   },
   {
    "name": "안창호",
    "years": "1878 — 1938",
    "hook": "흥사단을 세우고 감옥에서도 가르치다"
   },
   {
    "name": "김구",
    "years": "1876 — 1949",
    "hook": "문지기가 되겠다던 사람이 주석이 되다"
   },
   {
    "name": "루트비히 판 베토벤",
    "years": "1770 — 1827",
    "hook": "유서를 쓴 뒤 교향곡 9번까지"
   },
   {
    "name": "빈센트 반 고흐",
    "years": "1853 — 1890",
    "hook": "귀를 자른 해에 별을 그리다"
   },
   {
    "name": "서재필",
    "years": "1864 — 1951",
    "hook": "가족을 잃고 망명했다가 한글 신문을 만들다"
   },
   {
    "name": "시어도어 루스벨트",
    "years": "1858 — 1919",
    "hook": "같은 날 아내와 어머니를 잃고 목장으로"
   },
   {
    "name": "프리다 칼로",
    "years": "1907 — 1954",
    "hook": "침대 위 거울로 자화상을 그리다"
   },
   {
    "name": "한용운",
    "years": "1879 — 1944",
    "hook": "1919, 태화관에서 만세를 선창하다"
   },
   {
    "name": "로자 파크스",
    "years": "1913 — 2005",
    "hook": "버스에서 일어나지 않은 42세"
   },
   {
    "name": "에멜라인 팽크허스트",
    "years": "1858 — 1928",
    "hook": "병들면 풀려나고 나으면 다시 잡힌 법"
   },
   {
    "name": "윤동주",
    "years": "1917 — 1945",
    "hook": "죽은 뒤에 나온 첫 시집, 31편의 시"
   },
   {
    "name": "프레더릭 더글러스",
    "years": "1818 — 1895",
    "hook": "알파벳을 배운 아이가 기차에 올랐다"
   },
   {
    "name": "바츨라프 하벨",
    "years": "1936 — 2011",
    "hook": "금지된 극작가가 쓴 242명의 이름"
   },
   {
    "name": "오드리 헵번",
    "years": "1929 — 1993",
    "hook": "굶주린 겨울이 발레를 앗아갔다"
   },
   {
    "name": "말랄라 유사프자이",
    "years": "1997 — ",
    "hook": "15세의 머리를 지나간 총알 1발"
   },
   {
    "name": "데스먼드 투투",
    "years": "1931 — 2021",
    "hook": "폭력이 온다고 6주 전에 편지했다"
   },
   {
    "name": "안중근",
    "years": "1879 — 1910",
    "hook": "사형 선고 뒤에 쓴 동양평화론"
   },
   {
    "name": "해리엇 터브먼",
    "years": "1822 — 1913",
    "hook": "밤에 13번 돌아가 70명을 데리고 나왔다"
   },
   {
    "name": "방정환",
    "years": "1899 — 1931",
    "hook": "신청자 18명이던 잡지가 어린이날이 됐다"
   },
   {
    "name": "이회영",
    "years": "1867 — 1932",
    "hook": "6형제가 전 재산을 팔아 세운 학교"
   },
   {
    "name": "플로렌스 나이팅게일",
    "years": "1820 — 1910",
    "hook": "4,077명의 죽음을 그림 한 장으로"
   },
   {
    "name": "수전 B. 앤서니",
    "years": "1820 — 1906",
    "hook": "100달러 벌금을 끝내 내지 않았다"
   },
   {
    "name": "주시경",
    "years": "1876 — 1914",
    "hook": "보따리 하나로 20여 학교를 다녔다"
   },
   {
    "name": "찰리 채플린",
    "years": "1889 — 1977",
    "hook": "재입국 허가 취소, 20년 뒤 12분의 박수"
   },
   {
    "name": "엘리너 루스벨트",
    "years": "1884 — 1962",
    "hook": "조약도 법도 아닌 문서에 48표를 모았다"
   },
   {
    "name": "클라라 바턴",
    "years": "1821 — 1912",
    "hook": "전쟁만 돕던 적십자에 재난을 더한 조항"
   },
   {
    "name": "신채호",
    "years": "1880 — 1936",
    "hook": "6,400자 끝에 민중을 혁명의 대본영이라 불렀다"
   },
   {
    "name": "마리안 앤더슨",
    "years": "1897 — 1993",
    "hook": "닫힌 문 앞 계단에서 75,000명 앞에 섰다"
   },
   {
    "name": "조지 마셜",
    "years": "1880 — 1959",
    "hook": "950단어로 17개국에 133억 달러를 보냈다"
   },
   {
    "name": "시몬 볼리바르",
    "years": "1783 — 1830",
    "hook": "두 번의 망명 끝에 안데스를 넘어 6개국을 독립시켰다"
   },
   {
    "name": "프랭크 로이드 라이트",
    "years": "1867 — 1959",
    "hook": "집을 잃고 의뢰가 끊긴 뒤, 69세에 개울 위에 집을 지었다"
   },
   {
    "name": "마리아 몬테소리",
    "years": "1870 — 1952",
    "hook": "정부가 문을 닫은 학교를 76세에 다시 세웠다"
   },
   {
    "name": "알베르트 슈바이처",
    "years": "1875 — 1965",
    "hook": "신학원 원장이 38세에 강을 14일 거슬러 올라갔다"
   },
   {
    "name": "한나 아렌트",
    "years": "1906 — 1975",
    "hook": "유리 상자 안의 남자를 ‘평범하다’고 쓴 사람"
   },
   {
    "name": "손기정",
    "years": "1912 — 2002",
    "hook": "일장기를 달고 우승하고, 월계수로 그 깃발을 가렸다"
   },
   {
    "name": "마더 테레사",
    "years": "1910 — 1997",
    "hook": "포위된 도시에 휴전을 중재하고 아이 37명을 데리고 나왔다"
   },
   {
    "name": "다그 함마르셸드",
    "years": "1905 — 1961",
    "hook": "만우절 장난으로 시작한 사무총장직, 돌아오지 않은 휴전 비행기"
   },
   {
    "name": "빌리 브란트",
    "years": "1913 — 1992",
    "hook": "나치를 피해 바꾼 이름, 바르샤바에서 꿇은 무릎"
   },
   {
    "name": "조지 오웰",
    "years": "1903 — 1950",
    "hook": "목을 지나간 총알, 죽어가며 끝낸 마지막 소설"
   },
   {
    "name": "프리드쇼프 난센",
    "years": "1861 — 1930",
    "hook": "북극점을 포기한 결단이 50개국이 인정한 여권이 되기까지"
   },
   {
    "name": "장 모네",
    "years": "1888 — 1979",
    "hook": "한 번도 선거에 나가지 않은 사람이 쓴 한 장의 초안"
   },
   {
    "name": "제인 애덤스",
    "years": "1860 — 1935",
    "hook": "쓸모없다 여긴 8년 뒤 연 29세의 빈 집"
   },
   {
    "name": "찰스 디킨스",
    "years": "1812 — 1870",
    "hook": "주당 6실링의 소년이 24세에 40,000부를 팔았다"
   },
   {
    "name": "빅토르 위고",
    "years": "1802 — 1885",
    "hook": "딸을 잃고 가명의 여권으로 19년을 망명했다"
   },
   {
    "name": "주세페 가리발디",
    "years": "1807 — 1882",
    "hook": "사형 선고를 받고 14년 만에 돌아와 왕국을 세웠다"
   },
   {
    "name": "표도르 도스토옙스키",
    "years": "1821 — 1881",
    "hook": "사형장에서 산 사람이 감옥에서 소설을 얻었다"
   },
   {
    "name": "오스카 쉰들러",
    "years": "1908 — 1974",
    "hook": "재산을 다 써서 1,200개의 이름을 샀다"
   },
   {
    "name": "메리 시콜",
    "years": "1805 — 1881",
    "hook": "세 번 거절당하고도 자기 돈으로 배를 탔다"
   },
   {
    "name": "디트리히 본회퍼",
    "years": "1906 — 1945",
    "hook": "마지막 예배를 마치고 다음 날 새벽 교수대에 올랐다"
   },
   {
    "name": "야누시 코르차크",
    "years": "1878 — 1942",
    "hook": "혼자 살 수 있었지만 아이들의 줄 맨 앞에 섰다"
   },
   {
    "name": "아스트리드 린드그렌",
    "years": "1907 — 2002",
    "hook": "거절당한 원고가 100개가 넘는 언어로 번역됐다"
   },
   {
    "name": "레프 톨스토이",
    "years": "1828 — 1910",
    "hook": "82살에 자기 집을 나선 백작"
   },
   {
    "name": "넬리 블라이",
    "years": "1864 — 1922",
    "hook": "미친 척하고 정신병원에서 10일을 버틴 23세 기자"
   },
   {
    "name": "안드레이 사하로프",
    "years": "1921 — 1989",
    "hook": "핵폭탄을 만든 물리학자가 노벨평화상을 받고 유배됐다"
   },
   {
    "name": "알베르 카뮈",
    "years": "1913 — 1960",
    "hook": "폐병으로 축구를 잃은 소년이 44세에 노벨상을 받았다"
   },
   {
    "name": "라울 발렌베리",
    "years": "1912 — 1947?",
    "hook": "보호여권 한 장과 32개 건물로 사람을 구한 외교관"
   },
   {
    "name": "프레데리크 쇼팽",
    "years": "1810 — 1849",
    "hook": "20세에 조국을 떠나 39세에 심장으로 돌아왔다"
   },
   {
    "name": "존 밀턴",
    "years": "1608 — 1674",
    "hook": "43세에 시력을 잃고 58세에 구술로 실낙원을 끝냈다"
   },
   {
    "name": "소저너 트루스",
    "years": "1797? — 1883",
    "hook": "노예로 태어나 소송으로 아들을 되찾고, 글을 모른 채 연설했다"
   },
   {
    "name": "아이다 B. 웰스",
    "years": "1862 — 1931",
    "hook": "기차에서 끌려 나오고 신문사를 잃고도 린치를 숫자로 남겼다"
   },
   {
    "name": "에밀 졸라",
    "years": "1840 — 1902",
    "hook": "징역 1년을 각오하고 대통령에게 '나는 고발한다'를 썼다"
   },
   {
    "name": "조셉 콘래드",
    "years": "1857 — 1924",
    "hook": "11세에 고아가 되어 20대에 영어를 배운 작가"
   },
   {
    "name": "호세 리잘",
    "years": "1861 — 1896",
    "hook": "소설 두 편으로 식민 통치를 고발하고 35세에 총살됐다"
   },
   {
    "name": "베니토 후아레스",
    "years": "1806 — 1872",
    "hook": "12세까지 스페인어를 몰랐던 소년, 대통령이 되다"
   },
   {
    "name": "콘라트 아데나워",
    "years": "1876 — 1967",
    "hook": "해임과 2번의 수감 끝에, 73세에 초대 총리가 되다"
   },
   {
    "name": "토마시 가리그 마사리크",
    "years": "1850 — 1937",
    "hook": "마부의 아들에서 자물쇠공 견습을 거쳐 초대 대통령이 되다"
   },
   {
    "name": "알시데 데 가스페리",
    "years": "1881 — 1954",
    "hook": "감옥과 도서관 14년 끝에 64세에 총리가 되다"
   },
   {
    "name": "샤를 드 골",
    "years": "1890 — 1970",
    "hook": "항복한 나라를 떠나 런던에서 4분의 방송을 하다"
   },
   {
    "name": "클레멘트 애틀리",
    "years": "1883 — 1967",
    "hook": "52석까지 줄었던 당을 393석으로 이끌다"
   },
   {
    "name": "부커 T. 워싱턴",
    "years": "1856 — 1915",
    "hook": "방 한 칸과 학생 30명에서 건물 100동까지"
   },
   {
    "name": "로베르 슈만",
    "years": "1886 — 1963",
    "hook": "공직 자격을 잃었다가 되찾고 유럽의 첫 공동체를 열다"
   },
   {
    "name": "에글란타인 젭",
    "years": "1876 — 1928",
    "hook": "적국 아이들의 전단으로 체포됐고, 1924년 아동권리선언을 썼다"
   },
   {
    "name": "메리 맥레오드 베순",
    "years": "1875 — 1955",
    "hook": "빈 상자로 만든 책상 6개에서 대학을 세웠다"
   },
   {
    "name": "B. R. 암베드카르",
    "years": "1891 — 1956",
    "hook": "하인이 없으면 물도 마시지 못하던 소년이 헌법을 썼다"
   },
   {
    "name": "존 흄",
    "years": "1937 — 2020",
    "hook": "폭탄을 든 사람과 대화한 죗값으로 비난을 받고 협정을 썼다"
   },
   {
    "name": "왕가리 마타이",
    "years": "1940 — 2011",
    "hook": "경찰에 맞아 정신을 잃고 12년 뒤 노벨 평화상을 받았다"
   },
   {
    "name": "프랜시스 퍼킨스",
    "years": "1880 — 1965",
    "hook": "잠긴 문에서 146명이 죽는 것을 보고 미국 첫 여성 각료가 됐다"
   },
   {
    "name": "지네트 랭킨",
    "years": "1880 — 1973",
    "hook": "진주만 다음 날 상·하원에서 홀로 반대표를 던졌다"
   },
   {
    "name": "파블로 카잘스",
    "years": "1876 — 1973",
    "hook": "헌책방에서 찾은 악보를 13년 연습해 첼로의 시대를 열었다"
   },
   {
    "name": "이그나치 얀 파데레프스키",
    "years": "1860 — 1941",
    "hook": "피아노를 멈추고 폴란드 독립을 연설해 1919년 총리가 됐다"
   },
   {
    "name": "엘리자베스 블랙웰",
    "years": "1821 — 1910",
    "hook": "150명의 농담 같은 투표로 입학해 미국 첫 여성 의사가 됐다"
   },
 {
    "name": "클라라 슈만",
    "years": "1819 — 1896",
    "hook": "포격 속 도시로 걸어 들어가 아이 3명을 데려왔다"
   },
 {
    "name": "메리 에드워즈 워커",
    "years": "1832 — 1919",
    "hook": "여자라 거절당한 군의관이 적진에서 4개월을 갇혔다"
   },
 {
    "name": "존 미어",
    "years": "1838 — 1914",
    "hook": "6주 동안 눈을 잃고 1,000마일을 걸어 요세미티에 갔다"
   },
 {
    "name": "올라우다 에퀴아노",
    "years": "1745 — 1797",
    "hook": "11살에 납치된 소년이 40파운드로 자기 몸을 샀다"
   },
 {
    "name": "메리 울스턴크래프트",
    "years": "1759 — 1797",
    "hook": "여자가 약한 것은 교육이 없어서라고 썼다"
   },
 {
    "name": "앤 설리번",
    "years": "1866 — 1936",
    "hook": "거의 눈이 먼 20살이 6살의 손바닥에 물을 썼다"
   },
 {
    "name": "이사벨라 버드",
    "years": "1831 — 1904",
    "hook": "의사가 권한 것은 야외였다, 말에 올라 800마일"
   },
   {
    "name": "토머스 버나도",
    "years": "1845 — 1905",
    "hook": "자리가 없어 돌려보낸 소년이 죽자, 문을 열어 두었다"
   },
  ]
 }
]


LEADERS_EN = [
 {
  "id": "biz",
  "icon": "<path d=\"M9 2.2c2.5 1.9 3.4 4.4 3.4 6.7 0 1.2-.3 2.2-.9 3.1H6.5a6.2 6.2 0 0 1-.9-3.1c0-2.3.9-4.8 3.4-6.7Z\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linejoin=\"round\"/><circle cx=\"9\" cy=\"6.5\" r=\"1.4\" stroke=\"currentColor\" stroke-width=\"1.1\"/><path d=\"M6.5 14h5M7.4 16h3.2\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linecap=\"round\"/>",
  "title": "Enterprise & endeavour",
  "people": [
   {"name": "Andrew Carnegie", "years": "1835 — 1919", "hook": "Boiler-room boy who lost his whole fortune on a first investment", "story": "carnegie-1873"},
   {"name": "Henry Ford", "years": "1863 — 1947", "hook": "2 companies closed; the third was cars", "story": "ford-1903"},
   {"name": "Milton Hershey", "years": "1857 — 1945", "hook": "2 candy shops closed; chocolate came from the 3rd", "story": "hershey-1886"},
   {"name": "Charles Goodyear", "years": "1800 — 1860", "hook": "Debt and prison, and he would not let go of rubber", "story": "goodyear-1839"},
   {"name": "Konosuke Matsushita", "years": "1894 — 1989", "hook": "Tuberculosis and poverty; a factory instead of a university", "story": "matsushita-1918"},
   {"name": "Soichiro Honda", "years": "1906 — 1991", "hook": "After the factory was gone, starting again from the engine", "story": "honda-1945"},
   {"name": "Chung Ju-yung", "years": "1915 — 2001", "hook": "Left home on the 70 won from his father's cow", "story": "chung-1940"},
   {"name": "Lee Byung-chull", "years": "1910 — 1987", "hook": "A shop opened after 3 failures", "story": "lee-1938"},
   {"name": "Henri Nestlé", "years": "1814 — 1890", "hook": "A doctor's infant formula that nobody bought at first", "story": "nestle-1867"},
   {"name": "Levi Strauss", "years": "1829 — 1902", "hook": "The young man who went for gold sold trousers", "story": "strauss-1873"},
   {"name": "Walt Disney", "years": "1901 — 1966", "hook": "The mouse drawn on a train, after losing the rights and the staff", "story": "disney-1928"},
   {"name": "Ray Kroc", "years": "1902 — 1984", "hook": "A salesman until 52, then a shop of his own", "story": "kroc-1955"},
   {"name": "Colonel Sanders", "years": "1890 — 1980", "hook": "At 66 on $105 a month, a pressure cooker in the car", "story": "sanders-1956"},
   {"name": "Estée Lauder", "years": "1908 — 2004", "hook": "A refused cream, 80 lipsticks and a line outside the store", "story": "lauder-1948"},
   {"name": "Coco Chanel", "years": "1883 — 1971", "hook": "An orphanage seamstress who took off the corset", "story": "chanel-1926"},
   {"name": "Akio Morita", "years": "1921 — 1999", "hook": "A rice cooker that failed on the third floor of a burned-out store", "story": "morita-1946"},
   {"name": "Ilhan New", "years": "1895 — 1971", "hook": "Left at 9, and left everything behind at the end", "story": "yuhan-1926"},
   {"name": "Steve Jobs", "years": "1955 — 2011", "hook": "Fired at 30 from the company he founded, back at 42", "story": "jobs-1985"},
   {"name": "Ingvar Kamprad", "years": "1926 — 2018", "hook": "Cut off from suppliers, he turned furniture into flat boxes", "story": "kamprad-1956"},
   {"name": "Momofuku Ando", "years": "1910 — 2007", "hook": "Bankrupt at 47, a year in a shed, the magic ramen", "story": "ando-1958"},
   {"name": "Sam Walton", "years": "1918 — 1992", "hook": "A lease with no renewal clause, and a new start 220 miles away", "story": "walton-1950"},
   {"name": "George Eastman", "years": "1854 — 1932", "hook": "What a bank clerk was making in his mother's kitchen at night", "story": "eastman-1880"},
   {"name": "Mary Kay Ash", "years": "1918 — 2001", "hook": "Retired at 45; a company opened a month later", "story": "ash-1963"},
   {"name": "Kokichi Mikimoto", "years": "1858 — 1954", "hook": "The year after the red tide, 5 pearls remained", "story": "mikimoto-1893"},
   {"name": "James Dyson", "years": "1947 — ", "hook": "5,126 failures, then prototype 5,127", "story": "dyson-1983"},
   {"name": "Howard Schultz", "years": "1953 — ", "hook": "242 people, and 217 who said no", "story": "schultz-1987"},
   {"name": "Enzo Ferrari", "years": "1898 — 1988", "hook": "At 49, the first car with his name, in a factory that burned twice", "story": "ferrari-1947"},
   {"name": "Phil Knight", "years": "1938 — ", "hook": "From a 50-dollar sample order and a car trunk to Nike", "story": "knight-1964"},
   {"name": "Koo In-hwoi", "years": "1907 — 1969", "hook": "The lids on his best-selling cream kept cracking", "story": "kooinhwoi-1947"},
   {"name": "Kiichiro Toyoda", "years": "1894 — 1952", "hook": "500 engine blocks thrown away before the first car", "story": "toyoda-1934"},
   {"name": "Madam C. J. Walker", "years": "1867 — 1919", "hook": "From the washtub to a company with 20,000 agents", "story": "walker-1906"},
   {"name": "King C. Gillette", "years": "1855 — 1932", "hook": "A blade they said could not be made; 51 sold the first year", "story": "gillette-1903"},
   {"name": "Henry J. Heinz", "years": "1844 — 1919", "hook": "Two months after bankruptcy, a company without his name", "story": "heinz-1876"},
   {"name": "John D. Rockefeller", "years": "1839 — 1937", "hook": "A 16-year-old who walked the same streets for 6 weeks", "story": "rockefeller-1855"},
   {"name": "J. P. Morgan", "years": "1837 — 1913", "hook": "A door that opened at 4:45, after the signatures", "story": "morgan-1907"},
   {"name": "Shibusawa Eiichi", "years": "1840 — 1931", "hook": "Japan's first bank, founded the year he left office", "story": "shibusawa-1873"},
   {"name": "Cornelius Vanderbilt", "years": "1794 — 1877", "hook": "The station a 74-year-old built after watered stock beat him", "story": "vanderbilt-1868"},
   {"name": "William Boeing", "years": "1881 — 1956", "hook": "Told the parts would take months, he built a factory", "story": "boeing-1916"},
   {"name": "Joseph Pulitzer", "years": "1847 — 1911", "hook": "A paper losing $40,000 a year, taken from 15,000 copies to 600,000", "story": "pulitzer-1883"},
   {"name": "Lillian Gilbreth", "years": "1878 — 1972", "hook": "She took the call when it went dead, then the firm", "story": "gilbreth-1924"}
,
   {"name": "Willis Carrier", "years": "1876 — 1950", "hook": "The summer the paper swelled, he dried the air with water", "story": "carrier-1902"},
   {"name": "Ferdinand Porsche", "years": "1875 — 1951", "hook": "At 55 he drew a car nobody had ordered, against his life insurance", "story": "porsche-1931"},
   {"name": "André Citroën", "years": "1878 — 1935", "hook": "Eight months between the car in April and the company lost in December", "story": "citroen-1934"},
   {"name": "Thomas J. Watson", "years": "1874 — 1956", "hook": "At 40 and facing prison, he was given the manager’s job, not the president’s", "story": "watson-1914"},
   {"name": "Edwin H. Land", "years": "1909 — 1991", "hook": "In the year sales fell below $2 million, a photograph in a minute", "story": "land-1948"},
   {"name": "Arthur Guinness", "years": "1725 — 1803", "hook": "At 34 he leased an abandoned brewery for 9,000 years", "story": "guinness-1759"},
   {"name": "Alfred Nobel", "years": "1833 — 1896", "hook": "Dynamite, 3 years after the shed that killed his brother", "story": "nobel-1864"},
   {"name": "Carl Benz", "years": "1844 — 1929", "hook": "Two companies lost, and the first car built in the third", "story": "benz-1886"},
   {"name": "George Westinghouse", "years": "1846 — 1914", "hook": "A brake that stops the train when the line breaks, and 360 patents", "story": "westinghouse-1907"},
   {"name": "Christian Dior", "years": "1905 — 1957", "hook": "In the year he lost everything, he drew clothes from his bed", "story": "dior-1947"},
   {"name": "John Logie Baird", "years": "1888 — 1946", "hook": "A picture made from a hatbox, a 1,000-volt shock and an eviction", "story": "baird-1926"},
   {"name": "Yves Saint Laurent", "years": "1936 — 2008", "hook": "The dismissal that reached a hospital bed, and the house a year later", "story": "saintlaurent-1961"},
   {"name": "Auguste and Louis Lumière", "years": "1862 — 1954", "hook": "\u201cAn invention without any future\u201d: the brothers who opened the dark room", "story": "lumiere-1895"},
   {"name": "Gustave Eiffel", "years": "1832 — 1923", "hook": "He took his name off his company at 61, and built a wind tunnel at 70", "story": "eiffel-1893"},
   {"name": "Thomas Cook", "years": "1808 — 1892", "hook": "A 15-mile walk, and a train that cost one shilling", "story": "cook-1841"},
   {"name": "Louis Vuitton", "years": "1821 — 1892", "hook": "At 13 he walked 470 kilometres to Paris", "story": "vuitton-1835"},
   {"name": "Gottlieb Daimler", "years": "1834 — 1900", "hook": "An engine in a garden the neighbours reported as a counterfeiter&rsquo;s", "story": "daimler-1882"},
   {"name": "Roald Amundsen", "years": "1872 — 1928", "hook": "2 years in the ice made a South Pole 13 years later", "story": "amundsen-1898"},
   {"name": "Georges Méliès", "years": "1861 — 1938", "hook": "With 400 prints melted, he sold toys in a station", "story": "melies-1925"},
   {"name": "Amelia Earhart", "years": "1897 — 1937", "hook": "Called baggage, she crossed that ocean alone 4 years later", "story": "earhart-1932"},
   {"name": "Julius Rosenwald", "years": "1862 — 1932", "hook": "He kept his name off 5,388 schools and left them anyway", "story": "rosenwald-1917"},
   {"name": "John C. Bogle", "years": "1929 — 2019", "hook": "He built a fund nobody would buy, and it changed investing", "story": "bogle-1975"},
   {"name": "Herman Hollerith", "years": "1860 — 1929", "hook": "A leap-day engineer cut an 8-year census to 6", "story": "hollerith-1890"},
   {"name": "John Wanamaker", "years": "1838 — 1922", "hook": "A brickmaker&rsquo;s son opened Philadelphia&rsquo;s first department store in an abandoned depot", "story": "wanamaker-1876"},
   {"name": "Harry Gordon Selfridge", "years": "1858 — 1947", "hook": "He built a store where nobody saw one, and lost everything in his eighties", "story": "selfridge-1909"}
,
   {"name": "Will Keith Kellogg", "years": "1860 — 1951", "hook": "Called dull for bad eyesight, he left his brother and started a company at 45", "story": "kellogg-1906"},
   {"name": "Clarence Birdseye", "years": "1886 — 1956", "hook": "In the year he went bankrupt he built the other way to freeze fish", "story": "birdseye-1924"},
   {"name": "Peter Cooper", "years": "1791 — 1883", "hook": "A locomotive that lost to a horse became a free school 30 years later", "story": "cooper-1830"},
   {"name": "Rowland Hussey Macy", "years": "1822 — 1877", "hook": "4 stores closed; the shop on Sixth Avenue took $11.08 on its first day", "story": "macy-1858"},
   {"name": "Henry Royce", "years": "1863 — 1933", "hook": "A newspaper boy&rsquo;s rebuilt car became Rolls-Royce at 40", "story": "royce-1903"},
   {"name": "Richard Warren Sears", "years": "1863 — 1914", "hook": "A refused crate of watches sold at $14, and $5,000 in 6 months", "story": "sears-1886"},
   {"name": "Amadeo Giannini", "years": "1870 — 1949", "hook": "A plank across 2 barrels, and loans on a handshake", "story": "giannini-1906"},
   {"name": "Frank W. Woolworth", "years": "1852 — 1919", "hook": "Told he could not sell, he built 1,000 five-and-dime stores", "story": "woolworth-1879"},
   {"name": "Thomas Lipton", "years": "1848 — 1931", "hook": "5 America&rsquo;s Cup defeats, and a cup for the best of all losers", "story": "lipton-1930"},
   {"name": "William Wrigley Jr.", "years": "1861 — 1932", "hook": "In a panic he borrowed $250,000 for $1.5 million of advertising", "story": "wrigley-1907"}
,
   {"name": "Isaac Merritt Singer", "years": "1811 — 1875", "hook": "A penniless actor built a sewing machine with $40 and 11 days", "story": "singer-1851"},
   {"name": "Elisha Graves Otis", "years": "1811 — 1861", "hook": "His businesses kept failing; then he cut an elevator rope in public", "story": "otis-1854"},
   {"name": "James L. Kraft", "years": "1874 — 1953", "hook": "Left with $65 by his partners, he rented a wagon and sold cheese", "story": "kraft-1903"},
   {"name": "Ernest Solvay", "years": "1838 — 1922", "hook": "Pleurisy closed the university; at a gasworks he remade soda", "story": "solvay-1861"},
   {"name": "Robert Bosch", "years": "1861 — 1942", "hook": "A backyard workshop at 25 became the world&rsquo;s ignition", "story": "bosch-1886"},
   {"name": "Walter Chrysler", "years": "1875 — 1940", "hook": "Pushed out at 44, he founded a company in his own name at 50", "story": "chrysler-1925"},
   {"name": "Charles Dow", "years": "1851 — 1902", "hook": "1 room of village schooling, and an average of 11 stocks", "story": "dow-1889"},
   {"name": "Cyrus McCormick", "years": "1809 — 1884", "hook": "A patent, then 7 years with almost no sales", "story": "mccormick-1834"},
   {"name": "Milton Bradley", "years": "1836 — 1911", "hook": "Lincoln grew a beard and he had to burn the stock", "story": "bradley-1860"},
   {"name": "William C. Durant", "years": "1861 — 1947", "hook": "He founded 2 car companies and lost both", "story": "durant-1908"},
   {"name": "George Pullman", "years": "1831 — 1897", "hook": "A house mover who put beds on trains", "story": "pullman-1864"},
   {"name": "Charles F. Kettering", "years": "1876 — 1958", "hook": "A boy whose eyesight ended his studies took the crank off the car", "story": "kettering-1911"},
   {"name": "Frederic Tudor", "years": "1783 — 1864", "hook": "A voyage the papers called a joke lost 4,500 dollars", "story": "tudor-1806"},
   {"name": "Maggie Lena Walker", "years": "1864 — 1934", "hook": "A former slave&rsquo;s daughter opened a bank that took a 31-cent deposit", "story": "walker-1903"},
   {"name": "John Deere", "years": "1804 — 1886", "hook": "Two burnt shops and a debt led to a plow that shed the prairie clay", "story": "deere-1837"},
   {"name": "Armand Peugeot", "years": "1849 — 1915", "hook": "When his cousin refused to invest in cars, he split the firm and built his own", "story": "peugeot-1896"},
   {"name": "Rudolf Diesel", "years": "1858 — 1913", "hook": "Through an explosion and lawsuits he built an engine of 26.2 per cent", "story": "diesel-1897"},
   {"name": "Ernst Abbe", "years": "1840 — 1905", "hook": "He remembered his father&rsquo;s 14-hour day and gave his firm 8 hours", "story": "abbe-1900"},
   {"name": "Eli Whitney", "years": "1765 — 1825", "hook": "He turned a pound a day into 55, and was left with debt", "story": "whitney-1793"},
   {"name": "Richard Arkwright", "years": "1732 — 1792", "hook": "A barber who never went to school built a mill by a waterwheel", "story": "arkwright-1785"},
   {"name": "George Stephenson", "years": "1781 — 1848", "hook": "Illiterate until 17, he drove the first public train of 450 people", "story": "stephenson-1825"},
   {"name": "James J. Hill", "years": "1838 — 1916", "hook": "Blind in one eye and out of school at 14, he built 1,700 miles without a subsidy", "story": "hill-1893"},
   {"name": "Josiah Wedgwood", "years": "1730 — 1795", "hook": "The year after he lost a leg he made services for a queen and an empress", "story": "wedgwood-1768"},
   {"name": "John Jacob Astor", "years": "1763 — 1848", "hook": "A fur empire lost to a war, won back 4 years later by one act of Congress", "story": "astor-1813"},
   {"name": "Cyrus West Field", "years": "1819 — 1892", "hook": "3 cables snapped; the 4th joined two continents", "story": "field-1866"},
   {"name": "Joseph Marie Jacquard", "years": "1752 — 1834", "hook": "He built a loom to spare the weavers, and the weavers broke it", "story": "jacquard-1805"},
   {"name": "Louis Daguerre", "years": "1787 — 1851", "hook": "On the night of the fire he shouted to save the plates on the fifth floor", "story": "daguerre-1839"},
  ]
 },
 {
  "id": "sci",
  "icon": "<path d=\"M7.2 2.5h3.6M8 2.5v4.2L4.4 14a1.4 1.4 0 0 0 1.2 2h6.8a1.4 1.4 0 0 0 1.2-2L10 6.7V2.5\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M6.3 11.6h5.4\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linecap=\"round\"/>",
  "title": "Science & invention",
  "people": [
   {"name": "Thomas Edison", "years": "1847 — 1931", "hook": "At 67, the morning after the laboratory burned", "story": "edison-1914"},
   {"name": "Nikola Tesla", "years": "1856 — 1943", "hook": "1895, the dawn the laboratory turned to ash", "story": "tesla-1895"},
   {"name": "Marie Curie", "years": "1867 — 1934", "hook": "4 years in a shed laboratory to find radium", "story": "curie-1906"},
   {"name": "The Wright brothers", "years": "1867 — 1948", "hook": "Wings built in a bicycle shop", "story": "wright-1903"},
   {"name": "Michael Faraday", "years": "1791 — 1867", "hook": "A bookbinder's notebook reaches the Royal Institution", "story": "faraday-1824"},
   {"name": "Louis Pasteur", "years": "1822 — 1895", "hook": "Proven in 50 dogs, never tried in a person", "story": "pasteur-1885"},
   {"name": "Charles Darwin", "years": "1809 — 1882", "hook": "A theory he could not publish for 20 years", "story": "darwin-1858"},
   {"name": "George Washington Carver", "years": "1864 — 1943", "hook": "The son of slaves who found use in the soil", "story": "carver-1896"},
   {"name": "Jang Yeong-sil", "years": "1390? — 1450?", "hook": "From slave to senior court rank: the hand that made the rain gauge", "story": "jang-1442"},
   {"name": "Alexander Graham Bell", "years": "1847 — 1922", "hook": "A teacher of the deaf who built the telephone", "story": "bell-1876"},
   {"name": "Albert Einstein", "years": "1879 — 1955", "hook": "The patent examiner who could not get a university post, 1905", "story": "einstein-1905"},
   {"name": "Galileo Galilei", "years": "1564 — 1642", "hook": "The last book, finished while blind", "story": "galileo-1638"},
   {"name": "Johannes Kepler", "years": "1571 — 1630", "hook": "70 repetitions of the same sum, and the circle had to go", "story": "kepler-1609"},
   {"name": "Alexander Fleming", "years": "1881 — 1955", "hook": "A mould nobody believed in, for 10 years", "story": "fleming-1928"},
   {"name": "Rosalind Franklin", "years": "1920 — 1958", "hook": "Her 51st photograph, a paper without her name", "story": "franklin-1952"},
   {"name": "Ada Lovelace", "years": "1815 — 1852", "hook": "In 1843 she wrote that a machine could work on music", "story": "lovelace-1843"},
   {"name": "Seok Joo-myung", "years": "1908 — 1950", "hook": "750,000 butterflies, 844 names erased", "story": "seok-1940"},
   {"name": "Lise Meitner", "years": "1878 — 1968", "hook": "She calculated fission and was left out of the prize", "story": "meitner-1938"},
   {"name": "Ignaz Semmelweis", "years": "1818 — 1865", "hook": "He cut deaths from 18 to 2 per cent, and medicine refused him", "story": "semmelweis-1847"},
   {"name": "Alan Turing", "years": "1912 — 1954", "hook": "A calculation that shortened a war, and a love that made him a criminal", "story": "turing-1952"},
   {"name": "Woo Jang-choon", "years": "1898 — 1959", "hook": "He would not change his name, and came home to a country with no seed", "story": "woo-1950"},
   {"name": "John Nash", "years": "1928 — 2015", "hook": "A diagnosis at 30, and some 30 years of silence", "story": "nash-1959"},
   {"name": "Katherine Johnson", "years": "1918 — 2020", "hook": "She recalculated the orbit by hand, and the astronaut trusted it", "story": "johnson-1962"},
   {"name": "Stephen Hawking", "years": "1942 — 2018", "hook": "2 years to live, and 55 years of calculation", "story": "hawking-1963"},
   {"name": "Jang Ki-ryo", "years": "1911 — 1995", "hook": "A hospital that did not ask for the fee first", "story": "jangkiryo-1951"},
   {"name": "Grace Hopper", "years": "1906 — 1992", "hook": "She taught English to a machine of arithmetic", "story": "hopper-1952"},
   {"name": "Katalin Karikó", "years": "1955 — ", "hook": "The mRNA that stayed after the demotion", "story": "kariko-1995"},
   {"name": "Jonas Salk", "years": "1914 — 1995", "hook": "7 years of doubt, and a vaccine without a patent", "story": "salk-1955"},
   {"name": "Richard Feynman", "years": "1918 — 1988", "hook": "One sealed letter after his wife died", "story": "feynman-1945"},
   {"name": "Barbara McClintock", "years": "1902 — 1992", "hook": "Genes nobody believed, and a Nobel Prize 32 years later", "story": "mcclintock-1951"},
   {"name": "Subrahmanyan Chandrasekhar", "years": "1910 — 1995", "hook": "The greatest authority laughed at a 24-year-old's calculation", "story": "chandrasekhar-1935"},
   {"name": "Benjamin W. Lee", "years": "1935 — 1977", "hook": "Refused a transfer to physics, he left the Standard Model a calculation", "story": "benjaminlee-1955"},
   {"name": "Robert H. Goddard", "years": "1882 — 1945", "hook": "8 lines mocked in 1920, 41 feet in 1926", "story": "goddard-1926"},
   {"name": "Alfred Wegener", "years": "1880 — 1930", "hook": "He said the continents move, and was right 30 years later", "story": "wegener-1912"},
   {"name": "James Clerk Maxwell", "years": "1831 — 1879", "hook": "The speed of light, worked out the year his chair vanished", "story": "maxwell-1860"},
   {"name": "Guglielmo Marconi", "years": "1874 — 1937", "hook": "A letter unanswered, equipment smashed at customs", "story": "marconi-1896"},
   {"name": "Charles Babbage", "years": "1791 — 1871", "hook": "He drew the machine for 28 years after the state stopped", "story": "babbage-1842"},
   {"name": "Robert Koch", "years": "1843 — 1910", "hook": "A laboratory made by dividing half a consulting room with a curtain", "story": "koch-1882"},
   {"name": "Rachel Carson", "years": "1907 — 1964", "hook": "Hiding metastatic cancer, she wrote about a spring without birds", "story": "carson-1962"},
   {"name": "Edwin Hubble", "years": "1889 — 1953", "hook": "He crossed out an N and wrote VAR!", "story": "hubble-1924"}
,
   {"name": "Alexander von Humboldt", "years": "1769 — 1859", "hook": "377 metres below the summit, he began to measure", "story": "humboldt-1802"},
   {"name": "Henri Becquerel", "years": "1852 — 1908", "hook": "2 overcast days: a drawer of plates overturned his own theory", "story": "becquerel-1896"},
   {"name": "Edward Jenner", "years": "1749 — 1823", "hook": "2 cuts in an 8-year-old’s arm, and 23 cases to prove it", "story": "jenner-1796"},
   {"name": "Hedy Lamarr", "years": "1914 — 2000", "hook": "The most famous face in Hollywood patented 88 frequencies", "story": "lamarr-1942"},
   {"name": "Rita Levi-Montalcini", "years": "1909 — 2012", "hook": "Driven out of her university, she put a microscope in her bedroom", "story": "levimontalcini-1938"},
   {"name": "John Bardeen", "years": "1908 — 1991", "hook": "After the transistor, pushed aside, he solved a 46-year-old question", "story": "bardeen-1957"},
   {"name": "Max Planck", "years": "1858 — 1947", "hook": "In 1900 he gave up the physics he believed to match the data", "story": "planck-1900"},
   {"name": "Linus Pauling", "years": "1901 — 1994", "hook": "The year he drew DNA wrong, he was 52", "story": "pauling-1953"},
   {"name": "Wilhelm Röntgen", "years": "1845 — 1923", "hook": "Expelled from school, he took the first Nobel in physics", "story": "roentgen-1895"},
   {"name": "Enrico Fermi", "years": "1901 — 1954", "hook": "After a Nobel Prize that was wrong, the first chain reaction in a squash court", "story": "fermi-1942"},
   {"name": "Niels Bohr", "years": "1885 — 1962", "hook": "He crossed by fishing boat and flew out in a bomber’s bomb bay", "story": "bohr-1943"},
   {"name": "J. Robert Oppenheimer", "years": "1904 — 1967", "hook": "The government whose bomb he built put him in the witness chair", "story": "oppenheimer-1954"},
   {"name": "William Thomson, Lord Kelvin", "years": "1824 — 1907", "hook": "A line broken twice on the seabed, and a third attempt", "story": "kelvin-1866"},
   {"name": "Ludwig Boltzmann", "years": "1844 — 1906", "hook": "He counted what could not be seen, and was left alone with the formula", "story": "boltzmann-1877"},
   {"name": "Karl Landsteiner", "years": "1868 — 1943", "hook": "When transfusion was a gamble, he found the 3 groups in blood", "story": "landsteiner-1901"},
   {"name": "Louis Braille", "years": "1809 — 1852", "hook": "Blinded at 3, he left 6 dots behind at 16", "story": "braille-1812"},
   {"name": "Carl Friedrich Gauss", "years": "1777 — 1855", "hook": "A calculation at 24 found a star the sky had lost", "story": "gauss-1801"},
   {"name": "Leonhard Euler", "years": "1707 — 1783", "hook": "With his last eye gone, he wrote a paper a week", "story": "euler-1766"},
   {"name": "Joseph Lister", "years": "1827 — 1912", "hook": "A ward at 46% became a ward at 15%", "story": "lister-1865"},
   {"name": "Emmy Noether", "years": "1882 — 1935", "hook": "4 years of lectures under a borrowed name left physics one law", "story": "noether-1918"},
   {"name": "Paul Ehrlich", "years": "1854 — 1915", "hook": "The 606th compound killed the spirochaete", "story": "ehrlich-1909"},
   {"name": "Gregor Mendel", "years": "1822 — 1884", "hook": "He counted 28,000 plants, and was ignored for 35 years", "story": "mendel-1865"},
   {"name": "Claude Shannon", "years": "1916 — 2001", "hook": "The 1948 paper that turned noise from a fog into a number", "story": "shannon-1948"},
   {"name": "Srinivasa Ramanujan", "years": "1887 — 1920", "hook": "9 pages of mathematics from a clerk with no degree beat Cambridge", "story": "ramanujan-1914"},
   {"name": "Alfred Russel Wallace", "years": "1823 — 1913", "hook": "He lost his specimens in a fire at sea, collected 8 more years, and hurried Darwin", "story": "wallace-1858"}
,
   {"name": "Irène Joliot-Curie", "years": "1897 — 1956", "hook": "A discovery missed twice and caught on the 3rd experiment", "story": "joliotcurie-1934"},
   {"name": "Dorothy Hodgkin", "years": "1910 — 1994", "hook": "With stiff hands she built a lever and mapped penicillin and B12", "story": "hodgkin-1964"},
   {"name": "Chien-Shiung Wu", "years": "1912 — 1997", "hook": "The experiment the Nobel passed over, nominated 23 times by 18 physicists", "story": "wu-1956"},
   {"name": "Frederick Banting", "years": "1891 — 1941", "hook": "A doctor whose practice failed won the Nobel Prize at 32", "story": "banting-1921"},
   {"name": "John Snow", "years": "1813 — 1858", "hook": "He mapped the addresses of the dead and named one pump", "story": "snow-1854"},
   {"name": "Joseph Henry", "years": "1797 — 1878", "hook": "He found it first and never took a patent", "story": "henry-1831"},
   {"name": "George Boole", "years": "1815 — 1864", "hook": "A shoemaker&rsquo;s son turned logic into 0 and 1", "story": "boole-1854"},
   {"name": "Charles Lyell", "years": "1797 — 1875", "hook": "Failing eyes turned a lawyer into the man who aged the earth", "story": "lyell-1830"},
   {"name": "Florence R. Sabin", "years": "1871 — 1953", "hook": "The first woman professor at a US medical school rebuilt a state&rsquo;s health at 73", "story": "sabin-1945"},
   {"name": "Gerty Cori", "years": "1896 — 1957", "hook": "One tenth of a salary for 13 years, and then the Nobel Prize", "story": "cori-1947"}
,
   {"name": "William Harvey", "years": "1578 — 1657", "hook": "He overturned 1,400 years with 72 pages of arithmetic", "story": "harvey-1628"},
   {"name": "Erwin Schr\u00f6dinger", "years": "1887 — 1961", "hook": "An equation written in a sanatorium became the language of quantum mechanics", "story": "schrodinger-1926"},
   {"name": "Emil von Behring", "years": "1854 — 1917", "hook": "A schoolmaster&rsquo;s son, one of 13, made the diphtheria antitoxin", "story": "behring-1901"},
   {"name": "Heinrich Hertz", "years": "1857 — 1894", "hook": "The waves he called useless became radio", "story": "hertz-1887"},
   {"name": "Nicolaus Otto", "years": "1832 — 1891", "hook": "An engine that broke in 3 minutes, finished 15 years later", "story": "otto-1876"},
   {"name": "Joseph Swan", "years": "1828 — 1914", "hook": "19 years of failing before 700 people saw the lamp", "story": "swan-1879"},
   {"name": "Cecilia Payne", "years": "1900 — 1979", "hook": "She had to write that her own result was &lsquo;almost certainly not real&rsquo;", "story": "payne-1925"},
   {"name": "Arthur Eddington", "years": "1882 — 1944", "hook": "16 plates through cloud measured 1.75 seconds of arc", "story": "eddington-1919"},
   {"name": "Edwin Howard Armstrong", "years": "1890 — 1954", "hook": "The wave that erased static took 20 years to clear his name", "story": "armstrong-1933"},
   {"name": "Ernest Rutherford", "years": "1871 — 1937", "hook": "A shell bouncing off tissue paper revealed the nucleus", "story": "rutherford-1911"},
   {"name": "Douglas Engelbart", "years": "1925 — 2013", "hook": "A wooden box with 2 wheels and 90 minutes on stage", "story": "engelbart-1968"},
   {"name": "Charles H. Townes", "years": "1915 — 2015", "hook": "15 minutes on a park bench after a year and a half without an answer", "story": "townes-1951"},
   {"name": "James Watt", "years": "1736 — 1819", "hook": "He fixed an engine that threw away 3 quarters of its heat, on a lawn", "story": "watt-1765"},
   {"name": "Clyde Tombaugh", "years": "1906 — 1997", "hook": "Hail took his college, so he dug a 24-foot pit with a shovel", "story": "tombaugh-1930"},
   {"name": "Henrietta Swan Leavitt", "years": "1868 — 1921", "hook": "A deaf computer turned the periods of 25 stars into the ruler of the universe", "story": "leavitt-1912"},
   {"name": "Dmitri Mendeleev", "years": "1834 — 1907", "hook": "He left three places empty and predicted the elements that would fill them", "story": "mendeleev-1869"},
   {"name": "Svante Arrhenius", "years": "1859 — 1927", "hook": "A fourth-class thesis became the Nobel Prize in Chemistry 19 years later", "story": "arrhenius-1884"},
   {"name": "Alice Hamilton", "years": "1869 — 1970", "hook": "She traced lead through more than 70 processes and became Harvard&rsquo;s first woman faculty member", "story": "hamilton-1910"},
   {"name": "Oliver Heaviside", "years": "1850 — 1925", "hook": "He left school at 16 and cut Maxwell&rsquo;s 20 equations to 4", "story": "heaviside-1884"},
   {"name": "Sophie Germain", "years": "1776 — 1831", "hook": "Barred from the schools, she wrote under a male student&rsquo;s name", "story": "germain-1816"},
   {"name": "Robert Millikan", "years": "1868 — 1953", "hook": "A classics major measured the electron&rsquo;s charge with a drop of oil", "story": "millikan-1909"},
   {"name": "Henri Poincar\u00e9", "years": "1854 — 1912", "hook": "He found that the paper which won him a prize was wrong", "story": "poincare-1889"},
   {"name": "Joseph Priestley", "years": "1733 — 1804", "hook": "In 1791 his church, house and laboratory burned for 3 days", "story": "priestley-1791"},
   {"name": "William Herschel", "years": "1738 — 1822", "hook": "The year 2 mirrors cracked he found a new planet", "story": "herschel-1781"},
   {"name": "André-Marie Ampère", "years": "1775 — 1836", "hook": "His father went to the guillotine at 18; 27 years later, electrodynamics in a week", "story": "ampere-1820"},
   {"name": "Antoine Lavoisier", "years": "1743 — 1794", "hook": "The man who named oxygen, guillotined at 50 as a tax farmer", "story": "lavoisier-1794"},
   {"name": "Mary Anning", "years": "1799 — 1847", "hook": "She found her first skeleton at 12 and stopped at a learned society's door", "story": "anning-1833"},
  ]
 },
 {
  "id": "lead",
  "icon": "<circle cx=\"9\" cy=\"9\" r=\"7\" stroke=\"currentColor\" stroke-width=\"1.1\"/><path d=\"M11.8 6.2l-1.6 4-4 1.6 1.6-4z\" stroke=\"currentColor\" stroke-width=\"1.1\" stroke-linejoin=\"round\"/>",
  "title": "Leadership & adversity",
  "people": [
   {"name": "Abraham Lincoln", "years": "1809 — 1865", "hook": "1858: he won the votes and lost the seat", "story": "lincoln-1858"},
   {"name": "Winston Churchill", "years": "1874 — 1965", "hook": "The 10 years when nobody wanted him", "story": "churchill-1915"},
   {"name": "Nelson Mandela", "years": "1918 — 2013", "hook": "27 years in prison, and what he learned there", "story": "mandela-1964"},
   {"name": "Martin Luther King", "years": "1929 — 1968", "hook": "A march that failed made the next march", "story": "king-1963"},
   {"name": "Mahatma Gandhi", "years": "1869 — 1948", "hook": "A lawyer thrown out of a colonial court", "story": "gandhi-1893"},
   {"name": "Helen Keller", "years": "1880 — 1968", "hook": "A child without speech learning to speak to the world", "story": "keller-1887"},
   {"name": "Yi Sun-sin", "years": "1545 — 1598", "hook": "Reduced to the ranks, and back on a ship", "story": "yi-1597"},
   {"name": "Sejong", "years": "1397 — 1450", "hook": "28 letters made against opposition", "story": "sejong-1443"},
   {"name": "Yu Gwan-sun", "years": "1902 — 1920", "hook": "The voice of a 17-year-old", "story": "yu-1919"},
   {"name": "Franklin D. Roosevelt", "years": "1882 — 1945", "hook": "Lost the use of his legs at 39 and became president", "story": "roosevelt-1921"},
   {"name": "Ernest Shackleton", "years": "1874 — 1922", "hook": "He lost the ship and brought all 28 home", "story": "shackleton-1915"},
   {"name": "John F. Kennedy", "years": "1917 — 1963", "hook": "He swam from a broken boat with 11 men", "story": "kennedy-1943"},
   {"name": "Ahn Chang-ho", "years": "1878 — 1938", "hook": "He founded the Young Korean Academy and taught through prison", "story": "ahn-1938"},
   {"name": "Kim Koo", "years": "1876 — 1949", "hook": "The man who asked to be a gatekeeper became chairman", "story": "kimkoo-1919"},
   {"name": "Ludwig van Beethoven", "years": "1770 — 1827", "hook": "After the testament, on to the Ninth", "story": "beethoven-1802"},
   {"name": "Vincent van Gogh", "years": "1853 — 1890", "hook": "In the year he cut off his ear he painted the stars", "story": "vangogh-1889"},
   {"name": "Philip Jaisohn", "years": "1864 — 1951", "hook": "He lost his family, fled abroad, and made a newspaper in Hangul", "story": "seo-1896"},
   {"name": "Theodore Roosevelt", "years": "1858 — 1919", "hook": "He lost his wife and his mother in one day, and went to a ranch", "story": "theodore-1884"},
   {"name": "Frida Kahlo", "years": "1907 — 1954", "hook": "A mirror above the bed, and a self-portrait", "story": "kahlo-1925"},
   {"name": "Han Yong-un", "years": "1879 — 1944", "hook": "1919, the cry at Taehwa-gwan", "story": "hanyongun-1919"},
   {"name": "Rosa Parks", "years": "1913 — 2005", "hook": "The 42-year-old who would not stand up", "story": "parks-1955"},
   {"name": "Emmeline Pankhurst", "years": "1858 — 1928", "hook": "Released while ill, caught again when well", "story": "pankhurst-1913"},
   {"name": "Yun Dong-ju", "years": "1917 — 1945", "hook": "The first collection, 31 poems, published after he died", "story": "yundongju-1943"},
   {"name": "Frederick Douglass", "years": "1818 — 1895", "hook": "The boy who learned the alphabet took a train", "story": "douglass-1838"},
   {"name": "Václav Havel", "years": "1936 — 2011", "hook": "242 names written by a banned playwright", "story": "havel-1977"},
   {"name": "Audrey Hepburn", "years": "1929 — 1993", "hook": "A hungry winter took the ballet; the face it left took the screen", "story": "hepburn-1944"},
   {"name": "Malala Yousafzai", "years": "1997 — ", "hook": "A bullet crossed a 15-year-old's head, and she spoke at the UN", "story": "malala-2012"},
   {"name": "Desmond Tutu", "years": "1931 — 2021", "hook": "He wrote that the violence was coming, six weeks early", "story": "tutu-1976"},
   {"name": "An Jung-geun", "years": "1879 — 1910", "hook": "The peace treatise he began after the death sentence", "story": "anjunggeun-1910"},
   {"name": "Harriet Tubman", "years": "1822 — 1913", "hook": "13 times back at night, about 70 people brought out", "story": "tubman-1849"},
   {"name": "Bang Jeong-hwan", "years": "1899 — 1931", "hook": "A magazine with 18 subscribers became Children's Day", "story": "bangjeonghwan-1923"},
   {"name": "Lee Hoe-yeong", "years": "1867 — 1932", "hook": "The school 6 brothers bought with everything they had", "story": "leehoyoung-1910"},
   {"name": "Florence Nightingale", "years": "1820 — 1910", "hook": "4,077 deaths drawn as one picture", "story": "nightingale-1858"},
   {"name": "Susan B. Anthony", "years": "1820 — 1906", "hook": "The $100 fine she never paid", "story": "anthony-1872"},
   {"name": "Ju Si-gyeong", "years": "1876 — 1914", "hook": "Some 20 schools, one cloth bundle", "story": "ju-1911"},
   {"name": "Charlie Chaplin", "years": "1889 — 1977", "hook": "Re-entry revoked, a 12-minute ovation 20 years later", "story": "chaplin-1952"},
   {"name": "Eleanor Roosevelt", "years": "1884 — 1962", "hook": "48 votes for a document that was neither treaty nor law", "story": "eleanor-1948"},
   {"name": "Clara Barton", "years": "1821 — 1912", "hook": "A clause that turned a wartime cross toward disasters", "story": "barton-1881"},
   {"name": "Shin Chae-ho", "years": "1880 — 1936", "hook": "6,400 characters that called the people the base camp", "story": "shin-1923"},
   {"name": "Marian Anderson", "years": "1897 — 1993", "hook": "75,000 came to the steps when the door closed", "story": "anderson-1939"}
,
   {"name": "George C. Marshall", "years": "1880 — 1959", "hook": "950 words that sent 13.3 billion dollars to 17 countries", "story": "marshall-1947"},
   {"name": "Simón Bolívar", "years": "1783 — 1830", "hook": "After 2 exiles he crossed the Andes and freed 6 nations", "story": "bolivar-1819"},
   {"name": "Frank Lloyd Wright", "years": "1867 — 1959", "hook": "He lost his house and his work, then built over a waterfall at 69", "story": "flwright-1937"},
   {"name": "Maria Montessori", "years": "1870 — 1952", "hook": "At 76 she reopened the schools the state had closed", "story": "montessori-1936"},
   {"name": "Albert Schweitzer", "years": "1875 — 1965", "hook": "At 38 he went 14 days upriver to build a hospital", "story": "schweitzer-1913"},
   {"name": "Hannah Arendt", "years": "1906 — 1975", "hook": "She called the man in the glass box ordinary", "story": "arendt-1961"},
   {"name": "Sohn Kee-chung", "years": "1912 — 2002", "hook": "He won under the Japanese flag and covered it with laurel", "story": "son-1936"},
   {"name": "Mother Teresa", "years": "1910 — 1997", "hook": "She brokered a ceasefire and carried 37 children out", "story": "teresa-1982"},
   {"name": "Dag Hammarskjöld", "years": "1905 — 1961", "hook": "An April Fool’s joke at 47, and a ceasefire flight that never landed", "story": "hammarskjold-1961"},
   {"name": "Willy Brandt", "years": "1913 — 1992", "hook": "A name changed to escape the Nazis, and a knee in Warsaw", "story": "brandt-1970"},
   {"name": "George Orwell", "years": "1903 — 1950", "hook": "A bullet through the throat, and a last novel finished while dying", "story": "orwell-1937"},
   {"name": "Fridtjof Nansen", "years": "1861 — 1930", "hook": "Giving up the pole, and making a passport 50 countries accepted", "story": "nansen-1895"},
   {"name": "Jean Monnet", "years": "1888 — 1979", "hook": "One page of draft, by a man who never stood for election", "story": "monnet-1950"},
   {"name": "Jane Addams", "years": "1860 — 1935", "hook": "At 29, after 8 years she called useless, she opened one house", "story": "addams-1889"},
   {"name": "Charles Dickens", "years": "1812 — 1870", "hook": "6 shillings a week at 12; 40,000 copies at 24", "story": "dickens-1824"},
   {"name": "Victor Hugo", "years": "1802 — 1885", "hook": "He lost his daughter, then left Paris on a false passport for 19 years", "story": "hugo-1843"},
   {"name": "Giuseppe Garibaldi", "years": "1807 — 1882", "hook": "Sentenced to death at 26; 14 years later he came back and took a kingdom", "story": "garibaldi-1834"},
   {"name": "Fyodor Dostoevsky", "years": "1821 — 1881", "hook": "A man who walked off the scaffold took a novel out of prison", "story": "dostoevsky-1849"},
   {"name": "Oskar Schindler", "years": "1908 — 1974", "hook": "He spent his whole fortune to buy 1,200 names", "story": "schindler-1944"},
   {"name": "Mary Seacole", "years": "1805 — 1881", "hook": "Refused 3 times, she paid her own way to the war", "story": "seacole-1855"},
   {"name": "Dietrich Bonhoeffer", "years": "1906 — 1945", "hook": "He finished his last service, and was hanged at dawn", "story": "bonhoeffer-1945"},
   {"name": "Janusz Korczak", "years": "1878 — 1942", "hook": "He could have lived, and stepped to the front of their line", "story": "korczak-1942"},
   {"name": "Astrid Lindgren", "years": "1907 — 2002", "hook": "A rejected manuscript translated into more than 100 languages", "story": "lindgren-1945"},
   {"name": "Leo Tolstoy", "years": "1828 — 1910", "hook": "The count who walked out of his own house at 82", "story": "tolstoy-1910"},
   {"name": "Nellie Bly", "years": "1864 — 1922", "hook": "A 23-year-old faked madness to spend 10 days in an asylum", "story": "bly-1887"}
,
   {"name": "Andrei Sakharov", "years": "1921 — 1989", "hook": "The man who built the bomb took the peace prize, then 6 years of exile", "story": "sakharov-1975"},
   {"name": "Albert Camus", "years": "1913 — 1960", "hook": "A boy who lost football to tuberculosis won the Nobel Prize at 44", "story": "camus-1957"},
   {"name": "Raoul Wallenberg", "years": "1912 — 1947?", "hook": "A diplomat who saved people with a pass and 32 buildings", "story": "wallenberg-1944"},
   {"name": "Frédéric Chopin", "years": "1810 — 1849", "hook": "Left his country at 20 and came back at 39 as a heart", "story": "chopin-1830"},
   {"name": "John Milton", "years": "1608 — 1674", "hook": "Blind at 43, he dictated Paradise Lost at 58", "story": "milton-1667"},
   {"name": "Sojourner Truth", "years": "1797? — 1883", "hook": "Born enslaved, she won her son back and spoke without reading", "story": "truth-1851"},
   {"name": "Ida B. Wells", "years": "1862 — 1931", "hook": "Dragged from a train, she left lynching on the record in numbers", "story": "wells-1892"},
   {"name": "\u00c9mile Zola", "years": "1840 — 1902", "hook": "A year in prison risked for one open letter", "story": "zola-1898"},
   {"name": "Joseph Conrad", "years": "1857 — 1924", "hook": "Orphaned at 11, he learned English in his twenties and rewrote its prose", "story": "conrad-1874"},
   {"name": "Jos\u00e9 Rizal", "years": "1861 — 1896", "hook": "Two novels indicted a colony, and he was shot for them at 35", "story": "rizal-1896"}
,
   {"name": "Benito Ju\u00e1rez", "years": "1806 — 1872", "hook": "Orphaned at 3, no Spanish at 12, president at 51", "story": "juarez-1867"},
   {"name": "Konrad Adenauer", "years": "1876 — 1967", "hook": "Dismissed and imprisoned twice, chancellor at 73", "story": "adenauer-1949"},
   {"name": "Tom\u00e1\u0161 Garrigue Masaryk", "years": "1850 — 1937", "hook": "A carter&rsquo;s son and locksmith&rsquo;s apprentice became a president at 68", "story": "masaryk-1918"},
   {"name": "Alcide De Gasperi", "years": "1881 — 1954", "hook": "After prison and 14 years in a library, prime minister at 64", "story": "degasperi-1945"},
   {"name": "Charles de Gaulle", "years": "1890 — 1970", "hook": "He left a surrendered country and spoke for 4 minutes", "story": "degaulle-1940"},
   {"name": "Clement Attlee", "years": "1883 — 1967", "hook": "52 seats to 393, led by the quiet man", "story": "attlee-1945"},
   {"name": "Booker T. Washington", "years": "1856 — 1915", "hook": "One room and 30 students to more than 100 buildings", "story": "washington-1881"},
   {"name": "Robert Schuman", "years": "1886 — 1963", "hook": "Stripped of office, then he opened Europe", "story": "schuman-1950"},
   {"name": "Eglantyne Jebb", "years": "1876 — 1928", "hook": "Arrested over a leaflet for enemy children, she wrote the 1924 declaration of children&rsquo;s rights", "story": "jebb-1919"},
   {"name": "Mary McLeod Bethune", "years": "1875 — 1955", "hook": "6 desks made from crates became a college", "story": "bethune-1904"},
   {"name": "B. R. Ambedkar", "years": "1891 — 1956", "hook": "He could not drink water without a servant, and wrote a constitution", "story": "ambedkar-1927"},
   {"name": "John Hume", "years": "1937 — 2020", "hook": "Condemned for talking to the men with bombs, he wrote the agreement", "story": "hume-1998"},
   {"name": "Wangari Maathai", "years": "1940 — 2011", "hook": "Knocked unconscious by police, she took the Nobel Prize 12 years later", "story": "maathai-1992"},
   {"name": "Frances Perkins", "years": "1880 — 1965", "hook": "She watched 146 die behind a locked door and became the first woman in a cabinet", "story": "perkins-1911"},
   {"name": "Jeannette Rankin", "years": "1880 — 1973", "hook": "The day after Pearl Harbor she cast the only vote against war in Congress", "story": "rankin-1941"},
   {"name": "Pablo Casals", "years": "1876 — 1973", "hook": "He practised a thrift-shop score for 13 years and opened the cello&rsquo;s age", "story": "casals-1889"},
   {"name": "Ignacy Jan Paderewski", "years": "1860 — 1941", "hook": "He left the stage to speak for Poland and signed its treaty in 1919", "story": "paderewski-1919"},
   {"name": "Elizabeth Blackwell", "years": "1821 — 1910", "hook": "Refused by every school, she entered on 150 students&rsquo; votes and became America&rsquo;s first woman doctor", "story": "blackwell-1849"},
   {"name": "Clara Schumann", "years": "1819 — 1896", "hook": "She walked into a city under fire for her 3 children", "story": "schumann-1849"},
   {"name": "Mary Edwards Walker", "years": "1832 — 1919", "hook": "Refused as a surgeon for being a woman, she spent 4 months a prisoner", "story": "walker-1864"},
   {"name": "John Muir", "years": "1838 — 1914", "hook": "6 weeks without sight sent him walking 1,000 miles", "story": "muir-1867"},
   {"name": "Olaudah Equiano", "years": "1745 — 1797", "hook": "Kidnapped at 11, he bought his own body for 40 pounds", "story": "equiano-1766"},
   {"name": "Mary Wollstonecraft", "years": "1759 — 1797", "hook": "She wrote that women were weak only because they were not taught", "story": "wollstonecraft-1792"},
   {"name": "Anne Sullivan", "years": "1866 — 1936", "hook": "Nearly blind herself, she spelled water into a 6-year-old&rsquo;s palm", "story": "sullivan-1887"},
   {"name": "Isabella Bird", "years": "1831 — 1904", "hook": "A doctor prescribed open air; she took a horse 800 miles through the Rockies", "story": "bird-1873"},
   {"name": "Thomas Barnardo", "years": "1845 — 1905", "hook": "A boy turned away died; from then on the door stayed open", "story": "barnardo-1870"},
  ]
 }
]
