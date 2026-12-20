# Foreslå en rettelse

**Bare melde fra?** [Åpne en sak](https://github.com/mortelil/botw-norsk/issues/new/choose) og velg språkfeil. Skriv hvor du var, hvem som snakket, hva som sto der på norsk, og hva du ville sagt i stedet. Forklar gjerne ordspill eller situasjonen. Du trenger ingen tekst-ID for å bidra.

## Rett i nettleseren

1. Søk etter noen særpregede norske ord i prosjektet. Se i [translations/nb-NO](translations/nb-NO), særlig `EventFlowMsg` for samtaler, `QuestMsg` for oppdrag og `LayoutMsg` for menyer. Prøv et kortere utdrag hvis et linjeskift deler setningen.
2. Åpne JSON-fila og finn nøkkelen til venstre for teksten. Det er tekst-ID-en. Sjekk om samme formulering brukes flere steder.
3. Velg **Fork** og deretter **Create fork** for å få en egen kopi. Åpne fila der og trykk på blyanten. Endre bare ordene mellom anførselstegnene på høyre side. Behold komma, nøkkel, markører, spesialtegn og linjeskift. Ikke formater om hele fila.
4. Velg **Commit changes** og gi endringen en kort tittel. Velg **Contribute → Open pull request** mot `mortelil/botw-norsk`, gren `main`. Forklar hva du endret og hvordan du har sjekket det.
5. Følg [språkstandarden](TRANSLATION_GUIDE.md). For et nytt navn, foreslå først endringen i en sak med eksempler på hvor ordet brukes.

[Lokale kontroller og bygg](docs/BYGGING.md) er nyttige ved større endringer. Oppgi om teksten er testet i spillet. Del bare eget arbeid som prosjektet får bruke i utgivelsene. Hold originaltekst, spillfiler og ferdigbygde modder utenfor både saker og endringsforslag. Se [rettigheter](RIGHTS.md).
