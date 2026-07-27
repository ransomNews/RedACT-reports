# RedACT

Semestral ransomware threat report by [ransomNews](https://ransomnews.online). Focus: ransomware claims against Italian organizations, verified manually. Data companion: the [ransomNews dashboard](https://ransomnews.github.io/RedACT/).

## Latest edition

Permanent link, always the current report:

**[Download the latest RedACT](https://github.com/ransomNews/RedACT-reports/releases/latest/download/ransomNews_RedACT_latest.pdf)**

## All editions

| Edition | Period | Published | Download | SHA-256 |
|---|---|---|---|---|
| 2026 H1 | Jan - Jun 2026 | 2026-07-27 | [PDF](https://github.com/ransomNews/RedACT-reports/releases/download/ransomNews_RedACT_2026_H1/ransomNews_RedACT_2026_H1.pdf) | `<hash>` |

Subscribe to new editions: [releases feed](https://github.com/ransomNews/RedACT-reports/releases.atom).

## Verify a download

Every release is immutable and carries a signed attestation.

    shasum -a 256 ransomNews_RedACT_2026_H1.pdf        # compare with the table above
    gh release verify-asset ransomNews_RedACT_2026_H1 ransomNews_RedACT_2026_H1.pdf --repo ransomNews/RedACT-reports

## License

Reports and data: [CC BY 4.0](LICENSE). Free to share and reuse with attribution to ransomNews. For special arrangements write to desk@ransomnews.online.
