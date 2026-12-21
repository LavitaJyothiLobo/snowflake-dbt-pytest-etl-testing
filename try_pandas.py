import pandas as pd

src = pd.DataFrame({"txn_id": [1, 2, 3], "amount": [500, -200, 900]})
tgt = pd.DataFrame({"txn_id": [1, 2], "amount": [500, -250]})

merged = src.merge(tgt, on="txn_id", how="outer",
                   suffixes=("_src", "_tgt"), indicator=False)
print(merged)

uniona = src.merge(tgt, on="txn_id", how="inner")

print(uniona)