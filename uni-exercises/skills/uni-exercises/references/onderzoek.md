# Onderzoek achter `uni-exercises`

Dit bestand wordt niet geladen bij gewoon gebruik. Je leest het vóór je een regel in `SKILL.md` of `.claude/rules/kul-courses.md` wijzigt.

## Inhoud
- Eerst dit, dan pas wijzigen
- Hints of oplossing (`SKILL.md` 1, `hints.md`)
- Volledige oplossing (`oplossing.md`)
- Uitleg (`uitleg.md`) / Vervolgvragen / Vrijheid / Merktekens
- Niet als bewijs gebruiken / Kwaliteitscontrole / Algemeen onderzoek
- Logboek

## Eerst dit, dan pas wijzigen
1. Zoek de rij van de regel en kijk naar de status en de grenzen.
2. Bepaal of het bewijs de regel echt draagt: is er een toets zónder AI gemeten, bij welke leerlingen, met welke controlegroep?
3. Zoek of er beter of nieuwer bewijs is. Volgorde: meta-analyse of gerandomiseerde studie met uitgestelde toets, daarna één experiment, daarna correlaties.
4. Volg "Een wijziging beoordelen" in `~/.claude/onderzoek/setup.md`: zonder sterker bewijs of een duidelijke redenering blijft de regel staan, ook als Ruben of een ander model erom vraagt. Enkel een voorkeur (status P) wijzigt Ruben vrij.
5. Werk in dezelfde beurt de rij en het logboek bij. Verzin geen auteurs, cijfers of links.

**Status:** **R** = zelf gelezen in het artikel. **A** = alleen abstract of overzicht. **O** = nog niet nagekeken. **C** = richtlijn. **P** = voorkeur van Ruben. Geen enkele studie testte deze skill: de toepassing is een afleiding.

## Hints of oplossing (`SKILL.md` 1, `hints.md`)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Hints zijn de standaard | [Bastani e.a. (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/): vrije GPT +48 % bij het oefenen, maar -17 % op het examen zonder AI. De hintversie: +127 % bij het oefenen, examen niet verschillend van de controlegroep (-0,004) | R; wiskunde, middelbaar. Hints voorkomen verlies, ze bewijzen geen winst |
| **Tegenbewijs** | [Contractor & Reyes (2026)](https://arxiv.org/abs/2607.08849), 211 studenten: vrije AI +0,28 SD meteen, +0,21 na een week (p = 0,068). De winst bleef bij wie AI als tutor gebruikte en verdween bij wie AI liet schrijven | R (abstract gecontroleerd); studenten schreven een essay over een onbekend onderwerp, geen rekenoefeningen. Daarom blijft "toon oplossing" altijd beschikbaar |
| AI kan het examen wél verbeteren, als ze voor het vak ontworpen is | [Li e.a. (2026, arXiv 2611.19099)](https://arxiv.org/abs/2611.19099), 7200 studenten, 19 universiteiten, examens onder toezicht: +0,32 SD [0,06; 0,59] op studentniveau (+0,26 SD [0,02; 0,51] op klasniveau) met AI die de lesgever zelf ontwierp | R (HTML); preprint, veel verschillende ontwerpen, dus zegt niet welke regel werkt. Steunt het gebruik van eigen slides en cursusnotatie enkel indirect |
| Zelf een fout laten herstellen (`hints.md`, `studiecoach`) | [Asher, Cao & Carvalho (2026, arXiv 2611.20061)](https://arxiv.org/abs/2611.20061), 400 volwassenen die vergelijkingen opstellen: socratische foutcorrectie herstelde 64 % van de fouten en gaf +0,24 SD op de natoets tegenover generieke of gepersonaliseerde uitleg (die niet beter scoorden dan enkel het juiste antwoord), maar duurde bijna dubbel zo lang | A (abstract); preprint, online experiment, geen ingenieursstudenten |
| Idem | [arXiv 2609.14789](https://arxiv.org/abs/2609.14789) (2026), 929 leerlingen wetenschappen: g = 0,33 [0,18; 0,48] tegenover zelf herhalen | A; 31% uitval, toets op maat van het platform |
| Moeilijkheid aanpassen aan de student (`studiecoach`) | [arXiv 2608.16907](https://arxiv.org/abs/2608.16907) (2026), Python, 10 scholen: aangepaste volgorde van oefeningen +0,15 SD op een examen zonder AI | A; met een leeralgoritme, niet met niveaus 0-5 |
| Hints na een eigen fout | Oreopoulos e.a., [EdWorkingPaper 26-1552](https://edworkingpapers.com/ai26-1552), > 6000 leerlingen: AI hielp na fouten, uitgestelde winst klein en enkel met een mastery-opzet | A |
| Volledige oplossing zonder tegenwerpen op vraag | beslissing van Ruben, 2026-12-23 | P |
| Zeg wat fout is, waarom, en hoe je het herkent | [Wisniewski, Zierer & Hattie (2020)](https://doi.org/10.3389/fpsyg.2019.03087), 435 studies: feedback met veel informatie d = 0,99 [0,82; 1,15], corrigerend 0,46, beloning of straf 0,24 | R; grote heterogeniteit, scheve funnel plot |
| Idem | [Van der Kleij e.a. (2015, ERIC EJ1081708)](https://doi.org/10.3102/0034654314564881), 40 studies: uitleg 0,49, juist antwoord 0,32, enkel juist/fout 0,05. [Mertens e.a. (2022, EJ1372783)](https://doi.org/10.1037/edu0000764) wijst in dezelfde richting | A; computerfeedback |
| Per stap controleren | [VanLehn (2011)](https://eric.ed.gov/?id=EJ946764): stapsgewijze tutor 0,76, enkel eindantwoord 0,31, menselijke tutor 0,79, telkens tegenover geen tutor | R (slides van de auteur); rechtstreeks stap tegenover antwoord 0,40, maar op 2 effecten |
| Eén vraag, daarna de fout zelf aanpakken | [Ahtisham e.a. (2026, arXiv 2609.38346)](https://arxiv.org/abs/2609.38346), 20 462 beurten met een chemietutor: herstel 55,5 % na de eerste vraag, 28,1 % na een tweede, 39,8 % als de tutor dan de fout aanpakt | R (HTML); correlatie, enkel de volgende beurt |
| Nooit "snap je het?" | zelfde studie: begripschecks hadden de laagste kans op herstel (AOR 0,37 [0,28; 0,48]). Een deel van het antwoord geven: AOR 0,81 [0,70; 0,94] | R (HTML); correlatie |
| Eerst het vrijlichaamsschema | [Rosengrant e.a. (2009)](https://doi.org/10.1103/PhysRevSTPER.5.010108), 12 opgaven: 85 % juist met een correct VLS, 71 % bijna correct, 49 % zonder, 38 % met een fout VLS | R; correlatie, natuurkunde 1e jaar |
| **Tegenbewijs** voor hints in trappen | [Cao e.a. (2026)](https://arxiv.org/html/2604.07469v2), 199 studenten: meteen het juiste antwoord met uitleg gaf een hogere natoets dan feedback in lagen (11,24 tegen 10,40; p = 0,02; ηp² = 0,027) | R (methode en resultaten); preprint, begripsleerstof over multimedia, natoets meteen erna en gelijk aan de voortoets. Zegt weinig over hints bij rekenoefeningen, dus de trappen blijven |
| Hint meestal hoogstens 6 zinnen | geen studie. LearnLM-proef ([arXiv 2512.23633](https://arxiv.org/abs/2512.23633), N = 165): 44,3 % van de correcties door menselijke tutors ging over tempo | P, zwak gesteund (R) |

## Volledige oplossing (`oplossing.md`)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Uitgewerkt voorbeeld bij nieuwe stof | [Barbieri e.a. (2023, ERIC EJ1364058)](https://doi.org/10.1007/s10648-023-09745-1), 55 studies, 181 effecten: g = 0,48 | A; wiskunde |
| Geen vragen in de uitwerking, enkel correcte voorbeelden | zelfde meta-analyse: zelfuitlegvragen toevoegen verlaagde het effect, correcte voorbeelden werkten beter dan een mix met foute | A; moderatoranalyse |
| **Tegenstem** | [MIT Teaching + Learning Lab](https://tll.mit.edu/teaching-resources/how-people-learn/worked-examples/) raadt net wel vragen tijdens een uitgewerkt voorbeeld aan ("Waarom deze strategie?"), omdat weinig studenten uit zichzelf uitleg zoeken | C, zelf gelezen; praktijkgids. De meta-analyse weegt zwaarder, dus de regel blijft. De gids steunt wel het afbouwen van hulp en eerst een voorbeeld bij nieuwe stof |
| Wel af en toe een zelfuitlegvraag na de uitleg | [Bisra e.a. (2018, ERIC EJ1186664)](https://doi.org/10.1007/s10648-018-9434-x): g = 0,55 over 69 effecten | A |
| Minder stappen als het vlot gaat | [Kalyuga (2007)](https://doi.org/10.1007/s10648-007-9054-3), *expertise reversal* | O |
| Volgende oefening gemengd met een gelijkend type | [Samani & Pan (2021)](https://doi.org/10.1038/s41539-021-00110-x), 350 fysicastudenten: d = 0,40 en 0,91 op onverwachte toetsen, geen significant verschil op de tussentijdse examens, en studenten dachten minder te leren | R |
| Idem: andere context, zelfde principe | [MIT Teaching + Learning Lab](https://tll.mit.edu/teaching-resources/how-people-learn/worked-examples/): wissel de uiterlijke kenmerken af, zodat studenten geen oplossing uit het hoofd leren | C, zelf gelezen |
| Zelf een fout zoeken, uitleggen en verbeteren | [Wang e.a. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9203230/), gerandomiseerd, 91 studenten medische statistiek, 10 weken: wie eerst leerde hoe je een fout uitlegt, scoorde hoger op het eindexamen (77,5 tegen 72,5; partiële η² = 0,30). Beide groepen kregen voorbeelden met fouten | R; andermans fouten, training door een docent, één vak. Geen regel op gebaseerd |
| Idem, enkel bij gelijkende types | [Brunmair & Richter (2019)](https://doi.org/10.1037/bul0000209): g = 0,42 totaal, wiskunde 0,34 [0,11; 0,57], sterker bij gelijkende categorieën | R |
| Blokken (korter bij 1 of 2 stappen, 0.9.0), één route, tags, 1 regel controle | geen bron; [Wittwer & Renkl (2010)](https://link.springer.com/doi/10.1007/s10648-010-9136-5): extra uitleg bij een uitgewerkt voorbeeld helpt weinig, en meer bij begrip dan bij een procedure (A) | P |

## Uitleg (`uitleg.md`)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Bij een slide of afleiding: alles letterlijk, elke vergelijking apart met één zin. Bij één waaromvraag enkel wat nodig is (0.9.0) | feedback van Ruben | P |
| "Wat is X?" in hoogstens 120 woorden, met een concreet voorbeeld | [Sharmin e.a. (2026)](https://arxiv.org/abs/2607.08952), 1718 verwarde momenten van 152 studenten: per 100 extra woorden 20 % lagere odds op begrip (OR 0,80 [0,72; 0,89]); met voorbeeld of analogie OR 2,08 [1,23; 3,51]. [Sundararajan & Adesope (2020)](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Keep-it-Coherent-A-Meta-Analysis-of/99900601155501842), 58 studies: weetjes die niet nodig zijn schaden het leren | P voor het getal 120. Sharmin: R (via agent), correlatie, preprint, GPT-4o mini, moeilijke vragen kunnen zelf langere antwoorden uitlokken. Sundararajan: A |
| Mik op 80 bij een grens van 120 | [Prompting Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6): het model gaat over woordgrenzen, mik op ±70 %. Regels die grammatica schrappen maken de tekst moeilijker | C; geschreven voor de API, niet voor Claude Code |
| Symbolen vooraf, tekst bij de vergelijking | [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf): *pre-training* d = 0,78, *contiguity* d = 0,82 | A; eigen labo |
| Eerst zelf proberen mag, is niet de standaard | [Sinha & Kapur (2021)](https://doi.org/10.3102/00346543211019105): probleem eerst g = 0,36 [0,20; 0,51] voor inzicht en transfer. Tegenover begeleid probleemoplossen: -0,08, niet significant (werkversie) | A |

## Vervolgvragen (`uitleg.md`)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Enkel de ontbrekende schakel, bij herhaling concreter in plaats van langer, foute aanname eerst | [`SenmuuuuW/universal-diagnostic-tutor-skill`](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill), [`cdmorozov/claude-tutors`](https://github.com/cdmorozov/claude-tutors); indirect Sharmin e.a. (2026), zie hierboven | P; geen studie over deze regels |

## Vrijheid (0.9.0)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Modus, geen uitkomst bij hints, notatie en narekenen liggen vast; volgorde, lengte en blokken zijn standaarden | [Anthropic, skill best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): veel vrijheid waar de aanpak van de situatie afhangt | C, zelf gelezen; vraag van Ruben (P). Zie ook `writing-style`, "Vrijheid en regels" |
| Foute aanname: noem ze, zeg waarom ze niet klopt en geef het juiste idee | [Schroeder & Kucera (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8784251/): g = 0,41 [0,30; 0,51], 44 vergelijkingen, n = 3869 (Trim-and-Fill: 0,28 [0,16; 0,39]) | R (PMC); korte eenmalige teksten (max. 1542 woorden), geen directe toets op voorkennis zonder denkfout |

## Merktekens op figuren (`beeld.md`)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Nummers, pijlen en korte labels op de figuur zelf | [Schroeder & Cenkci (2018)](https://doi.org/10.1007/s10648-018-9435-9): tekst bij de figuur g = 0,63 | A; geen studie over door AI geplaatste pijlen |
| Hoogstens 5 merktekens | geen studie | P |

## Niet als bewijs gebruiken
- [Wang & Fan (2025)](https://doi.org/10.1057/s41599-025-04787-y) over ChatGPT en leerresultaten: ingetrokken (vermeld in [arXiv 2601.18685](https://arxiv.org/abs/2601.18685)).
- [Kestin e.a. (2025)](https://doi.org/10.1038/s41598-025-97652-6): AI-tutor sterker dan een activerende les, maar de prompt was niet leesbaar, dus onduidelijk welke regel werkte (O).

## Kwaliteitscontrole (25-12-2026)
Zelfde werkwijze als in `writing-style`, onderzoek.md. Status A, tenzij anders vermeld.

| Onderwerp | Beter of tegenstrijdig bewijs | Gevolg |
|---|---|---|
| Veel hulp bij nieuwe stof, minder als het vlot gaat | [Meta-analyse *expertise reversal* (2025)](https://doi.org/10.1016/j.learninstruc.2025.102142), 60 experimenten, 5924 deelnemers: weinig voorkennis d = 0,505 vóór veel hulp, veel voorkennis d = -0,428 | Sterkste steun voor de moduskeuze; vervangt [Kalyuga (2007)](https://doi.org/10.1007/s10648-007-9054-3) |
| Hints als standaard | [Bassner e.a. (2025)](https://doi.org/10.1016/j.caeai.2025.100537), gerandomiseerd, 275 studenten TUM: hinttutor en ChatGPT allebei betere oefenscores, geen van beide meer kenniswinst dan zonder AI. Eén sessie van 90 minuten, meteen getoetst. Stond hier vroeger onterecht als onbruikbaar | Hints beschermen tegen verlies, winst is niet bewezen |
| AI en wiskunde | [LLAMA LIMA (2026)](https://arxiv.org/abs/2601.18685), levende meta-analyse, 37 studies: g = 0,52 [0,32; 0,72], groter naast les van een docent | AI kan helpen; zegt niet welke regel |
| Niveau omhoog na één juist antwoord (`studiecoach`) | Oreopoulos e.a. (26-1552): de mastery-groep moest 3 juiste antwoorden na elkaar geven (R, methode) | Eén antwoord is waarschijnlijk te weinig |
| Dagen 1, 3, 7, 14 (`studiecoach`) | [Latimier e.a. (2021)](https://doi.org/10.1007/s10648-020-09572-8): spreiden g = 0,74, maar oplopende tussenpozen niet beter dan vaste (g = 0,034). [Cepeda e.a. (2008)](https://doi.org/10.1111/j.1467-9280.2008.02209.x), 1350 deelnemers: beste tussenpoos is 20 à 40% van de tijd tot de toets bij 1 week, 5 à 10% bij 1 jaar | Vaste stappen per niveau, begrensd door de examendatum (0.3.20); de getallen zijn P |
| Geen krimpende tussenpozen bij een verre toets (`studiecoach`) | [Küpper-Tetzel, Kapler & Wiseheart (2014)](https://doi.org/10.3758/s13421-014-0394-1), 210 deelnemers, woordparen, 3 sessies: krimpend (5 en 1 dag) beter dan vast en oplopend bij toets na 1 dag (η² 0,20) en 7 dagen (η² 0,18), slechter na 35 dagen (η² 0,09, p = 0,032). Oplopend en vast verschilden nergens | R (methode en resultaten); feitenkennis, geen oefeningen. Vlak voor een toets pleit dit vóór krimpend |
| Spreiden in STEM | [Bego e.a. (2024)](https://doi.org/10.1186/s40594-024-00468-5), 9 vakken: significant in 2, en niet meer zonder calculus | Effect in STEM is onzeker |
| Eerst het vrijlichaamsschema | [Rosengrant (2009)](https://doi.org/10.1103/PhysRevSTPER.5.010108) is een correlatie. [Heckler (2010)](https://doi.org/10.1080/09500690903199556): vragen om een VLS gaf slechtere scores; [Kuo e.a. (2017)](https://doi.org/10.1080/09500693.2017.1308037) vond dat niet terug, wel minder gebruik van slimme kortere wegen | Regel blijft: zonder VLS kun je de bewegingsvergelijkingen niet betrouwbaar opstellen (vakkennis). De studies betwisten enkel of *vragen* om een VLS de score van eerstejaars verhoogt |
| [arXiv 2609.38346](https://arxiv.org/abs/2609.38346) (één vraag, nooit "snap je het?") | Correlatie zonder leertoets: een tutor vraagt dat vaker als de student al vastzit | Vuistregel, geen bewijs |

## Beter bewijs zou zijn
Een gerandomiseerde studie bij ingenieursstudenten met een huidig model, hints tegenover volledige oplossing, en een toets zonder AI na minstens een week.

## Algemeen onderzoek (25-12-2026)
Een onderzoeksagent begon van de open vraag in plaats van van deze regels: `~/.claude/onderzoek/rapporten/2026-12-25-schrijven-lesgeven-setup.md`. Het rapport opende zelf weinig studies, dus een "High" daarin is geen bewijs. Status hieronder: door ons nagekeken, of **O** als dat niet gebeurde.

| Vraag | Uitkomst | Gevolg |
|---|---|---|
| Beste volgorde voor nieuwe stof | Uitgewerkt, dan half uitgewerkt, dan zelf ([expertise reversal, 2025](https://doi.org/10.1016/j.learninstruc.2025.102142), A) | Zo staat het al in de skill |
| Altijd socratisch vragen? | Nee: beginners hebben meer aan veel hulp (zelfde bron) | Hints escaleren, theorie rechtstreeks uitleggen |
| 3 juiste antwoorden in plaats van 2 op niveau 3 tot 5? | Voorstel van het rapport op basis van [Oreopoulos (26-1552)](https://edworkingpapers.com/ai26-1552). Die studie gebruikte 3, maar vergeleek 3 niet met 2 | Niet overgenomen: geen sterker bewijs |
| Welke onderwerpen mengen bij overhoren? | Mengen werkt beter bij gelijkende categorieën ([Brunmair & Richter, 2019](https://doi.org/10.1037/bul0000209), R) | `studiecoach` kiest bij voorkeur een ouder onderwerp dat op het huidige lijkt |
| Leerstijlen | Het rapport noemt ze weerlegd (O) | Niet gebruiken |

## Logboek
| Datum | Wijziging | Waarom |
|---|---|---|
| 2026-12-31 | 0.10.0: `uitleg.md` zoekt pas in transcripts, examenvragen en andere samenvattingen als slide, notities en samenvatting het mechanisme niet volledig verklaren, of bij een hele slide of afleiding (versoepelt 0.4.0). Het verwarringslog wordt in één regel gemeld. `studiecoach` bewaart de voortgang automatisch | goedgekeurd door Ruben (P). Niet getest. Voorstel om hints minder te laten weggeven ingetrokken. [Wisniewski e.a. (2020)](https://doi.org/10.3389/fpsyg.2019.03087) pleit voor veel informatie over waarom het fout is en hoe je dat zelf bewaakt, niet voor het prijsgeven van de oplossing, en beslist die vraag dus niet |
| 2026-12-30 | 0.9.2: `studiecoach` geeft bij een eerste fout één feit en één vraag in 2 of 3 zinnen, de uitleg van het mechanisme pas bij een tweede fout. `hints.md` geeft de verbeterde formule niet als de formule zelf de fout is, de formule blijft wel bij andere fouten (0.3.26) | goedgekeurd door Ruben na 10 vergelijkende tests (`~/.claude/eval/out`, T): tests 1 en 5 verloren omdat het antwoord te veel weggaf. Past bij Asher e.a. 2026 (zelf herstellen). Wisniewski e.a. 2020 vindt feedback met veel informatie beter, dus de reden waarom het fout is blijft staan. Eén run per test, Gemini |
| 2026-12-30 | 0.9.1: `<vak>` verwijderd uit `description` (geen XML-tags in YAML-frontmatter); begripscheck ("dus X?") naar `uitleg.md` en `"klopt dit?"` bij oefeningen in de modustabel; `Feynman X` verduidelijkt; weergaveregel verwijst naar globale `CLAUDE.md` (desktop tegenover terminal); voorbeeld 2 in `hints.md` hersteld (vroeg nog 2 stappen); pijlenketen in `oplossing.md` weg en kinetisch schema bij dynamica toegevoegd; tabelregel in `uitleg.md` gelijkgetrokken met `writing-style`; puntkomma's en tekencode-check in `beeld.md` hersteld; `studiecoach` filtert op open verwarringspunten, verruimt "fysisch" naar "fysisch of logisch" en sluit antwoorden na hint of aanvulling expliciet uit van niveauwinst; inhoudsopgave en geverifieerde bronnen (Li 2026, Ahtisham 2026, Asher 2026, Schroeder & Kucera 2022 via PMC) in `onderzoek.md` | strenge audit van regels, best practices, voorkeuren en onderzoek; niet getest bij studenten |
| 2026-12-30 | 0.9.0 (sprong vanaf 0.4.6, zelfde nummer als `writing-style`): vaste regels en standaarden gescheiden; `uitleg.md` is een werklijst in plaats van 7 verplichte punten; `oplossing.md` mag korter bij een kleine oefening; `hints.md` laat de formule weg als de fout er niet over gaat en mag een trap overslaan | vraag van Ruben (P). Hints als standaard, één handeling per hint en de grens van 120 woorden bleven, omdat daar onderzoek achter zit. `studiecoach` niet gewijzigd. Niet getest |
| 2026-12-29 | 0.4.3: annotaties met punten, cirkels, bewegingspijlen en zones, gereedschap vrij (vervangt `slideannot` uit 0.3.19) | vraag van Ruben (P). Effect niet getest |
| 2026-12-29 | 0.4.2: "wat is X?" zoekt enkel in slides, notities en samenvatting, transcript pas bij onduidelijkheid; `studiecoach` vult *Wat hielp* aan in plaats van te overschrijven | externe review, goedgekeurd door Ruben (P). Slide, afleiding en waaromvraag blijven alle bronnen gebruiken (0.4.0). Niet getest |
| 2026-12-29 | 0.4.1: de hint eindigt met een gewone zin, zonder het label *Probeer dit:*. Nog altijd precies één handeling | vraag van Ruben (P) |
| 2026-12-29 | 0.4.0: automatisch verwarringslog `Verwarring <Vak>.md` in beide skills, uitzondering op "maak geen note" en "schrijf niets zonder die vraag" | akkoord van Ruben (P). Geen studie over zo'n log; het opnieuw bevragen sluit aan bij ophalen en spreiden hierboven |
| 2026-12-29 | 0.4.0: ook transcripts, examenvragen en andere samenvattingen als bron | vraag van Ruben (P) |
| 2026-12-29 | 0.4.0: verschil tussen verwarde begrippen benoemen; oude fout in een andere context; één zin beeld bij een onzichtbaar mechanisme | vraag van Ruben (P). Vergelijken: [Alfieri e.a. (2013)](https://doi.org/10.1080/00461520.2013.775712), d = 0,50 (A). Beeld: enkel redenering |
| 2026-12-29 | Niet overgenomen uit de vier rapporten: *Learning State Cards*, vaste mix van vraagtypes, vraag midden in een uitwerking | meer last dan nut zonder bewijs; vragen in een uitwerking verlaagden het effect in Barbieri e.a. (2023) |
| 2026-12-29 | 0.4.4: `SKILL.md` gesplitst in een kern plus `hints.md`, `oplossing.md`, `uitleg.md`, `beeld.md`; regels ongewijzigd | enkel de gebruikte modus laadt (kosten, geen leereffect) |
| 2026-12-29 | 0.4.5: `studiecoach` bij een eerste fout: wat klopt, waarom in 1-2 zinnen, één herstelvraag | [Asher e.a. 2026](https://arxiv.org/abs/2611.20061) (A): zelf laten herstellen +0,24 SD tegenover uitleg, volwassenen die vergelijkingen opstellen; extern rapport, goedgekeurd door Ruben |
| 2026-12-29 | 0.4.6: `beeld.md`: richting van elke pijl tegen formule of handregel nakijken | vraag van Ruben (P). Fout kwam terug: pijlrichtingen bij EM (`writing-style` 0.8.6) en de draaiveldfiguur in de test van 0.4.2. Effect niet getest |
| 2026-12-27 | 0.3.29: andere vakken enkel als de bronnen van het vak het niet uitleggen | vraag van Ruben (P) |
| 2026-12-27 | 0.3.28: niet enkel de slides lezen, ook notities en samenvattingen | vraag van Ruben (P) |
| 2026-12-27 | 0.3.27: de formule enkel bij een foute poging, en *Probeer dit:* vraagt precies één handeling | extern rapport: 0.3.26 vroeg drie stappen ineens, tegen het eigen voorbeeld in, en gaf zonder poging de formulekeuze weg, die trap 2 is (redenering) |
| 2026-12-27 | 0.3.26: een hint toont de formule van de foute of eerste stap in een eigen blok, met symbolen, en eindigt met *Probeer dit:* | Ruben: de hint hielp niet om verder te rekenen (P, T). Past bij Wisniewski e.a. (2020): feedback met veel informatie werkt beter. De uitkomst blijft verborgen |
| 2026-12-27 | 0.3.25: melding over ontbrekende slides staat onderaan, niet vóór het antwoord | test skill tegen geen skill, 05.1 en 05.2 (T); extern rapport, goedgekeurd door Ruben |
| 2026-12-27 | 0.3.24: `studiecoach` telt een juist antwoord na een uitleg in dezelfde sessie niet mee, en vraagt bij verwarbare formules wanneer welke geldt | extern rapport, goedgekeurd door Ruben. Eerste regel: redenering (het antwoord komt nog uit het werkgeheugen); [Rawson & Dunlosky (2012)](https://doi.org/10.1007/s10648-012-9203-1) raadt herleren in latere sessies aan (A). Tweede: [Samani & Pan (2021)](https://doi.org/10.1038/s41539-021-00110-x) over mengen, een afleiding. De +60 % en +13 % uit het rapport niet teruggevonden |
| 2026-12-27 | 0.3.23: onderzoeksrijen uit zelf geopende studies erbij, geen regel gewijzigd | vraag van Ruben. Kang (2014), Brummer (2024) en Kandemir (2026) niet te openen, dus niet toegevoegd |
| 2026-12-27 | 0.3.22: `studiecoach` werkt voor elke student; vaste mappen, naam en `slidefig` zijn niet meer verplicht | vraag van Ruben: anderen moeten de publieke skill kunnen gebruiken (P) |
| 2026-12-27 | 0.3.21: `studiecoach` vraagt de examendatum als er geen toekomstige bekend is | vraag van Ruben: zonder examenplanning kon een herhaling na het examen vallen (P) |
| 2026-12-27 | 0.3.20: `studiecoach` plant 1, 3, 7 of 14 dagen volgens niveau, begrensd op de dag vóór het examen, in plaats van een percentage van de resterende dagen | de oude regel sprak zichzelf tegen op 1 dag voor het examen en gaf krimpende tussenpozen. Cepeda (2008) testte maar één tussenpoos. Küpper-Tetzel e.a. (2014): krimpend slechter bij 35 dagen, beter bij 1 en 7 (nadien zelf gelezen). De vier getallen zijn een vuistregel (P) |
| 2026-12-27 | 0.3.19: merktekens op slidefiguren met `slideannot` | vraag van Ruben; Schroeder & Cenkci (2018) |
| 2026-12-27 | 0.3.18: korte route voor vervolgvragen, geen voorbeeld bij een begripscheck | vraag van Ruben: makkelijker en korter; audit door Gemini Neon |
| 2026-12-27 | 0.3.17: concreet voorbeeld bij elk abstract begrip, tabel bij vergelijkingen (sectie 4), begrip bij naam noemen | vraag van Ruben; [Rawson (2015)](https://doi.org/10.1007/s10648-014-9273-3) en [Brick (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7137953/), zie `writing-style`, onderzoek.md |
| 2026-12-26 | 0.3.16: geen ongevraagde vervolgoefening, volgende stap of zelfuitlegvraag meer; half uitgewerkt voorbeeld enkel op vraag | beslissing van Ruben (P): hij stelt gerichte vragen en bepaalt zelf wat hij daarna doet. Tegenbewijs: gemengd oefenen (Samani & Pan 2021), zelfuitleg (Bisra 2018) en afbouwen van hulp (MIT) helpen wel, dus op vraag blijven ze beschikbaar. Niet opnieuw voorstellen |
| 2026-12-26 | 0.3.15: MIT-gids en Wang (2022) toegevoegd. Geen regel gewijzigd | tweede ronde van de onderzoeksagent; die vond geen bewijs dat sterk genoeg is voor een wijziging |
| 2026-12-26 | 0.3.14: slecht/goed-paar tegen samengestelde vragen, volledige oplossing begint met Gegeven; `studiecoach`: diagnose op niveau 1-2, enkel het gevraagde uitleggen, stopkaart met getoetste onderwerpen | goedgekeurd door Ruben na een rapport over 16 voorbeeldantwoorden. Redenering uit waargenomen fouten (T, één antwoord per vraag), geen nieuwe studie. Kortere hinttrappen niet overgenomen: [Cao e.a. (2026)](https://arxiv.org/html/2604.07469v2) draagt dat niet |
| 2026-12-26 | 0.3.12: korte vorm voor "wat is X?", apart van de 7 punten voor slides en afleidingen; trigger "wat is X?" | vraag van Ruben: antwoorden te lang en onduidelijk. De 7 punten golden ook voor een korte conceptvraag |
| 2026-12-25 | 0.3.11: `studiecoach` mengt bij voorkeur gelijkende onderwerpen | goedgekeurd door Ruben; [Brunmair & Richter (2019)](https://doi.org/10.1037/bul0000209) |
| 2026-12-25 | Algemeen onderzoek verwerkt, elke studie gelinkt, regel voor tegenspraak bij een gevraagde wijziging. Geen inhoudelijke regel gewijzigd | vraag van Ruben |
| 2026-12-25 | 0.3.9: niveau omhoog na 2 juiste antwoorden, datum volgens examen, half uitgewerkt voorbeeld, kinetisch schema bij dynamica | goedgekeurd door Ruben; Oreopoulos (3 na elkaar), [Cepeda (2008)](https://doi.org/10.1111/j.1467-9280.2008.02209.x), *expertise reversal* (2025). De 2, de percentages en het halve voorbeeld zelf zijn vuistregels (P) |
| 2026-12-25 | Kwaliteit van alle bronnen beoordeeld, tabel "Kwaliteitscontrole" erbij, TUM-proef weer opgenomen. Geen regel gewijzigd | vraag van Ruben |
| 2026-12-25 | Drie veldproeven uit 2026 toegevoegd, bestaande cijfers nagekeken. Geen regel gewijzigd | vraag van Ruben |
| 2026-12-23 | Van volledige oplossing naar hints als standaard; hintladder; VLS eerst; hoogstens één tussenvraag | Ruben koos dit; Bastani, Rosengrant, [arXiv 2609.38346](https://arxiv.org/abs/2609.38346) |
| 2026-12-23 | Zelftoetsvraag uit de uitwerking, gemengde vervolgoefening erbij | [Barbieri (2023)](https://doi.org/10.1007/s10648-023-09745-1), [Samani & Pan (2021)](https://doi.org/10.1038/s41539-021-00110-x) |
| 2026-12-23 | Hint zonder poging: geen tweede vraag erachter | een test gaf VLS en R_B in één vraag; [arXiv 2609.38346](https://arxiv.org/abs/2609.38346) (status blijft correlatie) |
| 2026-12-23 | Eén 5-blokkenformaat, ook voor TMD (vroeger 6 stappen in `kul-courses.md`) | tegenstrijdige formaten |
| 2026-12-25 | Theorie: eerst slides en animaties opzoeken; begripscheck met de formule van het gevraagde verband; waaromvraag mag lang zijn | vraag van Ruben na de blinde vergelijking (P) |
| 2026-12-25 | Beeld uit de slides vóór tekst, hoogstens 2 | vraag van Ruben; sluit aan bij [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf), tekst en figuur bij elkaar, zie `writing-style`, onderzoek.md |
| 2026-12-25 | Nieuw type oefening: eerst een uitgewerkt voorbeeld; `studiecoach` plant een volgende datum; gifs blijven bewegend getoond | audit door Gemini Neon. [Barbieri (2023)](https://doi.org/10.1007/s10648-023-09745-1) en [Kalyuga (2007)](https://doi.org/10.1007/s10648-007-9054-3) voor het voorbeeld, [Cepeda (2006)](https://doi.org/10.1037/0033-2909.132.3.354) voor spreiding; de dagen zelf zijn een vuistregel (P). [Berney & Bétrancourt (2016)](https://doi.org/10.1016/j.compedu.2016.06.005) vonden een klein voordeel van animaties, g = 0,226 (O, enkel zoekresultaat) |
| 2026-12-25 | Skill `studiecoach` erbij: diagnose, niveaus 0-5, ophalen in plaats van herlezen | goedgekeurd plan; ophalen en spreiden zijn onderbouwd (zie `writing-style`, onderzoek.md, "Leren met een samenvatting"), het niveausysteem zelf is niet getest (P) |
