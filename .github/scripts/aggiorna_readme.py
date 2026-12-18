#!/usr/bin/env python3
"""Aggiorna il README di RedACT-reports a partire dai PDF nella cartella edizioni.

Lo lancia da solo il flusso .github/workflows/release.yml, dopo ogni PDF caricato.
Chi pubblica carica solo il PDF: il README si aggiorna in un minuto.

Cosa cambia nel README, e nient'altro:
  - il link sotto "Ultima edizione" passa all'edizione semestrale più recente;
  - la tabella "Tutte le edizioni" riceve una riga per ogni edizione nuova,
    con la data di oggi (ora italiana) e l'impronta SHA-256, al suo posto in ordine;
  - se un PDF è stato sostituito, nella sua riga cambia solo l'impronta;
  - il comando di esempio sotto "Verificare un file" usa l'ultima edizione.

Le righe scritte a mano restano come sono: lo script non toglie mai una riga e
non cambia i titoli (il sito punta a #tutte-le-edizioni).
Un PDF con un nome diverso da ransomNews_RedACT_AAAA_H1.pdf (o H2) viene
segnalato e lasciato fuori dalla tabella.

Uso:
  python3 .github/scripts/aggiorna_readme.py              aggiorna il README
  python3 .github/scripts/aggiorna_readme.py --controlla  dice solo se va aggiornato

Uscita: 0 fatto (o niente da fare); 1 con --controlla se il README va aggiornato;
2 se il README non ha la forma attesa (in quel caso non viene toccato).
"""
import argparse
import datetime
import hashlib
import os
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

NOME = re.compile(r"ransomNews_RedACT_(\d{4})_H([12])\.pdf")
ULTIMA = re.compile(
    r"^\*\*\[Leggi RedACT [^\]]*\]\(edizioni/([^)]+\.pdf)\)\*\*[^\n]*$", re.M
)
ESEMPIO = re.compile(r"shasum -a 256 ransomNews_RedACT_\d{4}_H[12]\.pdf")
IMPRONTA = re.compile(r"`[0-9a-f]{64}`")
LINK = re.compile(r"\]\(edizioni/([^)]+\.pdf)\)")
PERIODO_BREVE = {1: "gen - giu", 2: "lug - dic"}
PERIODO_LUNGO = {1: "gennaio - giugno", 2: "luglio - dicembre"}


def chiave(nome):
    m = NOME.fullmatch(nome)
    return (int(m.group(1)), int(m.group(2))) if m else None


def etichetta(nome):
    anno, sem = chiave(nome)
    return f"{anno} H{sem}"


def sha256(percorso):
    h = hashlib.sha256()
    with open(percorso, "rb") as f:
        for blocco in iter(lambda: f.read(1 << 20), b""):
            h.update(blocco)
    return h.hexdigest()


def aggiorna(testo, edizioni, oggi):
    """edizioni: {nome del file: impronta}, solo edizioni semestrali.
    Restituisce (testo nuovo, note). ValueError se il README non ha la forma attesa."""
    note = []
    righe = testo.split("\n")

    # La tabella sotto "## Tutte le edizioni"
    if "## Tutte le edizioni" not in righe:
        raise ValueError('manca il titolo "## Tutte le edizioni"')
    i = righe.index("## Tutte le edizioni") + 1
    while i < len(righe) and not righe[i].startswith(("|", "## ")):
        i += 1
    if not (
        i + 1 < len(righe)
        and righe[i].startswith("| Edizione")
        and righe[i + 1].startswith("|-")
    ):
        raise ValueError('sotto "## Tutte le edizioni" manca l\'intestazione della tabella')
    inizio = i + 2
    fine = inizio
    while fine < len(righe) and righe[fine].startswith("|"):
        fine += 1
    tabella = righe[inizio:fine]

    presenti = {}
    for n, riga in enumerate(tabella):
        m = LINK.search(riga)
        if m:
            presenti.setdefault(m.group(1), n)

    # PDF sostituiti: cambia solo l'impronta
    for nome in sorted(set(edizioni) & set(presenti), key=chiave, reverse=True):
        n = presenti[nome]
        if not IMPRONTA.search(tabella[n]):
            note.append(f"avviso: nella riga di {etichetta(nome)} non trovo l'impronta, lasciata com'è")
            continue
        nuova = IMPRONTA.sub(f"`{edizioni[nome]}`", tabella[n], count=1)
        if nuova != tabella[n]:
            tabella[n] = nuova
            note.append(f"{etichetta(nome)}: impronta aggiornata, il PDF è stato sostituito")

    # Edizioni nuove: una riga, al suo posto (la più recente in alto)
    for nome in sorted(set(edizioni) - set(presenti), key=chiave, reverse=True):
        anno, sem = chiave(nome)
        riga = (
            f"| {anno} H{sem} | {PERIODO_BREVE[sem]} {anno} | {oggi} "
            f"| [PDF](edizioni/{nome}) | `{edizioni[nome]}` |"
        )
        posto = len(tabella)
        for n, r in enumerate(tabella):
            m = LINK.search(r)
            k = chiave(m.group(1)) if m else None
            if k and k < chiave(nome):
                posto = n
                break
        tabella.insert(posto, riga)
        note.append(f"{etichetta(nome)}: riga aggiunta alla tabella")

    righe[inizio:fine] = tabella
    testo = "\n".join(righe)

    # Il link sotto "## Ultima edizione"
    trovate = list(ULTIMA.finditer(testo))
    if len(trovate) != 1:
        raise ValueError(
            'sotto "## Ultima edizione" non trovo una sola riga '
            '"**[Leggi RedACT ...](edizioni/....pdf)** (...)"'
        )
    ultima = max(edizioni, key=chiave)
    if trovate[0].group(1) != ultima:
        anno, sem = chiave(ultima)
        linea = f"**[Leggi RedACT {anno} H{sem}](edizioni/{ultima})** ({PERIODO_LUNGO[sem]} {anno})"
        testo = testo[: trovate[0].start()] + linea + testo[trovate[0].end():]
        note.append(f"Ultima edizione: ora {etichetta(ultima)}")

    # Il comando di esempio sotto "Verificare un file"
    esempio = f"shasum -a 256 {ultima}"
    nuovo = ESEMPIO.sub(esempio, testo)
    if nuovo != testo:
        testo = nuovo
        note.append(f"esempio di verifica: ora {ultima}")

    return testo, note


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("--cartella", default=".", help="radice del repository (predefinita: quella attuale)")
    a.add_argument("--data", help="data per le righe nuove, AAAA-MM-GG (predefinita: oggi, ora italiana)")
    a.add_argument("--controlla", action="store_true", help="non scrive: esce con 1 se il README va aggiornato")
    arg = a.parse_args()

    radice = Path(arg.cartella)
    oggi = arg.data or datetime.datetime.now(ZoneInfo("Europe/Rome")).date().isoformat()
    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"

    edizioni, altri = {}, []
    for pdf in sorted((radice / "edizioni").glob("*.pdf")):
        if chiave(pdf.name):
            edizioni[pdf.name] = sha256(pdf)
        else:
            altri.append(pdf.name)

    note = []
    for nome in altri:
        note.append(
            f"avviso: {nome} non ha la forma ransomNews_RedACT_AAAA_H1.pdf (o H2): "
            "non è nella tabella, aggiungi la riga a mano"
        )
        if in_actions:
            print(f"::warning file=edizioni/{nome}::Nome non semestrale: il README non lo elenca da solo.")

    readme = radice / "README.md"
    originale = readme.read_bytes().decode("utf-8")
    crlf = "\r\n" in originale
    testo = originale.replace("\r\n", "\n")

    if edizioni:
        try:
            testo, altre = aggiorna(testo, edizioni, oggi)
        except ValueError as e:
            print(f"README non aggiornato: {e}. Il file non è stato toccato.", file=sys.stderr)
            if in_actions:
                print(f"::error file=README.md::README non aggiornato: {e}")
            return 2
        note += altre
    else:
        note.append("nessuna edizione semestrale in edizioni/: niente da fare")

    if crlf:
        testo = testo.replace("\n", "\r\n")
    cambiato = testo != originale

    if not cambiato:
        note.append("README già aggiornato")
    elif arg.controlla:
        note.append("il README va aggiornato (non scritto: --controlla)")
    else:
        readme.write_bytes(testo.encode("utf-8"))

    for n in note:
        print(n)
    riepilogo = os.environ.get("GITHUB_STEP_SUMMARY")
    if riepilogo:
        with open(riepilogo, "a", encoding="utf-8") as f:
            f.write("### README\n\n" + "".join(f"- {n}\n" for n in note))

    return 1 if (cambiato and arg.controlla) else 0


if __name__ == "__main__":
    sys.exit(main())
