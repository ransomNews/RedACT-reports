# RedACT

Report semestrale sulle minacce ransomware, a cura di [ransomNews](https://ransomnews.online). Focus: rivendicazioni ransomware contro organizzazioni italiane, verificate manualmente. Compagno di dati: la [dashboard ransomNews](https://ransomnews.github.io/RedACT/).

## Ultima edizione

Link permanente, sempre al report più recente:

**[Scarica l'ultimo RedACT](https://github.com/ransomNews/RedACT-reports/releases/latest/download/ransomNews_RedACT_latest.pdf)**

## Tutte le edizioni

| Edizione | Periodo | Pubblicazione | Download | SHA-256 |
|---|---|---|---|---|
| 2026 H1 | gen - giu 2026 | 2026-07-27 | [PDF](https://github.com/ransomNews/RedACT-reports/releases/download/ransomNews_RedACT_2026_H1/ransomNews_RedACT_2026_H1.pdf) | `<hash>` |

Per essere avvisati delle nuove edizioni: [feed delle release](https://github.com/ransomNews/RedACT-reports/releases.atom).

## Verificare un download

Ogni release è immutabile e accompagnata da un'attestazione firmata.

    shasum -a 256 ransomNews_RedACT_2026_H1.pdf        # confronta con la tabella qui sopra
    gh release verify-asset ransomNews_RedACT_2026_H1 ransomNews_RedACT_2026_H1.pdf --repo ransomNews/RedACT-reports

## Licenza

Report e dati: [CC BY 4.0](LICENSE). Liberi di condividere e riutilizzare citando ransomNews.
Per esigenze particolari, report su misura e data insight scrivete a: desk@ransomnews.online
