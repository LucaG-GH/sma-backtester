import pandas as pd
import yfinance as yf

# scarico dati da yfinanace
df = yf.download("SPY", start="2000-12-20")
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
rs = rs.iloc[1:]
rb = rendimenti.loc[inizio:]
rb = rb.iloc[1:]

# è il rendimento totale  s  per strategia (vendi e compra quando le medie si incrociano) e b per compri e tieni
equity_s = (1+rs).cumprod()
equity_b = (1+rb).cumprod()

# calcolo il maggiore drawdown mai subito dallo spy
def max_drawdown(equity):
    massimo = equity.cummax()   #prendo il valore massimo di  equity con cummax
    dd = (equity/massimo)-1
    return dd.min()

print("max dd strat: ", max_drawdown(equity_s))
print("max dd SPY: ", max_drawdown(equity_b))

