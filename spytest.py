import pandas as pd
import yfinance as yf

# scarico dati da yfinanace
df = yf.download("SPY", start="2000-12-20", end="2026-12-22")
prezzi = df["Close"].squeeze()

# calcola in percentuale i rendimenti dei prezzi
rendimenti = prezzi.pct_change()

# calcola media 50 (veloce) e 200 (lenta)
media50 =  prezzi.rolling(50).mean()
media200 = prezzi.rolling(200).mean()

# dice quando la media veloce è maggiore di quella lenta (crescita nel breve)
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
    """Peggiore caduta in percentuale da un massimo precedente"""
    massimo = equity.cummax()   #prendo il valore massimo di  equity con cummax
    dd = (equity/massimo)-1
    return dd.min()

# non include tasse e commissioni quindi facciamo la stima più precisa con il CAGR (rendimento annuo costante che
# ti porterebbe allo stesso capitale finale). (1+CAGR)^n di anni = capitale finale.
# dire che rende tot in tot anni non ha senso se non relazionato con nulla .

def cagr(equity):
    """Rendimento annuo composto, su circa 252 giorni di borsa"""
    anni = len(equity)/252
    cagr = equity.iloc[-1]**(1/anni) - 1
    return cagr

# print(cagr(equity_s)/max_drawdown(equity_s))
# print(cagr(equity_b)/max_drawdown(equity_b))

# calcolo il numero totale di transazioni per capire quanto perdo dalle commissioni
cambi = posiz.diff().abs()
operazioni = cambi.loc[inizio:].sum()
#applico la commissione per ogni operazione (shiftando sempre di 1 per correttezza)
rs_netto = rs - (cambi.shift(1) * 0.001)
equity_s_netto = (1+rs_netto).cumprod()
# test: il netto deve essere = lordo * (1-commissione)^n_operazioni

def backtest(veloce, lenta):
    media_vel = prezzi.rolling(veloce).mean()
    media_lent = prezzi.rolling(lenta).mean()

    posizioni = (media_vel > media_lent).astype(int)
    strategia = rendimenti *  posizioni.shift(1)

    inizio = media_lent.first_valid_index()

    strategia = strategia.loc[inizio:]
    hold = rendimenti.loc[inizio:]
    strategia = strategia.iloc[1:]
    hold = hold.iloc[1:]

    cambi = posizioni.diff().abs().shift(1).loc[inizio:].iloc[1:]    #calcolo i cambi da 0 a 1 e  1 0 (operazioni)
    
    strat_netto = strategia - (cambi * 0.001)
    equity_strat_netto = (1+strat_netto).cumprod()
    eq_normale = (1+hold).cumprod()
    
    cagr_strat = cagr(equity_strat_netto)
    max_dd_strat = max_drawdown(equity_strat_netto)
    cagr_spy = cagr(eq_normale)
    max_dd_spy = max_drawdown(eq_normale)

    return cagr_strat, max_dd_strat, cagr_spy, max_dd_spy

for veloce, lenta in [(20, 180), (50, 200), (100, 300)]:
    print(backtest(veloce, lenta))


