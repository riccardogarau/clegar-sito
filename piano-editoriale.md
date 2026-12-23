# Piano editoriale Insights

Tre articoli a settimana: lunedì, mercoledì e venerdì. Il compito pianificato
`articolo-insights` parte alle **10:00** (ora di Roma) di quei giorni, prepara
l'articolo nelle due lingue e lo sottopone in chat. **Non si pubblica senza il
via libera**, e si pubblica appena il via libera arriva.

## Come si sceglie il prossimo

Si prende il primo argomento non pubblicato della linea di servizio che ha
**meno articoli**, non la prima voce dell'elenco. Il motivo è che una pagina di
servizio senza articoli resta fuori dalla rete di collegamenti interni e non
riceve niente dagli Insights: finché una linea è a zero, un secondo articolo
su una linea già coperta rende meno.

A parità di articoli pubblicati vince l'ordine in cui le linee sono elencate
qui sotto. L'8 ottobre 2026 la regola scritta prima diceva "il primo
argomento in ordine" e avrebbe dato un terzo articolo a Operational
Excellence mentre due linee erano ancora a zero: la lettera contraddiceva il
motivo, e ha vinto il motivo.

**Ogni articolo è nuovo.** Prima di scrivere si rileggono i titoli e i corpi
di quelli già in `articles.py`: non basta un titolo diverso, perché un
argomento è già coperto anche quando coincidono il meccanismo tecnico,
l'esempio lavorato o la tesi. In quel caso si salta alla voce successiva e si
annota qui perché. Citare e linkare un articolo pubblicato va bene; rifarlo no.

Già online, da non riprendere:

| Articolo | Linea | Di che cosa parla già |
|---|---|---|
| Che cosa facciamo | — | presentazione, indipendenza |
| Il controllo agli incroci | Marine Geoscience | differenze agli incroci, TVU S-44, mobilità del fondale |
| Quando il critical path si sposta | Project Management | float, near-critical, weather allowance, recupero di schedule |
| Il problema del datum | Marine Geoscience | ETRS89 / WGS84, realizzazioni, epoche, codici EPSG |
| La classificazione del tempo nave | Operational Excellence | off-hire e on hire, weather standby contro guasto, categorie del rapporto giornaliero |
| Readiness review prima della partenza | Operational Excellence | margine delle voci aperte contro percentuale di chiusura, riapertura su revisione del documento, partenza condizionata |
| Il witnessing di una calibrazione | Owner's Engineering | patch test di roll, passata di conferma e residuo, convenzione di segno, roll contro velocità del suono |
| La seconda opinione prima dell'accettazione | Technical Advisory | QC del contractor contro assunzioni, velocità di conversione tempo-profondità nei sedimenti, taratura sui CPT, classificazione del tracciato rispetto a una soglia |
| L'accettazione della mobilitazione, voce per voce | Owner's Engineering | riferimento indipendente e più preciso della tolleranza, errore costante invisibile agli incroci, bordo libero comune a multibeam e single-beam, volume di dragaggio, rimisurare finché passa |
| Due diligence su un dataset ereditato | Technical Advisory | copertura del cavo come differenza fra quota del cavo e fondale mobile, sand wave, quote assolute nel data room, costante verticale fra due rilievi, incertezza in pianta sui fianchi |
| Le interfacce fra contractor | Project Management | contratti separati, Rev A contro dati definitivi, ciclo di revisione come durata, date contrattuali contro date dei programmi, registro delle interfacce tenuto dal committente |
| Le lessons learned che si usano | Operational Excellence | lezione come percentuale contro parametro, tempo in linea più line turn, run-in del towfish, production rate scomposta in gara, posto della nota nel modello di stima |
| Che cosa decide in giornata il rappresentante a bordo | Owner's Engineering | perdita delle correzioni di posizionamento, rifare subito contro attendere il post-processing, costo del ritorno che cresce con la distanza, osservazioni grezze come condizione del recupero, scadenza legata alla posizione della nave, confine fra decisioni di bordo e di terra |
| Il parere tecnico in una controversia | Technical Advisory | measured mile, perdita di produttività di un aratro, scelta del tratto di riferimento, differenza di terreno contro evento contestato, controllo incrociato sulle ore di fermo, incertezze con il loro verso, IBA Rules art. 5.2, confine fra fatto tecnico e responsabilità |
| La spaziatura delle linee | Marine Geoscience | ombra del side scan e distanza dalla linea, striscia sotto la linea con copertura al 100%, spaziatura sopra e sotto la portata, multibeam come copertura della striscia, criterio di riconoscimento in gara, feature detection contro feature search in S-44 |
| Dove i path paralleli si incontrano | Project Management | merge bias, probabilità della milestone come prodotto delle probabilità dei path, float che non misura la coda della durata, dipendenza fra path per il meteo, predecessori ridotti al blocco che serve, GAO-16-89G |
| Un profilo di velocità del suono scaduto | Marine Geoscience | termoclino che scende sotto la sonda al trasduttore, regola dei profili a orario, differenza fra bordo e nadir in funzione delle ore dal profilo, ritorno a zero con il profilo nuovo, interpolazione fra profili in processing, S-44 che non fissa la frequenza dei profili |
| La deriva dello zero di un CPT | Owner's Engineering | letture di riferimento prima e dopo la prova, deriva dello zero in kPa contro resistenza netta nell'argilla tenera, classi di applicazione 2012 e categoria di prova 2022, correzione lineare della deriva, taratura di Nkt che non assorbe uno spostamento costante, ripetizione con il pontone sul punto |
| La coda fra acquisizione e processing | Operational Excellence | processing più lento dell'acquisizione, coda che cresce fra due fasi in regola, attesa come indicatore nel daily report, km esposti a un difetto come produzione per attesa, quick-look in ordine di arrivo contro data di consegna, legge di Little e regime stazionario |
| Il controllo a campione | Technical Advisory | limite superiore di un campione senza errori, regola del tre, campione in percentuale che limita il numero e non la quota, ISO 2859-1 (AQL, serie di lotti) contro ISO 2859-2 (LQ, lotto isolato), estrazione casuale del committente, errori trovati che non si correggono uno per uno, lotto per zona, campione dalla lista contro campione dall'area |
| Un SPI che torna a 1 | Project Management | SPI che dopo la data di fine prevista diventa percentuale di completamento, earned schedule con SV(t) e SPI(t), soglia del recovery plan che smette di scattare, PD / SPI(t) come controllo della data del programma, earned schedule sul critical path, baseline aggiornata |
| Quanti ricambi a bordo | Operational Excellence | «un ricambio per componente» contro esemplari installati, guasti di Poisson con m = n · T / MTBF, probabilità di fermo per mancanza del pezzo, giorni persi attesi in funzione del tempo di arrivo del pezzo, obiettivo sulla campagna ripartito sui componenti, MTBF del costruttore contro storia di flotta (IEC 61709), off-hire che sposta il costo e non la data, acquisizione degradata scritta in specifica |
| La precisione di un USBL | Owner's Engineering | precisione in percentuale della distanza obliqua, statistica della scheda (CEP50, DRMS, sigma) contro tolleranza al 95%, fattori di conversione per errore circolare e allungato, distanza obliqua massima e layback come parametro di programma, heading come errore costante, ripetibilità contro precisione assoluta, distanza obliqua nel registro delle linee |
| Dune o artefatto di moto | Technical Advisory | residuo di heave al periodo d'incontro con le onde, passo delle bande come velocità per periodo d'incontro, linee reciproche e linea trasversale come prova geometrica, tolleranza S-44 che limita il punto e non la forma, spettro dell'heave come controllo, filtro lungo la linea che toglie anche il fondale vero, superfici per linea contro griglia finale |
| La persistenza delle finestre meteo | Project Management | percentuale di operatività contro persistenza, lavoro interrompibile contro blocchi continui, calme più corte del blocco e resti delle calme lunghe, durata come distribuzione (media e P80) simulata sulla serie oraria, periodo di riferimento TR = TPOP + TC e contingenza, fattore alfa sul limite di partenza (DNV-OS-H101), statistiche di persistenza dall'hindcast |
| La marea del porto | Marine Geoscience | riduzione di marea con un mareografo lontano, errore come differenza fra due sinusoidi con il periodo della marea, ritardo contro rapporto di escursione, quota della TVU Order 1a e Special Order, incroci che confrontano due errori e non vedono la parte comune, gradino fra linee adiacenti, zone di marea con correzioni di tempo e di escursione (NOAA HSSD 4.1.6), mareografo temporaneo nell'area, livello dell'acqua dal GNSS come controllo, modello di separazione |
| Autonomia della nave e scali | Operational Excellence | autonomia in giorni come quantità a bordo diviso consumo, consumo per modo (transito, rilievo, DP, attesa del meteo), autonomia dell'offerta calcolata sul rilievo contro campagna in DP, numero di scali a gradini, scalo nel brutto tempo solo se scelto e margine che aggiunge scali, rifornimento in mare e cambio equipaggio in elicottero, giorni di scalo registrati come transito, autonomia residua nel rapporto giornaliero |
| L'altezza del magnetometro | Owner's Engineering | anomalia di un oggetto compatto che decresce con il cubo della distanza (quadrato per una condotta), punto peggiore a metà fra le linee e alla profondità di sepoltura, altezza massima ricavata da distanza di rilevamento, spaziatura e sepoltura, altezza media contro altezza punto per punto, sand wave che alzano il towfish, linee di riempimento contro altezza oltre cui nessuna spaziatura basta, target di riferimento misurato a più distanze in mobilitazione, gradiometro con la quarta potenza, copertura calcolata ogni giorno dal registro delle altezze |
| Il valore caratteristico di uno strato | Technical Advisory | media prudente al 95% contro 5° percentile, stima di una media contro valore in un punto non provato, moltiplicatori con t di Student (varianza ricavata dalle prove), prove in più che alzano la media prudente ma non oltre la dispersione il percentile, CPT nel punto della struttura locale, valore sotto tutte le prove, normale contro lognormale, trend con la profondità e regressione con n – 2, superficie di scorrimento contro scala della variabilità, un valore per strato e per meccanismo nell'Interpretive Report |
| La densità dei sounding multibeam | Marine Geoscience | densità che cala con il quadrato della profondità (larghezza della fascia e intervallo fra impulsi), requisito di 5 sounding nel 95% delle celle su una cella fissa, media contro minimo su un reticolo, due impulsi per ciclo, velocità, fascia più stretta e cella più grande come leve, impronta del fascio lungo la rotta contro dimensione della cella, cella legata all'oggetto per fascia di profondità (NOAA HSSD 6.4 e 6.9), griglia della densità come deliverable |
| Due acquisizioni, una nave | Project Management | risorsa condivisa che non è un legame, livellamento che corregge le date e non il float, float di 12 giorni mostrato contro 2 reali, slittamento propagato lungo la nave, legame di risorsa contrassegnato (preferential logic), ordine delle acquisizioni e suo costo, seconda nave, GAO-16-89G |
| Turni di dodici ore e ore di riposo | Operational Excellence | riposo minimo MLC di 10 ore in 24 e 77 in sette giorni, margine di 7 ore alla settimana di un turno di 12, passaggio di consegne e rapporto serale fuori turno, registro giornaliero in regola con la settimana sotto il minimo, somma mobile contro settimana di calendario, tecnico unico e chiamate notturne, orario delle esercitazioni e blocco di sei ore, chi è marittimo secondo lo Stato di bandiera, limiti scritti nel contratto per tutti a bordo |

Pubblicato un articolo, si segna `[x]` e si aggiunge la data.

## Arretrato

### Operational Excellence — 7 articoli pubblicati
- [x] La classificazione del tempo nave: chi paga la giornata in cui non si è lavorato — 2026-10-05
- [x] Readiness review: che cosa si verifica prima che la nave parta — 2026-10-05
  *(tratta persone, documenti, permessi, interfacce e contingenze. La verifica
  della strumentazione in banchina resta all'articolo sull'accettazione della
  mobilitazione, che quindi non si sovrappone.)*
- [x] Le lessons learned che nessuno rilegge, e come si scrive una nota che verrà usata — 2026-10-19
  *(l'esempio sono le durate di acquisizione e i line turn di un sistema
  trainato: non riprende la classificazione del tempo nave, che riguarda chi
  paga una giornata, né la readiness review.)*

- [x] La coda fra acquisizione e processing: quanti giorni passano prima che qualcuno guardi il dato — 2026-11-18
  *(aggiunto il 2026-11-18: quattro linee erano a pari merito con tre articoli,
  vinceva Operational Excellence per ordine, e non aveva voci in arretrato.
  L'esempio è un processing più lento dell'acquisizione e l'attesa che cresce
  fra le due fasi, misurata in km esposti a un difetto. Non riprende il
  rappresentante a bordo, che riguarda il costo del ritorno su un tratto noto,
  né il profilo di velocità del suono, che riguarda una firma nel dato, né il
  critical path, che riguarda durate e float.)*

- [x] Quanti ricambi a bordo: perché «uno di ciascuno» non è una misura — 2026-11-27
  *(aggiunto il 2026-11-27: tutte e cinque le linee erano a pari merito con
  quattro articoli, vinceva Operational Excellence per ordine, e non aveva
  voci in arretrato. L'esempio è un modulo montato in dodici esemplari che,
  con un ricambio, ha il 34% di probabilità di fermo in 42 giorni, contro lo
  0,5% di un componente singolo con lo stesso MTBF. Non riprende la
  classificazione del tempo nave, che riguarda chi paga la giornata, né la
  readiness review, che verifica ciò che c'è a bordo senza dimensionarlo; il
  calcolo sulla campagna usa l'aritmetica del merge bias e lo cita.)*

- [x] 35 giorni di autonomia, uno scalo ogni 20: quanto dura davvero una tratta in campagna — 2026-12-11
  *(aggiunto il 2026-12-11: tutte e cinque le linee erano a pari merito con
  cinque articoli, vinceva Operational Excellence per ordine, e non aveva
  voci in arretrato. L'esempio è un'autonomia dichiarata di 35 giorni,
  calcolata sul consumo di un rilievo, che in una campagna geotecnica al 70%
  in DP diventa 20,2: quattro scali invece di due in 90 giorni sul posto,
  cinque giorni di calendario in più. Non riprende la classificazione del
  tempo nave, che riguarda chi paga la giornata, né la persistenza delle
  finestre meteo, che riguarda le calme, né i ricambi, che riguardano i
  guasti. Le clausole SUPPLYTIME sul carburante non sono state citate perché
  non è stato possibile verificarne il testo.)*

- [x] Dodici ore di turno, sette di margine: il riposo che una campagna 24 ore su 24 dà per scontato — 2026-12-23
  *(aggiunto il 2026-12-23: Project Management era la linea con meno articoli
  pubblicati, ma aveva già una bozza in attesa di approvazione; contandola,
  tutte le linee erano a pari merito con sei, vinceva Operational Excellence
  per ordine, e non aveva voci in arretrato. L'esempio è un party chief che
  riposa 10,5 ore ogni giorno e 73,5 alla settimana, 3,5 sotto il minimo. Non
  riprende la classificazione del tempo nave, che riguarda chi paga la
  giornata, né i ricambi, che riguardano il pezzo e non la persona, né
  l'autonomia, che riguarda gli scali. Fonti lette: MLC 2006 con emendamenti
  2018, Standard A2.3, e MGN 471 (M) Amendment 2.)*

### Owner's Engineering — 6 articoli pubblicati
- [x] Il witnessing di una calibrazione: che cosa si firma e che cosa si guarda — 2026-10-08
  *(tratta il patch test di roll e il residuo della passata di conferma: la
  verifica a tappeto della mobilitazione resta alla voce successiva, che
  quindi non si sovrappone.)*
- [x] L'accettazione della mobilitazione, voce per voce — 2026-10-12
  *(l'esempio è verticale – immersione dei trasduttori – perché la verifica di
  posizione su un punto noto in mobilitazione era già nell'articolo sul datum.)*
- [x] Che cosa decide in giornata un rappresentante a bordo — 2026-10-21
  *(l'esempio è un tratto di linea senza correzioni di posizionamento e la
  scelta fra rifarlo e attendere il post-processing. Non riprende la
  classificazione del tempo nave, che riguarda chi paga le ore, né il
  witnessing o l'accettazione della mobilitazione, che si fanno in banchina.)*
- [x] La deriva dello zero di un CPT: che cosa si legge dopo ogni prova, finché il pontone è sul punto — 2026-11-20
  *(aggiunto il 2026-11-20: Owner's Engineering, Technical Advisory e Project
  Management erano a pari merito con tre articoli, vinceva Owner's Engineering
  per ordine, e non aveva voci in arretrato. L'esempio è una campagna CPTU
  sottocosta in argilla tenera, con uno spostamento dello zero di 60 kPa che
  sovrastima su del 50% a 2 m. Non riprende l'accettazione della
  mobilitazione, che verifica uno strumento contro un riferimento esterno, né
  la seconda opinione, che usava i CPT come riferimento per tarare una
  velocità.)*
- [x] Lo 0,2% della distanza obliqua: che cosa promette la precisione di un USBL — 2026-11-30
  *(aggiunto il 2026-11-30: Owner's Engineering, Technical Advisory, Marine
  Geoscience e Project Management erano a pari merito con quattro articoli,
  vinceva Owner's Engineering per ordine, e non aveva voci in arretrato.
  L'esempio è un tracciato di 60 km da 200 a 1.200 m di profondità: lo 0,2%
  letto come CEP50 invece che al 95% lascia 24 km fuori da una tolleranza di
  5 m. Non riprende il witnessing, che riguarda il patch test del multibeam,
  né l'accettazione della mobilitazione, che verifica l'immersione dei
  trasduttori, né il rappresentante a bordo, che riguarda la perdita delle
  correzioni GNSS: qui si tratta della statistica con cui è scritta una
  precisione acustica.)*
- [x] Quattro metri dal fondale: l'altezza di un magnetometro e i target che non vede — 2026-12-14
  *(aggiunto il 2026-12-14: Owner's Engineering, Technical Advisory, Marine
  Geoscience e Project Management erano a pari merito con cinque articoli,
  vinceva Owner's Engineering per ordine, e non aveva voci in arretrato.
  L'esempio è un rilievo UXO con linee ogni 5 m e limite di 4 m: una linea
  con altezza media di 3,9 m lascia scoperto il 16% della striscia per un
  target sepolto a 1 m, perché sulle sand wave il sensore sale a 4,8 e 5,2 m.
  Non riprende la spaziatura delle linee, che riguarda l'ombra del side scan
  sotto la linea, né l'USBL, che riguarda la statistica di una precisione di
  posizione, né il rappresentante a bordo, che riguarda le correzioni GNSS
  perse. CIRIA C754 non è stata citata perché l'anno di edizione risulta
  incerto (2015 o 2016) e il testo non è stato consultato.)*

### Technical Advisory & Assurance — 6 articoli pubblicati
- [x] La seconda opinione prima di firmare un'accettazione — 2026-10-09
  *(tratta la velocità di conversione di una mappa di spessori, tarata sui CPT.
  La due diligence su un dataset ereditato resta alla voce successiva, che
  quindi non si sovrappone, purché non riprenda la taratura sui dati geotecnici.)*
- [x] Due diligence su un dataset che arriva insieme all'asset — 2026-10-14
- [x] Il parere tecnico in una controversia: che cosa lo rende utilizzabile — 2026-10-23
  *(l'esempio è una richiesta per perdita di produttività di un aratro, con il
  measured mile e la scelta del tratto di riferimento. Non riprende la seconda
  opinione, che riguarda le assunzioni di un'interpretazione, né la
  classificazione del tempo nave, che riguarda chi paga una giornata.)*
- [x] Il controllo a campione: che cosa dice un campione senza errori — 2026-11-23
  *(aggiunto il 2026-11-23: Technical Advisory e Project Management erano a
  pari merito con tre articoli, vinceva Technical Advisory per ordine, e non
  aveva voci in arretrato. L'esempio è una lista di 2.400 contatti verificata
  su 30 senza errori, compatibile con il 9,5% di contatti sbagliati. Non
  riprende il crossline check né l'accettazione della mobilitazione, che
  riguardano la precisione di una misura, né la spaziatura delle linee, che
  riguarda perché un masso non si vede: qui si tratta di che cosa dimostra una
  verifica a campione.)*
- [x] Dune o artefatto: le ondulazioni che seguono la nave invece del fondale — 2026-12-02
  *(aggiunto il 2026-12-02: Technical Advisory, Marine Geoscience e Project
  Management erano a pari merito con quattro articoli, vinceva Technical
  Advisory per ordine, e non aveva voci in arretrato. L'esempio è un campo di
  «dune» alto 15 cm, conforme alla S-44, con passo di 13,5 m sulle linee
  verso nord-ovest e 20,4 m su quelle verso sud-est: un residuo di heave al
  periodo d'incontro. Non riprende il witnessing, che separa il roll dalla
  velocità del suono di traverso alla linea, né il profilo di velocità del
  suono, che riguarda la rifrazione, né la due diligence, che riguarda la
  copertura di un cavo su sand wave vere.)*
- [x] Trenta o quaranta kPa: il valore caratteristico di uno strato e la domanda che lo decide — 2026-12-16
  *(aggiunto il 2026-12-16: Technical Advisory, Marine Geoscience e Project
  Management erano a pari merito con cinque articoli, vinceva Technical
  Advisory per ordine, e non aveva voci in arretrato. L'esempio sono otto CPT
  nello stesso strato con media 45 kPa: media prudente 39,9 per una
  fondazione a gravità, 5° percentile 29,8 per un mudmat fra le prove, il 25%
  in meno. Non riprende la seconda opinione, che tarava una velocità sui CPT,
  né la deriva dello zero, che riguarda un errore della misura, né il
  controllo a campione, che riguarda attributi e non un parametro continuo.
  I numeri di clausola di EN 1997-1 non sono stati citati perché le fonti
  consultate non concordavano e il testo originale non è stato letto.)*

### Marine Geoscience — 6 articoli pubblicati
- [x] Spaziatura delle linee: che cosa non si vede fra una linea e l'altra — 2026-10-26
  *(pubblicato come "la striscia in cui un masso non si vede": l'esempio è
  l'ombra del side scan che si accorcia vicino alla linea. Non riprende il
  crossline check, che riguarda l'accordo verticale agli incroci, né il
  witnessing, che riguarda il roll sui fasci esterni.)*
- [x] Un profilo di velocità del suono scaduto, e come si riconosce dai dati — 2026-11-16
  *(il witnessing spiega già che un errore di velocità del suono incurva i
  bordi dello swath e si distingue dal roll con passate reciproche. Questo
  articolo non lo rifà: l'esempio è un termoclino che scende durante la
  giornata senza che la sonda al trasduttore lo veda, e la firma nel tempo –
  cresce con le ore dal profilo, torna a zero con il profilo nuovo.)*
- [x] La marea del porto: l'errore di un mareografo a 25 km dal rilievo — 2026-12-04
  *(aggiunto il 2026-12-04: Marine Geoscience e Project Management erano a
  pari merito con quattro articoli, vinceva Marine Geoscience per ordine, e
  non aveva voci in arretrato. L'esempio è una riduzione con la marea di un
  porto a 25 km, con alta marea 20 minuti più tardi ed escursione del 10%
  maggiore nell'area: errore fino a 0,30 m, il 54% della TVU Order 1a a 20 m.
  Non riprende il crossline check, che riguarda l'accordo verticale agli
  incroci, né il profilo di velocità del suono, che riguarda la rifrazione,
  né l'accettazione della mobilitazione, che usa il mareografo solo per
  l'immersione dei trasduttori; lo zero idrografico dell'area resta fuori.)*
- [x] Cinque sounding per cella: la profondità a cui una griglia da 1 m smette di reggere — 2026-12-18
  *(aggiunto il 2026-12-18: Marine Geoscience e Project Management erano a
  pari merito con cinque articoli, vinceva Marine Geoscience per ordine, e
  non aveva voci in arretrato. L'esempio è un tracciato da 20 a 100 m con una
  griglia di 1 m e 5 sounding nel 95% delle celle, rilevato a 4,5 nodi: oltre
  i 57 m il requisito non si rispetta, sul 54% del tracciato, e a 60 m una
  media di 6,6 sounding per m² lascia il 12% delle celle a 4. Non riprende la
  spaziatura delle linee, che riguarda l'ombra del side scan sotto la linea e
  cita l'impronta del multibeam solo alla verticale, né il crossline check,
  che riguarda l'accordo verticale. Fonte verificata: NOAA HSSD versione
  2026.0.02, paragrafi 6.4 e 6.9; il mese di edizione non compare sul
  documento e non è stato citato.)*

### Project Management — 6 articoli pubblicati
- [x] Le interfacce fra contractor: dove si rompono e chi le tiene — 2026-10-16
  *(tratta la stessa parola con due significati in due contratti separati. Non
  si sovrappone alla readiness review, che riapre una voce chiusa su una
  revisione di documento, né al critical path, che riguarda il meteo.)*
- [x] Dove i path paralleli si incontrano: la probabilità di una milestone — 2026-10-28
  *(aggiunto il 2026-10-28: Project Management era la linea con meno articoli
  e non aveva voci in arretrato. L'esempio è il merge bias – tre path
  all'80% che danno una milestone al 56% – e il float che non misura la coda
  della durata. Non riprende il critical path, che è deterministico e
  riguarda quale path vincola quando cambia l'assunzione sul meteo.)*
- [x] Un SPI che torna a 1: il ritardo che l'earned value smette di vedere — 2026-11-25
  *(aggiunto il 2026-11-25: Project Management era l'unica linea con tre
  articoli e non aveva voci in arretrato. L'esempio è una campagna di 10
  settimane che ne dura 13, con un SPI di 0,98 alla dodicesima settimana e
  un SPI(t) di 0,79. Non riprende il critical path, che riguarda durate e
  float, né il merge bias, che riguarda probabilità, né la coda fra
  acquisizione e processing, che riguarda l'attesa fra due fasi: qui si
  tratta di come un indice di avanzamento misura il ritardo.)*
- [x] Il 63% del tempo non è una finestra: la durata delle operazioni che non si interrompono — 2026-12-09
  *(aggiunto il 2026-12-09: Project Management era l'unica linea con quattro
  articoli e non aveva voci in arretrato. L'esempio è una campagna di otto
  sondaggi da 36 ore continue con limite Hs 1,5 m e operatività del 63%: 19
  giorni nel programma, 27 di media simulati sulla serie oraria, 47 con il
  periodo di riferimento doppio. Non riprende il critical path, che usa la
  percentuale di operatività per decidere quale path vincola, né il merge
  bias, che riguarda probabilità di path paralleli: qui si tratta della
  persistenza e del blocco che non si interrompe.)*
- [x] Due acquisizioni, una nave: il float che un programma livellato non vede — 2026-12-23
  *(preparato il 2026-12-21 e pubblicato il 2026-12-23: Project Management era
  l'unica linea con cinque articoli e non aveva voci in arretrato. L'esempio
  è una nave geofisica con due acquisizioni in sequenza e una milestone al
  giorno 60: il programma livellato mostra 12 giorni di float dove ce ne sono
  2, e 5 giorni di meteo ne costano 3 alla milestone. Non riprende il critical
  path, che cambia per un'assunzione sul meteo, né il merge bias, che riguarda
  probabilità: qui manca un legame fra due attività sulla stessa nave.)*

## Che cosa si consegna per ogni articolo

Tre cose, non una: il testo italiano, il testo inglese, e il **post LinkedIn
nelle due lingue** in `post-linkedin.md`. Un articolo senza post resta senza
lettori, perche' il profilo LinkedIn e' l'unico canale di distribuzione del
sito. Su LinkedIn pubblica l'utente, non il generatore: il post va solo
preparato e lasciato pronto da copiare.

## Regole di contenuto

Valgono quelle di `CLAUDE.md`, in particolare: ogni numero va **ricalcolato**,
non riletto; i dataset degli esempi sono sintetici e la didascalia lo dichiara;
ogni affermazione tecnica va difesa dall'obiezione più ovvia; e ogni articolo
dichiara il proprio `topic`, altrimenti resta isolato dalla rete di link.
