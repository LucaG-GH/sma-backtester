import pandas as pd
import yfinance as yf

# scarico i dati da yfinance con date fisse
df = yf.download("SPY", start="2000-12-20", end="2026-12-22")
prezzi = df["Close"].squeeze()

# rendimenti giornalieri
rendimenti = prezzi.pct_change()

def max_drawdown(equity):
    """Peggior caduta percentuale da un massimo precedente."""
    massimo = equity.cummax()
    dd = equity / massimo - 1
    return dd.min()

def cagr(equity):
    """Rendimento annuo composto, con circa 252 giorni di borsa all'anno."""
    anni = len(equity) / 252
    return equity.iloc[-1] ** (1 / anni) - 1


def backtest(veloce, lenta):
    media_vel = prezzi.rolling(veloce).mean()
    media_lent = prezzi.rolling(lenta).mean()

    # 1 dentro 0 fuori
    posizioni = (media_vel > media_lent).astype(int)

    #il rendimento si applica alla chiusura dopo
    strategia = rendimenti *  posizioni.shift(1)

    #si parte con il primo giorno di media lenta, per evitare confronti con NaN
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


