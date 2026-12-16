# RedACT

Report semestrale sulle minacce ransomware, a cura di [ransomNews](https://ransomnews.online). Focus: rivendicazioni ransomware contro organizzazioni italiane, verificate manualmente. Compagno di dati: la [dashboard ransomNews](https://ransomnews.github.io/RedACT/).

## Ultima edizione

**[Leggi RedACT 2026 H1](edizioni/ransomNews_RedACT_2026_H1.pdf)** (gennaio - giugno 2026)

## Tutte le edizioni

| Edizione | Periodo | Pubblicazione | Leggi | SHA-256 |
|---|---|---|---|---|
| 2026 H1 | gen - giu 2026 | 2026-07-27 | [PDF](edizioni/ransomNews_RedACT_2026_H1.pdf) | `6bfe6d4aabd9dc6762f5e923b51561670103eff861ec24aed1884b9adcbab693` |

Per essere avvisati delle nuove edizioni: [feed delle release](https://github.com/ransomNews/RedACT-reports/releases.atom).

## Verificare un file

Ogni edizione è pubblicata anche come release immutabile, con un'attestazione firmata. Il pulsante di download del visualizzatore di GitHub scarica lo stesso file.

    shasum -a 256 ransomNews_RedACT_2026_H1.pdf        # confronta con la tabella qui sopra
    gh release verify-asset ransomNews_RedACT_2026_H1 ransomNews_RedACT_2026_H1.pdf --repo ransomNews/RedACT-reports

## Licenza

Report e dati: [CC BY 4.0](LICENSE.md). Liberi di condividere e riutilizzare citando ransomNews.
Per esigenze particolari, report su misura e data insight scrivete a: desk@ransomnews.online
