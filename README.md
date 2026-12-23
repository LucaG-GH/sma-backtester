# SMA-BACKTESTER-SPY

## Domanda
Uscire quando lo SPY inizia ad avere trend negativo e ricomprare a trend positivo riduce le perdite rispetto a comprare e tenere?

## Metodo
- Dati: presi da Yahoo Finance (yfinance), prezzi rettificati dal 2000 a dicembre 2026.
- Regola: sta dentro quando la media veloce è sopra la media lenta e esce appena si inverte
- Il segnato è calcolato alla chiusura e il rendimento parte dalla chiusura del giorno successivo (shift(1))
- La commissione per operazione è 0.1%

## Risultati
| Medie | CAGR | Max DD | CAGR SPY | Max DD SPY |
|---|---|---|---|---|
| 20/180 | 8,6% | -26,7% | 9,8% | -55,2% |
| 50/200 | 8,5% | -33,7% | 9,8% | -55,2% |
| 100/300 | 10,0% | -33,7% | 9,7% | -55,2% |

il rendimento è più basso rispetto a comprare e tenere in 2 su 3 strategie, però tutte e tre hanno un drawdown massimo molto meno grave rispetto allo SPY.

## Limiti 
- Non sono ancora considerate le tasse, i costi sono stimati
- Ci sono ancora poche prove dell'efficienza della strategia
- Reagisce tardi ai crolli veloci come quello del 2020

## Esecuzione
Bisogna avere installato yfinance e pandas tramite:
- pip install pandas yfinance

Mentre per farlo partire effettivamente: 
- python spytest.py