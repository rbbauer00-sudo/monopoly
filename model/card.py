from dataclasses import dataclass
from collections import deque
from collections.abc import Callable

type CardAction = Callable[[], None]

@dataclass
class Card:
  id: int
  title:str
  subtitle: str | None
  action: CardAction

"""@dataclass
class PlayerData:
  id: int
  money: int = 1500
  debt: int = 0
  cards: list[Card] = []
  is_bankrupt: bool = False
  location: int = 0"""


ch_titles = [
  "ADVANCE\nTO GO",
  "TAKE A WALK\nON THE BOARDWALK",
  "ADVANCE TO\nST. CHARLES PLACE",
  "TAKE A RIDE\nON THE READING",
  "ADVANCE TOKEN TO NEAREST UTILITY",
  "YOUR BUILDING\nAND LOAN MATURES",
  "You Have Been\nELECTED\nCHAIRMAN\nOF THE BOARD",
  "Make General Repairs\nOn All Your Property",
  "Advance token to the\nnearest Railroad and\npay owner Twice the\nRental to which he/she is\notherwise entitled.",
  "GO DIRECTLY\nTO JAIL",
  "THIS CARD MAY BE KEPT\nUNTIL NEEDED, OR SOLD",
  "GO BACK\n3 SPACES",
  "BANK PAYS YOU\nDIVIDEND OF $50",
  "PAY\nPOOR TAX\nOF $15",
  "ADVANCE TO\nILLINOIS AVE.",
]
ch_subs = [
  "COLLECT $200", #Go
  "ADVANCE TOKEN\nTO BOARDWALK", # Boardwalk
  "IF YOU PASS GO, COLLECT $200", #St Charles
  "IF YOU PASS GO\nCOLLECT $200",  # Reading RR
  "IF UNOWNED you may buy it from the Bank. \nIF OWNED, throw the dice and pay the owner a total of ten times the amount thrown.", # Utility
  "COLLECT $150", # Building and loan  
  "PAY\nEACH PLAYER $50", # Chairman OTB
  "FOR EACH HOUSE\nPAY $25\nFOR EACH HOTEL $100", #General repairs
  "If Railroad is UNOWNED, you may buy it from the Bank.", #nearest railroad
  "DO NOT PASS GO, DO NOT COLLECT $200", # go to jail
  "GET OUT OF JAIL\nFREE", #kept until needed
  None, None, None, None,
]
ch_actions = [
  "advance_to_fn(0)",#go
  "advance_to_fn(39)",#bw
  "advance_to_fn(11)", #stch
  "advance_to_fn(5)",#reading
  "advance_to_fn(nearest(12,28), x10=True)",
  "collect_fn(150)",#bldg
  "chairman_otb",
  "gen_repairs",
  "advance(nearest(5,15,25,35), rnt2x=True)",
  "send_to_jail",
  "take_goojf('chance')",
  "advance_to_fn(-3)",#goback3
  "bank_xfer_fn(50)",#bankdiv
  "bank_xfer_fn(-15)",#poortax
  "advance_to_fn(24)",#ill 
]
chance_deck = deque(
  Card(idx, title, sub, action)
  for idx,( title, sub, action )
  in enumerate(zip(
    ch_titles, ch_subs, ch_actions
  ))
)
