GAME='botw'
FILES={'Pack/Bootup_USen.pack': '175a5014193b9c8fb14c1f82ec242b757fbbb9cad6484470aca00b6e6257e6d2'}
from formatarkiv import (Path, json, re, unique, split, encode, local_code, sarc,
                          message, repack, read)
import argparse
import hashlib
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NB = ROOT / 'translations/nb-NO'
TARGET = next(iter(FILES))


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding='utf8'), object_pairs_hook=unique)


def validate():
    texts, schema = {}, {}
    for p in sorted(NB.rglob('*.json')):
        name = p.relative_to(NB).as_posix()
        entries = load(p)
        schema[name] = {}
        for key, text in entries.items():
            if not isinstance(text, str) or not text.strip() or '\ufffd' in text:
                raise ValueError(f'{name} / {key}: ugyldig tekst')
            count = text.count('⟦')
            try:
                encode(text, [b''] * count)
            except ValueError as exc:
                raise ValueError(f'{name} / {key}: {exc}') from exc
            schema[name][key] = count
        texts[name] = entries
    info = load(ROOT / 'patcher/kontroll.json')
    if digest(json.dumps(schema, sort_keys=True).encode()) != info['skjema']:
        raise ValueError('Filnavn, tekst-ID eller antall markører er endret.')
    print('Kontroll OK.', sum(map(len, texts.values())), 'norske oppføringer.')
    return texts, info['total']


def inputs(folder):
    result = {}
    if GAME == 'totk' and (folder / 'index.json').is_file():
        with (folder / 'romfs.bin').open('rb') as stream:
            for entry in load(folder / 'index.json')['files']:
                name = entry['path']
                if name in FILES:
                    if not 0 < entry['size'] < 8000000:
                        raise ValueError('Ugyldig størrelse i indeks')
                    stream.seek(entry['offset'])
                    result[name] = stream.read(entry['size'])
    else:
        result = {name: (folder / name).read_bytes() for name in FILES}
    for name, expected in FILES.items():
        if digest(result.get(name, b'')) != expected:
            raise ValueError(f'{name}: feil spillversjon eller endret originalfil.')
    return result


def run(folder, export):
    texts, _ = validate()
    original = inputs(folder)
    outer = original[TARGET]
    with tempfile.TemporaryDirectory() as tmp:
        if GAME == 'totk':
            from formatarkiv import zs
            dic = Path(tmp) / 'zs.zsdic'
            dic.write_bytes(dict(sarc(zs(original['Pack/ZsDic.pack.zs'], '-d')))['zs.zsdic'])
            args = ['-D', str(dic)]
            archive = zs(outer, '-d', *args)
        else:
            from formatarkiv import unzip, compress
            key, packed = next(sarc(outer))
            archive = unzip(packed)
        resources = {}
        dest = ROOT / 'lokalt' / ('en' if export else 'Norsk')
        if dest.exists():
            raise ValueError(f'Flytt den eksisterende mappen først: {dest}')
        for name, raw in sarc(archive):
            rel = Path(name).with_suffix('.json')
            nb = texts.pop(rel.as_posix(), {})
            values = read(raw)
            if not nb.keys() <= values.keys():
                raise ValueError(f'Ukjent tekst-ID i {name}')
            if export:
                path = dest / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                en = {k: split(v)[0] for k, v in values.items()}
                path.write_text(json.dumps(en, ensure_ascii=False, indent=2), encoding='utf8')
                continue
            for k, t in nb.items():
                values[k] = encode(t, [local_code(c) for c in split(values[k])[1]])
            resources[name] = message(raw, values.values()) if nb else raw
            if read(resources[name]) != values:
                raise ValueError(f'Gjenlesing feilet i {name}')
        if texts:
            raise ValueError('Ukjente tekstfiler i oversettelsen.')
        if not export:
            data = repack(archive, resources)
            if GAME == 'totk':
                result = zs(data, '-12', '--no-check', f'--stream-size={len(data)}', *args)
                check = zs(result, '-d', *args)
            else:
                result = repack(outer, {key: compress(data)})
                check = unzip(dict(sarc(result))[key])
            if data != check or dict(sarc(check)) != resources:
                raise ValueError('Arkivkontroll feilet.')
            path = dest / 'romfs' / TARGET
            path.parent.mkdir(parents=True)
            with path.open('xb') as out:
                out.write(result)
        print('Ferdig:', dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Norske spilltekster – ' + GAME.upper())
    parser.add_argument('romfs', type=Path, nargs='?')
    parser.add_argument('--referanse', action='store_true')
    opt = parser.parse_args()
    try:
        if not __debug__:
            raise ValueError('Bruk Python uten -O.')
        if opt.romfs is None:
            validate()
        else:
            run(opt.romfs, opt.referanse)
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
