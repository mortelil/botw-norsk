# Bygging og kontroll

Kjør fra prosjektroten med Python 3.10 eller nyere. Bruk UTF-8. Begge kontrollene under kan kjøres uten spillfiler.

```sh
python3 patcher/norsk.py
python3 tools/utgave.py
```

Den første kontrollerer blant annet unike nøkler, UTF-8, markørrekkefølge og et SHA-256-avtrykk av alle filnavn, ID-er og antall markører. Den andre sammenligner [statistikken](STATUS.md) med kildene. Retting av tekst krever ingen endring i skjemaet. Ved ny spillversjon må vedlikeholderen gjennomgå ID-er, koder og filkontroller på nytt.

## Lokal referanse og spilltest

```sh
python3 patcher/norsk.py "/sti/til/romfs" --referanse
python3 patcher/norsk.py "/sti/til/romfs"
```

Første kommando er valgfri. Den lager lesbare originaltekster i `lokalt/en` med samme ressurser og ID-er. Andre kommando henter kontrollkodene fra spillet, erstatter de valgte oppføringene, pakker og leser resultatet tilbake. Se [installasjon](INSTALLASJON.md) for test i spillet. Bruk en ny mappe for hvert bygg. Del aldri innholdet i `lokalt`.

## Utgivelse

Oppdater versjon i verktøyet, dokumentasjonen og endringsloggen. Kjør `python3 tools/utgave.py --status`, les gjennom endringene og kjør `python3 tools/utgave.py --pakke` i en ren kopi. ZIP og SHA256SUMS.txt skrives i `dist`. Bare filene i pakkelista tas med. Kontroller med `sha256sum -c SHA256SUMS.txt` i den mappa, pakk ut og prøvebygg på nytt. Opprett utgivelsen manuelt fra den testede commit-en.

Bare kontroll uten spillfiler egner seg for offentlig CI. Hold lokal referanse, generert mod og alle originalressurser utenfor automatiserte opplastinger.
