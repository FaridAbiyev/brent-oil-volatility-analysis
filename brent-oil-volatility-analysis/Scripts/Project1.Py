import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(
    "C:/Users/user/Desktop/brent-oil-volatility-analysis/Data/Brent_raw.csv")

df['Date'] = df["Date"].str.replace("Sept", "Sep")
df["Date"] = pd.to_datetime(df["Date"], format='%b %d, %Y')

df = df.sort_values("Date")
df = df.set_index('Date')

df = df.rename(columns={
    "Europe Brent Spot Price FOB (Dollars per Barrel)": "Price"
})

df['Return'] = df['Price'].pct_change()

volatility = df['Return'].std()
print("Total volatility:", volatility)

last_10_years = df.loc["2016-01-01":]
vol_10y = last_10_years["Return"].std()
print("10Y volatility:", vol_10y)

df['Rolling_Volatility'] = df['Return'].rolling(window=30).std()

plt.figure(figsize=(12, 6))
plt.plot(df.index, df['Rolling_Volatility'])
plt.title("30-Day Rolling Volatility of Brent Oil Prices")
plt.show()

pre_covid = df['2018':'2019']
covid = df['2020':'2021']
post_covid = df['2022':]

print("Pre-covid:", pre_covid['Return'].std())
print("Covid:", covid['Return'].std())
print("Post-covid:", post_covid['Return'].std())


df.to_csv("brent_clean.csv")
