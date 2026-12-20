# Installasjon · Breath of the Wild v0.1.0

Bygg kontrollert med Breath of the Wild 1.9.0 for Nintendo Switch og filene fra Savage Wind 0.7.1-beta.1 nightly i et Linux-miljø på SteamOS. Selve spillet er ikke prøvekjørt med denne utgaven. Wii U, Cemu og direkte installasjon på Switch er ikke støttet her. Arkivet inneholder EX-tekster. Ingen DLC følger med, og tilleggene er ikke testet separat.

## Før du begynner

Bruk din egen lovlig anskaffede spillkopi. Du trenger Python 3.10 eller nyere. Sjekk i terminalen med `python3 --version`. På SteamOS kan du bruke skrivebordsmodus og en terminal i et Linux-miljø som har tilgang til spillmappa. Bygget er testet i Distrobox på SteamOS. Windows og selve Steam Deck-maskinvaren er ikke verifisert.

## Lag modden

1. Lukk spillet. Last ned `BOTW-Norsk-v0.1.0.zip` og `SHA256SUMS.txt` fra https://github.com/mortelil/botw-norsk/releases/latest. Velg den navngitte ZIP-fila under utgivelsen.
2. Åpne en terminal i nedlastingsmappa og kjør `sha256sum -c SHA256SUMS.txt`. Fortsett bare ved godkjent kontroll.
3. Pakk ut ZIP-fila i en ny, skrivbar mappe. Åpne mappa med `LESMEG.txt` i terminalen.
4. Finn spillets `romfs`-mappe. Mappa må inneholde den uendrede fila `Pack/Bootup_USen.pack`.
5. Bytt ut eksempelstien i kommandoen under med stien til denne mappa. Behold anførselstegnene.

```sh
python3 patcher/norsk.py "/sti/til/romfs"
```

6. Vent til terminalen viser «Ferdig». Originalene blir bare lest. Kopier hele mappa `Norsk` fra `lokalt` til kjøremiljøets mods-mappe. Ved standardoppsettet som ble undersøkt, ligger `mods` ved siden av Savage Wind-AppImage-fila.
7. Sjekk at du nå har `mods/Norsk/romfs/Pack/Bootup_USen.pack`. Unngå dobbelt mappenavn. Aktiver Norsk i modmenyen, velg amerikansk engelsk og start på nytt.
8. Åpne utstyrsmenyen og les en gjenstandsbeskrivelse. Se etter norsk tekst og riktige bokstaver. Ved problemer, slå av andre tekstmodder og prøv igjen.

## Oppdater eller fjern

Bygg hver ny versjon i en ny mappe med de uendrede originalene. Flytt gammel `Norsk` ut av mods-mappa mens spillet er lukket og kopier inn den nye. Behold den gamle til du har prøvd den nye. Slå av modden eller flytt den ut og start på nytt for å gå tilbake. La spillfiler og lagrede spill ligge urørt.

[Hjelp og konflikter](https://github.com/mortelil/botw-norsk/blob/main/docs/FEILSOKING.md)
