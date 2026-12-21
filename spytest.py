import pandas as pd
import yfinance as yf

# scarico dati da yfinanace
df = yf.download("SPY", start="2023-12-20")
prezzi = df["Close"].squeeze()

# calcola in percentuale i rendimenti dei prezzi
rendimenti = prezzi.pct_change()

# calcola media 50 (veloce) e 200 (lenta)
media50 =  prezzi.rolling(50).mean()
media200 = prezzi.rolling(200).mean()

# dice quando la media veloce è maggiore di quella lenta, significa crescita nel breve
posiz = (media50 > media200).astype(int)

# compro alla chiusura quando c'è un 1 nelle posizione e vendo quando c'è il primo 0 successivo, sempre 
# alla chiusura quindi c'è un piccolo errore di slippage.
rend_strat = rendimenti * posiz.shift(1)

# poiché media 200 necessità 200 giorni i primi 199 valori saranno NaN, prendo il primo indice disponibile così
inizio = media200.first_valid_index()
# correggo al primo indice valido con loc[]
rs = rend_strat.loc[inizio:]
rb = rendimenti.loc[inizio:]

print(rs.head())
print(rb.head())

# r = pd.Series([0.10, -0.05, 0.02])
# print((1 + r).cumprod()) 



