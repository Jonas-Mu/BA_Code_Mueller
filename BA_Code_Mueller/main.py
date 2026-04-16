# This is a sample Python script.

# Press Umschalt+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


dimport refinitiv.data as rd
import pandas as pd

rd.open_session()

start = "2025-01-01"
end   = "2025-01-10"

universe = "0#.SPX"

# Daten
data = rd.get_history(
    universe=universe,
    fields=["TR.PriceClose"],
    start=start,
    end=end
)

# DataFrame erstellen
df = pd.DataFrame(data)

df.to_csv("sp500_prices.csv", index=False)

rd.close_session()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
