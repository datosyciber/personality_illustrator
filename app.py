# https://www.datacamp.com/tutorial/introduction-fastapi-tutorial?utm_cid=23781701478&utm_aid=196565213035&utm_campaign=260417_1-ps-dscia~amx-tofu~python_2-b2c_3-europe_4-prc_5-na_6-na_7-le_8-pdsh-go_9-nb-e_10-na_11-na&utm_loc=1005545-&utm_mtd=p-c&utm_kw=coding%20best%20practices%20and%20guidelines%20python&utm_source=google&utm_medium=paid_search&utm_content=ps-dscia~europe-en~amx~tofu~tutorial~python&gad_source=1&gad_campaignid=23781701478&gbraid=0AAAAADQ9WsHl62jOPFMOKvYJY9bxMQ5yM&gclid=Cj0KCQiArY7ZBhDqARIsAOXx0o32IhwoTAhR2SnDNB4-i61OiPetM9xbw41TdZ17icuQiBtUiy_fvUQaAq0AEALw_wcB

from typing import Union
from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")

def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
