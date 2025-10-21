# test_portfolio_unit01.py
import unittest
from portfolio import Portfolio

class PortfolioTest(unittest.TestCase):
    def test_ibm(self):
        p = Portfolio()
        p.buy("IBM", 100, 176.48)
        assert p.cost() == 17648.0

if __name__ == '__main__':
    unittest.main()
