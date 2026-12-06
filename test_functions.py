import pytest

from functions import calculate_mid_price, calculate_spread_bps

def test_mid_price():
  assert calcutlate_mid_price(100,102) == 101

def tests_spread_bps():
  assert calculate_spread_bps(99,101) == pytest.approx(200)

def test_equal_bid_and_ask():
  assert calculate_spread_bps(100,100) == 0
