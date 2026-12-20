# Bygging og kontroll

Spilleren installerer ferdige ZIP-er. Denne veiledningen er for vedlikeholderen, med Python 3.10 eller nyere.

## Kontroller uten spillfiler

```sh
python3 patcher/norsk.py
python3 tools/utgave.py
python3 -m unittest discover -s tests -v
```

De to første kontrollene gjelder felles oversettelser og deres opprinnelige USen-statistikk. `patcher/norsk.py` er fortsatt den eldre USen-patcheren. `tools/utgave.py --pakke` henviser nå til EUen-byggeverktøyet, slik at gamle patcherpakker ikke får nye installasjonsinstruksjoner ved en feil. Bruk verktøyet under for ferdige EUen-installasjonspakker.

## Bygg begge ferdige EUen-pakker

```sh
python3 tools/bygg_euen.py \
  --switch-pack "/sti/til/switch/Pack/Bootup_EUen.pack" \
  --wiiu-pack "/sti/til/wiiu/Bootup_EUen.pack"
```

Resultatet legges i `dist/v0.2.0/`: to ZIP-er, `SHA256SUMS.txt` og en kontrollrapport per plattform. Utmappen må ikke finnes fra før. Velg en ny mappe med `--output` ved ny bygging. Originalfilene leses, men endres ikke. En mislykket bygging etterlater ikke en halvferdig utgivelsesmappe.

Bare de to gjennomgåtte originalfilene godtas, med SHA-256-avtrykk i `SOURCES` i byggeprogrammet. Switch-fila er fra 1.9.0. Wii U-fila kommer fra oppdateringsmappen som ble levert for brukerens Cemu-spill med versjon **208 / 1.5.0**. Den tidligere løse Wii U-fila godtas ikke.

Bygget kontrollerer:

- SARC/MSBT-byteorden, UTF-16 og gjenlesing av alle originaltekster.
- Tekst-ID-er, ordnet markørsekvens og byteidentiske kontrollkoder fra målarkivet.
- At uoversatte tekster og andre MSBT-seksjoner bevares.
- At alle 26 939 Switch-oppføringer eller 26 695 Wii U-oppføringer brukes. De 244 kildetekstene uten Wii U-motstykke listes i rapporten; eksakt originalavtrykk og oversettelsesskjema låser ID-settet.
- SARC/Yaz0-gjenlesing og at meldingsarkivet ikke vokser, slik at bygg ikke øker det eksisterende arkivets størrelsesbehov uten gjennomgang av ressurstabellen.
- ZIP-innhold, CRC og byteidentisk gjenlesing, samt sjekksummer.

Switch UK og US har identiske kontrollkoder i de gjennomgåtte originalene. Wii U-oppdateringen har samme antall og typer kontrollkoder for alle felles oversatte ID-er. Parametre kan være plattformavhengige: bygget henter alltid kontrollkodene fra sin egen originalfil. Ingen særskilte teksttilpasninger trengs for de to støttede filene.

Kontrollrapportene oppgir hvilke oversettelses-ID-er som ikke finnes i Wii U-kilden. Ikke kall dette manglende oversettelse i den konkrete originalfila: en del av tekstene tilhører andre versjoner eller plattformer.

## Før utgivelse

Prøvekjør begge pakker i riktig spillutgave og språk. Sjekk dialogvalg, prisvariabler, menyer, knappeikoner, filmtekster, æ/ø/å og lange tekster. For Wii U testes med oppdatering 1.5.0 (v208), og eventuell DLC må testes separat. Ikke merk utgaven som spilltestet før dette er gjort.

Hold lokale spillfiler og kontrollreferanser utenfor Git. ZIP-er i `dist` er eksplisitte utgivelsesartefakter og skal ikke automatisk lastes opp av tester eller CI.
