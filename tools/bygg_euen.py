"""Build ready-to-install EU English mods from explicitly supported local files."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'patcher'))
from norsk import ROOT, validate
from euformat import Format
from formatarkiv import unzip, compress

VERSION = '0.2.0'
SOURCES = {
    'Switch': ('little', '26be360ba74d240793ca3370bbd886d3ed89543a656f578da484276ad7054e39', 26939, 0),
    'WiiU-Cemu': ('big', 'fc8aa19253edd294adc18aa8da3396dc027b048b72cb519c625e91fb0f611f1d', 26695, 244),
}
KEY = 'Message/Msg_EUen.product.ssarc'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build(platform, source, texts):
    order, expected, expected_count, expected_missing = SOURCES[platform]
    original = source.read_bytes()
    if sha(original) != expected:
        raise ValueError(f'{platform}: ukjent originalfil; må gjennomgås før bygging')
    fmt = Format(order)
    outer = fmt.sarc(original)
    if list(outer) != [KEY]:
        raise ValueError('Uventet innhold i Bootup_EUen.pack')
    archive = unzip(outer[KEY])
    resources = fmt.sarc(archive)
    patched = {}
    found, missing = set(), []
    count = unchanged = 0
    for name, raw in resources.items():
        json_name = Path(name).with_suffix('.json').as_posix()
        values = fmt.read(raw)
        result = dict(values)
        nb = texts.get(json_name, {})
        for key, value in values.items():
            text, codes = fmt.split(value)
            if fmt.encode(text, codes) != value:
                raise ValueError(f'Originaltekst kunne ikke gjenleses: {name}/{key}')
            if key not in nb:
                unchanged += 1
                continue
            found.add((json_name, key))
            target = nb[key]
            result[key] = fmt.encode(target, codes)
            check_text, check_codes = fmt.split(result[key])
            if check_text != target or check_codes != codes:
                raise ValueError(f'Tekst/kontrollkoder endret: {name}/{key}')
            count += 1
        patched[name] = fmt.message(raw, result.values()) if result != values else raw
        if fmt.read(patched[name]) != result:
            raise ValueError(f'MSBT-gjenlesing feilet: {name}')
        before = [(tag, payload) for tag, _, payload in fmt.sections(raw) if tag != b'TXT2']
        after = [(tag, payload) for tag, _, payload in fmt.sections(patched[name]) if tag != b'TXT2']
        if before != after:
            raise ValueError(f'Andre MSBT-seksjoner endret: {name}')
    for name, entries in texts.items():
        missing.extend(f'{name}/{key}' for key in entries if (name, key) not in found)
    if count != expected_count or len(missing) != expected_missing:
        raise ValueError('Uventet oversettelsesdekning')
    packed_archive = fmt.repack(archive, patched)
    # Avoid increasing the message archive allocation requirement. If this changes,
    # the platform's original RSTB must be reviewed before a package can be built.
    if len(packed_archive) > len(archive):
        raise ValueError(f'{platform}: meldingsarkivet vokste; RSTB må kontrolleres')
    packed = fmt.repack(original, {KEY: compress(packed_archive)})
    reread = unzip(fmt.sarc(packed)[KEY])
    if reread != packed_archive or fmt.sarc(reread) != patched:
        raise ValueError('SARC/Yaz0-gjenlesing feilet')
    report = {
        'platform': platform, 'language_slot': 'EUen',
        'source_sha256': sha(original), 'output_sha256': sha(packed),
        'translated': count, 'unchanged': unchanged,
        'platform_overrides': 0,
        'absent_translation_entries': len(missing),
        'absent_entries': sorted(missing),
        'message_archive_before': len(archive), 'message_archive_after': len(packed_archive),
        'pack_before': len(original), 'pack_after': len(packed),
        'game_tested': False,
        'game_version': '1.9.0' if platform == 'Switch' else '1.5.0 (v208), oppgitt for levert oppdateringsfil',
    }
    return packed, report


def readme(platform):
    common = ('BOTW på norsk bokmål – v' + VERSION + '\n\n'
              'Erstatter English (UK) / EUen. Ingen Python nødvendig for installasjon.\n'
              'Slå av/fjern den gamle USen-modden og andre tekstmodder før bruk.\n'
              'Arkiv og tekster er kontrollert maskinelt. Ikke prøvekjørt i spillet.\n\n')
    if platform == 'Switch':
        return common + (
            'SWITCH / YUZU / SAVAGE WIND – bygget fra Switch 1.9.0\n'
            '26 939 norske tekstoppføringer.\n\n'
            'Yuzu: Høyreklikk BOTW og velg Open Mod Data Location. Pakk ut ZIP-en\n'
            'der. Resultatet skal være Norsk/romfs/Pack/Bootup_EUen.pack.\n'
            'Savage Wind: Pakk ut i spillets mods-mappe og aktiver Norsk.\n'
            'Velg English (UK), og om nødvendig Europe som region. Start på nytt.\n\n'
            'Fysisk Switch med Atmosphere: Kopier innholdet i Norsk/romfs til\n'
            'atmosphere/contents/01007EF00011E000/romfs på SD-kortet.\n'
            'Velg engelsk og europeisk region. Denne installasjonsmåten er ikke testet.\n\n'
            'Fjern Norsk-mappen for å avinstallere i emulatoren. På konsoll fjernes\n'
            'kun moddens Bootup_EUen.pack, ikke andre modfiler.\n')
    return common + (
        'WII U / CEMU – EU-utgave, 1.5.0 (v208)\n'
        '26 695 norske tekstoppføringer, bygget fra levert oppdateringsfil.\n'
        'Alle oversatte ID-er og kontrollmarkører i denne fila er kontrollert.\n'
        'Pakken inneholder også DLC-tekster, men ingen DLC eller spilloppdatering.\n'
        'Spillet og DLC er ikke prøvekjørt med modden.\n\n'
        'Cemu: Pakk ut i graphicPacks (ikke downloadedGraphicPacks).\n'
        'Du skal få Norsk/rules.txt og Norsk/content/Pack/Bootup_EUen.pack.\n'
        'Åpne Options > Graphic packs og aktiver Norsk under BOTW > Mods.\n'
        'Bruk europeisk spillutgave og engelsk konsollspråk (EUen). Start på nytt.\n\n'
        'Fysisk Wii U med SDCafiine: Kopier content-mappen fra Norsk til\n'
        'wiiu/sdcafiine/00050000101C9500/Norsk/ på SD-kortet, og velg modden\n'
        'i SDCafiine. Denne installasjonsmåten er ikke testet.\n\n'
        'Fjern Norsk-mappen eller slå av grafikkpakken for å avinstallere.\n')


def package(platform, data, dest):
    path = 'Norsk/romfs/Pack/Bootup_EUen.pack' if platform == 'Switch' else 'Norsk/content/Pack/Bootup_EUen.pack'
    files = {path: data, 'LESMEG.txt': readme(platform).encode('utf8'), 'RIGHTS.md': (ROOT / 'RIGHTS.md').read_bytes()}
    if platform == 'WiiU-Cemu':
        files['Norsk/rules.txt'] = (
            '[Definition]\ntitleIds = 00050000101C9500\nname = Norsk (EUen)\n'
            'path = "The Legend of Zelda: Breath of the Wild/Mods/Norsk"\n'
            'description = Norsk bokmal over EU English. Wii U 1.5.0 (v208). Ikke spilltestet.\nversion = 6\n'
        ).encode('utf8')
    with ZipFile(dest, 'x') as archive:
        for name, raw in sorted(files.items()):
            info = ZipInfo(name, date_time=(2026, 12, 20, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info, raw, compress_type=ZIP_DEFLATED)
    with ZipFile(dest) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != set(files):
            raise ValueError('ZIP-kontroll feilet')
        for name, raw in files.items():
            if archive.read(name) != raw:
                raise ValueError('ZIP-gjenlesing feilet')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--switch-pack', required=True, type=Path)
    parser.add_argument('--wiiu-pack', required=True, type=Path)
    parser.add_argument('--output', type=Path, default=ROOT / 'dist' / f'v{VERSION}')
    args = parser.parse_args()
    if args.output.exists():
        raise ValueError('Utmappe finnes allerede; velg en ny mappe')
    texts, _ = validate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
        stage = Path(tmp) / 'release'
        stage.mkdir()
        sums = []
        for platform, source in [('Switch', args.switch_pack), ('WiiU-Cemu', args.wiiu_pack)]:
            data, report = build(platform, source, texts)
            name = f'BOTW-Norsk-{platform}-EUen-v{VERSION}.zip'
            package(platform, data, stage / name)
            sums.append(f'{sha((stage / name).read_bytes())}  {name}')
            (stage / f'kontroll-{platform}.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
            print(platform, ':', report['translated'], 'norske oppføringer;', report['platform_overrides'], 'tilpasninger;', report['message_archive_before'], '->', report['message_archive_after'], 'byte', flush=True)
        (stage / 'SHA256SUMS.txt').write_text('\n'.join(sums) + '\n', encoding='utf8')
        stage.rename(args.output)
    print('Ferdig:', args.output)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
