# Uitleg voor wie aan deze site verder werkt

## Werkwijze
- Praat Nederlands met Mathias, kort en eenvoudig.
- Maak eerst een voorbeeld: `python3 maak-voorbeeld.py` geeft `voorbeeld.html`. Toon dat aan Mathias.
- `main` is de online site. Zet er alleen iets op na een duidelijke ja van Mathias, ook bij kleine wijzigingen. Werk dat nog niet goedgekeurd is, komt op een aparte branch.
- Deze repository is openbaar. Zet er geen persoonlijke gegevens, wachtwoorden of sleutels in.
- Verzin geen feiten, namen of contactgegevens. Vraag het aan Mathias.
- Dit project staat los van andere websites. Neem daar niets uit over en verander er niets aan.

## Keuzes
- Een HTML-bestand zonder framework: snel, gratis en makkelijk aan te passen. Alle pagina's zitten erin en wisselen via het menu. Lettertypes staan in de repository.
- Letters: naam en instrumentnamen in Syne, tekst in Figtree, menu in Raleway met hoofdletters, alle paginatitels in Italiana met hoofdletters, overal hetzelfde (gsm, tablet en computer).
- Home: brede foto met naam, instrumenten en stijlen. Onderaan elke pagina alleen het e-mailadres en ronde knopjes voor sociale media.
- Op computer en tablet staat het menu in het midden. Op gsm is het een ronde knop en staat de paginatitel in de balk.
- Instrumenten: elk instrument staat altijd volledig in beeld, ook onderaan. Kiezen kan met swipen, slepen, knoppen en pijltjestoetsen. Rustige blauwe achtergrond zoals bij Contact, zonder lichtbollen, en een zachte beweging.
- Stijlen: jazz, klassiek, blues en bigband.
- De biotekst is goedgekeurd. Verander er niets aan zonder vraag van Mathias. Schrijf "Mathias", niet "hij" of "zij".
- Het formulier opent het mailprogramma van de bezoeker. Er is geen server en er wordt niets bewaard.
- Het i-knopje op Instrumenten toont wie de instrumentfoto's maakte. De makers van de instrumentfoto's blijven staan zolang die beelden gebruikt worden.
- Op de pagina Foto's komen alleen eigen foto's, geen foto's van instrumenten.

## Online
- https://mathiasadant.be, via Netlify (gratis), gekoppeld aan `main`. Instellingen staan in `netlify.toml`. GitHub Pages wordt niet gebruikt: dat bleef hangen.
- De naam staat bij OVH, met de DNS daar: `@` A `75.2.60.5` en `www` CNAME `mathiasadant.netlify.app`.
- Gratis heeft Netlify een maandlimiet, en elke keer online zetten telt mee. Bundel daarom wijzigingen.
- Kijk na elke wijziging op het echte adres of alles werkt.
- De regel `google-site-verification` in `docs/index.html` bewijst aan Google dat de site van Mathias is. Laat ze staan. Verder niets voor Google doen zonder vraag van Mathias.

## Nog aan te vullen
- Home, Bio en Contact: eigen foto's van Mathias (`mathias-home`, `mathias-bio`, `mathias-contact`), gekozen uit een reeks van 20. Geen jaartal eronder. Bij de homefoto is de blauwe zweem uit de huid gehaald, op vraag van Mathias (zelfde foto als op het visitekaartje).
- Icoontje in het tabblad: het gezicht met sax uit de contactfoto, foto 20 (`icoon-rond.png`), en op het beginscherm van een gsm `icoon-telefoon.png`. Zo dichtbij omdat het maar 16 tot 32 px groot getoond wordt.
- Foto's: drie eigen foto's, met "2027", "2027" en "2025" eronder. Vaste keuze van Mathias: nieuwere foto's komen altijd bovenaan. Elk jaar staat op een eigen rij. Foto's staan even groot als de staande foto's op de fotopagina van Spencer Rubin (computer 289 px hoog, gsm 72% van de breedte), op vraag van Mathias. Nieuwe foto's komen erbij in `docs/index.html`, verkleind en zonder verborgen gegevens zoals de locatie.
- Video en Audio: daar staat "Hier staat nog niks." De vakken liggen klaar in `later/video-en-fotos.html`, met uitleg.
