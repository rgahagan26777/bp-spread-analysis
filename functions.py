def calculate_mid_price(bid,ask):
  """Return the midpoint between the best bid and best ask."""
  return (bid+ask) / 2

def calculate_spread_bps(bid,ask):
  """Return the bid-ask spread in basis points relative to the midpoint"""
  mid_price =  calculate_mid_price(bid,ask)
  spread = ask-bid
  return (spread/ mid_price)*10000


