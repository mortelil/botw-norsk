# 🇳🇴 The Legend of Zelda: Breath of the Wild – Norsk oversettelse

**[Last ned siste utgave](https://github.com/mortelil/botw-norsk/releases/latest)** · [Installasjon](docs/INSTALLASJON.md) · [Meld en feil](https://github.com/mortelil/botw-norsk/issues/new/choose)

**v0.1.0 · Bokmål · Testutgave**

Spill med norsk dialog, oppdragslogg, menyer, kartnavn, tips og gjenstandsbeskrivelser. Runer, gudebeist og forkjempernes krefter følger den norske ordlista. Tale og kjøremiljøets egne innstillinger er uendret.

## Hvor langt har vi kommet?

26 939 av 31 117 tekstfelt er endret (86,57 %). 4 178 bruker originalen. Språkvasken har omfattet 21 266 dialogfelt, inkludert svar og utrop. Det kan fortsatt finnes feil og engelske uttrykk. [Se tall per kategori og hvordan de er beregnet](docs/STATUS.md).

Bygg kontrollert med Breath of the Wild 1.9.0 for Nintendo Switch og filene fra Savage Wind 0.7.1-beta.1 nightly i et Linux-miljø på SteamOS. Selve spillet er ikke prøvekjørt med denne utgaven. Wii U, Cemu og direkte installasjon på Switch er ikke støttet her. Arkivet inneholder EX-tekster. Ingen DLC følger med, og tilleggene er ikke testet separat.

## Kom i gang

Du trenger din egen spillkopi, Python 3.10 eller nyere. Nedlastingen inneholder norsk tekst og en lokal patcher. **Ikke pakk ZIP-fila direkte ut i mods.**

Pakk ut `BOTW-Norsk-v0.1.0.zip`. Åpne en terminal i mappa med `patcher`. Kjør `python3 patcher/norsk.py "/sti/til/romfs"` med din egen sti. Kopier deretter `lokalt/Norsk` til modsmappa, aktiver Norsk og velg amerikansk engelsk (USen). Start spillet på nytt.

Sjekk særlig linjeskift, knappeikoner og navn som spillet setter sammen. [Se feilsøking](docs/FEILSOKING.md) hvis du får engelsk tekst.

## Bli med

Du kan [foreslå en rettelse](CONTRIBUTING.md) i nettleseren. Se [språkstandard](TRANSLATION_GUIDE.md), [ordliste](docs/ORDLISTE.md), [terminologirapport](docs/TERMINOLOGI.md), [bygging](docs/BYGGING.md) og [endringslogg](CHANGELOG.md).

Prosjekt ved mortelil. Oversettelsen er utarbeidet med maskinoversettelse og KI-assistert språkvask. Takk til alle som tester og foreslår bedre formuleringer.

Uoffisielt fanprosjekt uten tilknytning til Nintendo. [Rettigheter og avhengigheter](RIGHTS.md).

Også på bokmål · [The Legend of Zelda: Tears of the Kingdom](https://github.com/mortelil/totk-norsk)
