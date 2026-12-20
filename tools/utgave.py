"""Kontroller, tell og pakk en lokal utgave uten spillfiler."""
import sys
from pathlib import Path
from collections import Counter
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'patcher'))
from norsk import ROOT, NB, GAME, validate, digest

VERSION = '0.1.0'
texts, totals = validate()
counts = Counter()
for name, entries in texts.items():
    counts[name.split('/')[0]] += len(entries)
lines = ['# Tekststatus', '', 'Tabellen viser oppføringer der patchen erstatter originalfeltet. Andelen måler endrede felt, også endret formatering. En tekst kan inneholde egennavn eller ha flere varianter. Uendrede felt omfatter blant annet koder, navn, utrop og eventuelle uoversatte tekster.', '',
         '| Ressursgruppe | Totalt | Endret | Uendret | Endret i prosent |',
         '|---|---:|---:|---:|---:|']
for name, n in list(totals.items()) + [('Totalt', sum(totals.values()))]:
    k = counts[name] if name != 'Totalt' else sum(counts.values())
    lines.append(f'| {name} | {n} | {k} | {n-k} | {100*k/n:.2f} % |'.replace('.', ','))
lines += ['', 'EventFlowMsg dekker blant annet dialog og valg. LayoutMsg gjelder grensesnittet. Oppdrag og gjenstander kan ha flere felt hver. Historie, sideoppdrag og eventuelle tillegg er ikke skilt ut når kildene blander dem.', '',
          'Grunntallene kommer fra den lokale USen-versjonen. Verktøyet teller ID-er i oversettelsen per ressursgruppe. Det finnes ingen separat attest for korrektur eller spilltest per tekst. En pålitelig prosent for ferdig oversettelse kan derfor ikke beregnes.']
status = '\n'.join(lines) + '\n'
if '--status' in sys.argv:
    (ROOT/'docs/STATUS.md').write_text(status, encoding='utf8')
if (ROOT/'docs/STATUS.md').read_text(encoding='utf8') != status:
    sys.exit('Kjør med --status for å oppdatere statistikken.')
if '--pakke' in sys.argv:
    out = ROOT / 'dist'
    out.mkdir(exist_ok=True)
    dest = out / f'{GAME.upper()}-Norsk-v{VERSION}.zip'
    names = ['LESMEG.txt','RIGHTS.md','patcher/norsk.py','patcher/formatarkiv.py','patcher/kontroll.json']
    names += ['translations/nb-NO/'+key for key in sorted(texts)]
    with ZipFile(dest,'x') as z:
        for name in names:
            f = ROOT / name
            if f.is_symlink() or ROOT not in f.resolve().parents:
                sys.exit('Ugyldig filbane')
            z.writestr(ZipInfo(name), f.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(dest) as z:
        assert z.testzip() is None and z.namelist() == names
        for name in names:
            assert z.read(name) == (ROOT/name).read_bytes()
    with (out/'SHA256SUMS.txt').open('x') as f:
        print(digest(dest.read_bytes()), ' ', dest.name, sep='', file=f)
    print(dest.name)
