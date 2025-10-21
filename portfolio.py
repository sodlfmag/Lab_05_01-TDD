# portfolio.py
# 출처 : "http://nedbatchelder.com/text/st.html" 중에
class Portfolio(object):
    """주식 포트폴리오"""

    def __init__(self):
        # "stocks"은 "[name, shares, price]"의 리스트
        self.stocks = []

    def buy(self, name, shares, price):
        """name 주식을 shares(주식 수) 만큼 주당 price에 산다."""
        self.stocks.append([name, shares, price])

    def cost(self):
        """이 포트폴리오의 총액을 계산 한다"""
        amt = 0.0
        for name, shares, price in self.stocks:
            amt += shares * price
        return amt

    def sort(self, key=None, reverse=False):
        """포트폴리오 내 주식을 정렬한다."""
        self.stocks.sort(key=key, reverse=reverse)

    def sell(self, name, shares):
        """name 주식을 shares(주식 수) 만큼 판다."""
        for holding in self.stocks:
            if holding[0] == name:
                if holding[1] < shares:
                    raise ValueError("Not enough shares")
                holding[1] -= shares
                break
            else:
                raise ValueError("You don't own that stock")