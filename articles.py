# -*- coding: utf-8 -*-
"""Contenuto degli articoli Insights.

Ogni articolo esiste in entrambe le lingue. Per aggiungerne uno nuovo,
copiare la struttura e aggiungerlo in testa alla lista ARTICLES
(l'ordine della lista è l'ordine di pubblicazione, dal più recente).
"""

FIG_ORIGIN = '__FIG_ORIGIN__'
FIG_LINES = '__FIG_LINES__'
FIG_TVU = '__FIG_TVU__'
FIG_MAP = '__FIG_MAP__'
FIG_WORK = '__FIG_WORK__'
FIG_SWAP = '__FIG_SWAP__'

ARTICLES = [
    {
        'id': 'ore-di-riposo',
        'topic': 'excellence',
        'date': '2026-12-23',
        'slug': {'it': 'turni-e-ore-di-riposo',
                 'en': 'shifts-and-hours-of-rest'},
        'title': {
            'it': 'Dodici ore di turno, sette di margine: il riposo che una campagna 24 ore su 24 dà per scontato',
            'en': 'Twelve-hour shifts, seven hours of margin: the rest a 24-hour campaign takes for granted',
        },
        'meta_title': {
            'it': 'Turni di 12 ore e ore di riposo a bordo | Insights',
            'en': '12-hour shifts and hours of rest on board | Insights',
        },
        'desc': {
            'it': ("Perché un turno di 12 ore per sette giorni lascia solo 7 ore di margine sul riposo minimo "
                   "settimanale, quali posizioni a bordo scendono sotto con un registro giornaliero in regola, e "
                   "che cosa chiedere in gara."),
            'en': ("Why a 12-hour shift worked seven days a week leaves only 7 hours of margin on the weekly "
                   "minimum rest, which positions on board fall below it with a compliant daily record, and what "
                   "to ask for in the tender."),
        },
        'abstract': {
            'it': ("Due turni di 12 ore coprono la giornata e lasciano 84 ore di riposo alla settimana, contro un "
                   "minimo di 77. Il passaggio di consegne consuma metà del margine. In un esempio sintetico "
                   "il party chief riposa 10,5 ore ogni giorno, sopra il minimo giornaliero di 10, e a fine "
                   "settimana è sotto di 3,5."),
            'en': ("Two 12-hour shifts cover the day and leave 84 hours of rest a week, against a minimum of 77. "
                   "The handover uses up half of that margin. In an illustrative example the party chief rests "
                   "10.5 hours every day, above the daily minimum of 10, and ends the week 3.5 hours short."),
        },
        'body': {
            'it': """
<p class="lede">L'offerta per un rilievo geofisico di 28 giorni, 24 ore su 24, prevede due turni di dodici ore. Il registro delle ore di riposo è in regola ogni giorno: nessuno scende sotto le dieci ore. Eppure il party chief, a fine settimana, ha riposato 3,5 ore meno del minimo settimanale, e il tecnico della strumentazione può essere chiamato fuori turno tre volte in sette giorni, non quattro.</p>

<p>Questo articolo mostra quanto margine lascia un turno di dodici ore, che cosa lo consuma posizione per posizione, perché il controllo giornaliero non lo vede, a chi si applicano i limiti e che cosa chiedere in gara.</p>

<h2>Due limiti, e il secondo è più stretto</h2>

<p>La Maritime Labour Convention (MLC) fissa il riposo minimo dei marittimi con due limiti che valgono insieme: dieci ore in qualsiasi periodo di 24 ore, e 77 ore in qualsiasi periodo di sette giorni. Settantasette diviso sette fa undici. Chi riposa dieci ore al giorno rispetta il primo limite e, a fine settimana, è a 70: sette ore sotto il secondo.</p>

<p>Un turno di dodici ore ne lascia altre dodici, cioè 84 alla settimana. Il margine sul minimo è di sette ore: un'ora al giorno. Qualsiasi attività che cade fuori dal turno – il passaggio di consegne, una riunione, una chiamata per un guasto – si paga con quell'ora.</p>

<div class="pull"><strong>7 ore</strong><span>il margine settimanale di un turno di dodici ore sul riposo minimo di 77, prima di contare il passaggio di consegne</span></div>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da un progetto reale. Il turno di giorno va dalle 06:00 alle 18:00, quello di notte dalle 18:00 alle 06:00, sette giorni su sette. Chi passa le consegne arriva un quarto d'ora prima e va via un quarto d'ora dopo: mezz'ora al giorno. Quattro posizioni a bordo:</p>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Il surveyor del turno di giorno.</strong><span class="t"> Fuori turno ha solo il passaggio di consegne.</span></span></li>
  <li><span class="k">02</span><span><strong>Il surveyor del turno di notte.</strong><span class="t"> Al passaggio di consegne si aggiungono, nella stessa settimana ma in due giorni diversi, un'esercitazione di emergenza e una riunione di sicurezza, un'ora ciascuna. Si tengono di giorno, quando chi lavora di notte riposa.</span></span></li>
  <li><span class="k">03</span><span><strong>Il party chief.</strong><span class="t"> Lavora nel turno di giorno. Dopo il passaggio di consegne serale scrive il rapporto giornaliero e fa la chiamata con l'ufficio: un'altra ora, tutti i giorni.</span></span></li>
  <li><span class="k">04</span><span><strong>Il tecnico della strumentazione.</strong><span class="t"> È uno solo, lavora nel turno di giorno e non ha nessuno a cui passare le consegne. Se qualcosa si guasta di notte viene chiamato: nell'esempio ogni chiamata dura due ore, dalle 20:00 alle 22:00.</span></span></li>
</ul>

<div class="tablewrap">
<table>
<thead>
<tr><th>Posizione</th><th class="num">Ore fuori turno in 7 giorni</th><th class="num">Riposo minimo in 24 ore</th><th class="num">Riposo in 7 giorni</th><th class="num">Margine su 77 ore</th></tr>
</thead>
<tbody>
<tr><td>Solo il turno, 12 ore</td><td class="num">0</td><td class="num">12</td><td class="num">84</td><td class="num">+7</td></tr>
<tr><td>Surveyor, turno di giorno</td><td class="num">3,5</td><td class="num">11,5</td><td class="num">80,5</td><td class="num">+3,5</td></tr>
<tr><td>Surveyor, turno di notte</td><td class="num">5,5</td><td class="num">10,5</td><td class="num">78,5</td><td class="num">+1,5</td></tr>
<tr><td>Party chief</td><td class="num">10,5</td><td class="num">10,5</td><td class="num">73,5</td><td class="num"><strong>–3,5</strong></td></tr>
<tr><td>Tecnico unico, 3 chiamate</td><td class="num">6</td><td class="num">10</td><td class="num">78</td><td class="num">+1</td></tr>
<tr><td>Tecnico unico, 4 chiamate</td><td class="num">8</td><td class="num">10</td><td class="num">76</td><td class="num"><strong>–1</strong></td></tr>
</tbody>
</table>
</div>

<p>La terza colonna non segnala niente: tutte le posizioni hanno almeno dieci ore di riposo ogni 24. Il party chief ne ha 10,5 tutti i giorni, e proprio per questo è sotto il minimo tutte le settimane: gliene servirebbero undici di media. Non è un'emergenza né un imprevisto: è scritto nell'organizzazione del lavoro dal primo giorno di campagna.</p>

<h2>Sette giorni qualsiasi, non la settimana del registro</h2>

<p>Il testo della convenzione parla di qualsiasi periodo di sette giorni, non della settimana del calendario. La differenza conta per le chiamate, che arrivano a gruppi: un'apparecchiatura che dà problemi li dà per più notti di seguito. Nell'esempio il tecnico viene chiamato quattro notti consecutive, dal quinto all'ottavo giorno di campagna:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Periodo di sette giorni</th><th class="num">Chiamate</th><th class="num">Riposo (ore)</th><th class="num">Margine su 77 ore</th></tr>
</thead>
<tbody>
<tr><td>Prima settimana, giorni 1–7</td><td class="num">3</td><td class="num">78</td><td class="num">+1</td></tr>
<tr><td>Seconda settimana, giorni 8–14</td><td class="num">1</td><td class="num">82</td><td class="num">+5</td></tr>
<tr><td>A cavallo delle due, giorni 5–11</td><td class="num">4</td><td class="num">76</td><td class="num"><strong>–1</strong></td></tr>
</tbody>
</table>
</div>

<p>Un registro che somma le ore per settimana di calendario riporta due settimane in regola. Il periodo che non lo è sta a cavallo, e si trova solo con una somma mobile, ricalcolata ogni giorno sui sette precedenti.</p>

<p>Il rimedio esiste e costa poco, se si applica in tempo: dopo la terza chiamata il tecnico comincia il turno successivo un'ora più tardi, e la quarta diventa possibile. Dopo la quarta è tardi, perché i sette giorni appena trascorsi sono già a 76.</p>

<h2>Anche l'orario di un'esercitazione conta</h2>

<p>La convenzione ammette di dividere il riposo in due periodi al massimo, e uno dei due deve durare almeno sei ore. Il surveyor di notte riposa dalle 06:15 alle 17:45. Se l'esercitazione di un'ora comincia alle 11:30, gli restano 5 ore e 15 minuti prima e altrettanto dopo: 10,5 ore in tutto, sopra il minimo, ma nessun blocco da sei. Per lasciargliene uno, l'esercitazione deve cominciare entro le 10:45 oppure non prima delle 12:15. La stessa convenzione chiede che le esercitazioni disturbino il riposo il meno possibile: con due turni, l'orario comodo per chi lavora di giorno cade a metà del sonno di chi lavora di notte.</p>

<h2>Le obiezioni</h2>

<p>La prima: surveyor e tecnici non sono marittimi, e quei limiti non li riguardano. È l'obiezione più seria, e in parte è fondata. La convenzione definisce marittimo chiunque lavori a qualsiasi titolo a bordo, ma lascia i casi dubbi allo Stato di bandiera. La guida britannica, per esempio, esclude i tecnici offshore specializzati il cui luogo di lavoro principale è a terra e chi, come un surveyor, è a bordo in modo occasionale e per poco tempo; precisa però che a decidere non è la qualifica, ma il tempo passato a bordo. Ne segue che sulla stessa nave il limite può valere per l'ufficiale di guardia e non per chi controlla il dato alle quattro del mattino. È una ragione per scriverlo nel contratto, non per ignorarlo: la stanchezza non dipende dalla definizione.</p>

<p>La seconda: dentro il turno ci sono le pause, e vanno contate come riposo. Le pause brevi no: la convenzione le esclude. Un'ora di pasto del tutto libera è un caso discutibile. Chi riposa in un solo blocco, come il party chief, potrebbe contarla come secondo periodo, e nell'esempio tornerebbe in regola; ma va accettata dallo Stato di bandiera, qualcuno deve coprire la posizione in quell'ora, e il registro deve riportarla. Per il tecnico già chiamato nella notte sarebbe un terzo periodo, e ne sono ammessi due.</p>

<p>La terza: si è sempre lavorato così. Dove lo Stato di bandiera ha scelto l'altra forma ammessa dalla convenzione, il massimo di ore di lavoro, il limite è di 72 ore in sette giorni, e dodici ore al giorno ne fanno 84: il turno è fuori già sulla carta. Le eccezioni sono possibili, ma attraverso norme nazionali o contratti collettivi autorizzati o registrati, non per consuetudine. La domanda da fare è quale delle due forme applica la bandiera della nave offerta, e con quali eccezioni.</p>

<p>La quarta: una persona in più costa, e a bordo le cuccette sono contate. È vero, e non sempre serve. Per il party chief basta spostare dentro il turno l'ora del rapporto e della chiamata: resta il passaggio di consegne, e il riposo risale a 80,5 ore. Per il tecnico la scelta è fra una seconda persona e un limite alle chiamate, e il limite ha un prezzo: a margine esaurito, un guasto alle 19:00 aspetta le 06:00, undici ore. È una decisione legittima in entrambi i sensi, purché la si prenda in gara e non quella notte.</p>

<h2>Che cosa chiedere in gara e a bordo</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La tabella delle ore per posizione, con le attività fuori turno.</strong><span class="t"> Passaggio di consegne, rapporti, riunioni, esercitazioni: per ogni posizione, il riposo in 24 ore e in sette giorni. Un organigramma con due turni non basta.</span></span></li>
  <li><span class="k">02</span><span><strong>Gli stessi limiti per tutti a bordo.</strong><span class="t"> Una clausola che applichi il riposo minimo anche a chi, per la bandiera della nave, non è marittimo: personale di rilievo, subappaltatori, rappresentante del committente.</span></span></li>
  <li><span class="k">03</span><span><strong>L'elenco delle posizioni coperte da una persona sola.</strong><span class="t"> Per ciascuna, quante chiamate fuori turno sono sostenibili in sette giorni e che cosa si ferma quando il margine è finito.</span></span></li>
  <li><span class="k">04</span><span><strong>La somma mobile su sette giorni nel registro.</strong><span class="t"> Aggiornata ogni giorno, con il margine residuo per persona. È il numero che dice in anticipo chi non può essere chiamato stanotte.</span></span></li>
  <li><span class="k">05</span><span><strong>Il recupero deciso prima della chiamata che porta sotto il minimo.</strong><span class="t"> Chi autorizza un inizio di turno ritardato, e chi copre quell'ora.</span></span></li>
</ul>

<p>La seconda voce riguarda anche il committente. Un rappresentante a bordo da solo, su una campagna che lavora 24 ore su 24, è nella stessa posizione del tecnico: dodici ore di turno e una chiamata ogni volta che di notte serve una decisione.</p>

<h2>Il punto di fondo</h2>

<p>Due turni di dodici ore coprono la giornata e lasciano un'ora al giorno di margine sul riposo minimo settimanale. È un'organizzazione che può funzionare, a condizione che quell'ora sia contata. Nell'esempio il passaggio di consegne ne prende metà, il rapporto serale porta il party chief sotto il minimo ogni settimana, e il registro giornaliero resta in regola dall'inizio alla fine. Il controllo che lo rileva è una somma su sette giorni, e si può fare sull'offerta, prima che la nave parta.</p>

<h3>Riferimenti</h3>

<ul>
  <li>International Labour Organization, <em>Maritime Labour Convention, 2006</em>, testo consolidato con gli emendamenti del 2018: articolo II, paragrafi 1(f) e 3, per la definizione di marittimo e i casi dubbi; Standard A2.3, paragrafi 1, 2, 5, 6, 7, 8 e 13, per i limiti, le pause brevi, la divisione del riposo, le esercitazioni, le chiamate e le eccezioni.</li>
  <li>UK Maritime and Coastguard Agency, MGN 471 (M) Amendment 2, <em>Maritime Labour Convention, 2006: Definitions</em>, giugno 2025: per chi è escluso dalla definizione di marittimo nell'interpretazione britannica.</li>
  <li>Su questo sito: <em>Che cosa decide in giornata un rappresentante a bordo: il tratto da rifare prima di lasciare l’area</em>, per le decisioni che non possono aspettare il mattino.</li>
</ul>

<div class="callout">
  <p>CLEGAR rilegge offerte e piani operativi per conto del committente, compresa l'organizzazione dei turni. Se state valutando l'organico proposto per una campagna 24 ore su 24, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The offer for a 28-day geophysical survey, working 24 hours a day, is based on two twelve-hour shifts. The record of hours of rest is compliant every day: nobody drops below ten hours. Yet by the end of the week the party chief has rested 3.5 hours less than the weekly minimum, and the equipment technician can be called out three times in seven days, not four.</p>

<p>This article shows how much margin a twelve-hour shift leaves, what uses it up position by position, why the daily check does not see it, who the limits apply to, and what to ask for in the tender.</p>

<h2>Two limits, and the second is tighter</h2>

<p>The Maritime Labour Convention (MLC) sets seafarers' minimum rest through two limits that apply together: ten hours in any 24-hour period, and 77 hours in any seven-day period. Seventy-seven divided by seven is eleven. Someone who rests ten hours a day meets the first limit and, by the end of the week, has reached 70: seven hours short of the second.</p>

<p>A twelve-hour shift leaves another twelve, that is 84 a week. The margin over the minimum is seven hours: one hour a day. Anything that falls outside the shift – the handover, a meeting, a call-out for a fault – is paid for out of that hour.</p>

<div class="pull"><strong>7 hours</strong><span>the weekly margin of a twelve-hour shift over the minimum rest of 77, before counting the handover</span></div>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from a real project. The day shift runs from 06:00 to 18:00, the night shift from 18:00 to 06:00, seven days a week. Those who hand over arrive a quarter of an hour early and leave a quarter of an hour late: half an hour a day. Four positions on board:</p>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The day-shift surveyor.</strong><span class="t"> Outside the shift there is only the handover.</span></span></li>
  <li><span class="k">02</span><span><strong>The night-shift surveyor.</strong><span class="t"> On top of the handover come, in the same week but on two different days, an emergency drill and a safety meeting, one hour each. They are held in the daytime, when those who work nights are resting.</span></span></li>
  <li><span class="k">03</span><span><strong>The party chief.</strong><span class="t"> Works the day shift. After the evening handover, writes the daily report and holds the call with the office: another hour, every day.</span></span></li>
  <li><span class="k">04</span><span><strong>The equipment technician.</strong><span class="t"> There is only one, working the day shift, with nobody to hand over to. If something fails at night the technician is called out: in the example each call-out lasts two hours, from 20:00 to 22:00.</span></span></li>
</ul>

<div class="tablewrap">
<table>
<thead>
<tr><th>Position</th><th class="num">Hours outside the shift in 7 days</th><th class="num">Minimum rest in 24 hours</th><th class="num">Rest in 7 days</th><th class="num">Margin over 77 hours</th></tr>
</thead>
<tbody>
<tr><td>Shift only, 12 hours</td><td class="num">0</td><td class="num">12</td><td class="num">84</td><td class="num">+7</td></tr>
<tr><td>Surveyor, day shift</td><td class="num">3.5</td><td class="num">11.5</td><td class="num">80.5</td><td class="num">+3.5</td></tr>
<tr><td>Surveyor, night shift</td><td class="num">5.5</td><td class="num">10.5</td><td class="num">78.5</td><td class="num">+1.5</td></tr>
<tr><td>Party chief</td><td class="num">10.5</td><td class="num">10.5</td><td class="num">73.5</td><td class="num"><strong>–3.5</strong></td></tr>
<tr><td>Single technician, 3 call-outs</td><td class="num">6</td><td class="num">10</td><td class="num">78</td><td class="num">+1</td></tr>
<tr><td>Single technician, 4 call-outs</td><td class="num">8</td><td class="num">10</td><td class="num">76</td><td class="num"><strong>–1</strong></td></tr>
</tbody>
</table>
</div>

<p>The third column flags nothing: every position has at least ten hours of rest in every 24. The party chief has 10.5 every day, and for that very reason is below the minimum every week: an average of eleven would be needed. This is neither an emergency nor an unforeseen event: it is written into the way the work is organised from the first day of the campaign.</p>

<h2>Any seven days, not the week in the record</h2>

<p>The text of the convention refers to any seven-day period, not to the calendar week. The difference matters for call-outs, which come in clusters: a piece of equipment that gives trouble gives it for several nights running. In the example the technician is called out on four consecutive nights, from the fifth to the eighth day of the campaign:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Seven-day period</th><th class="num">Call-outs</th><th class="num">Rest (hours)</th><th class="num">Margin over 77 hours</th></tr>
</thead>
<tbody>
<tr><td>First week, days 1–7</td><td class="num">3</td><td class="num">78</td><td class="num">+1</td></tr>
<tr><td>Second week, days 8–14</td><td class="num">1</td><td class="num">82</td><td class="num">+5</td></tr>
<tr><td>Across the two, days 5–11</td><td class="num">4</td><td class="num">76</td><td class="num"><strong>–1</strong></td></tr>
</tbody>
</table>
</div>

<p>A record that adds up hours by calendar week reports two compliant weeks. The period that is not compliant lies across them, and it is found only with a rolling sum, recomputed every day over the previous seven.</p>

<p>The remedy exists and costs little, if applied in time: after the third call-out the technician starts the next shift an hour later, and the fourth becomes possible. After the fourth it is too late, because the seven days just ended already stand at 76.</p>

<h2>The time of a drill matters too</h2>

<p>The convention allows rest to be split into two periods at most, and one of them must last at least six hours. The night surveyor rests from 06:15 to 17:45. If the one-hour drill starts at 11:30, that leaves 5 hours 15 minutes before it and the same after: 10.5 hours in all, above the minimum, but no six-hour block. To leave one, the drill has to start by 10:45 or no earlier than 12:15. The same convention asks for drills to disturb rest as little as possible: with two shifts, the time that suits those who work days falls in the middle of the sleep of those who work nights.</p>

<h2>The objections</h2>

<p>The first: surveyors and technicians are not seafarers, and those limits do not concern them. It is the most serious objection, and it is partly well founded. The convention defines a seafarer as anyone who works in any capacity on board, but leaves doubtful cases to the flag state. The UK guidance, for example, excludes specialist offshore technicians whose principal place of work is ashore and those who, like a surveyor, are on board occasionally and for a short time; it specifies, however, that what decides is not the job title but the time spent on board. It follows that on the same vessel the limit may apply to the officer of the watch and not to the person checking the data at four in the morning. That is a reason to write it into the contract, not to ignore it: tiredness does not depend on the definition.</p>

<p>The second: there are breaks within the shift, and they should count as rest. Short breaks do not: the convention excludes them. A mealtime hour that is entirely free is a debatable case. Someone who rests in a single block, like the party chief, might count it as a second period, and in the example would be compliant again; but the flag state has to accept it, someone has to cover the position during that hour, and the record has to show it. For the technician already called out that night it would be a third period, and two are allowed.</p>

<p>The third: it has always been done this way. Where the flag state has chosen the other form the convention allows, maximum hours of work, the limit is 72 hours in seven days, and twelve hours a day make 84: the shift is out of bounds on paper already. Exceptions are possible, but through national rules or authorised or registered collective agreements, not by custom. The question to ask is which of the two forms the flag of the vessel on offer applies, and with what exceptions.</p>

<p>The fourth: an extra person costs money, and berths on board are limited. True, and one is not always needed. For the party chief it is enough to move the hour for the report and the call inside the shift: the handover remains, and rest goes back up to 80.5 hours. For the technician the choice is between a second person and a limit on call-outs, and the limit has a price: once the margin is used up, a fault at 19:00 waits until 06:00, eleven hours. It is a legitimate decision either way, provided it is taken at tender stage and not that night.</p>

<h2>What to ask for in the tender and on board</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The table of hours by position, with the activities outside the shift.</strong><span class="t"> Handover, reports, meetings, drills: for each position, the rest in 24 hours and in seven days. An organisation chart with two shifts is not enough.</span></span></li>
  <li><span class="k">02</span><span><strong>The same limits for everyone on board.</strong><span class="t"> A clause that applies the minimum rest also to those who, under the vessel's flag, are not seafarers: survey personnel, subcontractors, the client representative.</span></span></li>
  <li><span class="k">03</span><span><strong>The list of positions covered by one person only.</strong><span class="t"> For each, how many call-outs are sustainable in seven days and what stops when the margin is gone.</span></span></li>
  <li><span class="k">04</span><span><strong>The rolling seven-day sum in the record.</strong><span class="t"> Updated every day, with the remaining margin per person. It is the number that says in advance who cannot be called out tonight.</span></span></li>
  <li><span class="k">05</span><span><strong>Recovery decided before the call-out that breaks the minimum.</strong><span class="t"> Who authorises a delayed start of shift, and who covers that hour.</span></span></li>
</ul>

<p>The second item concerns the client too. A client representative alone on board, on a campaign working 24 hours a day, is in the same position as the technician: a twelve-hour shift and a call-out every time a decision is needed at night.</p>

<h2>The underlying point</h2>

<p>Two twelve-hour shifts cover the day and leave one hour a day of margin over the weekly minimum rest. It is an arrangement that can work, provided that hour is counted. In the example the handover takes half of it, the evening report puts the party chief below the minimum every week, and the daily record stays compliant from start to finish. The check that reveals it is a sum over seven days, and it can be done on the offer, before the vessel sails.</p>

<h3>References</h3>

<ul>
  <li>International Labour Organization, <em>Maritime Labour Convention, 2006</em>, consolidated text including the 2018 amendments: Article II, paragraphs 1(f) and 3, for the definition of seafarer and doubtful cases; Standard A2.3, paragraphs 1, 2, 5, 6, 7, 8 and 13, for the limits, short breaks, the division of rest, drills, call-outs and exceptions.</li>
  <li>UK Maritime and Coastguard Agency, MGN 471 (M) Amendment 2, <em>Maritime Labour Convention, 2006: Definitions</em>, June 2025: for who is excluded from the definition of seafarer in the UK interpretation.</li>
  <li>On this site: <em>What a client representative decides on board within the day: the segment to rerun before leaving the area</em>, for the decisions that cannot wait until morning.</li>
</ul>

<div class="callout">
  <p>CLEGAR reviews offers and operational plans on behalf of the client, including how shifts are organised. If you are assessing the crewing proposed for a campaign working 24 hours a day, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'legame-di-risorsa',
        'topic': 'pm',
        'date': '2026-12-21',
        'slug': {'it': 'due-acquisizioni-una-nave',
                 'en': 'two-surveys-one-vessel'},
        'title': {
            'it': 'Due acquisizioni, una nave: il float che un programma livellato non vede',
            'en': 'Two surveys, one vessel: the float a levelled schedule does not see',
        },
        'meta_title': {
            'it': 'Risorse condivise, livellamento e float | Insights',
            'en': 'Shared resources, levelling and float | Insights',
        },
        'desc': {
            'it': ("Perché in un programma livellato l'attività che condivide la nave con un'altra può mostrare "
                   "12 giorni di float e averne 2, come se ne accorge il committente e che cosa chiedere nel "
                   "programma del contractor."),
            'en': ("Why in a levelled schedule an activity that shares its vessel with another can show 12 days "
                   "of float and have 2, how the client can tell, and what to ask for in the contractor's "
                   "schedule."),
        },
        'abstract': {
            'it': ("Una nave geofisica, due acquisizioni in sequenza, una milestone al giorno 60. Il programma "
                   "livellato ha le date giuste e chiude al giorno 58, ma mostra l'acquisizione nell'area con 12 "
                   "giorni di float: ne ha 2. Con 5 giorni di meteo avverso il programma non segnala niente, e "
                   "la milestone slitta di 3."),
            'en': ('One geophysical vessel, two surveys in sequence, a milestone on day 60. The levelled schedule '
                   'has the right dates and finishes on day 58, but shows the array survey with 12 days of float: '
                   'it has 2. With 5 days of adverse weather the schedule flags nothing, and the milestone slips '
                   'by 3.'),
        },
        'body': {
            'it': """
<p class="lede">Il programma di una campagna di site investigation per un parco eolico prevede due acquisizioni geofisiche con la stessa nave – l'area delle turbine e il tracciato del cavo di export – e porta la milestone di consegna al giorno 58, due giorni prima della data contrattuale. Le date sono giuste. Il float no: l'acquisizione nell'area compare con 12 giorni di float, e ne ha 2.</p>

<p>Questo articolo mostra da dove viene la differenza, quanto pesa quando il meteo allunga proprio quell'attività, che cosa rispondere alle obiezioni del contractor e che cosa chiedere nel programma che consegna.</p>

<h2>Il float si calcola sui legami, non sulle risorse</h2>

<p>Il float di un'attività è quanto può slittare senza spostare la milestone. Il software lo ricava dai legami fra le attività: calcola le date più anticipate possibili andando avanti dall'inizio, quelle più tardive possibili andando indietro dalla milestone, e prende la differenza. Una nave assegnata a due attività non è un legame. La guida della GAO statunitense sulla valutazione dei programmi lo dice in modo esplicito: il metodo del critical path assume risorse illimitate, anche quando al programma sono state assegnate le risorse.</p>

<p>Il livellamento delle risorse corregge le date: sposta in avanti una delle due attività finché la nave non è libera. Non aggiunge però un legame, e il float continua a essere calcolato come se le due attività fossero indipendenti. La stessa guida elenca le risorse livellate fra le cause di valori di total float fuorvianti, che portano a sbagliare quale sequenza di attività decide la data di fine. L'esempio che segue mostra in quale punto.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da un progetto reale. Una nave geofisica, due acquisizioni: l'area delle turbine in 18 giorni, il tracciato del cavo di export in 14, con un giorno di transito fra l'una e l'altra. Dall'acquisizione nell'area dipendono un processing preliminare di 8 giorni, su cui si posizionano i punti della campagna geotecnica, e la campagna geotecnica stessa, 22 giorni con un'altra nave e un altro contractor. Dall'acquisizione sul tracciato dipendono il report del tracciato, 10 giorni, e l'ingegneria del tracciato, 15. Servono entrambi i rami per la milestone – i dati per il ground model – fissata in contratto al giorno 60.</p>

<p>Senza contare la nave, i due rami partono insieme al giorno 0 e durano 48 e 39 giorni: la milestone cadrebbe al giorno 48. Con una nave sola, le due acquisizioni si fanno una dopo l'altra. Se si comincia dall'area, il tracciato si acquisisce dal giorno 19 al 33 e il suo ramo si chiude al giorno 58. Se si comincia dal tracciato, l'area si acquisisce dal giorno 15 al 33 e il suo ramo si chiude al giorno 63, tre giorni dopo la data contrattuale. L'ordine non è indifferente: vale cinque giorni.</p>

<p>Il programma del contractor è livellato e ha scelto l'ordine giusto: prima l'area, milestone al giorno 58. La tabella confronta il float di ogni attività in tre versioni dello stesso programma: senza tener conto della nave, livellato, e con la sequenza della nave scritta come legame, cioè l'acquisizione sul tracciato che comincia un giorno dopo la fine di quella nell'area.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Attività</th><th class="num">Durata (giorni)</th><th class="num">Float senza la nave</th><th class="num">Float nel programma livellato</th><th class="num">Float con il legame di risorsa</th></tr>
</thead>
<tbody>
<tr><td>Acquisizione nell'area</td><td class="num">18</td><td class="num">12</td><td class="num">12</td><td class="num">2</td></tr>
<tr><td>Processing preliminare dell'area</td><td class="num">8</td><td class="num">12</td><td class="num">12</td><td class="num">12</td></tr>
<tr><td>Campagna geotecnica</td><td class="num">22</td><td class="num">12</td><td class="num">12</td><td class="num">12</td></tr>
<tr><td>Acquisizione sul tracciato</td><td class="num">14</td><td class="num">21</td><td class="num">2</td><td class="num">2</td></tr>
<tr><td>Report del tracciato</td><td class="num">10</td><td class="num">21</td><td class="num">2</td><td class="num">2</td></tr>
<tr><td>Ingegneria del tracciato</td><td class="num">15</td><td class="num">21</td><td class="num">2</td><td class="num">2</td></tr>
<tr><td><strong>Milestone prevista (giorno)</strong></td><td class="num"></td><td class="num"><strong>48</strong></td><td class="num"><strong>58</strong></td><td class="num"><strong>58</strong></td></tr>
</tbody>
</table>
</div>

<p>Il livellamento corregge la data della milestone e il float del ramo del tracciato, che ora parte al giorno 19. Non corregge il float dell'acquisizione nell'area, che resta a 12 giorni, perché nel programma nessun legame la collega all'attività che la segue sulla nave. Eppure è lei a decidere quando comincia l'acquisizione sul tracciato, e quindi quando si chiude il ramo che vincola la milestone. Il critical path vero è acquisizione nell'area, transito, acquisizione sul tracciato, report e ingegneria: 58 giorni. Nel programma livellato quel path comincia al giorno 19, senza un predecessore che spieghi perché non comincia prima.</p>

<div class="pull"><strong>2 giorni</strong><span>il float reale dell'acquisizione nell'area, che il programma livellato mostra con 12</span></div>

<h2>Quando il meteo allunga l'attività sbagliata</h2>

<p>L'acquisizione nell'area si fa in mare, e diciotto giorni di acquisizione in una stagione marginale si allungano facilmente di qualche giorno. La tabella confronta il ritardo della milestone che si legge nel float del programma livellato con quello che si ottiene propagando lo slittamento lungo la nave.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Slittamento dell'acquisizione nell'area (giorni)</th><th class="num">Ritardo della milestone secondo il programma</th><th class="num">Ritardo reale della milestone</th></tr>
</thead>
<tbody>
<tr><td class="num">2</td><td class="num">0</td><td class="num">0</td></tr>
<tr><td class="num">5</td><td class="num">0</td><td class="num">3</td></tr>
<tr><td class="num">8</td><td class="num">0</td><td class="num">6</td></tr>
<tr><td class="num">12</td><td class="num">0</td><td class="num">10</td></tr>
<tr><td class="num">15</td><td class="num">3</td><td class="num">13</td></tr>
</tbody>
</table>
</div>

<p>Con cinque giorni di weather standby, il 28% della durata prevista, il programma non segnala niente: l'attività ha ancora 7 giorni di float, e chi ordina le attività per float la trova fra le meno critiche. La milestone, invece, slitta di tre giorni. Il ritardo diventa visibile quando l'acquisizione sul tracciato non può partire alla data prevista, oppure al primo nuovo livellamento: a cose fatte, non quando c'era ancora il tempo di decidere qualcosa.</p>

<p>È lo stesso effetto descritto nell'articolo sul critical path che si sposta: le protezioni del progetto vanno sul path che il programma mostra. Là il path mostrato era sbagliato per un'assunzione sul meteo; qui è giusto, ma gli manca il primo tratto, ed è il tratto più esposto al meteo.</p>

<h2>Le obiezioni del contractor</h2>

<p>La prima: il planner sa benissimo che la nave è una, e l'ordine delle acquisizioni è scritto nel piano di campagna. È vero, e il problema non sta lì. Il numero che arriva nel rapporto mensile, nel registro dei rischi e nell'analisi di un ritardo è il float calcolato dal software, e il software quella conoscenza non ce l'ha.</p>

<p>La seconda: un legame di risorsa irrigidisce il programma, e se le condizioni cambiano può servire invertire l'ordine. Anche questo è vero, ed è il motivo per cui la guida GAO tratta questi legami come preferential logic – una sequenza scelta da chi pianifica, non imposta dal lavoro – e li sottopone al controllo delle modifiche del programma. Un legame che si cambia con una decisione registrata è meglio di un ordine che il software rifà a ogni livellamento con le proprie regole di priorità. E nell'esempio invertire l'ordine costa cinque giorni: è una decisione da prendere sapendolo.</p>

<p>La terza: se il margine si consuma, si chiama una seconda nave. Con una seconda nave sul tracciato, disponibile da subito, i due rami tornano indipendenti, e il float del programma senza la nave torna a essere vero. Ma per decidere se e quando chiamarla serve sapere che il margine è di due giorni, non di dodici.</p>

<h2>Che cosa chiedere nel programma</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Le risorse condivise dichiarate.</strong><span class="t"> Nave, spread, attrezzature, squadra di processing: quali attività usano la stessa risorsa, e in quale ordine.</span></span></li>
  <li><span class="k">02</span><span><strong>La sequenza di ogni risorsa condivisa scritta come legame, e contrassegnata.</strong><span class="t"> Dalla fine di un'attività all'inizio della successiva sulla stessa risorsa, con il transito come ritardo del legame, e marcata come legame di risorsa per distinguerla dai legami imposti dal lavoro.</span></span></li>
  <li><span class="k">03</span><span><strong>Nessun inizio spostato in avanti senza un legame che lo spieghi.</strong><span class="t"> Un'attività che parte più tardi di quanto consentano i suoi predecessori è il segno di un livellamento: lì c'è un float da ricalcolare.</span></span></li>
  <li><span class="k">04</span><span><strong>L'ordine alternativo e il suo costo.</strong><span class="t"> Quando due attività possono scambiarsi sulla stessa risorsa, l'offerta dice quanto vale l'ordine scelto rispetto all'altro. Nell'esempio, cinque giorni.</span></span></li>
  <li><span class="k">05</span><span><strong>Il path che vincola la milestone, legami di risorsa compresi, in ogni aggiornamento.</strong><span class="t"> Con il float di ogni attività calcolato su quel path. È lì che vanno le mitigazioni.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un programma livellato può avere tutte le date giuste e il float sbagliato. Il float si calcola dai legami, e una nave condivisa che non è scritta come legame resta fuori dal calcolo. Nell'esempio l'attività che decideva l'inizio del ramo critico compariva con 12 giorni di float invece di 2. La domanda da fare a un programma non è soltanto se rispetta la data, ma quale attività, se slitta, la sposta.</p>

<h3>Riferimenti</h3>

<ul>
  <li>U.S. Government Accountability Office, GAO-16-89G, <em>Schedule Assessment Guide: Best Practices for Project Schedules</em>, dicembre 2015: Best Practice 3, paragrafo "Resource Leveling" e nota sulla preferential logic; Best Practice 6, paragrafi "The Critical Path and the Longest Path" e "Resource Leveling and Critical Resources".</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce project management e technical assurance per campagne offshore. Se state rivedendo il programma che un contractor vi ha consegnato, o preparando i requisiti di pianificazione di una gara, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The schedule for a site investigation campaign for a wind farm has two geophysical surveys on the same vessel – the turbine array and the export cable route – and brings the delivery milestone in on day 58, two days ahead of the contractual date. The dates are right. The float is not: the array survey is shown with 12 days of float, and it has 2.</p>

<p>This article shows where the difference comes from, how much it weighs when weather lengthens exactly that activity, how to answer the contractor's objections, and what to ask for in the schedule the contractor delivers.</p>

<h2>Float is computed from links, not from resources</h2>

<p>An activity's float is how far it can slip without moving the milestone. The software derives it from the links between activities: it computes the earliest dates working forward from the start, the latest dates working back from the milestone, and takes the difference. A vessel assigned to two activities is not a link. The US GAO's guide to assessing schedules says so explicitly: the critical path method assumes unlimited resources, even when the schedule has been resource loaded.</p>

<p>Resource levelling corrects the dates: it pushes one of the two activities forward until the vessel is free. It does not add a link, however, and float goes on being computed as if the two activities were independent. The same guide lists levelled resources among the causes of misleading total float values, which lead to the wrong sequence of activities being taken as the one that drives the finish date. The example below shows where.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from a real project. One geophysical vessel, two surveys: the turbine array in 18 days, the export cable route in 14, with one day of transit between them. The array survey feeds a preliminary processing of 8 days, on which the geotechnical locations are positioned, and then the geotechnical campaign itself, 22 days with another vessel and another contractor. The route survey feeds the route report, 10 days, and route engineering, 15. Both branches are needed for the milestone – the data for the ground model – set in the contract for day 60.</p>

<p>Leaving the vessel out, the two branches start together on day 0 and last 48 and 39 days: the milestone would fall on day 48. With a single vessel, the two surveys are run one after the other. Starting with the array, the route is surveyed from day 19 to day 33 and its branch closes on day 58. Starting with the route, the array is surveyed from day 15 to day 33 and its branch closes on day 63, three days after the contractual date. The order is not indifferent: it is worth five days.</p>

<p>The contractor's schedule is levelled and has chosen the right order: the array first, milestone on day 58. The table compares the float of each activity in three versions of the same schedule: without the vessel, levelled, and with the vessel's sequence written as a link, that is the route survey starting one day after the array survey ends.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Activity</th><th class="num">Duration (days)</th><th class="num">Float without the vessel</th><th class="num">Float in the levelled schedule</th><th class="num">Float with the resource link</th></tr>
</thead>
<tbody>
<tr><td>Array survey</td><td class="num">18</td><td class="num">12</td><td class="num">12</td><td class="num">2</td></tr>
<tr><td>Preliminary array processing</td><td class="num">8</td><td class="num">12</td><td class="num">12</td><td class="num">12</td></tr>
<tr><td>Geotechnical campaign</td><td class="num">22</td><td class="num">12</td><td class="num">12</td><td class="num">12</td></tr>
<tr><td>Route survey</td><td class="num">14</td><td class="num">21</td><td class="num">2</td><td class="num">2</td></tr>
<tr><td>Route report</td><td class="num">10</td><td class="num">21</td><td class="num">2</td><td class="num">2</td></tr>
<tr><td>Route engineering</td><td class="num">15</td><td class="num">21</td><td class="num">2</td><td class="num">2</td></tr>
<tr><td><strong>Forecast milestone (day)</strong></td><td class="num"></td><td class="num"><strong>48</strong></td><td class="num"><strong>58</strong></td><td class="num"><strong>58</strong></td></tr>
</tbody>
</table>
</div>

<p>Levelling corrects the milestone date and the float of the route branch, which now starts on day 19. It does not correct the float of the array survey, which stays at 12 days, because no link in the schedule ties it to the activity that follows it on the vessel. Yet it is the array survey that decides when the route survey starts, and so when the branch that drives the milestone closes. The true critical path is array survey, transit, route survey, report and engineering: 58 days. In the levelled schedule that path starts on day 19, with no predecessor to explain why it does not start earlier.</p>

<div class="pull"><strong>2 days</strong><span>the real float of the array survey, which the levelled schedule shows with 12</span></div>

<h2>When weather lengthens the wrong activity</h2>

<p>The array survey is done at sea, and eighteen days of acquisition in a marginal season easily stretch by a few days. The table compares the milestone delay read from the float in the levelled schedule with the delay obtained by carrying the slip along the vessel.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Slip of the array survey (days)</th><th class="num">Milestone delay according to the schedule</th><th class="num">Actual milestone delay</th></tr>
</thead>
<tbody>
<tr><td class="num">2</td><td class="num">0</td><td class="num">0</td></tr>
<tr><td class="num">5</td><td class="num">0</td><td class="num">3</td></tr>
<tr><td class="num">8</td><td class="num">0</td><td class="num">6</td></tr>
<tr><td class="num">12</td><td class="num">0</td><td class="num">10</td></tr>
<tr><td class="num">15</td><td class="num">3</td><td class="num">13</td></tr>
</tbody>
</table>
</div>

<p>With five days of weather standby, 28% of the planned duration, the schedule flags nothing: the activity still has 7 days of float, and anyone ranking activities by float finds it among the least critical. The milestone, meanwhile, slips by three days. The delay becomes visible when the route survey cannot start on its planned date, or at the next re-levelling: after the fact, not while there was still time to decide something.</p>

<p>It is the same effect described in the article on the critical path that moves: the project's protections go on the path the schedule shows. There the path shown was wrong because of an assumption about weather; here it is right, but its first stretch is missing, and that is the stretch most exposed to weather.</p>

<h2>The contractor's objections</h2>

<p>The first: the planner knows perfectly well there is one vessel, and the order of the surveys is written in the campaign plan. True, and that is not where the problem lies. The number that reaches the monthly report, the risk register and the analysis of a delay is the float computed by the software, and the software does not have that knowledge.</p>

<p>The second: a resource link makes the schedule rigid, and if conditions change it may be necessary to reverse the order. That is also true, and it is why the GAO guide treats such links as preferential logic – a sequence chosen by the planner, not imposed by the work – and subjects them to schedule change control. A link changed by a recorded decision is better than an order the software redoes at every levelling run with its own priority rules. And in the example reversing the order costs five days: it is a decision to take knowing that.</p>

<p>The third: if the margin is used up, a second vessel is called in. With a second vessel on the route, available from the start, the two branches become independent again, and the float of the schedule without the vessel becomes true again. But deciding whether and when to call it in requires knowing that the margin is two days, not twelve.</p>

<h2>What to ask for in the schedule</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Shared resources declared.</strong><span class="t"> Vessel, spread, equipment, processing team: which activities use the same resource, and in what order.</span></span></li>
  <li><span class="k">02</span><span><strong>The sequence on every shared resource written as a link, and flagged.</strong><span class="t"> From the finish of one activity to the start of the next on the same resource, with the transit as the link's lag, and marked as a resource link to tell it apart from the links imposed by the work.</span></span></li>
  <li><span class="k">03</span><span><strong>No start pushed forward without a link to explain it.</strong><span class="t"> An activity that starts later than its predecessors allow is the sign of levelling: there is a float to recompute there.</span></span></li>
  <li><span class="k">04</span><span><strong>The alternative order and its cost.</strong><span class="t"> When two activities can swap places on the same resource, the offer states what the chosen order is worth against the other. In the example, five days.</span></span></li>
  <li><span class="k">05</span><span><strong>The path driving the milestone, resource links included, at every update.</strong><span class="t"> With the float of each activity computed on that path. That is where mitigation goes.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A levelled schedule can have all the right dates and the wrong float. Float is computed from links, and a shared vessel that is not written as a link stays out of the calculation. In the example the activity that decided the start of the critical branch was shown with 12 days of float instead of 2. The question to put to a schedule is not only whether it meets the date, but which activity, if it slips, moves it.</p>

<h3>References</h3>

<ul>
  <li>U.S. Government Accountability Office, GAO-16-89G, <em>Schedule Assessment Guide: Best Practices for Project Schedules</em>, December 2015: Best Practice 3, section "Resource Leveling" and note on preferential logic; Best Practice 6, sections "The Critical Path and the Longest Path" and "Resource Leveling and Critical Resources".</li>
</ul>

<div class="callout">
  <p>CLEGAR provides project management and technical assurance for offshore campaigns. If you are reviewing the schedule a contractor has delivered to you, or preparing the planning requirements for a tender, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'densita-multibeam',
        'topic': 'geoscience',
        'date': '2026-12-18',
        'slug': {'it': 'densita-dei-sounding-multibeam',
                 'en': 'multibeam-sounding-density'},
        'title': {
            'it': 'Cinque sounding per cella: la profondità a cui una griglia da 1 m smette di reggere',
            'en': 'Five soundings per cell: the depth at which a 1 m grid stops holding up',
        },
        'meta_title': {
            'it': 'Densità multibeam e dimensione della cella | Insights',
            'en': 'Multibeam sounding density and grid cell size | Insights',
        },
        'desc': {
            'it': ("Perché un requisito di 5 sounding per cella su una griglia di 1 m è, di fatto, una velocità "
                   "massima che si stringe con la profondità, quali leve ha il contractor e quanto costano, e che "
                   "cosa scrivere nella specifica di un rilievo multibeam."),
            'en': ('Why a requirement of 5 soundings per cell on a 1 m grid is in effect a maximum speed that '
                   'tightens with depth, which levers the contractor has and what they cost, and what to write '
                   'in a multibeam survey specification.'),
        },
        'abstract': {
            'it': ("Un tracciato da 20 a 100 m, una griglia di 1 m con 5 sounding nel 95% delle celle, un "
                   "multibeam a 4,5 nodi. Oltre i 57 m il requisito non si rispetta: a 60 m la media è 6,6 "
                   "sounding per metro quadrato, ma il 12% delle celle ne ha 4. A 100 m basta una cella di 2 m, "
                   "e la NOAA ne prevede una di 4."),
            'en': ('A route from 20 to 100 m, a 1 m grid with 5 soundings in 95% of cells, a multibeam at 4.5 '
                   'knots. Beyond 57 m the requirement cannot be met: at 60 m the average is 6.6 soundings per '
                   'square metre, but 12% of cells hold 4. At 100 m a 2 m cell is enough, and NOAA provides for '
                   'a 4 m one.'),
        },
        'body': {
            'it': """
<p class="lede">La specifica di un rilievo per il tracciato di un cavo chiede un modello del fondale a celle di 1 m, con almeno 5 sounding multibeam nel 95% delle celle. Il tracciato scende da 20 a 100 m di profondità, e il requisito viene da un progetto sottocosta, dove era ragionevole. Il contractor offre un multibeam e una velocità di 4,5 nodi, e nessuno dei due documenti mette in relazione le due cose. Oltre i 57 m, a quella velocità, il requisito non si può rispettare.</p>

<p>Un requisito di densità sembra una richiesta sulla qualità del dato. È invece un limite alla velocità della nave, e un limite che si stringe con la profondità. Questo articolo mostra da dove viene, quanto pesa nell'esempio, quali leve ha il contractor e quanto costano, e che cosa scrivere nella specifica.</p>

<h2>La densità cala con il quadrato della profondità</h2>

<p>A ogni impulso un multibeam misura una fila di sounding di traverso alla rotta. Quanti ne cadono su un metro quadrato di fondale dipende da due distanze: fra due sounding della stessa fila, e fra due file successive.</p>

<p>La prima è la larghezza della fascia divisa per il numero di sounding. Con un'apertura di 60 gradi per lato la fascia è larga 2 × tan 60° × D, cioè 3,46 volte la profondità D: a parità di sounding per impulso, la distanza fra l'uno e l'altro cresce in proporzione alla profondità.</p>

<p>La seconda è la velocità della nave moltiplicata per l'intervallo fra due impulsi. Prima di emettere il successivo, il sistema deve ricevere l'eco del fascio più esterno, che a 60 gradi dalla verticale percorre una distanza obliqua doppia della profondità, all'andata e al ritorno. Con il suono a 1.500 m/s l'intervallo minimo è 4 × D / 1.500 secondi, e anche questa distanza cresce in proporzione alla profondità.</p>

<p>I sounding per metro quadrato sono l'inverso del prodotto delle due distanze, e quindi calano con il quadrato della profondità: a 100 m sono un venticinquesimo di quelli a 20 m. Una cella di dimensione fissa ne riceve sempre meno man mano che il fondale scende, e da una certa profondità in poi non ne riceve abbastanza.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da un progetto reale. Tracciato di 60 km, con la profondità che cresce in modo regolare da 20 m all'approdo a 100 m all'arrivo. Specifica: griglia a celle di 1 m su tutto il corridoio, almeno 5 sounding nel 95% delle celle. Offerta: multibeam con 512 sounding per impulso a passo costante sul fondale, apertura di 60 gradi per lato, un impulso per ciclo, 4,5 nodi, fasce di linee adiacenti sovrapposte per il 20% della larghezza. La frequenza degli impulsi è la massima consentita dal tempo di andata e ritorno del suono: un sistema reale non fa di meglio, quindi i numeri che seguono sono favorevoli al contractor.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Profondità (m)</th><th class="num">Impulsi al secondo</th><th class="num">Distanza fra le file (m)</th><th class="num">Distanza fra i sounding (m)</th><th class="num">Sounding per m²</th><th class="num">Celle sotto 5 sounding</th></tr>
</thead>
<tbody>
<tr><td class="num">20</td><td class="num">18,75</td><td class="num">0,12</td><td class="num">0,14</td><td class="num">59,7</td><td class="num">0%</td></tr>
<tr><td class="num">40</td><td class="num">9,38</td><td class="num">0,25</td><td class="num">0,27</td><td class="num">14,9</td><td class="num">0%</td></tr>
<tr><td class="num">50</td><td class="num">7,50</td><td class="num">0,31</td><td class="num">0,34</td><td class="num">9,6</td><td class="num">0%</td></tr>
<tr><td class="num">60</td><td class="num">6,25</td><td class="num">0,37</td><td class="num">0,41</td><td class="num">6,6</td><td class="num">12%</td></tr>
<tr><td class="num">70</td><td class="num">5,36</td><td class="num">0,43</td><td class="num">0,47</td><td class="num">4,9</td><td class="num">46%</td></tr>
<tr><td class="num">80</td><td class="num">4,69</td><td class="num">0,49</td><td class="num">0,54</td><td class="num">3,7</td><td class="num">74%</td></tr>
<tr><td class="num">100</td><td class="num">3,75</td><td class="num">0,62</td><td class="num">0,68</td><td class="num">2,4</td><td class="num">87%</td></tr>
</tbody>
</table>
</div>

<p>Fino a 50 m ogni cella ha almeno 6 sounding. Le celle sotto 5 sounding superano il 5% a 57 m di profondità, che sul tracciato dell'esempio si raggiungono al km 27,8. Da lì all'arrivo la griglia consegnata non può rispettare la specifica, qualunque cosa faccia chi elabora il dato.</p>

<div class="pull"><strong>54%</strong><span>del tracciato in cui la griglia da 1 m, alla velocità dell'offerta, non arriva a 5 sounding nel 95% delle celle</span></div>

<h2>La media non è il minimo</h2>

<p>A 60 m i sounding sono in media 6,6 per metro quadrato, più dei 5 richiesti, eppure il 12% delle celle non ci arriva. Il motivo è che i sounding cadono su un reticolo. Lungo la rotta le file distano 0,37 m, e un metro ne contiene 3 nel 70% delle celle e 2 nel 30%. Di traverso i sounding distano 0,41 m, e un metro ne contiene 3 nel 46% delle celle e 2 nel 54%. Dove capitano insieme due file e due sounding per fila, la cella ne ha 4: succede nel 30% × 54%, cioè nel 16% delle celle viste da una linea sola.</p>

<p>Con il 20% di sovrapposizione, un quarto del fondale è visto da due linee e riceve i sounding di entrambe: lì nessuna cella resta sotto 5. Pesata su tutto il fondale, la quota scende dal 16% al 12%, e resta più del doppio del 5% ammesso.</p>

<p>Il reticolo regolare, poi, è il caso migliore. In mare il beccheggio e l'imbardata spostano le file l'una rispetto all'altra, e una distribuzione dispersa lascia più celle povere: se i sounding cadessero del tutto a caso, con la stessa media di 6,6, quelle sotto 5 sarebbero il 21% nella parte vista da una linea sola. Il requisito si confronta con il minimo, e il minimo dipende dalla geometria, non dalla media.</p>

<h2>Le leve del contractor</h2>

<p>Per rientrare nel requisito a 100 m, la profondità peggiore del tracciato, il contractor ha quattro leve: più impulsi per ciclo, meno velocità, una fascia più stretta, una cella più grande. La tabella le confronta con l'offerta; il tempo è quello di acquisizione nel tratto profondo, a parità di corridoio, con l'offerta pari a 1.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Configurazione a 100 m</th><th class="num">Cella (m)</th><th class="num">Celle sotto 5 sounding</th><th class="num">Tempo di acquisizione</th></tr>
</thead>
<tbody>
<tr><td>Offerta: un impulso per ciclo, 60° per lato, 4,5 nodi</td><td class="num">1</td><td class="num">87%</td><td class="num">1,00</td></tr>
<tr><td>Due impulsi per ciclo, 60° per lato, 4,5 nodi</td><td class="num">1</td><td class="num">39%</td><td class="num">1,00</td></tr>
<tr><td>Due impulsi per ciclo, 60° per lato, 2,9 nodi</td><td class="num">1</td><td class="num">0%</td><td class="num">1,55</td></tr>
<tr><td>Un impulso per ciclo, 60° per lato, 1,45 nodi</td><td class="num">1</td><td class="num">0%</td><td class="num">3,10</td></tr>
<tr><td>Due impulsi per ciclo, 45° per lato, 4,5 nodi</td><td class="num">1</td><td class="num">0%</td><td class="num">1,73</td></tr>
<tr><td>Un impulso per ciclo, 60° per lato, 4,5 nodi</td><td class="num">2</td><td class="num">0%</td><td class="num">1,00</td></tr>
</tbody>
</table>
</div>

<p>I sistemi che emettono due fasce per ciclo, una subito dopo l'altra, dimezzano la distanza fra le file. A 4,5 nodi reggono fino a 77 m, non oltre: a 100 m lasciano sotto 5 sounding il 39% delle celle. Per rispettare il requisito anche lì bisogna scendere a 2,9 nodi, con il 55% di tempo in più nel tratto profondo, e 2,9 nodi sono il limite del calcolo, senza margine per il moto della nave. Con un impulso solo per ciclo la velocità scende a 1,45 nodi e il tempo triplica. Stringere la fascia a 45 gradi per lato avvicina i sounding e accorcia l'intervallo fra gli impulsi, ma una fascia larga 200 m invece di 346 richiede il 73% di linee in più.</p>

<p>L'ultima riga lascia la nave com'è e cambia la cella. Con celle di 2 m l'offerta rispetta il requisito su tutto il tracciato, e a 100 m ogni cella riceve almeno 6 sounding. È la leva che non costa niente, e la domanda diventa un'altra: a 100 m di profondità, la cella di 1 m serviva?</p>

<h2>Una cella più piccola dell'impronta</h2>

<p>Ogni fascio di un multibeam ha una larghezza angolare, e ogni sounding rappresenta il fondale dentro la sua impronta. Con un fascio di 1 grado, a 100 m di profondità l'impronta è larga 1,75 m alla verticale e, lungo la rotta, 3,49 m a 60 gradi dalla verticale. Una cella di 1 m con cinque sounding non descrive il fondale al metro, se ciascun sounding riassume un tratto lungo quasi il doppio della cella o più. L'articolo sulla spaziatura delle linee faceva lo stesso conto per un masso sotto la rotta; qui la conseguenza è sulla griglia: la densità dice quanti sounding cadono in una cella, non quanto è piccolo ciò che la griglia può mostrare.</p>

<p>L'obiezione ovvia è che di traverso alla rotta i fasci esterni non sono limitati dall'impronta geometrica, perché il sistema ricava la posizione del sounding dalla fase del segnale. È vero, e per questo il conto qui sopra usa l'impronta lungo la rotta, dove la fase non aiuta.</p>

<h2>Che cosa fa lo standard da cui il requisito viene</h2>

<p>La regola dei 5 sounding nel 95% delle celle è quella delle specifiche idrografiche della NOAA, le <em>Hydrographic Survey Specifications and Deliverables</em>. Nello stesso documento, però, la cella non è fissa: è la metà della dimensione minima dell'oggetto che il rilievo deve rilevare. Per la categoria di uso generale l'oggetto è un cubo di 2 m fino a 40 m di profondità e, oltre, un oggetto alto il 10% della profondità. Ne viene una cella che raddoppia per fasce: 1 m fino a 40 m, 2 m fino a 80, 4 m fino a 160. Celle di 0,5 m e di 0,25 m sono riservate alle categorie in cui l'oggetto è un cubo di 1 m o di 0,5 m, che secondo lo stesso documento si usano per lo più fra 0 e 20 m.</p>

<p>Con le celle della NOAA, l'offerta dell'esempio rispetta la densità su tutto il tracciato senza toccare né la nave né la velocità. La specifica dell'esempio ha preso la regola sulla densità e lasciato la tabella delle celle: separate, le due metà chiedono una cosa che la geometria del multibeam non consente.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La cella legata all'oggetto da rilevare, per fascia di profondità.</strong><span class="t"> Prima l'oggetto, poi la cella come sua frazione, con le profondità a cui cambia. Una cella unica su un tracciato che scende da 20 a 100 m è troppo fine in fondo o troppo larga in testa.</span></span></li>
  <li><span class="k">02</span><span><strong>La densità come minimo per cella, con la percentuale di celle.</strong><span class="t"> Non come media per metro quadrato: nell'esempio una media di 6,6 lascia il 12% delle celle sotto 5.</span></span></li>
  <li><span class="k">03</span><span><strong>Il calcolo della densità nell'offerta, per fascia di profondità.</strong><span class="t"> Apertura, sounding e impulsi per ciclo, frequenza reale degli impulsi, velocità, sovrapposizione, e la densità minima che ne risulta. Se per rispettarla serve rallentare, la velocità ridotta entra nel programma e nel prezzo in gara, non in campagna.</span></span></li>
  <li><span class="k">04</span><span><strong>La velocità massima fra i parametri controllati.</strong><span class="t"> Una per fascia di profondità, confrontata con il registro delle linee. Una linea corsa più veloce del valore dichiarato si verifica sulla densità prima di accettarla.</span></span></li>
  <li><span class="k">05</span><span><strong>La griglia della densità fra i deliverable, e prodotta ogni giorno.</strong><span class="t"> Il numero di sounding per cella accanto alla batimetria, con le celle sotto la soglia evidenziate. Guardata in campagna, mostra il problema mentre la nave è ancora sul tracciato.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Una cella e una densità, scritte insieme, fissano una velocità massima per ogni profondità. Se la specifica non la ricava, la ricava il contractor in campagna, oppure nessuno, e la si scopre nel modello consegnato. Nell'esempio la domanda giusta non era quanti sounding mettere in una cella di 1 m a 100 m di profondità, ma se a 100 m servisse una cella di 1 m.</p>

<h3>Riferimenti</h3>

<ul>
  <li>NOAA Office of Coast Survey, <em>Hydrographic Survey Specifications and Deliverables</em>, versione 2026.0.02: paragrafo 6.4 e tabelle 6.4.0–6.4.2, dimensione minima degli oggetti da rilevare e risoluzione della griglia per fascia di profondità; paragrafo 6.9, almeno 5 sounding nel 95% delle celle.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce QC indipendente e technical assurance su dataset geofisici per sviluppatori, contractor e asset owner dell'offshore. Se state redigendo la specifica di un rilievo multibeam, o confrontando le offerte dei contractor, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The specification for a cable route survey asks for a seabed model with 1 m cells and at least 5 multibeam soundings in 95% of the cells. The route runs from 20 to 100 m water depth, and the requirement comes from a nearshore project, where it was reasonable. The contractor offers a multibeam and a speed of 4.5 knots, and neither document connects the two. Beyond 57 m, at that speed, the requirement cannot be met.</p>

<p>A density requirement looks like a demand on data quality. It is in fact a limit on the vessel's speed, and a limit that tightens with depth. This article shows where it comes from, how much it weighs in the example, which levers the contractor has and what they cost, and what to write in the specification.</p>

<h2>Density falls with the square of depth</h2>

<p>With each ping a multibeam measures a row of soundings across the track. How many land on a square metre of seabed depends on two distances: between two soundings in the same row, and between two successive rows.</p>

<p>The first is the swath width divided by the number of soundings. With an opening of 60 degrees per side the swath is 2 × tan 60° × D wide, that is 3.46 times the water depth D: for the same number of soundings per ping, the distance between them grows in proportion to depth.</p>

<p>The second is the vessel's speed multiplied by the interval between two pings. Before transmitting the next one, the system has to receive the echo of the outermost beam, which at 60 degrees from the vertical travels a slant distance of twice the depth, out and back. With sound at 1,500 m/s the minimum interval is 4 × D / 1,500 seconds, and this distance too grows in proportion to depth.</p>

<p>Soundings per square metre are the inverse of the product of the two distances, and so they fall with the square of depth: at 100 m there are one twenty-fifth as many as at 20 m. A cell of fixed size receives fewer and fewer as the seabed deepens, and beyond a certain depth it does not receive enough.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from a real project. A 60 km route, with depth increasing steadily from 20 m at the landfall to 100 m at the far end. Specification: a grid with 1 m cells over the whole corridor, at least 5 soundings in 95% of cells. Offer: a multibeam with 512 soundings per ping at constant spacing on the seabed, an opening of 60 degrees per side, one ping per cycle, 4.5 knots, swaths of adjacent lines overlapping by 20% of their width. The ping rate is the highest that the two-way travel time of sound allows: no real system does better, so the figures below favour the contractor.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Depth (m)</th><th class="num">Pings per second</th><th class="num">Distance between rows (m)</th><th class="num">Distance between soundings (m)</th><th class="num">Soundings per m²</th><th class="num">Cells below 5 soundings</th></tr>
</thead>
<tbody>
<tr><td class="num">20</td><td class="num">18.75</td><td class="num">0.12</td><td class="num">0.14</td><td class="num">59.7</td><td class="num">0%</td></tr>
<tr><td class="num">40</td><td class="num">9.38</td><td class="num">0.25</td><td class="num">0.27</td><td class="num">14.9</td><td class="num">0%</td></tr>
<tr><td class="num">50</td><td class="num">7.50</td><td class="num">0.31</td><td class="num">0.34</td><td class="num">9.6</td><td class="num">0%</td></tr>
<tr><td class="num">60</td><td class="num">6.25</td><td class="num">0.37</td><td class="num">0.41</td><td class="num">6.6</td><td class="num">12%</td></tr>
<tr><td class="num">70</td><td class="num">5.36</td><td class="num">0.43</td><td class="num">0.47</td><td class="num">4.9</td><td class="num">46%</td></tr>
<tr><td class="num">80</td><td class="num">4.69</td><td class="num">0.49</td><td class="num">0.54</td><td class="num">3.7</td><td class="num">74%</td></tr>
<tr><td class="num">100</td><td class="num">3.75</td><td class="num">0.62</td><td class="num">0.68</td><td class="num">2.4</td><td class="num">87%</td></tr>
</tbody>
</table>
</div>

<p>Down to 50 m every cell holds at least 6 soundings. Cells below 5 soundings exceed 5% at 57 m water depth, which on the example route is reached at km 27.8. From there to the end, the delivered grid cannot meet the specification, whatever the data processor does.</p>

<div class="pull"><strong>54%</strong><span>of the route where the 1 m grid, at the offered speed, does not reach 5 soundings in 95% of cells</span></div>

<h2>The average is not the minimum</h2>

<p>At 60 m there are on average 6.6 soundings per square metre, more than the 5 required, and yet 12% of cells fall short. The reason is that soundings land on a lattice. Along the track the rows are 0.37 m apart, and one metre holds 3 of them in 70% of cells and 2 in 30%. Across the track the soundings are 0.41 m apart, and one metre holds 3 in 46% of cells and 2 in 54%. Where two rows and two soundings per row coincide, the cell holds 4: that happens in 30% × 54%, that is in 16% of the cells seen by a single line.</p>

<p>With 20% overlap, a quarter of the seabed is seen by two lines and receives the soundings of both: there no cell stays below 5. Weighted over the whole seabed, the share drops from 16% to 12%, and remains more than twice the 5% allowed.</p>

<p>The regular lattice, moreover, is the best case. At sea pitch and yaw shift the rows relative to each other, and a scattered distribution leaves more sparse cells: if the soundings fell entirely at random, with the same average of 6.6, those below 5 would be 21% of the part seen by a single line. The requirement is tested against the minimum, and the minimum depends on the geometry, not on the average.</p>

<h2>The contractor's levers</h2>

<p>To meet the requirement at 100 m, the worst depth on the route, the contractor has four levers: more pings per cycle, less speed, a narrower swath, a larger cell. The table compares them with the offer; the time is the acquisition time over the deep section, for the same corridor, with the offer set at 1.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Configuration at 100 m</th><th class="num">Cell (m)</th><th class="num">Cells below 5 soundings</th><th class="num">Acquisition time</th></tr>
</thead>
<tbody>
<tr><td>Offer: one ping per cycle, 60° per side, 4.5 knots</td><td class="num">1</td><td class="num">87%</td><td class="num">1.00</td></tr>
<tr><td>Two pings per cycle, 60° per side, 4.5 knots</td><td class="num">1</td><td class="num">39%</td><td class="num">1.00</td></tr>
<tr><td>Two pings per cycle, 60° per side, 2.9 knots</td><td class="num">1</td><td class="num">0%</td><td class="num">1.55</td></tr>
<tr><td>One ping per cycle, 60° per side, 1.45 knots</td><td class="num">1</td><td class="num">0%</td><td class="num">3.10</td></tr>
<tr><td>Two pings per cycle, 45° per side, 4.5 knots</td><td class="num">1</td><td class="num">0%</td><td class="num">1.73</td></tr>
<tr><td>One ping per cycle, 60° per side, 4.5 knots</td><td class="num">2</td><td class="num">0%</td><td class="num">1.00</td></tr>
</tbody>
</table>
</div>

<p>Systems that transmit two swaths per cycle, one right after the other, halve the distance between rows. At 4.5 knots they hold up to 77 m, not beyond: at 100 m they leave 39% of cells below 5 soundings. Meeting the requirement there too means slowing to 2.9 knots, with 55% more time over the deep section, and 2.9 knots is the limit of the calculation, with no margin for vessel motion. With a single ping per cycle the speed falls to 1.45 knots and the time triples. Narrowing the swath to 45 degrees per side brings the soundings closer and shortens the interval between pings, but a swath 200 m wide instead of 346 needs 73% more lines.</p>

<p>The last row leaves the vessel as it is and changes the cell. With 2 m cells the offer meets the requirement along the whole route, and at 100 m every cell receives at least 6 soundings. It is the lever that costs nothing, and the question becomes a different one: at 100 m water depth, was the 1 m cell needed?</p>

<h2>A cell smaller than the footprint</h2>

<p>Every multibeam beam has an angular width, and every sounding represents the seabed within its footprint. With a 1 degree beam at 100 m depth, the footprint is 1.75 m wide at the vertical and, along the track, 3.49 m at 60 degrees from the vertical. A 1 m cell with five soundings does not describe the seabed to the metre if each sounding summarises a stretch nearly twice as long as the cell, or more. The article on line spacing made the same calculation for a boulder beneath the track; here the consequence is for the grid: density says how many soundings fall in a cell, not how small a thing the grid can show.</p>

<p>The obvious objection is that across the track the outer beams are not limited by the geometric footprint, because the system derives the position of the sounding from the phase of the signal. That is true, and it is why the calculation above uses the footprint along the track, where phase does not help.</p>

<h2>What the standard behind the requirement does</h2>

<p>The rule of 5 soundings in 95% of cells is the one in NOAA's hydrographic specifications, the <em>Hydrographic Survey Specifications and Deliverables</em>. In the same document, however, the cell is not fixed: it is half the minimum size of the object the survey has to detect. For the general-use category the object is a 2 m cube down to 40 m depth and, beyond that, an object 10% of the depth high. The result is a cell that doubles by bands: 1 m down to 40 m, 2 m down to 80, 4 m down to 160. Cells of 0.5 m and 0.25 m are reserved for the categories in which the object is a 1 m or 0.5 m cube, which the same document says are mostly used between 0 and 20 m.</p>

<p>With NOAA's cells, the offer in the example meets the density along the whole route without touching either the vessel or the speed. The specification in the example took the density rule and left out the table of cells: apart, the two halves ask for something that multibeam geometry does not allow.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The cell tied to the object to be detected, by depth band.</strong><span class="t"> First the object, then the cell as a fraction of it, with the depths at which it changes. A single cell on a route running from 20 to 100 m is too fine at the deep end or too coarse at the shallow one.</span></span></li>
  <li><span class="k">02</span><span><strong>Density as a minimum per cell, with the percentage of cells.</strong><span class="t"> Not as an average per square metre: in the example an average of 6.6 leaves 12% of cells below 5.</span></span></li>
  <li><span class="k">03</span><span><strong>The density calculation in the offer, by depth band.</strong><span class="t"> Opening, soundings and pings per cycle, actual ping rate, speed, overlap, and the minimum density that results. If meeting it requires slowing down, the reduced speed goes into the schedule and the price at tender, not at sea.</span></span></li>
  <li><span class="k">04</span><span><strong>Maximum speed among the controlled parameters.</strong><span class="t"> One per depth band, checked against the line log. A line run faster than the declared value is checked for density before it is accepted.</span></span></li>
  <li><span class="k">05</span><span><strong>The density grid among the deliverables, and produced every day.</strong><span class="t"> The number of soundings per cell alongside the bathymetry, with cells below the threshold highlighted. Looked at during the campaign, it shows the problem while the vessel is still on the route.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A cell size and a density, written together, set a maximum speed for every depth. If the specification does not derive it, the contractor derives it at sea, or nobody does, and it turns up in the delivered model. In the example the right question was not how many soundings to put in a 1 m cell at 100 m depth, but whether a 1 m cell was needed at 100 m.</p>

<h3>References</h3>

<ul>
  <li>NOAA Office of Coast Survey, <em>Hydrographic Survey Specifications and Deliverables</em>, version 2026.0.02: section 6.4 and Tables 6.4.0–6.4.2, minimum detected feature sizes and grid resolution by depth band; section 6.9, at least 5 soundings in 95% of grid nodes.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides independent QC and technical assurance on geophysical datasets for offshore developers, contractors and asset owners. If you are drafting a multibeam survey specification, or comparing contractors' offers, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'valore-caratteristico',
        'topic': 'advisory',
        'date': '2026-12-16',
        'slug': {'it': 'valore-caratteristico-di-uno-strato',
                 'en': 'characteristic-value-of-a-soil-layer'},
        'title': {
            'it': 'Trenta o quaranta kPa: il valore caratteristico di uno strato e la domanda che lo decide',
            'en': 'Thirty or forty kPa: the characteristic value of a soil layer and the question that decides it',
        },
        'meta_title': {
            'it': 'Valore caratteristico: media prudente o 5° percentile | Insights',
            'en': 'Characteristic value: cautious mean or 5% fractile | Insights',
        },
        'desc': {
            'it': ("Perché lo stesso strato, con le stesse prove, ha due valori caratteristici diversi a seconda "
                   "che il meccanismo dipenda dalla media su un volume esteso o dal terreno in un punto, e che "
                   "cosa chiedere in un Interpretive Report."),
            'en': ('Why the same layer, with the same tests, has two different characteristic values depending '
                   'on whether the mechanism depends on the average over a large volume or on the ground at one '
                   'point, and what to ask for in an Interpretive Report.'),
        },
        'abstract': {
            'it': ("Otto CPT nello stesso strato di argilla, media 45 kPa. La media prudente al 95% è 39,9 kPa, "
                   "il 5° percentile 29,8: il 25% in meno, dagli stessi dati. Entrambi sono valori caratteristici "
                   "corretti, per strutture diverse, e un rapporto che ne dà uno solo per lo strato lascia al "
                   "progettista la scelta che spettava all'interpretazione."),
            'en': ('Eight CPTs in the same clay layer, mean 45 kPa. The cautious mean at 95% is 39.9 kPa, the 5% '
                   'fractile 29.8: 25% less, from the same data. Both are correct characteristic values, for '
                   'different structures, and a report that gives only one for the layer leaves the designer '
                   'with a choice that belonged to the interpretation.'),
        },
        'body': {
            'it': """
<p class="lede">Il rapporto geotecnico di un sito assegna a uno strato di argilla una resistenza al taglio non drenata caratteristica di 29,8 kPa. Le otto prove da cui viene hanno una media di 45 kPa. Lo stesso calcolo, sugli stessi otto valori, poteva dare 39,9 kPa, e sarebbe stato altrettanto corretto. La differenza non sta nei dati né nell'aritmetica, ma in una domanda a cui il rapporto non risponde: il valore serve a una struttura che mobilita lo strato su una superficie estesa, o a una che dipende dal terreno in un punto solo?</p>

<p>Questo articolo mostra che cosa distingue i due valori, quanto si allontanano nell'esempio, quali obiezioni si sentono e che cosa chiedere in un Interpretive Report e nella sua revisione.</p>

<h2>Una parola, due statistiche</h2>

<p>L'Eurocodice 7, nell'edizione EN 1997-1:2004, definisce il valore caratteristico di un parametro geotecnico come una stima prudente del valore che governa lo stato limite. Quando lo si ricava con metodi statistici, chiede che la probabilità di un valore peggiore non superi il 5%, e distingue due casi. Se il meccanismo coinvolge un volume di terreno esteso, il valore che conta è la media su quel volume, e la stima prudente è la media con un livello di confidenza del 95%. Se la rottura può essere locale, il valore che conta è quello del punto più debole, e la stima prudente è il 5° percentile.</p>

<p>Le due stime rispondono a domande diverse. La prima chiede quanto possa essere più bassa la media vera, dato che la si è stimata con poche prove: è un'incertezza sulla stima, e aggiungendo prove si riduce, tanto che con molte prove la media prudente si avvicina alla media. La seconda chiede quanto possa essere debole il terreno in un punto in cui non si è provato: lì pesa la dispersione del terreno stesso, che aggiungendo prove si misura meglio ma non diminuisce. Con molte prove, per una distribuzione normale, il 5° percentile si avvicina alla media meno 1,645 deviazioni standard, non alla media.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da un sito o da un progetto reali. Un sito è indagato con otto CPT. A 2 m sotto il fondale tutte attraversano lo stesso strato di argilla, e la resistenza al taglio non drenata ricavata a quella quota, con lo stesso Nkt per tutte, è questa:</p>
"""
                   + """
<div class="tablewrap">
<table>
<thead>
<tr><th>Prova</th><th class="num">CPT-01</th><th class="num">CPT-02</th><th class="num">CPT-03</th><th class="num">CPT-04</th><th class="num">CPT-05</th><th class="num">CPT-06</th><th class="num">CPT-07</th><th class="num">CPT-08</th></tr>
</thead>
<tbody>
<tr><td>su a 2 m (kPa)</td><td class="num">34</td><td class="num">56</td><td class="num">42</td><td class="num">49</td><td class="num">38</td><td class="num">53</td><td class="num">41</td><td class="num">47</td></tr>
</tbody>
</table>
</div>

<p>La media è 45,0 kPa, la deviazione standard 7,56 kPa, il coefficiente di variazione 16,8%. Con la dispersione ricavata dalle prove stesse, entrambe le stime si scrivono come la media meno un multiplo della deviazione standard, e il multiplo viene dalla t di Student al 95% con 7 gradi di libertà, cioè 1,895:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Stima</th><th>Moltiplicatore</th><th class="num">Valore (kPa)</th></tr>
</thead>
<tbody>
<tr><td>media delle prove</td><td>0</td><td class="num">45,0</td></tr>
<tr><td>media prudente, confidenza 95%</td><td>1,895 / √8 = 0,670</td><td class="num">39,9</td></tr>
<tr><td>5° percentile, confidenza 95%</td><td>1,895 × √(1 + 1/8) = 2,010</td><td class="num">29,8</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>25%</strong><span>quanto il 5° percentile sta sotto la media prudente, ricavati dagli stessi otto valori dello stesso strato</span></div>

<p>Sul sito sono previste due strutture, entrambe con gonne che penetrano fino a 2 m, dove scorrerebbero sullo strato. Una fondazione a gravità larga decine di metri sta al centro dell'area indagata: la superficie di scorrimento attraversa lo strato per tutta la sua larghezza, e la resistenza che conta è la media lungo quella superficie. Per lei il valore è 39,9 kPa. Un mudmat largo pochi metri va posato in un punto fra le prove, dove nessuna CPT è stata spinta: la resistenza che conta è quella del terreno in quel punto, che può essere uno qualunque dei valori del sito. Per lui il valore è 29,8 kPa.</p>

<p>Il rapporto dà 29,8 kPa per lo strato, senza dire per quale struttura. Se lo usa la fondazione a gravità, la sua resistenza allo scorrimento in condizioni non drenate, che è l'area della base per su, risulta il 25% più bassa di quella che i dati sostengono, e la differenza diventa base più larga, più zavorra o un altro tipo di fondazione.</p>

<p>Più prove spostano le due stime in modo diverso. Con la stessa media e la stessa deviazione standard:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Numero di prove</th><th class="num">t di Student al 95%</th><th class="num">Media prudente (kPa)</th><th class="num">5° percentile (kPa)</th></tr>
</thead>
<tbody>
<tr><td class="num">4</td><td class="num">2,353</td><td class="num">36,1</td><td class="num">25,1</td></tr>
<tr><td class="num">8</td><td class="num">1,895</td><td class="num">39,9</td><td class="num">29,8</td></tr>
<tr><td class="num">16</td><td class="num">1,753</td><td class="num">41,7</td><td class="num">31,3</td></tr>
<tr><td class="num">32</td><td class="num">1,696</td><td class="num">42,7</td><td class="num">32,0</td></tr>
<tr><td class="num">infinite</td><td class="num">1,645</td><td class="num">45,0</td><td class="num">32,6</td></tr>
</tbody>
</table>
</div>

<p>Oltre le 16 prove il 5° percentile può guadagnare al più 1,3 kPa: il limite è la dispersione del terreno, non il numero delle prove. La media prudente, invece, continua a salire verso 45. Per la fondazione a gravità ogni prova in più nell'area alza il valore di progetto; per il mudmat la prova che conta è un'altra, una CPT nel punto in cui viene posato, che sostituisce la dispersione del sito con una misura.</p>
"""
                   + """
<h2>Le obiezioni</h2>

<p>La prima: il valore caratteristico è sotto tutte le prove. La più bassa è 34 kPa, il 5° percentile 29,8. È ciò che deve essere. Con otto valori da una distribuzione normale, il più basso cade in media 1,42 deviazioni standard sotto la media, cioè a circa 34 kPa come nell'esempio; il 5° percentile del terreno sta a 1,645, e l'incertezza su media e deviazione, stimate con otto prove, porta il moltiplicatore a 2,01. La prova più bassa non è il punto più debole del sito: è il più debole fra gli otto in cui si è guardato.</p>

<p>La seconda: usare sempre il valore più basso è dalla parte della sicurezza. Lo è, e costa: nell'esempio il 25% della resistenza allo scorrimento di una fondazione a gravità. Una revisione che accetta il valore basso ovunque approva quel 25% senza chiedere a che cosa serva. E il verso opposto esiste: se il rapporto desse 39,9 kPa per lo strato e lo usasse il mudmat, e il terreno del sito avesse davvero media 45 e deviazione 7,56, un punto su quattro starebbe sotto il valore di progetto.</p>

<p>La terza: la resistenza al taglio non ha una distribuzione normale. Spesso è più vicina a una lognormale, e con quella il 5° percentile dell'esempio diventa 31,6 kPa invece di 29,8. La distribuzione va dichiarata, ma sposta il risultato di meno di 2 kPa; la scelta fra media e percentile lo sposta di 10.</p>

<p>La quarta: nell'argilla la resistenza cresce con la profondità. Per questo le prove dell'esempio sono alla stessa quota. Otto valori presi a quote diverse hanno una dispersione che in buona parte è il trend, e una deviazione standard calcolata sui valori grezzi è gonfiata da quel trend e abbassa il valore caratteristico. La statistica si fa sugli scarti da una retta di regressione con la profondità, con n – 2 gradi di libertà invece di n – 1, come mostra Takács.</p>

<p>La quinta: la superficie di scorrimento di una fondazione non media su tutto il sito. È vero, e la media prudente presuppone che la superficie sia estesa rispetto alla distanza su cui il terreno cambia. Se lo strato ha zone più deboli grandi quanto la fondazione, il valore giusto sta fra i due, e la revisione chiede su che cosa il rapporto abbia basato la scelta. Un valore dato senza motivazione non lascia nemmeno lo spazio per la domanda.</p>

<p>La sesta: il progetto non segue l'Eurocodice 7. Per l'offshore il riferimento può essere un altro, e DNV-RP-C207 tratta proprio la rappresentazione statistica dei dati di terreno e l'interpretazione dei valori caratteristici. I dettagli cambiano da un documento all'altro; la domanda – media su un volume o valore in un punto – resta, e la risposta va scritta.</p>

<p>La settima: i numeri sono sintetici. Lo sono, e 45 kPa con un coefficiente di variazione del 16,8% non si trasferiscono a un sito reale. Si trasferisce il meccanismo: con gli stessi dati, la media prudente e il 5° percentile possono distare un quarto del valore, e quale dei due usare lo decide la struttura, non la statistica.</p>

<h2>Che cosa chiedere nell'Interpretive Report e nella revisione</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Un valore per strato e per meccanismo.</strong><span class="t"> Non un solo valore caratteristico per strato, ma uno per ogni uso, con lo stato limite e il volume di terreno che quel meccanismo mobilita.</span></span></li>
  <li><span class="k">02</span><span><strong>La statistica dichiarata.</strong><span class="t"> Media prudente o percentile, livello di confidenza, distribuzione, numero di valori e gradi di libertà: con questi dati un revisore rifà il conto in pochi minuti, senza questi lo può solo accettare.</span></span></li>
  <li><span class="k">03</span><span><strong>I valori di partenza.</strong><span class="t"> Le prove usate, quelle escluse e perché, le quote e il fattore di correlazione con cui la resistenza è stata ricavata. Un valore caratteristico senza i valori da cui viene non si verifica.</span></span></li>
  <li><span class="k">04</span><span><strong>Il trend tolto prima della statistica.</strong><span class="t"> Per i parametri che cambiano con la profondità, la retta di regressione, gli scarti e la dispersione calcolata su quelli, non sui valori grezzi.</span></span></li>
  <li><span class="k">05</span><span><strong>La prova nel punto, dove conta.</strong><span class="t"> Per le strutture che dipendono dal terreno in un punto, una CPT in quel punto, prevista già nella specifica della campagna: senza, il loro valore resta al 5° percentile del sito qualunque sia il numero delle prove altrove.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>"Valore caratteristico" nomina due stime diverse: la media prudente, per i meccanismi che mobilitano un volume esteso, e il 5° percentile, per quelli che dipendono da un punto. Dagli stessi otto valori dell'esempio la prima dà 39,9 kPa, la seconda 29,8, il 25% in meno. Un rapporto che ne dà una sola per lo strato ha già scelto per il progettista, senza dirlo. La revisione comincia chiedendo per quale struttura.</p>

<h3>Riferimenti</h3>

<ul>
  <li>CEN, EN 1997-1:2004, <em>Eurocodice 7 – Progettazione geotecnica – Parte 1: Regole generali</em>: per la definizione del valore caratteristico come stima prudente, il limite del 5% per i metodi statistici e la distinzione fra media con confidenza del 95% e 5° percentile.</li>
  <li>A. Takács, <em>Some statistical aspects of the semi-probabilistic approach (partial factoring) of the EUROCODE 7</em>, Periodica Polytechnica Civil Engineering, 55/1 (2011), pp. 45–52: per i moltiplicatori con dispersione nota e ricavata dalle prove, e per i parametri che variano con la profondità.</li>
  <li>DNV-RP-C207, <em>Statistical representation of soil data</em>, edizione 2019, emendata nel 2021: per la rappresentazione statistica dei dati di terreno nei progetti offshore.</li>
  <li>Su questo sito: <em>La deriva dello zero di un CPT: che cosa si legge dopo ogni prova, finché il pontone è sul punto</em>, per un errore nei valori di partenza che nessuna statistica corregge; <em>La seconda opinione prima di firmare un’accettazione: che cosa il QC del contractor non controlla</em>, per la revisione delle assunzioni di un'interpretazione; <em>Il controllo a campione: che cosa dice un campione senza errori</em>, per che cosa può dimostrare un campione piccolo.</li>
</ul>

<div class="callout">
  <p>CLEGAR rivede per i committenti i rapporti geotecnici e le basi di progetto prima che diventino le dimensioni di una fondazione. Se state leggendo un Interpretive Report, o scrivendo la specifica della campagna che lo produrrà, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The geotechnical report for a site assigns a clay layer a characteristic undrained shear strength of 29.8 kPa. The eight tests it comes from have a mean of 45 kPa. The same calculation, on the same eight values, could have given 39.9 kPa, and would have been just as correct. The difference lies neither in the data nor in the arithmetic, but in a question the report does not answer: is the value for a structure that mobilises the layer over a large surface, or for one that depends on the ground at a single point?</p>

<p>This article shows what separates the two values, how far apart they are in the example, which objections come up and what to ask for in an Interpretive Report and in its review.</p>

<h2>One word, two statistics</h2>

<p>Eurocode 7, in the EN 1997-1:2004 edition, defines the characteristic value of a geotechnical parameter as a cautious estimate of the value affecting the occurrence of the limit state. When it is derived with statistical methods, it asks that the probability of a worse value be no greater than 5%, and it distinguishes two cases. If the mechanism involves a large volume of ground, the value that matters is the mean over that volume, and the cautious estimate is the mean at a 95% confidence level. If failure can be local, the value that matters is that of the weakest point, and the cautious estimate is the 5% fractile.</p>

<p>The two estimates answer different questions. The first asks how much lower the true mean could be, given that it was estimated from few tests: it is an uncertainty about the estimate, and adding tests reduces it, so much so that with many tests the cautious mean approaches the mean. The second asks how weak the ground could be at a point where no test was made: there the scatter of the ground itself counts, which adding tests measures better but does not reduce. With many tests, for a normal distribution, the 5% fractile approaches the mean minus 1.645 standard deviations, not the mean.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from a real site or project. A site is investigated with eight CPTs. At 2 m below the seabed all of them cross the same clay layer, and the undrained shear strength derived at that depth, with the same Nkt for all, is as follows:</p>
"""
                   + """
<div class="tablewrap">
<table>
<thead>
<tr><th>Test</th><th class="num">CPT-01</th><th class="num">CPT-02</th><th class="num">CPT-03</th><th class="num">CPT-04</th><th class="num">CPT-05</th><th class="num">CPT-06</th><th class="num">CPT-07</th><th class="num">CPT-08</th></tr>
</thead>
<tbody>
<tr><td>su at 2 m (kPa)</td><td class="num">34</td><td class="num">56</td><td class="num">42</td><td class="num">49</td><td class="num">38</td><td class="num">53</td><td class="num">41</td><td class="num">47</td></tr>
</tbody>
</table>
</div>

<p>The mean is 45.0 kPa, the standard deviation 7.56 kPa, the coefficient of variation 16.8%. With the scatter derived from the tests themselves, both estimates are written as the mean minus a multiple of the standard deviation, and the multiple comes from Student's t at 95% with 7 degrees of freedom, that is 1.895:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Estimate</th><th>Multiplier</th><th class="num">Value (kPa)</th></tr>
</thead>
<tbody>
<tr><td>mean of the tests</td><td>0</td><td class="num">45.0</td></tr>
<tr><td>cautious mean, 95% confidence</td><td>1.895 / √8 = 0.670</td><td class="num">39.9</td></tr>
<tr><td>5% fractile, 95% confidence</td><td>1.895 × √(1 + 1/8) = 2.010</td><td class="num">29.8</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>25%</strong><span>how far the 5% fractile lies below the cautious mean, both derived from the same eight values of the same layer</span></div>

<p>Two structures are planned on the site, both with skirts penetrating to 2 m, where they would slide on the layer. A gravity foundation tens of metres wide stands at the centre of the investigated area: the sliding surface crosses the layer across its whole width, and the strength that matters is the mean along that surface. For it the value is 39.9 kPa. A mudmat a few metres wide is to be installed at a point between the tests, where no CPT was pushed: the strength that matters is that of the ground at that point, which could be any of the values on the site. For it the value is 29.8 kPa.</p>

<p>The report gives 29.8 kPa for the layer, without saying for which structure. If the gravity foundation uses it, its undrained sliding resistance, which is the base area times su, comes out 25% lower than the data support, and the difference turns into a wider base, more ballast or another type of foundation.</p>

<p>More tests move the two estimates differently. With the same mean and the same standard deviation:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Number of tests</th><th class="num">Student's t at 95%</th><th class="num">Cautious mean (kPa)</th><th class="num">5% fractile (kPa)</th></tr>
</thead>
<tbody>
<tr><td class="num">4</td><td class="num">2.353</td><td class="num">36.1</td><td class="num">25.1</td></tr>
<tr><td class="num">8</td><td class="num">1.895</td><td class="num">39.9</td><td class="num">29.8</td></tr>
<tr><td class="num">16</td><td class="num">1.753</td><td class="num">41.7</td><td class="num">31.3</td></tr>
<tr><td class="num">32</td><td class="num">1.696</td><td class="num">42.7</td><td class="num">32.0</td></tr>
<tr><td class="num">infinite</td><td class="num">1.645</td><td class="num">45.0</td><td class="num">32.6</td></tr>
</tbody>
</table>
</div>

<p>Beyond 16 tests the 5% fractile can gain 1.3 kPa at most: the limit is the scatter of the ground, not the number of tests. The cautious mean, on the other hand, keeps rising towards 45. For the gravity foundation, every additional test in the area raises the design value; for the mudmat the test that counts is a different one, a CPT at the point where it is installed, which replaces the scatter of the site with a measurement.</p>
"""
                   + """
<h2>The objections</h2>

<p>The first: the characteristic value is below every test. The lowest is 34 kPa, the 5% fractile 29.8. That is what it should be. With eight values from a normal distribution, the lowest falls on average 1.42 standard deviations below the mean, that is at about 34 kPa as in the example; the 5% fractile of the ground lies at 1.645, and the uncertainty on mean and deviation, estimated from eight tests, brings the multiplier to 2.01. The lowest test is not the weakest point on the site: it is the weakest of the eight where anyone looked.</p>

<p>The second: always using the lower value is on the safe side. It is, and it costs: in the example, 25% of the sliding resistance of a gravity foundation. A review that accepts the lower value everywhere approves that 25% without asking what it is for. And the opposite direction exists: if the report gave 39.9 kPa for the layer and the mudmat used it, and the ground on the site really had a mean of 45 and a deviation of 7.56, one point in four would lie below the design value.</p>

<p>The third: shear strength is not normally distributed. It is often closer to a lognormal, and with that the 5% fractile of the example becomes 31.6 kPa instead of 29.8. The distribution has to be stated, but it moves the result by less than 2 kPa; the choice between mean and fractile moves it by 10.</p>

<p>The fourth: in clay, strength increases with depth. That is why the tests in the example are at the same depth. Eight values taken at different depths have a scatter that is largely the trend, and a standard deviation computed on the raw values is inflated by that trend and lowers the characteristic value. The statistics are done on the deviations from a regression line against depth, with n – 2 degrees of freedom instead of n – 1, as Takács shows.</p>

<p>The fifth: the sliding surface of a foundation does not average over the whole site. True, and the cautious mean assumes that the surface is large compared with the distance over which the ground changes. If the layer has weaker zones as large as the foundation, the right value lies between the two, and the review asks what the report based its choice on. A value given without a reason does not even leave room for the question.</p>

<p>The sixth: the project does not follow Eurocode 7. Offshore the reference may be a different one, and DNV-RP-C207 deals precisely with the statistical representation of soil data and the interpretation of characteristic values. The details change from one document to another; the question – mean over a volume or value at a point – remains, and the answer has to be written down.</p>

<p>The seventh: the numbers are synthetic. They are, and 45 kPa with a coefficient of variation of 16.8% do not transfer to a real site. The mechanism does: from the same data, the cautious mean and the 5% fractile can be a quarter of the value apart, and which of the two to use is decided by the structure, not by the statistics.</p>

<h2>What to ask for in the Interpretive Report and in the review</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>One value per layer and per mechanism.</strong><span class="t"> Not a single characteristic value per layer, but one for each use, with the limit state and the volume of ground that mechanism mobilises.</span></span></li>
  <li><span class="k">02</span><span><strong>The statistics stated.</strong><span class="t"> Cautious mean or fractile, confidence level, distribution, number of values and degrees of freedom: with these a reviewer redoes the calculation in a few minutes, without them they can only accept it.</span></span></li>
  <li><span class="k">03</span><span><strong>The starting values.</strong><span class="t"> The tests used, those excluded and why, the depths and the correlation factor from which the strength was derived. A characteristic value without the values it comes from cannot be checked.</span></span></li>
  <li><span class="k">04</span><span><strong>The trend removed before the statistics.</strong><span class="t"> For parameters that change with depth, the regression line, the deviations and the scatter computed on those, not on the raw values.</span></span></li>
  <li><span class="k">05</span><span><strong>The test at the point, where it matters.</strong><span class="t"> For structures that depend on the ground at one point, a CPT at that point, provided for already in the specification of the campaign: without it, their value stays at the 5% fractile of the site however many tests are made elsewhere.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>"Characteristic value" names two different estimates: the cautious mean, for mechanisms that mobilise a large volume, and the 5% fractile, for those that depend on a point. From the same eight values of the example the first gives 39.9 kPa, the second 29.8, 25% less. A report that gives only one for the layer has already chosen for the designer, without saying so. The review starts by asking for which structure.</p>

<h3>References</h3>

<ul>
  <li>CEN, EN 1997-1:2004, <em>Eurocode 7 – Geotechnical design – Part 1: General rules</em>: for the definition of the characteristic value as a cautious estimate, the 5% limit for statistical methods and the distinction between the mean at 95% confidence and the 5% fractile.</li>
  <li>A. Takács, <em>Some statistical aspects of the semi-probabilistic approach (partial factoring) of the EUROCODE 7</em>, Periodica Polytechnica Civil Engineering, 55/1 (2011), pp. 45–52: for the multipliers with known scatter and with scatter derived from the tests, and for parameters that vary with depth.</li>
  <li>DNV-RP-C207, <em>Statistical representation of soil data</em>, 2019 edition, amended in 2021: for the statistical representation of soil data in offshore projects.</li>
  <li>On this site: <em>Zero drift in a CPT: what to read after every test, while the pontoon is still on location</em>, for an error in the starting values that no statistics can correct; <em>A second opinion before signing an acceptance: what the contractor’s QC does not check</em>, for the review of the assumptions of an interpretation; <em>Spot checks: what a sample with no errors actually says</em>, for what a small sample can prove.</li>
</ul>

<div class="callout">
  <p>CLEGAR reviews geotechnical reports and design bases for clients before they become the dimensions of a foundation. If you are reading an Interpretive Report, or writing the specification of the campaign that will produce one, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'altezza-magnetometro',
        'topic': 'owners',
        'date': '2026-12-14',
        'slug': {'it': 'altezza-del-magnetometro',
                 'en': 'magnetometer-altitude'},
        'title': {
            'it': "Quattro metri dal fondale: l'altezza di un magnetometro e i target che non vede",
            'en': 'Four metres above the seabed: magnetometer altitude and the targets it does not see',
        },
        'meta_title': {
            'it': 'Altezza del magnetometro in un rilievo UXO | Insights',
            'en': 'Magnetometer altitude on a UXO survey | Insights',
        },
        'desc': {
            'it': ("Perché in un rilievo magnetometrico per UXO l'altezza del sensore va ricavata dalla distanza "
                   "di rilevamento, dalla spaziatura e dalla sepoltura, e verificata punto per punto invece che "
                   "in media."),
            'en': ('Why on a UXO magnetometer survey the sensor altitude has to be derived from detection range, '
                   'line spacing and burial depth, and checked point by point rather than on average.'),
        },
        'abstract': {
            'it': ("La specifica chiede linee ogni 5 m e il sensore a non più di 4 m dal fondale, e la linea "
                   "registra un'altezza media di 3,9 m. Sul 16% della striscia fra quella linea e la successiva, "
                   "però, un target sepolto a un metro non supera la soglia: l'anomalia decresce con il cubo "
                   "della distanza, e la distanza conta in ogni punto, non in media."),
            'en': ('The specification asks for lines every 5 m and the sensor no more than 4 m above the seabed, '
                   'and the line logs a mean altitude of 3.9 m. Over 16% of the strip between that line and the '
                   'next, though, a target buried one metre deep does not exceed the threshold: the anomaly falls '
                   'off with the cube of distance, and distance counts at every point, not on average.'),
        },
        'body': {
            'it': """
<p class="lede">La specifica di un rilievo magnetometrico per la ricerca di ordigni inesplosi (UXO) chiede linee ogni 5 m e il sensore a non più di 4 m dal fondale. Il registro di una linea riporta un'altezza media di 3,9 m, e la linea passa il controllo. Su quasi un sesto della striscia fra quella linea e la successiva, però, un oggetto come il target di riferimento, sepolto a un metro, non darebbe un'anomalia sopra la soglia di rilevamento. La media è giusta. Il difetto è che l'anomalia non dipende dall'altezza media, ma dalla distanza fra il sensore e l'oggetto nel punto in cui l'oggetto si trova, e decresce con il cubo di quella distanza.</p>

<p>Questo articolo mostra come altezza, spaziatura delle linee e profondità di sepoltura si combinano in una sola distanza, che cosa ne deriva nell'esempio, quali obiezioni si sentono e che cosa chiedere nella specifica e nel controllo giornaliero.</p>

<h2>Perché conta la distanza, e con il cubo</h2>

<p>Un oggetto ferroso compatto deforma il campo magnetico terrestre come un dipolo, e l'anomalia che produce decresce con il cubo della distanza dal sensore: a distanza doppia ne resta un ottavo. Per un oggetto lungo, come una condotta, la diminuzione è più lenta, con il quadrato. Gli ordigni che si cercano sono compatti rispetto alle distanze in gioco, e per loro vale il cubo.</p>

<p>La distanza che conta, però, non è l'altezza del sensore. Un oggetto che sta fra due linee è di lato rispetto a entrambe, e uno sepolto sta sotto il fondale: la sua distanza dal sensore è l'ipotenusa di un triangolo che ha per cateti la distanza laterale dalla linea e la somma di altezza e profondità di sepoltura. Il punto peggiore è a metà fra due linee, alla profondità massima a cui la specifica chiede di cercare.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da un rilievo o da un progetto reali. In mobilitazione, un target di riferimento che rappresenta il più piccolo oggetto da trovare dà un'anomalia di 24 nT a 3 m dal sensore. Il piano di processing fissa la soglia di rilevamento a 3 nT, in base al rumore misurato in linea. Con la legge del cubo l'anomalia scende a 3 nT a 6 m: oltre quella distanza il target non si distingue dal rumore. La specifica chiede linee ogni 5 m e oggetti fino a 1 m sotto il fondale.</p>

<p>Nel punto peggiore – 2,5 m di lato dalla linea, 1 m sotto il fondale – la distanza e l'anomalia cambiano con l'altezza così:</p>
"""
                   + """
<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Altezza del sensore (m)</th><th class="num">Distanza dal punto peggiore (m)</th><th class="num">Anomalia nel punto peggiore (nT)</th><th class="num">Larghezza rilevata da una linea (m)</th><th class="num">Striscia coperta, linee a 5 m (%)</th></tr>
</thead>
<tbody>
<tr><td class="num">3,0</td><td class="num">4,72</td><td class="num">6,17</td><td class="num">8,94</td><td class="num">100</td></tr>
<tr><td class="num">3,5</td><td class="num">5,15</td><td class="num">4,75</td><td class="num">7,94</td><td class="num">100</td></tr>
<tr><td class="num">4,0</td><td class="num">5,59</td><td class="num">3,71</td><td class="num">6,63</td><td class="num">100</td></tr>
<tr><td class="num">4,5</td><td class="num">6,04</td><td class="num">2,94</td><td class="num">4,80</td><td class="num">95,9</td></tr>
<tr><td class="num">4,8</td><td class="num">6,32</td><td class="num">2,57</td><td class="num">3,07</td><td class="num">61,4</td></tr>
<tr><td class="num">5,0</td><td class="num">6,50</td><td class="num">2,36</td><td class="num">0</td><td class="num">0</td></tr>
</tbody>
</table>
</div>

<p>La larghezza rilevata è la fascia, centrata sulla linea, in cui un oggetto sepolto a 1 m resta entro 6 m dal sensore. Fino a 4 m di altezza le fasce di due linee adiacenti si sovrappongono, e la specifica è rispettata con margine. Il limite vero è 4,45 m, dove la fascia è larga esattamente 5 m. Oltre, la copertura non cala in proporzione: fra 4,5 e 5 m passa dal 96% a zero, perché a 5 m di altezza un oggetto sepolto a 1 m è a 6 m dal sensore anche quando sta esattamente sotto la linea.</p>

<p>La linea del registro è lunga 2 km. Per 1.500 m il towfish vola a 3,5 m dal fondale. Dove la linea attraversa un campo di sand wave il fondale si abbassa fra una cresta e l'altra, il towfish non lo segue del tutto, e l'altezza sale a 4,8 m per 300 m e a 5,2 m per altri 200. L'altezza media è 3,9 m. La linea adiacente attraversa le stesse sand wave, e si assume che voli alle stesse altezze:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Tratto</th><th class="num">Lunghezza (m)</th><th class="num">Altezza (m)</th><th class="num">Striscia coperta (%)</th></tr>
</thead>
<tbody>
<tr><td>fuori dalle sand wave</td><td class="num">1.500</td><td class="num">3,5</td><td class="num">100</td></tr>
<tr><td>sand wave, prima parte</td><td class="num">300</td><td class="num">4,8</td><td class="num">61,4</td></tr>
<tr><td>sand wave, seconda parte</td><td class="num">200</td><td class="num">5,2</td><td class="num">0</td></tr>
<tr><td>linea intera</td><td class="num">2.000</td><td class="num">3,9</td><td class="num">84,2</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>16%</strong><span>la parte della striscia fra due linee in cui un target sepolto a 1 m non supera la soglia, su una linea con altezza media di 3,9 m, conforme alla specifica</span></div>

<p>Per un oggetto appoggiato sul fondale, invece, la stessa linea è coperta per intero: anche a 5,2 m di altezza la fascia rilevata è larga 6,0 m, più della spaziatura. La stessa altezza è adeguata o no a seconda della profondità a cui la specifica chiede di cercare, ed è per questo che la profondità va scritta insieme all'altezza.</p>
"""
                   + """
<h2>Le obiezioni</h2>

<p>La prima: la specifica dice 4 m, e la media è 3,9. La specifica dice 4 m perché a quell'altezza il target si vede, e l'anomalia si forma nel punto in cui l'oggetto si trova, non in media. Un limite di altezza verificato con la media accetta qualunque linea abbia abbastanza tratti bassi da compensare quelli alti. Nell'esempio i tratti alti cadono sulle sand wave, dove il sedimento si muove e un oggetto ha più probabilità di essere sepolto.</p>

<p>La seconda: sulle sand wave non si può volare più bassi senza rischiare il towfish. È vero, ed è una ragione per non abbassarlo, non per accettare il dato. Il rimedio dipende dall'altezza. A 4,8 m la fascia rilevata è larga 3,1 m: linee di riempimento a metà fra quelle esistenti portano la spaziatura a 2,5 m e chiudono le lacune. A 5,2 m nessuna spaziatura basta, perché un oggetto sepolto a 1 m è oltre i 6 m anche sotto la linea. Lì servono un sistema che porti il sensore più vicino al fondale, oppure la decisione scritta di accettare quel rischio residuo, con la sua estensione, nel registro dei rischi.</p>

<p>La terza: la legge del cubo è un'approssimazione. Lo è. Vale per oggetti compatti a distanze grandi rispetto alle loro dimensioni, e l'anomalia dipende anche dall'orientamento dell'oggetto, dalla sua magnetizzazione permanente e dall'inclinazione del campo terrestre: il manuale di Breiner avverte che le stime ricavate dalla massa possono sbagliare di un fattore da 2 a 5, o più. Per questo l'esempio parte da un'anomalia misurata su un target di riferimento e non da una massa. Misurata a due o tre distanze, la stessa prova dà anche l'esponente con cui l'anomalia decresce, e il conto si rifà con quello.</p>

<p>La quarta: con un gradiometro il problema non si pone. Si pone allo stesso modo, ed è più ripido. Il gradiometro misura la differenza fra due sensori, che elimina le variazioni lente del campo comuni a entrambi; ma il gradiente di un'anomalia che decresce con il cubo decresce con la quarta potenza. Il rumore è più basso, e un metro in più di distanza costa di più. Il conto è lo stesso, con la soglia e l'esponente del gradiometro.</p>

<p>La quinta: i numeri sono sintetici. Lo sono, e un'anomalia di 24 nT a 3 m o una soglia di 3 nT non si trasferiscono a un rilievo reale. Si trasferisce il meccanismo: l'altezza ammissibile si ricava dalla distanza di rilevamento, dalla spaziatura e dalla profondità di sepoltura, e un limite ricavato così si verifica punto per punto.</p>

<h2>Che cosa chiedere nella specifica e nel controllo giornaliero</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Il target di riferimento e la profondità.</strong><span class="t"> Il più piccolo oggetto da trovare e la profondità massima di sepoltura a cui cercarlo, scritti nella specifica. Senza la profondità, un limite di altezza non ha un riferimento.</span></span></li>
  <li><span class="k">02</span><span><strong>L'anomalia misurata in mobilitazione.</strong><span class="t"> Sul target di riferimento, a due o tre distanze e nell'orientamento meno favorevole, perché quello dell'oggetto in mare non si conosce, con la soglia di rilevamento ricavata dal rumore misurato in linea. Da lì vengono la distanza di rilevamento e l'esponente.</span></span></li>
  <li><span class="k">03</span><span><strong>L'altezza massima ricavata, non scelta.</strong><span class="t"> Dalla distanza di rilevamento, da metà della spaziatura e dalla profondità di sepoltura: nell'esempio la radice di 6² meno 2,5², meno 1, cioè 4,45 m. Il limite di specifica sta sotto questo valore, con un margine dichiarato.</span></span></li>
  <li><span class="k">04</span><span><strong>L'altezza come requisito punto per punto.</strong><span class="t"> La percentuale di linea sopra il limite, non la media, e la distanza fra l'altimetro e il sensore quando non sono nello stesso punto del towfish.</span></span></li>
  <li><span class="k">05</span><span><strong>La copertura calcolata ogni giorno.</strong><span class="t"> Dal registro delle altezze e dalla posizione misurata del sensore, non dalla linea di progetto, una mappa delle lacune per la profondità di specifica, letta dal rappresentante del committente mentre la nave è ancora in zona: le linee di riempimento costano meno da lì che con una nuova mobilitazione. Dove nessuna spaziatura basta, la decisione – un altro sistema o un rischio residuo accettato – si scrive.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>L'anomalia di un oggetto compatto decresce con il cubo della distanza, e la distanza che conta è quella fra il sensore e l'oggetto nel punto peggiore: metà della spaziatura di lato, altezza più profondità di sepoltura in verticale. Un limite di altezza ricavato da questa geometria si verifica punto per punto. Verificato in media, nell'esempio lascia il 16% della striscia senza copertura per un oggetto sepolto a 1 m, su una linea conforme.</p>

<h3>Riferimenti</h3>

<ul>
  <li>S. Breiner, <em>Applications Manual for Portable Magnetometers</em>, Geometrics, edizione 1999: per la diminuzione dell'anomalia con il cubo della distanza negli oggetti compatti e con il quadrato in una condotta, e per l'incertezza delle stime ricavate dalla massa.</li>
  <li>Su questo sito: <em>La spaziatura delle linee: la striscia in cui un masso non si vede, con la copertura al 100%</em>, per la stessa domanda posta al side scan, dove la lacuna sta sotto la linea e non fra le linee; <em>Lo 0,2% della distanza obliqua: che cosa promette la precisione di un USBL</em>, per la posizione misurata del sensore trainato; <em>Che cosa decide in giornata un rappresentante a bordo: il tratto da rifare prima di lasciare l'area</em>, per il costo del ritorno su un tratto già rilevato.</li>
</ul>

<div class="callout">
  <p>CLEGAR rappresenta i committenti a bordo e prepara le specifiche che danno al rappresentante un criterio da applicare in giornata. Se state scrivendo i requisiti di un rilievo UXO, o leggendo i registri di uno in corso, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The specification for a magnetometer survey searching for unexploded ordnance (UXO) asks for lines every 5 m and the sensor no more than 4 m above the seabed. The log of one line reports a mean altitude of 3.9 m, and the line passes the check. Over almost a sixth of the strip between that line and the next, though, an object like the reference target, buried one metre deep, would not produce an anomaly above the detection threshold. The mean is right. The fault is that the anomaly does not depend on the mean altitude but on the distance between the sensor and the object at the point where the object lies, and it falls off with the cube of that distance.</p>

<p>This article shows how altitude, line spacing and burial depth combine into a single distance, what follows in the example, which objections come up and what to ask for in the specification and in the daily check.</p>

<h2>Why distance matters, and with the cube</h2>

<p>A compact ferrous object distorts the Earth's magnetic field like a dipole, and the anomaly it produces falls off with the cube of its distance from the sensor: at twice the distance an eighth is left. For a long object, such as a pipeline, the fall-off is slower, with the square. The ordnance being searched for is compact compared with the distances involved, and for it the cube applies.</p>

<p>The distance that matters, though, is not the sensor altitude. An object lying between two lines is off to the side of both, and a buried one lies below the seabed: its distance from the sensor is the hypotenuse of a triangle whose sides are the lateral offset from the line and the sum of altitude and burial depth. The worst point is halfway between two lines, at the greatest depth the specification asks to search to.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from a real survey or project. During mobilisation, a reference target representing the smallest object to be found gives an anomaly of 24 nT at 3 m from the sensor. The processing plan sets the detection threshold at 3 nT, based on the noise measured on line. By the cube law the anomaly falls to 3 nT at 6 m: beyond that distance the target cannot be told apart from noise. The specification asks for lines every 5 m and objects down to 1 m below the seabed.</p>

<p>At the worst point – 2.5 m to the side of the line, 1 m below the seabed – distance and anomaly change with altitude as follows:</p>
"""
                   + """
<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Sensor altitude (m)</th><th class="num">Distance to the worst point (m)</th><th class="num">Anomaly at the worst point (nT)</th><th class="num">Width detected by one line (m)</th><th class="num">Strip covered, lines at 5 m (%)</th></tr>
</thead>
<tbody>
<tr><td class="num">3.0</td><td class="num">4.72</td><td class="num">6.17</td><td class="num">8.94</td><td class="num">100</td></tr>
<tr><td class="num">3.5</td><td class="num">5.15</td><td class="num">4.75</td><td class="num">7.94</td><td class="num">100</td></tr>
<tr><td class="num">4.0</td><td class="num">5.59</td><td class="num">3.71</td><td class="num">6.63</td><td class="num">100</td></tr>
<tr><td class="num">4.5</td><td class="num">6.04</td><td class="num">2.94</td><td class="num">4.80</td><td class="num">95.9</td></tr>
<tr><td class="num">4.8</td><td class="num">6.32</td><td class="num">2.57</td><td class="num">3.07</td><td class="num">61.4</td></tr>
<tr><td class="num">5.0</td><td class="num">6.50</td><td class="num">2.36</td><td class="num">0</td><td class="num">0</td></tr>
</tbody>
</table>
</div>

<p>The detected width is the band, centred on the line, within which an object buried 1 m deep stays within 6 m of the sensor. Up to 4 m of altitude the bands of two adjacent lines overlap, and the specification is met with a margin. The real limit is 4.45 m, where the band is exactly 5 m wide. Beyond it, coverage does not drop in proportion: between 4.5 and 5 m it goes from 96% to zero, because at 5 m of altitude an object buried 1 m deep is 6 m from the sensor even when it lies directly below the line.</p>

<p>The logged line is 2 km long. For 1,500 m the towfish flies 3.5 m above the seabed. Where the line crosses a sand wave field the seabed drops between one crest and the next, the towfish does not fully follow it, and the altitude rises to 4.8 m for 300 m and to 5.2 m for another 200. The mean altitude is 3.9 m. The adjacent line crosses the same sand waves, and is assumed to fly at the same altitudes:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Segment</th><th class="num">Length (m)</th><th class="num">Altitude (m)</th><th class="num">Strip covered (%)</th></tr>
</thead>
<tbody>
<tr><td>outside the sand waves</td><td class="num">1,500</td><td class="num">3.5</td><td class="num">100</td></tr>
<tr><td>sand waves, first part</td><td class="num">300</td><td class="num">4.8</td><td class="num">61.4</td></tr>
<tr><td>sand waves, second part</td><td class="num">200</td><td class="num">5.2</td><td class="num">0</td></tr>
<tr><td>whole line</td><td class="num">2,000</td><td class="num">3.9</td><td class="num">84.2</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>16%</strong><span>the part of the strip between two lines where a target buried 1 m deep does not exceed the threshold, on a line with a mean altitude of 3.9 m, compliant with the specification</span></div>

<p>For an object lying on the seabed, on the other hand, the same line is covered in full: even at 5.2 m of altitude the detected band is 6.0 m wide, more than the line spacing. The same altitude is adequate or not depending on the depth the specification asks to search to, and that is why the depth has to be written down together with the altitude.</p>
"""
                   + """
<h2>The objections</h2>

<p>The first: the specification says 4 m, and the mean is 3.9. The specification says 4 m because at that altitude the target can be seen, and the anomaly forms at the point where the object lies, not on average. An altitude limit checked against the mean accepts any line with enough low segments to make up for the high ones. In the example the high segments fall on the sand waves, where sediment moves and an object is more likely to be buried.</p>

<p>The second: over sand waves one cannot fly lower without putting the towfish at risk. True, and it is a reason not to lower it, not a reason to accept the data. The remedy depends on the altitude. At 4.8 m the detected band is 3.1 m wide: infill lines halfway between the existing ones bring the spacing to 2.5 m and close the gaps. At 5.2 m no spacing is enough, because an object buried 1 m deep is beyond 6 m even below the line. There, what is needed is a system that takes the sensor closer to the seabed, or a written decision to accept that residual risk, with its extent, in the risk register.</p>

<p>The third: the cube law is an approximation. It is. It holds for compact objects at distances large compared with their size, and the anomaly also depends on the orientation of the object, on its permanent magnetisation and on the inclination of the Earth's field: Breiner's manual warns that estimates derived from mass may be off by a factor of 2 to 5, or more. That is why the example starts from an anomaly measured on a reference target and not from a mass. Measured at two or three distances, the same test also gives the exponent with which the anomaly falls off, and the calculation is redone with that.</p>

<p>The fourth: with a gradiometer the problem does not arise. It arises in the same way, and more steeply. A gradiometer measures the difference between two sensors, which removes the slow field variations common to both; but the gradient of an anomaly that falls off with the cube falls off with the fourth power. The noise is lower, and an extra metre of distance costs more. The calculation is the same, with the threshold and the exponent of the gradiometer.</p>

<p>The fifth: the numbers are synthetic. They are, and an anomaly of 24 nT at 3 m or a threshold of 3 nT do not transfer to a real survey. The mechanism does: the admissible altitude is derived from detection range, line spacing and burial depth, and a limit derived that way is checked point by point.</p>

<h2>What to ask for in the specification and in the daily check</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The reference target and the depth.</strong><span class="t"> The smallest object to be found and the greatest burial depth to search to, written into the specification. Without the depth, an altitude limit has nothing to refer to.</span></span></li>
  <li><span class="k">02</span><span><strong>The anomaly measured during mobilisation.</strong><span class="t"> On the reference target, at two or three distances and in the least favourable orientation, because that of the object at sea is unknown, with the detection threshold derived from the noise measured on line. Detection range and exponent come from there.</span></span></li>
  <li><span class="k">03</span><span><strong>The maximum altitude derived, not chosen.</strong><span class="t"> From the detection range, half the line spacing and the burial depth: in the example the square root of 6² minus 2.5², minus 1, that is 4.45 m. The specification limit sits below this value, with a stated margin.</span></span></li>
  <li><span class="k">04</span><span><strong>Altitude as a point-by-point requirement.</strong><span class="t"> The percentage of line above the limit, not the mean, and the offset between altimeter and sensor when they are not at the same point on the towfish.</span></span></li>
  <li><span class="k">05</span><span><strong>Coverage computed every day.</strong><span class="t"> From the altitude log and the measured sensor position, not the planned line, a map of the gaps for the specified depth, read by the client representative while the vessel is still in the area: infill lines cost less from there than with a new mobilisation. Where no spacing is enough, the decision – another system or an accepted residual risk – is written down.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>The anomaly of a compact object falls off with the cube of distance, and the distance that matters is the one between the sensor and the object at the worst point: half the line spacing to the side, altitude plus burial depth vertically. An altitude limit derived from this geometry is checked point by point. Checked on average, in the example it leaves 16% of the strip uncovered for an object buried 1 m deep, on a compliant line.</p>

<h3>References</h3>

<ul>
  <li>S. Breiner, <em>Applications Manual for Portable Magnetometers</em>, Geometrics, 1999 edition: for the fall-off of the anomaly with the cube of distance for compact objects and with the square for a pipeline, and for the uncertainty of estimates derived from mass.</li>
  <li>On this site: <em>Line spacing: the strip where a boulder goes unseen at 100% coverage</em>, for the same question asked of side scan, where the gap lies below the line and not between lines; <em>0.2% of slant range: what a USBL accuracy figure promises</em>, for the measured position of the towed sensor; <em>What a client representative decides on board within the day: the segment to rerun before leaving the area</em>, for the cost of returning to a segment already surveyed.</li>
</ul>

<div class="callout">
  <p>CLEGAR represents clients on board and prepares the specifications that give the representative a criterion to apply within the day. If you are writing the requirements for a UXO survey, or reading the logs of one under way, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'autonomia-scali',
        'topic': 'excellence',
        'date': '2026-12-11',
        'slug': {'it': 'autonomia-della-nave-e-scali',
                 'en': 'vessel-endurance-and-port-calls'},
        'title': {
            'it': '35 giorni di autonomia, uno scalo ogni 20: quanto dura davvero una tratta in campagna',
            'en': '35 days’ endurance, a port call every 20: how long a leg really lasts on a campaign',
        },
        'meta_title': {
            'it': 'Autonomia della nave e scali nel programma | Insights',
            'en': 'Vessel endurance and port calls in the schedule | Insights',
        },
        'desc': {
            'it': ("Perché l'autonomia dichiarata da una nave dipende dal consumo con cui è calcolata, quanti "
                   "scali in più ne derivano in una campagna in DP, e che cosa chiedere nell'offerta e nel "
                   "programma."),
            'en': ('Why the endurance a vessel declares depends on the consumption it is calculated with, how '
                   'many extra port calls follow on a DP campaign, and what to ask for in the proposal and '
                   'the schedule.'),
        },
        'abstract': {
            'it': ("L'offerta dichiara 35 giorni di autonomia e il programma prevede due scali in 90 giorni di "
                   "lavoro sul posto. In una campagna geotecnica che passa il 70% del tempo in DP il carburante "
                   "dura 20 giorni, e gli scali sono quattro: cinque giorni di calendario che il programma non "
                   "riporta e che il rapporto giornaliero registra come transito."),
            'en': ('The proposal declares 35 days of endurance and the schedule provides for two port calls in '
                   '90 days on site. On a geotechnical campaign that spends 70% of its time on DP the fuel lasts '
                   '20 days, and there are four calls: five calendar days the schedule does not show and the '
                   'daily report records as transit.'),
        },
        'body': {
            'it': """
<p class="lede">L'offerta per una campagna geotecnica da nave dichiara un'autonomia di 35 giorni. Il sito è a 180 miglia dal porto di appoggio, il lavoro richiede 90 giorni sul posto, e il programma prevede due scali per il rifornimento: 90 giorni divisi in tratte da 35. La nave ne fa quattro. Il numero dell'offerta non è sbagliato: è l'autonomia con il consumo di un rilievo geofisico, mentre la campagna passa sette decimi del tempo in posizionamento dinamico (DP), che consuma più del doppio.</p>

<p>Questo articolo mostra perché l'autonomia non è una caratteristica della nave ma il rapporto fra ciò che ha a bordo e il consumo con cui lo usa, quanti scali e quanti giorni ne derivano nell'esempio, quali obiezioni si sentono e che cosa chiedere nell'offerta e nel programma.</p>

<h2>Che cosa misura l'autonomia</h2>

<p>L'autonomia in giorni è una divisione: una quantità a bordo divisa per un consumo giornaliero. Il numeratore sta nella scheda della nave – capacità dei serbatoi, acqua dolce, viveri. Il denominatore no, perché dipende da che cosa fa la nave: in transito, in rilievo a quattro o cinque nodi, ferma in DP su un punto, o in attesa che il mare cali. Lo stesso serbatoio dura un numero di giorni diverso in ciascuno di questi modi, e un'autonomia scritta senza il modo non dice per quale vale.</p>

<p>Le quantità a bordo, poi, sono più d'una. Carburante, acqua dolce e viveri hanno ciascuno la propria autonomia, e lo stesso vale per la rotazione dell'equipaggio quando il cambio si fa in porto. Il ritmo degli scali lo decide la più corta. Nell'esempio è il carburante, e il resto dell'articolo segue quello.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da una nave o da un progetto reali. La nave parte con 380 m³ di gasolio utilizzabile e deve arrivare in porto con almeno 40 m³, la riserva che l'armatore si è dato. Il sito è a 180 miglia: a 10 nodi sono 18 ore di transito in ciascun verso, e 13,5 m³ di carburante con un consumo di transito di 18 m³ al giorno. Tolti la riserva, l'andata e il ritorno, per il lavoro sul posto restano 313 m³ a ogni tratta, cioè fra uno scalo e il successivo.</p>

<p>Sul posto la nave consuma 9 m³ al giorno in rilievo, 20 in DP e 5 in attesa del meteo. Il mare consente di lavorare il 70% del tempo; nel restante 30% la nave aspetta. Ogni scalo richiede l'andata, il ritorno e 24 ore in banchina: 60 ore, due giorni e mezzo.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Impiego sul posto</th><th class="num">Consumo (m³/giorno)</th><th class="num">Autonomia sul posto (giorni)</th></tr>
</thead>
<tbody>
<tr><td>solo rilievo</td><td class="num">9,0</td><td class="num">34,8</td></tr>
<tr><td>solo DP</td><td class="num">20,0</td><td class="num">15,7</td></tr>
<tr><td>solo attesa del meteo</td><td class="num">5,0</td><td class="num">62,6</td></tr>
<tr><td>campagna di rilievo: 70% rilievo, 30% attesa</td><td class="num">7,8</td><td class="num">40,1</td></tr>
<tr><td>campagna geotecnica: 70% DP, 30% attesa</td><td class="num">15,5</td><td class="num">20,2</td></tr>
</tbody>
</table>
</div>

<p>La prima riga è il numero dell'offerta: 313 m³ divisi per 9 fanno 34,8 giorni, arrotondati a 35. È l'autonomia giusta per il lavoro che quella nave fa più spesso. Nella campagna geotecnica, con lo stesso serbatoio, scende a 20,2 giorni: il DP consuma più del doppio del rilievo, e le ore di attesa, che consumano poco, non bastano a compensare.</p>

<div class="pull"><strong>20 giorni</strong><span>l'autonomia della nave nella campagna geotecnica dell'esempio: l'offerta ne dichiara 35, calcolati sul consumo di un rilievo</span></div>
"""
                   + """
<h2>Gli scali che ne derivano</h2>

<p>Novanta giorni sul posto con 35 giorni di autonomia richiedono due scali, ai giorni 35 e 70. Con 20,2 giorni ne richiedono quattro, ai giorni 20,2, 40,4, 60,6 e 80,8, e l'ultima tratta dura 9,2 giorni.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th></th><th class="num">Programma</th><th class="num">Campagna</th></tr>
</thead>
<tbody>
<tr><td>Autonomia sul posto (giorni)</td><td class="num">35</td><td class="num">20,2</td></tr>
<tr><td>Scali</td><td class="num">2</td><td class="num">4</td></tr>
<tr><td>Giorni di scalo</td><td class="num">5,0</td><td class="num">10,0</td></tr>
<tr><td>Giorni di calendario, con i transiti di inizio e fine</td><td class="num">96,5</td><td class="num">101,5</td></tr>
</tbody>
</table>
</div>

<p>I due scali in più valgono cinque giorni di calendario, il 5% della campagna. E il numero di scali non cresce in proporzione: cresce a gradini. Con 20,2 giorni di autonomia, fino a 80 giorni sul posto bastano tre scali; oltre ne serve un quarto, e nell'esempio i giorni sono 90. Una campagna che il meteo allunga di qualche giorno può aggiungere uno scalo intero, che a sua volta la allunga ancora.</p>

<h2>Le obiezioni</h2>

<p>La prima: l'autonomia dichiarata è corretta. Lo è, per il modo in cui è calcolata. Il difetto non sta nel numero ma nell'uso: il programma ha diviso la durata della campagna per un'autonomia calcolata su un altro lavoro. Una scheda che desse il consumo per modo renderebbe il conto immediato; una che dà un solo numero in giorni lo nasconde.</p>

<p>La seconda: lo scalo si fa quando il mare è brutto, e allora non costa niente. Costa meno se lo si sceglie, non se capita. Uno scalo che cade a caso rispetto al meteo trova il mare lavorabile per il 70% delle sue ore, come ogni altro momento della campagna, e quelle ore di lavoro vanno recuperate sul posto: in media il calendario si allunga dell'intera durata dello scalo. Per far cadere lo scalo in una mareggiata bisogna poterla aspettare, cioè partire con un margine di carburante. Con tre giorni di margine la tratta scende a 17,2 giorni, e gli scali in 90 giorni passano da quattro a cinque. Lo scambio fra margine e numero di scali è una scelta da fare nel programma, non a bordo il giorno in cui il carburante scarseggia.</p>

<p>La terza: il carburante si può prendere in mare, e l'equipaggio si può cambiare con l'elicottero o con una nave di appoggio. Si può, e spesso costa meno di uno scalo. Ma anche queste soluzioni hanno un limite di stato del mare per il trasferimento, un costo e un ritmo, e il ritmo lo decide di nuovo il consumo. Se il contractor intende usarle, il posto per dirlo è l'offerta, con la frequenza e le condizioni, non il rapporto giornaliero.</p>

<p>La quarta: cinque giorni su cento sono pochi. Sono pochi rispetto alla campagna, non rispetto al float che la separa dalla milestone successiva, e soprattutto non compaiono come scostamento da nessuna parte. Nel rapporto giornaliero i giorni di scalo sono transito e sosta in porto, attività classificate correttamente: nessuna categoria dice che il programma non li prevedeva. Lo scostamento si vede alla fine, distribuito su voci tutte legittime.</p>

<p>La quinta: i consumi sono sintetici, e una nave vera consuma in modo diverso. È vero, e il consumo in DP dipende anche dal mare e dalla corrente: per questo i numeri dell'esempio non si trasferiscono a una nave reale. Si trasferisce il meccanismo. Se il lavoro previsto consuma più di quello su cui è calcolata l'autonomia, la tratta si accorcia nella stessa proporzione. I consumi veri stanno nei registri di bordo delle campagne precedenti, ed è da lì che vanno presi.</p>
"""
                   + """
<h2>Che cosa chiedere nell'offerta e nel programma</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>L'autonomia per risorsa, non un numero solo.</strong><span class="t"> Carburante, acqua dolce, viveri e rotazione dell'equipaggio, ciascuno con la propria durata, e l'indicazione di quale vincola gli scali.</span></span></li>
  <li><span class="k">02</span><span><strong>Il consumo per modo di impiego.</strong><span class="t"> Transito, rilievo, DP, attesa del meteo e sosta in porto, in m³ al giorno, ricavati dai registri di bordo delle campagne precedenti e non dalla scheda della nave.</span></span></li>
  <li><span class="k">03</span><span><strong>La riserva e la durata dello scalo.</strong><span class="t"> Con quanto carburante la nave deve arrivare in porto, quante ore servono in banchina e da quale porto, perché da lì dipende il transito.</span></span></li>
  <li><span class="k">04</span><span><strong>Il piano degli scali nel programma.</strong><span class="t"> Calcolato sul consumo di ogni fase della campagna, con le date previste, il margine con cui si parte per poter scegliere il momento, e le eventuali alternative in mare con i loro limiti.</span></span></li>
  <li><span class="k">05</span><span><strong>L'autonomia residua nel rapporto giornaliero.</strong><span class="t"> I giorni di autonomia che restano al consumo della fase in corso, accanto ai giorni che mancano allo scalo previsto. Quando il primo numero scende sotto il secondo, lo scalo si anticipa, e il programma va aggiornato quel giorno, non a fine campagna.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>L'autonomia in giorni è una quantità a bordo divisa per un consumo, e il consumo dipende dal lavoro. Un'autonomia dichiarata senza il modo con cui è calcolata vale per un lavoro che forse non è il vostro: nell'esempio, 35 giorni in rilievo diventano 20 in una campagna in DP, e due scali diventano quattro. Un'offerta che dà i consumi per modo e un programma che ne ricava gli scali trasformano un numero di scheda in un piano che si può verificare dal primo giorno di campagna.</p>

<h3>Riferimenti</h3>

<ul>
  <li>Su questo sito: <em>Il 63% del tempo non è una finestra: la durata delle operazioni che non si interrompono</em>, per il meteo trattato come persistenza e non come percentuale; <em>La classificazione del tempo nave: chi paga la giornata in cui non si è lavorato</em>, per le categorie del rapporto giornaliero; <em>Le lessons learned che nessuno rilegge, e come si scrive una nota che verrà usata</em>, per la misura scritta come parametro invece che come percentuale.</li>
</ul>

<div class="callout">
  <p>CLEGAR rilegge offerte e programmi operativi per conto del committente. Se avete una campagna con un piano degli scali costruito sull'autonomia di scheda, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The proposal for a vessel-based geotechnical campaign declares an endurance of 35 days. The site is 180 miles from the supply port, the work needs 90 days on site, and the schedule provides for two port calls to replenish: 90 days divided into legs of 35. The vessel makes four. The figure in the proposal is not wrong: it is the endurance at the consumption of a geophysical survey, while the campaign spends seven tenths of its time on dynamic positioning (DP), which burns more than twice as much.</p>

<p>This article shows why endurance is not a property of the vessel but the ratio between what it has on board and the consumption it uses it at, how many port calls and how many days follow in the example, which objections come up and what to ask for in the proposal and the schedule.</p>

<h2>What endurance measures</h2>

<p>Endurance in days is a division: a quantity on board divided by a daily consumption. The numerator is on the vessel's datasheet – tank capacity, fresh water, provisions. The denominator is not, because it depends on what the vessel is doing: in transit, surveying at four or five knots, holding on DP over a location, or waiting for the sea to go down. The same tank lasts a different number of days in each of these modes, and an endurance written without the mode does not say which one it applies to.</p>

<p>And there is more than one quantity on board. Fuel, fresh water and provisions each have their own endurance, and so does the crew rotation when the change is made in port. The rhythm of the port calls is set by the shortest. In the example it is the fuel, and the rest of the article follows that.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from a real vessel or project. The vessel sails with 380 m³ of usable gas oil and has to reach port with at least 40 m³, the reserve its owner has set. The site is 180 miles away: at 10 knots that is 18 hours of transit each way, and 13.5 m³ of fuel at a transit consumption of 18 m³ per day. After the reserve, the outbound and the return transit, 313 m³ are left for the work on site on each leg, that is between one port call and the next.</p>

<p>On site the vessel burns 9 m³ per day surveying, 20 on DP and 5 waiting on weather. The sea allows work 70% of the time; for the remaining 30% the vessel waits. Each port call takes the outbound transit, the return and 24 hours alongside: 60 hours, two and a half days.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Use on site</th><th class="num">Consumption (m³/day)</th><th class="num">Endurance on site (days)</th></tr>
</thead>
<tbody>
<tr><td>survey only</td><td class="num">9.0</td><td class="num">34.8</td></tr>
<tr><td>DP only</td><td class="num">20.0</td><td class="num">15.7</td></tr>
<tr><td>waiting on weather only</td><td class="num">5.0</td><td class="num">62.6</td></tr>
<tr><td>survey campaign: 70% survey, 30% waiting</td><td class="num">7.8</td><td class="num">40.1</td></tr>
<tr><td>geotechnical campaign: 70% DP, 30% waiting</td><td class="num">15.5</td><td class="num">20.2</td></tr>
</tbody>
</table>
</div>

<p>The first row is the figure in the proposal: 313 m³ divided by 9 makes 34.8 days, rounded to 35. It is the right endurance for the work that vessel does most often. On the geotechnical campaign, with the same tank, it falls to 20.2 days: DP burns more than twice as much as surveying, and the hours of waiting, which burn little, are not enough to make up for it.</p>

<div class="pull"><strong>20 days</strong><span>the vessel's endurance on the geotechnical campaign of the example: the proposal declares 35, calculated at the consumption of a survey</span></div>
"""
                   + """
<h2>The port calls that follow</h2>

<p>Ninety days on site with 35 days of endurance need two port calls, on days 35 and 70. With 20.2 days they need four, on days 20.2, 40.4, 60.6 and 80.8, and the last leg lasts 9.2 days.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th></th><th class="num">Schedule</th><th class="num">Campaign</th></tr>
</thead>
<tbody>
<tr><td>Endurance on site (days)</td><td class="num">35</td><td class="num">20.2</td></tr>
<tr><td>Port calls</td><td class="num">2</td><td class="num">4</td></tr>
<tr><td>Port call days</td><td class="num">5.0</td><td class="num">10.0</td></tr>
<tr><td>Calendar days, with the opening and closing transits</td><td class="num">96.5</td><td class="num">101.5</td></tr>
</tbody>
</table>
</div>

<p>The two extra calls are worth five calendar days, 5% of the campaign. And the number of calls does not grow in proportion: it grows in steps. With 20.2 days of endurance, up to 80 days on site three calls are enough; beyond that a fourth is needed, and in the example the days are 90. A campaign that the weather stretches by a few days can add a whole port call, which in turn stretches it further.</p>

<h2>The objections</h2>

<p>The first: the declared endurance is correct. It is, for the mode it is calculated in. The fault is not in the figure but in its use: the schedule divided the duration of the campaign by an endurance calculated on different work. A datasheet giving consumption by mode would make the calculation immediate; one giving a single figure in days hides it.</p>

<p>The second: the port call is made when the sea is bad, and then it costs nothing. It costs less if it is chosen, not if it happens. A port call falling at random with respect to the weather finds the sea workable for 70% of its hours, like any other moment of the campaign, and those working hours have to be made up on site: on average the calendar grows by the whole duration of the call. To make the call fall in a storm one has to be able to wait for the storm, that is sail with a fuel margin. With three days of margin the leg falls to 17.2 days, and the calls in 90 days go from four to five. The trade-off between margin and number of calls is a choice to make in the schedule, not on board on the day fuel runs low.</p>

<p>The third: fuel can be taken at sea, and the crew can be changed by helicopter or by a support vessel. It can, and it often costs less than a port call. But these solutions too have a sea state limit for the transfer, a cost and a rhythm, and the rhythm is again set by consumption. If the contractor intends to use them, the place to say so is the proposal, with the frequency and the conditions, not the daily report.</p>

<p>The fourth: five days out of a hundred are few. They are few compared with the campaign, not compared with the float that separates it from the next milestone, and above all they do not show up as a deviation anywhere. In the daily report the port call days are transit and time in port, activities correctly classified: no category says that the schedule did not provide for them. The deviation shows at the end, spread over items that are all legitimate.</p>

<p>The fifth: the consumptions are synthetic, and a real vessel burns differently. True, and consumption on DP also depends on sea and current: that is why the numbers of the example do not transfer to a real vessel. The mechanism does. If the planned work burns more than the work the endurance is calculated on, the leg shortens in the same proportion. The real consumptions are in the vessel's logs from previous campaigns, and that is where they have to be taken from.</p>
"""
                   + """
<h2>What to ask for in the proposal and the schedule</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Endurance by resource, not a single figure.</strong><span class="t"> Fuel, fresh water, provisions and crew rotation, each with its own duration, and a statement of which one constrains the port calls.</span></span></li>
  <li><span class="k">02</span><span><strong>Consumption by mode of use.</strong><span class="t"> Transit, survey, DP, waiting on weather and time in port, in m³ per day, taken from the vessel's logs of previous campaigns and not from its datasheet.</span></span></li>
  <li><span class="k">03</span><span><strong>The reserve and the duration of a port call.</strong><span class="t"> How much fuel the vessel has to reach port with, how many hours are needed alongside and from which port, because the transit depends on it.</span></span></li>
  <li><span class="k">04</span><span><strong>The port call plan in the schedule.</strong><span class="t"> Calculated on the consumption of each phase of the campaign, with the planned dates, the margin the vessel sails with so the moment can be chosen, and any alternatives at sea with their limits.</span></span></li>
  <li><span class="k">05</span><span><strong>Remaining endurance in the daily report.</strong><span class="t"> The days of endurance left at the consumption of the current phase, next to the days remaining to the planned port call. When the first number falls below the second, the call is brought forward, and the schedule is updated that day, not at the end of the campaign.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>Endurance in days is a quantity on board divided by a consumption, and the consumption depends on the work. An endurance declared without the mode it is calculated in applies to work that may not be yours: in the example, 35 days of surveying become 20 on a DP campaign, and two port calls become four. A proposal that gives consumption by mode and a schedule that derives the port calls from it turn a datasheet figure into a plan that can be checked from the first day of the campaign.</p>

<h3>References</h3>

<ul>
  <li>On this site: <em>63% of the time is not a window: the duration of operations that cannot be interrupted</em>, for weather treated as persistence rather than as a percentage; <em>Classifying vessel time: who pays for the day nothing was done</em>, for the categories of the daily report; <em>The lessons learned nobody rereads, and how to write a note that will be used</em>, for a measure written as a parameter rather than as a percentage.</li>
</ul>

<div class="callout">
  <p>CLEGAR reviews proposals and operational schedules on behalf of the client. If you have a campaign with a port call plan built on datasheet endurance, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'persistenza-finestre',
        'topic': 'pm',
        'date': '2026-12-09',
        'slug': {'it': 'persistenza-delle-finestre-meteo',
                 'en': 'weather-window-persistence'},
        'title': {
            'it': 'Il 63% del tempo non è una finestra: la durata delle operazioni che non si interrompono',
            'en': '63% of the time is not a window: the duration of operations that cannot be interrupted',
        },
        'meta_title': {
            'it': 'Persistenza delle finestre meteo nel programma | Insights',
            'en': 'Weather window persistence in the schedule | Insights',
        },
        'desc': {
            'it': ('Perché dividere il lavoro per la percentuale di tempo sotto il limite operativo sottostima '
                   'la durata delle operazioni che richiedono ore continue di mare calmo, di quanto, e che cosa '
                   'chiedere nel programma.'),
            'en': ('Why dividing the work by the percentage of time below the operating limit underestimates '
                   'the duration of operations that need continuous hours of calm sea, by how much, and what '
                   'to ask for in the schedule.'),
        },
        'abstract': {
            'it': ("Otto sondaggi da 36 ore continue, un limite di 1,5 m e un mare che vi resta sotto il 63% del "
                   "tempo: il programma scrive 19 giorni, la simulazione sulla serie oraria ne dà 27 di media. "
                   "La percentuale dice quante ore sono buone, non quante sono consecutive, e con il margine "
                   "per la contingenza la differenza raddoppia."),
            'en': ('Eight boreholes of 36 continuous hours, a 1.5 m limit and a sea that stays below it 63% of '
                   'the time: the schedule says 19 days, a simulation on the hourly series gives 27 on average. '
                   'The percentage says how many hours are good, not how many are consecutive, and with the '
                   'margin for contingency the difference doubles.'),
        },
        'body': {
            'it': """
<p class="lede">Il programma di una campagna geotecnica da nave prevede otto sondaggi da 36 ore di lavoro ciascuno, con un limite operativo di 1,5 m di altezza d'onda significativa. L'hindcast dice che nella stagione scelta il mare resta sotto quel limite il 63% del tempo, e il planner divide: 288 ore di lavoro diviso 0,63 fa 19 giorni di calendario. Il conto è giusto per un lavoro che si può interrompere a ogni ora e riprendere quando il mare cala. Un sondaggio che, una volta iniziato, deve finire non è quel lavoro, e la stessa campagna dura in media 27 giorni.</p>

<p>Questo articolo mostra da dove vengono quegli otto giorni, perché crescono con la durata del blocco che non si interrompe, che cosa vi aggiunge il margine per la contingenza, quali obiezioni si sentono e che cosa chiedere nel programma.</p>

<h2>Che cosa misura la percentuale</h2>

<p>La percentuale di operatività è la frazione delle ore in cui l'altezza d'onda significativa sta sotto il limite operativo. Nel programma si chiama spesso finestra operativa, ma non dice niente di come quelle ore sono distribuite: lo stesso 63% può essere fatto di lunghe calme separate da poche mareggiate o di molte calme brevi separate da molte mareggiate brevi.</p>

<p>Per un lavoro che si interrompe e si riprende senza perdite, la distribuzione non conta: ogni ora buona produce un'ora di lavoro, e il calendario è il lavoro diviso la percentuale. Per un'operazione che richiede 36 ore consecutive conta tutto. Una calma di 30 ore non serve, e di una calma di 50 ore se ne usano 36: le altre 14 restano buone e inutilizzate. La grandezza che decide la durata è la persistenza, cioè quanto spesso il mare resta sotto il limite per almeno la durata dell'operazione.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali. Lo stato del mare è una serie oraria simulata di altezza d'onda significativa, con mediana di 1,25 m e calme e mareggiate che durano da qualche ora a diversi giorni: sotto il limite di 1,5 m resta il 63% del tempo. Metà delle calme non supera le 35 ore, la media è di 59 ore.</p>

<p>Otto sondaggi da 36 ore di lavoro ciascuno, 288 ore in tutto. Nell'esempio un sondaggio interrotto non si riprende: si recupera l'attrezzatura e si ricomincia da capo. Ogni sondaggio parte solo se il mare resterà sotto il limite per tutte le 36 ore, come se la previsione fosse perfetta, e i trasferimenti fra un punto e l'altro sono trascurati. La campagna parte in un'ora qualunque della serie, e la simulazione la ripete da diverse migliaia di date di partenza.</p>

<p>Per confronto, la stessa quantità di lavoro è divisa in blocchi più corti: 288 blocchi da un'ora, cioè un lavoro che si interrompe e si riprende a ogni ora, poi blocchi da 6, 12, 24 e 36 ore.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Lavoro di 288 ore in blocchi continui da</th><th class="num">Blocchi</th><th class="num">Giorni di calendario (media)</th><th class="num">Giorni di calendario (P80)</th></tr>
</thead>
<tbody>
<tr><td>calcolo del programma: 288 / 0,63</td><td class="num">–</td><td class="num">19</td><td class="num">–</td></tr>
<tr><td>1 ora (lavoro interrompibile)</td><td class="num">288</td><td class="num">20</td><td class="num">24</td></tr>
<tr><td>6 ore</td><td class="num">48</td><td class="num">21</td><td class="num">25</td></tr>
<tr><td>12 ore</td><td class="num">24</td><td class="num">22</td><td class="num">26</td></tr>
<tr><td>24 ore</td><td class="num">12</td><td class="num">24</td><td class="num">30</td></tr>
<tr><td>36 ore</td><td class="num">8</td><td class="num">27</td><td class="num">34</td></tr>
</tbody>
</table>
</div>

<p>Il P80 è la durata che la campagna non supera in otto partenze su dieci. La riga del lavoro interrompibile dà quasi il risultato del calcolo del programma: la media è più alta di mezza giornata perché una campagna che parte durante una mareggiata la deve prima aspettare. Da lì in avanti, con lo stesso mare e la stessa quantità di lavoro, la durata cresce con la lunghezza del blocco. Con blocchi da 36 ore la media è di 27 giorni, il 40% in più dei 19 del programma.</p>

<div class="pull"><strong>27 giorni</strong><span>la durata media di otto sondaggi da 36 ore continue in un mare che resta sotto il limite il 63% del tempo: il programma, con la stessa percentuale, ne scrive 19</span></div>

<p>Da dove vengono gli otto giorni si vede dalle calme. Le calme più corte di 36 ore, metà del totale, non possono ospitare un sondaggio. Sono però le più brevi, e contengono solo il 13% delle ore buone: il resto della perdita sta nelle code delle calme lunghe, le ore che avanzano quando un sondaggio è finito e il successivo non ci sta più.</p>

<p>Detto con il linguaggio del programma: 288 ore sono 12 giorni di lavoro. Il calcolo con la percentuale vi aggiunge il 59% di tempo meteo, la campagna a blocchi da 36 ore ne richiede il 123%.</p>
"""
                   + """
<h2>La finestra è più lunga dell'operazione</h2>

<p>Finora ogni sondaggio richiedeva una finestra esattamente lunga quanto il lavoro. Nessuno pianifica così: se qualcosa va storto a metà – un'attrezzatura da ripristinare, una manovra da ripetere – il mare deve restare buono abbastanza a lungo da finire o da mettere tutto in sicurezza.</p>

<p>Per le operazioni marine – sollevamenti, trasporti, installazioni – le norme DNV lo scrivono da anni. Il periodo di riferimento dell'operazione è la durata pianificata più un tempo di contingenza, e la finestra richiesta è lunga quanto il periodo di riferimento, non quanto la durata pianificata. Se la contingenza non è valutata in dettaglio, il periodo di riferimento è di norma almeno il doppio della durata pianificata; una contingenza del 50% è accettata per operazioni ripetitive di cui la durata è nota dall'esperienza, e una inferiore a 6 ore di norma non lo è.</p>

<p>Un sondaggio non è un'operazione marina in quel senso, ma il ragionamento si applica uguale. La tabella ripete i sondaggi da 36 ore chiedendo finestre più lunghe: il lavoro consumato resta di 36 ore per sondaggio, la finestra richiesta per partire cresce.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Otto sondaggi da 36 ore, finestra richiesta</th><th class="num">Giorni di calendario (media)</th><th class="num">Giorni di calendario (P80)</th></tr>
</thead>
<tbody>
<tr><td>36 ore (nessuna contingenza)</td><td class="num">27</td><td class="num">34</td></tr>
<tr><td>54 ore (contingenza del 50%)</td><td class="num">36</td><td class="num">47</td></tr>
<tr><td>72 ore (periodo di riferimento doppio)</td><td class="num">47</td><td class="num">64</td></tr>
</tbody>
</table>
</div>

<p>Con il periodo di riferimento doppio la campagna dura in media 47 giorni, due volte e mezzo i 19 del programma, e in due partenze su dieci supera i 64. La percentuale di operatività è sempre la stessa, 63%.</p>

<h2>Le obiezioni</h2>

<p>La prima: il weather allowance copre già il meteo. Lo copre se è calcolato sulla persistenza. Un weather allowance in percentuale della durata, o la durata divisa per l'operatività, è lo stesso calcolo della prima riga della tabella, e nell'esempio vale 19 giorni. La differenza fra il lavoro interrompibile e quello a blocchi non entra in nessun numero ricavato dalla sola percentuale, per quanto prudente.</p>

<p>La seconda: aspettare la finestra è il mestiere del contractor. Lo è, e l'attesa resta tempo di calendario. Su un noleggio con clausole come quelle viste nell'articolo sulla classificazione del tempo nave, una nave ferma perché il mare supera il limite è in weather standby e resta on hire: gli otto giorni dell'esempio, o i ventotto con il periodo di riferimento doppio, sono in buona parte giornate di nave pagate. Che il programma non li preveda non li elimina: li sposta dalla pianificazione alla contestazione.</p>

<p>La terza: un sondaggio si può sospendere. Alcuni sì, con un costo, e allora il blocco che conta non è il sondaggio intero ma la parte che non si interrompe, più il tempo per mettere tutto in sicurezza. È lo stesso criterio che la norma DNV usa per le operazioni lunghe che si possono fermare. Il metodo non cambia: cambia la durata del blocco da mettere in tabella, e quella va dichiarata per ogni attività invece di essere lasciata implicita.</p>

<p>La quarta: la serie è sintetica e il mare vero è diverso. È vero, e per questo i numeri dell'esempio non si trasferiscono a un sito reale. Quanto pesa la persistenza dipende da quanto durano le calme del sito rispetto al blocco dell'operazione: dove le calme sono lunghe la differenza si riduce, dove sono brevi cresce. Che una durata ricavata dalla sola percentuale sia ottimista per un'operazione che non si interrompe, invece, non dipende dal sito: una calma più corta del blocco non si usa mai, una più lunga lascia un resto.</p>

<p>La quinta: la previsione non è perfetta. Nella simulazione lo è, e anche per questo i numeri sono ottimisti. Con una previsione vera la partenza si decide su un limite ridotto, per tenere conto dell'incertezza della previsione stessa: la norma DNV lo fa con un fattore alfa che moltiplica il limite operativo. Nella tabella di base, per un'operazione fino a 36 ore, il fattore vale 0,62 con un limite di 1 m e 0,71 con un limite di 2 m; interpolato a 1,5 m vale 0,665, e il sondaggio parte solo con una previsione sotto 1,0 m. Le finestre utili diventano più rare, e la campagna più lunga.</p>
"""
                   + """
<h2>Che cosa chiedere nel programma</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La durata del blocco che non si interrompe, per ogni attività.</strong><span class="t"> Quante ore consecutive richiede, che cosa succede se il mare supera il limite a metà, e quanto tempo serve per mettere tutto in sicurezza.</span></span></li>
  <li><span class="k">02</span><span><strong>La finestra richiesta, con la sua contingenza.</strong><span class="t"> La durata pianificata e il tempo di contingenza dichiarati separatamente, e la finestra calcolata sulla loro somma.</span></span></li>
  <li><span class="k">03</span><span><strong>Statistiche di persistenza, non soltanto di superamento.</strong><span class="t"> Dall'hindcast del sito, per il limite di ogni attività e la sua finestra: quante finestre di quella durata ci sono in media nel mese, e quanto si aspetta in media la prossima.</span></span></li>
  <li><span class="k">04</span><span><strong>La durata come distribuzione.</strong><span class="t"> La campagna simulata sulla serie oraria dell'hindcast, partendo da molte date diverse, con la media e il P80, invece del lavoro diviso la percentuale.</span></span></li>
  <li><span class="k">05</span><span><strong>Il criterio di partenza su previsione.</strong><span class="t"> Il limite con cui si decide di iniziare un blocco, e quanto è più basso del limite operativo, perché è quello che stabilisce quali finestre si usano davvero.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>La percentuale di operatività conta le ore buone senza guardare se sono consecutive. Per un lavoro che si interrompe e si riprende basta; per un'operazione che, una volta iniziata, deve finire, contano solo le calme lunghe almeno quanto la finestra richiesta, e di ognuna si perde il resto. Nell'esempio sono otto giorni in più dei diciannove del programma senza contingenza, e ventotto con il periodo di riferimento doppio. Un programma che dichiara per ogni attività il blocco che non si interrompe e la finestra che gli serve trasforma una divisione in una durata che si può verificare sull'hindcast.</p>

<h3>Riferimenti</h3>

<ul>
  <li>DNV, DNV-OS-H101 <em>Marine Operations, General</em>, ottobre 2011: sezione 4, B200–B400, periodo di riferimento TR = TPOP + TC, periodo di riferimento almeno doppio della durata pianificata quando la contingenza non è valutata in dettaglio, contingenza del 50% per operazioni ripetitive e non inferiore a 6 ore; B500, operazioni a restrizione meteo; B700 e tabella 4-1, fattore alfa per le onde. Nel 2016 la norma è stata sostituita dalla DNVGL-ST-N001 <em>Marine operations and marine warranty</em>, oggi DNV-ST-N001.</li>
</ul>

<div class="callout">
  <p>CLEGAR rilegge programmi e analisi meteo-marine per conto del committente. Se avete una campagna con operazioni che non si interrompono e un programma costruito sulla percentuale di operatività, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The schedule of a vessel-based geotechnical campaign provides for eight boreholes of 36 working hours each, with an operating limit of 1.5 m significant wave height. The hindcast says that in the chosen season the sea stays below that limit 63% of the time, and the planner divides: 288 working hours divided by 0.63 makes 19 calendar days. The arithmetic is right for work that can be interrupted at any hour and resumed when the sea goes down. A borehole that, once started, has to be finished is not that work, and the same campaign takes 27 days on average.</p>

<p>This article shows where those eight days come from, why they grow with the length of the block that cannot be interrupted, what the margin for contingency adds to them, which objections come up and what to ask for in the schedule.</p>

<h2>What the percentage measures</h2>

<p>The workability percentage is the fraction of hours in which significant wave height stays below the operating limit. In the schedule it is often called the operating window, but it says nothing about how those hours are distributed: the same 63% can be made of long calms separated by a few storms or of many short calms separated by many short storms.</p>

<p>For work that is interrupted and resumed without loss, the distribution does not matter: every good hour produces an hour of work, and the calendar is the work divided by the percentage. For an operation that needs 36 consecutive hours it matters entirely. A 30-hour calm is of no use, and of a 50-hour calm 36 hours are used: the other 14 stay good and unused. The quantity that decides the duration is persistence, that is how often the sea stays below the limit for at least the duration of the operation.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects. The sea state is a simulated hourly series of significant wave height, with a median of 1.25 m and calms and storms lasting from a few hours to several days: it stays below the 1.5 m limit 63% of the time. Half of the calms last no more than 35 hours, the mean is 59 hours.</p>

<p>Eight boreholes of 36 working hours each, 288 hours in all. In the example an interrupted borehole is not resumed: the equipment is recovered and the borehole starts again from scratch. Each borehole starts only if the sea will stay below the limit for all 36 hours, as if the forecast were perfect, and moves between locations are neglected. The campaign starts at an arbitrary hour of the series, and the simulation repeats it from several thousand start dates.</p>

<p>For comparison, the same amount of work is divided into shorter blocks: 288 one-hour blocks, that is work interrupted and resumed at any hour, then blocks of 6, 12, 24 and 36 hours.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>288 hours of work in continuous blocks of</th><th class="num">Blocks</th><th class="num">Calendar days (mean)</th><th class="num">Calendar days (P80)</th></tr>
</thead>
<tbody>
<tr><td>schedule calculation: 288 / 0.63</td><td class="num">–</td><td class="num">19</td><td class="num">–</td></tr>
<tr><td>1 hour (interruptible work)</td><td class="num">288</td><td class="num">20</td><td class="num">24</td></tr>
<tr><td>6 hours</td><td class="num">48</td><td class="num">21</td><td class="num">25</td></tr>
<tr><td>12 hours</td><td class="num">24</td><td class="num">22</td><td class="num">26</td></tr>
<tr><td>24 hours</td><td class="num">12</td><td class="num">24</td><td class="num">30</td></tr>
<tr><td>36 hours</td><td class="num">8</td><td class="num">27</td><td class="num">34</td></tr>
</tbody>
</table>
</div>

<p>P80 is the duration the campaign does not exceed in eight start dates out of ten. The interruptible-work row gives almost the result of the schedule calculation: the mean is half a day higher because a campaign that starts during a storm has to wait for it to pass first. From there on, with the same sea and the same amount of work, the duration grows with the length of the block. With 36-hour blocks the mean is 27 days, 40% more than the schedule's 19.</p>

<div class="pull"><strong>27 days</strong><span>the mean duration of eight boreholes of 36 continuous hours in a sea that stays below the limit 63% of the time: the schedule, with the same percentage, says 19</span></div>

<p>Where the eight days come from shows in the calms. The calms shorter than 36 hours, half of the total, cannot hold a borehole. But they are the shortest ones, and they contain only 13% of the good hours: the rest of the loss lies in the tails of the long calms, the hours left over when one borehole is finished and the next one no longer fits.</p>

<p>Put in the language of the schedule: 288 hours are 12 days of work. The calculation with the percentage adds 59% of weather time to them, the campaign in 36-hour blocks needs 123%.</p>
"""
                   + """
<h2>The window is longer than the operation</h2>

<p>So far every borehole required a window exactly as long as the work. Nobody plans that way: if something goes wrong halfway – equipment to restore, a manoeuvre to repeat – the sea has to stay good long enough to finish or to make everything safe.</p>

<p>For marine operations – lifts, transports, installations – DNV standards have stated this for years. The operation reference period is the planned operation period plus a contingency time, and the required window is as long as the reference period, not as long as the planned period. If contingency is not assessed in detail, the reference period is normally at least twice the planned period; a contingency of 50% is accepted for repetitive operations whose duration is known from experience, and one below 6 hours normally is not.</p>

<p>A borehole is not a marine operation in that sense, but the reasoning applies just the same. The table repeats the 36-hour boreholes asking for longer windows: the work consumed stays at 36 hours per borehole, the window required to start grows.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Eight 36-hour boreholes, required window</th><th class="num">Calendar days (mean)</th><th class="num">Calendar days (P80)</th></tr>
</thead>
<tbody>
<tr><td>36 hours (no contingency)</td><td class="num">27</td><td class="num">34</td></tr>
<tr><td>54 hours (50% contingency)</td><td class="num">36</td><td class="num">47</td></tr>
<tr><td>72 hours (reference period doubled)</td><td class="num">47</td><td class="num">64</td></tr>
</tbody>
</table>
</div>

<p>With the reference period doubled the campaign takes 47 days on average, two and a half times the schedule's 19, and in two start dates out of ten it exceeds 64. The workability percentage is the same throughout, 63%.</p>

<h2>The objections</h2>

<p>The first: the weather allowance already covers the weather. It does if it is calculated on persistence. A weather allowance as a percentage of the duration, or the duration divided by workability, is the same calculation as the first row of the table, and in the example it is worth 19 days. The difference between interruptible work and work in blocks does not enter any number derived from the percentage alone, however prudent.</p>

<p>The second: waiting for the window is the contractor's job. It is, and the waiting is still calendar time. On a charter with clauses like those discussed in the article on vessel time classification, a vessel standing by because the sea exceeds the limit is on weather standby and remains on hire: the eight days of the example, or the twenty-eight with the reference period doubled, are largely paid vessel days. That the schedule does not provide for them does not remove them: it moves them from planning to dispute.</p>

<p>The third: a borehole can be suspended. Some can, at a cost, and then the block that counts is not the whole borehole but the part that cannot be interrupted, plus the time to make everything safe. It is the same criterion the DNV standard uses for long operations that can be halted. The method does not change: what changes is the block duration to put in the table, and it has to be declared for each activity instead of being left implicit.</p>

<p>The fourth: the series is synthetic and the real sea is different. True, and that is why the numbers of the example do not transfer to a real site. How much persistence weighs depends on how long the site's calms last compared with the operation's block: where calms are long the difference shrinks, where they are short it grows. That a duration derived from the percentage alone is optimistic for an operation that cannot be interrupted, on the other hand, does not depend on the site: a calm shorter than the block is never used, a longer one leaves a remainder.</p>

<p>The fifth: the forecast is not perfect. In the simulation it is, and that is another reason the numbers are optimistic. With a real forecast the start is decided on a reduced limit, to allow for the uncertainty of the forecast itself: the DNV standard does this with an alpha factor that multiplies the operating limit. In the base-case table, for an operation of up to 36 hours, the factor is 0.62 with a 1 m limit and 0.71 with a 2 m limit; interpolated at 1.5 m it is 0.665, and the borehole starts only on a forecast below 1.0 m. Useful windows become rarer, and the campaign longer.</p>
"""
                   + """
<h2>What to ask for in the schedule</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The duration of the block that cannot be interrupted, for each activity.</strong><span class="t"> How many consecutive hours it needs, what happens if the sea exceeds the limit halfway, and how long it takes to make everything safe.</span></span></li>
  <li><span class="k">02</span><span><strong>The required window, with its contingency.</strong><span class="t"> Planned period and contingency time declared separately, and the window calculated on their sum.</span></span></li>
  <li><span class="k">03</span><span><strong>Persistence statistics, not only exceedance.</strong><span class="t"> From the site hindcast, for the limit of each activity and its window: how many windows of that length there are on average per month, and how long the wait for the next one is on average.</span></span></li>
  <li><span class="k">04</span><span><strong>Duration as a distribution.</strong><span class="t"> The campaign simulated on the hourly hindcast series, starting from many different dates, with the mean and the P80, instead of the work divided by the percentage.</span></span></li>
  <li><span class="k">05</span><span><strong>The forecast start criterion.</strong><span class="t"> The limit on which the decision to start a block is taken, and how much lower it is than the operating limit, because it is what decides which windows are actually used.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>The workability percentage counts the good hours without looking at whether they are consecutive. For work that is interrupted and resumed that is enough; for an operation that, once started, has to be finished, only calms at least as long as the required window count, and of each one the remainder is lost. In the example that is eight days more than the schedule's nineteen without contingency, and twenty-eight with the reference period doubled. A schedule that declares for each activity the block that cannot be interrupted and the window it needs turns a division into a duration that can be checked against the hindcast.</p>

<h3>References</h3>

<ul>
  <li>DNV, DNV-OS-H101 <em>Marine Operations, General</em>, October 2011: Section 4, B200–B400, reference period TR = TPOP + TC, reference period at least twice the planned period when contingency is not assessed in detail, contingency of 50% for repetitive operations and not less than 6 hours; B500, weather restricted operations; B700 and Table 4-1, alpha factor for waves. In 2016 the standard was replaced by DNVGL-ST-N001 <em>Marine operations and marine warranty</em>, now DNV-ST-N001.</li>
</ul>

<div class="callout">
  <p>CLEGAR reviews schedules and metocean analyses on behalf of the client. If you have a campaign with operations that cannot be interrupted and a schedule built on the workability percentage, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'riduzione-marea',
        'topic': 'geoscience',
        'date': '2026-12-04',
        'slug': {'it': 'riduzione-di-marea-mareografo-lontano',
                 'en': 'tidal-reduction-distant-gauge'},
        'title': {
            'it': "La marea del porto: l'errore di un mareografo a 25 km dal rilievo",
            'en': "The port's tide: the error of a tide gauge 25 km from the survey",
        },
        'meta_title': {
            'it': 'Riduzione di marea da un mareografo lontano | Insights',
            'en': 'Tidal reduction from a distant tide gauge | Insights',
        },
        'desc': {
            'it': ('Come una riduzione di marea fatta con un mareografo lontano lascia nel multibeam un errore '
                   'con il ritmo della marea, perché la tolleranza lo accoglie e il controllo agli incroci può '
                   'non vederlo, e che cosa chiedere nella specifica.'),
            'en': ('How a tidal reduction made with a distant tide gauge leaves an error in multibeam data '
                   'with the rhythm of the tide, why the tolerance absorbs it and the crossline check may '
                   'miss it, and what to ask for in the specification.'),
        },
        'abstract': {
            'it': ("Un mareografo a 25 km, un'alta marea che nell'area arriva 20 minuti dopo e un'escursione "
                   "maggiore del 10%: abbastanza per sbagliare di 30 cm le profondità ridotte in alcune ore "
                   "del giorno, più della metà della tolleranza dell'Order 1a. Il ritardo pesa quasi il "
                   "doppio dell'escursione, e un controllo agli incroci fra linee acquisite nella stessa fase "
                   'di marea non lo vede.'),
            'en': ('A tide gauge 25 km away, high water reaching the area 20 minutes later and a range 10% '
                   'larger: enough to put the reduced depths 30 cm out for some hours of the day, more than '
                   'half the Order 1a tolerance. The delay weighs almost twice as much as the range, and a '
                   'crossline check between lines acquired at the same phase of the tide does not see it.'),
        },
        'body': {
            'it': """
<p class="lede">Il rilievo multibeam di un tracciato di cavo si chiude con un dato conforme alla S-44 e un controllo agli incroci senza anomalie. Le profondità sono ridotte con la marea osservata dal mareografo del porto, come chiede la specifica. Il porto è a 25 km. La marea non sale e non scende ovunque nello stesso momento e della stessa quantità, e per alcune ore ogni giorno le profondità ridotte del rilievo risultano maggiori del vero di quasi 30 cm.</p>

<p>Questo articolo mostra da dove viene quell'errore, perché la tolleranza lo accoglie e il controllo agli incroci può non vederlo, quanto ne toglie una correzione di tempo e quanto una di escursione, quali obiezioni si sentono e che cosa chiedere nella specifica.</p>

<h2>Che cosa sottrae la riduzione di marea</h2>

<p>Un ecoscandaglio misura la distanza fra il trasduttore, che sale e scende con la superficie dell'acqua, e il fondale. Per ottenere una profondità che non dipenda dall'ora in cui è stata misurata, il processing sottrae l'altezza della marea in quel momento, riferita allo zero idrografico. La sottrazione è giusta se l'altezza sottratta è quella dell'acqua sopra il punto misurato. Il mareografo, però, la misura dove è installato.</p>

<p>L'onda di marea si propaga lungo la costa e sulla piattaforma: arriva in punti diversi in momenti diversi, e con escursioni diverse. Se si sottrae la marea del porto a una profondità misurata altrove, nella profondità ridotta resta la differenza fra le due maree: la marea nell'area del rilievo meno quella del porto, in quel momento.</p>

<p>La differenza fra due sinusoidi con lo stesso periodo è a sua volta una sinusoide con quel periodo. L'errore quindi non è costante: cresce, si annulla, cambia segno e torna, con il ritmo della marea. Per una marea semidiurna, ogni dodici ore e venticinque minuti.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali. La marea è ridotta alla sola componente semidiurna principale, una sinusoide con periodo di 12,42 ore: una marea vera ne ha altre, e se ne parla più avanti.</p>

<p>Rilievo multibeam di un tracciato di cavo su fondali di 20 m, a 25 km dal porto in cui è installato il mareografo. Al porto l'escursione di marea è di 3,0 m, cioè un'ampiezza di 1,5 m attorno al livello medio. Nell'area del rilievo l'escursione è di 3,3 m, il 10% in più, e l'alta marea arriva 20 minuti dopo. La specifica chiede di ridurre le profondità con la marea osservata al porto, senza correzioni.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Ore dopo l'alta marea al porto</th><th class="num">Marea al porto (m)</th><th class="num">Marea nell'area (m)</th><th class="num">Errore della profondità ridotta (m)</th></tr>
</thead>
<tbody>
<tr><td class="num">0</td><td class="num">1,50</td><td class="num">1,63</td><td class="num">+0,13</td></tr>
<tr><td class="num">1</td><td class="num">1,31</td><td class="num">1,56</td><td class="num">+0,24</td></tr>
<tr><td class="num">2</td><td class="num">0,80</td><td class="num">1,10</td><td class="num">+0,30</td></tr>
<tr><td class="num">3</td><td class="num">0,08</td><td class="num">0,36</td><td class="num">+0,28</td></tr>
<tr><td class="num">4</td><td class="num">−0,66</td><td class="num">−0,46</td><td class="num">+0,19</td></tr>
<tr><td class="num">5</td><td class="num">−1,23</td><td class="num">−1,17</td><td class="num">+0,06</td></tr>
<tr><td class="num">6</td><td class="num">−1,49</td><td class="num">−1,59</td><td class="num">−0,10</td></tr>
</tbody>
</table>
</div>

<p>L'errore è la marea nell'area meno quella del porto, calcolato prima dell'arrotondamento: in due righe differisce di un centimetro dalla differenza delle colonne arrotondate. Nelle sei ore successive i valori si ripetono con il segno opposto. Quando l'errore è positivo la profondità ridotta è maggiore del vero, quando è negativo è minore. Su una superficie che verrà confrontata con un rilievo precedente, per esempio per seguire la copertura del cavo, entrambi i segni diventano un falso movimento del fondale.</p>

<p>Il massimo, 0,30 m, cade 2 ore e 15 minuti dopo l'alta marea al porto, mentre l'acqua cala. L'errore si annulla 51 minuti prima dell'alta marea al porto e 5 ore e 22 minuti dopo. Una linea acquisita vicino a quei due momenti è quasi esatta; una acquisita due ore più tardi no, con la stessa nave, lo stesso multibeam e lo stesso processing.</p>

<div class="pull"><strong>0,30 m</strong><span>l'errore massimo di una profondità ridotta con la marea di un porto a 25 km: più della metà della tolleranza verticale dell'Order 1a a 20 m, e più dell'intera tolleranza dello Special Order</span></div>

<h2>Perché la tolleranza lo accoglie</h2>

<p>A 20 m di profondità la S-44 ammette per l'Order 1a un'incertezza verticale totale di 0,56 m al 95%: la radice di 0,5² + (0,013 × 20)². L'errore di marea, da solo, ne vale il 54%. Per lo Special Order la tolleranza a 20 m è di 0,29 m, e l'errore di marea da solo la supera.</p>

<p>La tolleranza è il bilancio di tutte le fonti di errore – posizionamento, moto della nave, velocità del suono, immersione dei trasduttori, marea – e questa è una voce sola. Non è nemmeno un errore casuale che si riduce mediando molti fasci: è uguale su tutti i fasci dello stesso ping, cambia lentamente lungo una linea, e una superficie lo conserva tutto. Un dato può restare dentro l'Order 1a in ogni punto e portare comunque, in alcune ore, 30 cm di marea sbagliata.</p>

<h2>Perché il controllo agli incroci può non vederlo</h2>

<p>Il controllo agli incroci confronta due profondità dello stesso punto, misurate da due linee diverse. Se tutte e due portano un errore di marea, all'incrocio si vede la differenza fra due errori, non l'errore. Una linea acquisita 2 ore dopo l'alta marea al porto e una trasversale acquisita mezz'ora più tardi sono sbagliate entrambe di 0,30 m: all'incrocio differiscono di meno di un millimetro.</p>

<p>Lo stesso incrocio, con la trasversale acquisita 8 ore e mezza dopo l'alta marea invece che 2 ore e mezza, mostra una differenza di 0,61 m. Il controllo vede quindi l'errore di marea solo nella misura in cui le linee che si incrociano sono state acquisite in fasi diverse della marea, e lo vede come dispersione delle differenze, senza dire da dove viene. La parte dell'errore comune alle due linee non la vede mai.</p>

<p>La firma si riconosce leggendo le differenze contro l'ora di acquisizione: se crescono con la distanza in fase di marea fra le due linee, la causa è la riduzione. Si riconosce anche nella griglia: fra due linee adiacenti acquisite a un'ora di distanza, nella fascia di sovrapposizione resta un gradino che in questo esempio arriva a 0,15 m.</p>

<h2>Che cosa toglie una correzione</h2>

<p>La cura classica è dividere l'area in zone di marea e dare a ciascuna una correzione di tempo e un rapporto di escursione rispetto al mareografo di riferimento. Le due correzioni non valgono lo stesso.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Correzione applicata alla marea del porto</th><th class="num">Errore massimo (m)</th><th class="num">Quota della TVU Order 1a</th><th class="num">Quota della TVU Special Order</th></tr>
</thead>
<tbody>
<tr><td>nessuna</td><td class="num">0,30</td><td class="num">54%</td><td class="num">104%</td></tr>
<tr><td>solo rapporto di escursione (× 1,10)</td><td class="num">0,28</td><td class="num">49%</td><td class="num">95%</td></tr>
<tr><td>solo correzione di tempo (+20 min)</td><td class="num">0,15</td><td class="num">27%</td><td class="num">51%</td></tr>
<tr><td>tempo ed escursione</td><td class="num">0,00</td><td class="num">0%</td><td class="num">0%</td></tr>
</tbody>
</table>
</div>

<p>Il ritardo pesa più dell'escursione. Corretto soltanto il tempo, resta la differenza di ampiezza fra le due maree, 1,65 − 1,50 = 0,15 m. Corretta soltanto l'escursione, resta quasi tutto lo sfasamento: venti minuti di ritardo su una marea di 3 m valgono quasi il doppio di un'escursione sbagliata del 10%.</p>

<p>L'ultima riga dà zero solo perché nell'esempio la marea è una sinusoide pura. Una marea vera ha più componenti, con ritardi e rapporti che non sono gli stessi per tutte, e una zona con una sola coppia di correzioni lascia un residuo. Nelle specifiche dei rilievi nautici della NOAA, che usano proprio questo metodo, l'errore tipico della riduzione con differenze di tempo e rapporti di escursione è stimato in 0,10 m al 95%, e può superare facilmente 0,20 m dove la marea è complessa o il meteo agisce in modo diverso sulle varie parti dell'area.</p>

<h2>Le obiezioni</h2>

<p>La prima: il mareografo del porto è il riferimento ufficiale. Lo è per lo zero idrografico del porto e per le sue previsioni. Alla riduzione serve invece l'altezza dell'acqua sopra il punto misurato, e il mareografo la misura soltanto dove è installato. Che lo zero idrografico dell'area coincida con quello del porto è una seconda questione, costante nel tempo, che questo articolo non tratta.</p>

<p>La seconda: abbiamo usato la marea osservata, non quella prevista. È la scelta giusta, e la S-44 la preferisce: la marea osservata contiene anche l'effetto del vento e della pressione di quel giorno, che la previsione non conosce. Ma li contiene al porto, e lo sfasamento fra il porto e l'area resta tutto.</p>

<p>La terza: la TVU comprende già la marea. La comprende se qualcuno ce l'ha messa. La S-44 chiede che, quando si riduce con maree osservate o previste, l'incertezza di quei valori entri nel calcolo della TVU. Se la specifica non dice quanto vale quella voce, nessuno l'ha stimata, e una riduzione da un porto a 25 km entra nel bilancio con lo stesso peso di una fatta sul posto.</p>

<p>La quarta: il mareografo non serve, si riduce con il GNSS. Si può: con le quote GNSS della nave riferite all'ellissoide e un modello di separazione fra ellissoide e zero idrografico, la marea non va più misurata altrove. Lontano dalla costa è spesso la soluzione più pratica. Ma l'incertezza si sposta dal mareografo al modello di separazione, che va dichiarato con la sua incertezza come ogni altra voce. E anche dove si riduce con un mareografo, il livello dell'acqua ricavato dal GNSS della nave, filtrato dal moto, è un controllo: confrontato con la marea del porto, ne mostra direttamente il ritardo e il rapporto di escursione. Una differenza costante fra le due curve non disturba il confronto, perché ritardo e rapporto si leggono dall'andamento nel tempo, non dal livello.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Il riferimento di marea con la sua distanza.</strong><span class="t"> Quale mareografo, a quale distanza dall'area, con quali correzioni di tempo e di escursione e da quale fonte sono ricavate.</span></span></li>
  <li><span class="k">02</span><span><strong>Un mareografo nell'area.</strong><span class="t"> Dove l'area è lontana dal mareografo di riferimento, uno strumento temporaneo nell'area o al suo bordo, in funzione per tutta l'acquisizione, per ricavare le correzioni dai dati invece che da una carta. La NOAA chiede ai suoi mareografi temporanei di registrare almeno da tre ore prima dell'inizio dell'acquisizione a tre ore dopo la fine.</span></span></li>
  <li><span class="k">03</span><span><strong>La marea nel bilancio di incertezza.</strong><span class="t"> Un valore in centimetri per la voce di marea nella TVU, con il modo in cui è stato stimato.</span></span></li>
  <li><span class="k">04</span><span><strong>L'ora di ogni linea e la marea applicata.</strong><span class="t"> Nel registro delle linee, così che ogni incrocio e ogni gradino si possano rileggere contro la fase della marea.</span></span></li>
  <li><span class="k">05</span><span><strong>Gli incroci letti contro la fase.</strong><span class="t"> Le differenze agli incroci riportate anche in funzione del tempo trascorso fra le due linee, non soltanto come statistica complessiva.</span></span></li>
  <li><span class="k">06</span><span><strong>Il livello dell'acqua dal GNSS come controllo.</strong><span class="t"> Dove la nave ha un posizionamento verticale GNSS adeguato, il livello dell'acqua ricavato confrontato linea per linea con la marea applicata; se si riduce all'ellissoide, il modello di separazione con la sua incertezza.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Una riduzione di marea sottrae l'altezza dell'acqua misurata in un posto da una profondità misurata in un altro. Se i due posti sono lontani, la differenza fra le due maree resta nel dato, con il periodo della marea e un'ampiezza che dipende soprattutto dal ritardo. La tolleranza la accoglie come una voce qualunque, e il controllo agli incroci ne vede solo una parte. Una specifica che dice da quale mareografo si riduce, con quali correzioni e con quale incertezza trasforma una scelta implicita in un numero che si può verificare.</p>

<h3>Riferimenti</h3>

<ul>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, edizione 6.0.0, settembre 2020: tabella 1, incertezza verticale totale dello Special Order con a = 0,25 m e b = 0,0075 e dell'Order 1a con a = 0,5 m e b = 0,013, al livello di confidenza del 95%; paragrafo 4.3, incertezza delle riduzioni di marea nel calcolo della TVU e preferenza per i valori osservati.</li>
  <li>NOAA Office of Coast Survey, <em>Hydrographic Survey Specifications and Deliverables</em>, marzo 2022: paragrafo 4.1.6, errore di riduzione con differenze di tempo e rapporti di escursione, tipicamente 0,10 m al 95%; paragrafo 4.2.1, periodo di registrazione dei mareografi temporanei.</li>
</ul>

<div class="callout">
  <p>CLEGAR rilegge specifiche e dati di rilievo per conto del committente. Se avete un rilievo da ridurre con un mareografo lontano, o differenze agli incroci che nessuno sa spiegare, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The multibeam survey of a cable route closes with data compliant with S-44 and a crossline check without anomalies. Depths are reduced with the tide observed at the port tide gauge, as the specification requires. The port is 25 km away. The tide does not rise and fall everywhere at the same moment and by the same amount, and for some hours every day the survey's reduced depths come out greater than the true depths by almost 30 cm.</p>

<p>This article shows where that error comes from, why the tolerance absorbs it and the crossline check may not see it, how much of it a time correction removes and how much a range correction does, which objections come up and what to ask for in the specification.</p>

<h2>What tidal reduction subtracts</h2>

<p>An echo sounder measures the distance between the transducer, which rises and falls with the water surface, and the seabed. To obtain a depth that does not depend on the time it was measured, processing subtracts the height of the tide at that moment, referred to chart datum. The subtraction is right if the height subtracted is that of the water above the point measured. The tide gauge, however, measures it where it is installed.</p>

<p>The tidal wave travels along the coast and across the shelf: it reaches different places at different times, and with different ranges. If the port's tide is subtracted from a depth measured elsewhere, the difference between the two tides stays in the reduced depth: the tide in the survey area minus the tide at the port, at that moment.</p>

<p>The difference between two sinusoids with the same period is itself a sinusoid with that period. The error is therefore not constant: it grows, vanishes, changes sign and comes back, with the rhythm of the tide. For a semidiurnal tide, every twelve hours and twenty-five minutes.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects. The tide is reduced to its main semidiurnal constituent alone, a sinusoid with a period of 12.42 hours: a real tide has others, and they are discussed further on.</p>

<p>A multibeam survey of a cable route in 20 m of water, 25 km from the port where the tide gauge is installed. At the port the tidal range is 3.0 m, that is an amplitude of 1.5 m about mean level. In the survey area the range is 3.3 m, 10% more, and high water arrives 20 minutes later. The specification requires depths to be reduced with the tide observed at the port, without corrections.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Hours after high water at the port</th><th class="num">Tide at the port (m)</th><th class="num">Tide in the area (m)</th><th class="num">Error in reduced depth (m)</th></tr>
</thead>
<tbody>
<tr><td class="num">0</td><td class="num">1.50</td><td class="num">1.63</td><td class="num">+0.13</td></tr>
<tr><td class="num">1</td><td class="num">1.31</td><td class="num">1.56</td><td class="num">+0.24</td></tr>
<tr><td class="num">2</td><td class="num">0.80</td><td class="num">1.10</td><td class="num">+0.30</td></tr>
<tr><td class="num">3</td><td class="num">0.08</td><td class="num">0.36</td><td class="num">+0.28</td></tr>
<tr><td class="num">4</td><td class="num">−0.66</td><td class="num">−0.46</td><td class="num">+0.19</td></tr>
<tr><td class="num">5</td><td class="num">−1.23</td><td class="num">−1.17</td><td class="num">+0.06</td></tr>
<tr><td class="num">6</td><td class="num">−1.49</td><td class="num">−1.59</td><td class="num">−0.10</td></tr>
</tbody>
</table>
</div>

<p>The error is the tide in the area minus the tide at the port, computed before rounding: in two rows it differs by one centimetre from the difference of the rounded columns. Over the following six hours the values repeat with the opposite sign. When the error is positive the reduced depth is greater than the truth, when it is negative it is smaller. On a surface that will be compared with an earlier survey, for instance to follow the cover over the cable, either sign becomes a false movement of the seabed.</p>

<p>The maximum, 0.30 m, falls 2 hours 15 minutes after high water at the port, while the water is falling. The error vanishes 51 minutes before high water at the port and 5 hours 22 minutes after it. A line acquired near those two moments is almost exact; one acquired two hours later is not, with the same vessel, the same multibeam and the same processing.</p>

<div class="pull"><strong>0.30 m</strong><span>the maximum error of a depth reduced with the tide of a port 25 km away: more than half the Order 1a vertical tolerance at 20 m, and more than the whole Special Order tolerance</span></div>

<h2>Why the tolerance absorbs it</h2>

<p>In 20 m of water S-44 allows Order 1a a total vertical uncertainty of 0.56 m at 95%: the square root of 0.5² + (0.013 × 20)². The tidal error, on its own, is worth 54% of it. For Special Order the tolerance at 20 m is 0.29 m, and the tidal error on its own exceeds it.</p>

<p>The tolerance is the budget for every source of error – positioning, vessel motion, sound velocity, transducer draft, tide – and this is a single item. Nor is it a random error that shrinks by averaging many beams: it is the same on every beam of a ping, it changes slowly along a line, and a surface keeps all of it. Data can stay within Order 1a at every point and still carry, for some hours, 30 cm of wrong tide.</p>

<h2>Why the crossline check may not see it</h2>

<p>The crossline check compares two depths of the same point, measured by two different lines. If both carry a tidal error, the crossing shows the difference between two errors, not the error. A line acquired 2 hours after high water at the port and a cross line acquired half an hour later are both wrong by 0.30 m: at the crossing they differ by less than a millimetre.</p>

<p>The same crossing, with the cross line acquired eight and a half hours after high water instead of two and a half, shows a difference of 0.61 m. The check therefore sees the tidal error only to the extent that the crossing lines were acquired at different phases of the tide, and it sees it as scatter in the differences, without saying where it comes from. The part of the error common to both lines it never sees.</p>

<p>The signature shows when the differences are read against acquisition time: if they grow with the tidal phase separating the two lines, the cause is the reduction. It also shows in the grid: between two adjacent lines acquired an hour apart, the overlap keeps a step that in this example reaches 0.15 m.</p>

<h2>What a correction removes</h2>

<p>The classic remedy is to divide the area into tide zones and give each a time correction and a range ratio relative to the reference gauge. The two corrections are not worth the same.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Correction applied to the port tide</th><th class="num">Maximum error (m)</th><th class="num">Share of Order 1a TVU</th><th class="num">Share of Special Order TVU</th></tr>
</thead>
<tbody>
<tr><td>none</td><td class="num">0.30</td><td class="num">54%</td><td class="num">104%</td></tr>
<tr><td>range ratio only (× 1.10)</td><td class="num">0.28</td><td class="num">49%</td><td class="num">95%</td></tr>
<tr><td>time correction only (+20 min)</td><td class="num">0.15</td><td class="num">27%</td><td class="num">51%</td></tr>
<tr><td>time and range</td><td class="num">0.00</td><td class="num">0%</td><td class="num">0%</td></tr>
</tbody>
</table>
</div>

<p>The delay weighs more than the range. With only the time corrected, what remains is the difference in amplitude between the two tides, 1.65 − 1.50 = 0.15 m. With only the range corrected, almost all of the phase shift remains: twenty minutes of delay on a 3 m tide are worth almost twice a range that is 10% wrong.</p>

<p>The last row gives zero only because in the example the tide is a pure sinusoid. A real tide has several constituents, with delays and ratios that are not the same for all of them, and a zone with a single pair of corrections leaves a residual. In NOAA's specifications for nautical charting surveys, which use exactly this method, the typical error of reduction with time differences and range ratios is estimated at 0.10 m at 95%, and can easily exceed 0.20 m where the tide is complex or the weather acts differently on different parts of the area.</p>

<h2>The objections</h2>

<p>The first: the port gauge is the official reference. It is, for the port's chart datum and for its predictions. What the reduction needs instead is the height of the water above the point measured, and the gauge measures it only where it is installed. Whether chart datum in the area coincides with the port's is a second question, constant in time, which this article does not cover.</p>

<p>The second: we used the observed tide, not the predicted one. That is the right choice, and S-44 prefers it: the observed tide also contains the effect of that day's wind and pressure, which the prediction does not know. But it contains them at the port, and the phase shift between the port and the area remains in full.</p>

<p>The third: TVU already includes the tide. It does if someone put it there. S-44 requires that, when soundings are reduced with observed or predicted tides, the uncertainty of those values enters the TVU calculation. If the specification does not say what that item is worth, nobody has estimated it, and a reduction from a port 25 km away enters the budget with the same weight as one made on site.</p>

<p>The fourth: no gauge is needed, the reduction is done with GNSS. It can be: with the vessel's GNSS heights referred to the ellipsoid and a separation model between ellipsoid and chart datum, the tide no longer has to be measured elsewhere. Far from the coast it is often the most practical solution. But the uncertainty moves from the gauge to the separation model, which has to be declared with its uncertainty like any other item. And even where a gauge is used for the reduction, the water level derived from the vessel's GNSS, filtered for motion, is a check: compared with the port tide, it shows the delay and the range ratio directly. A constant difference between the two curves does not disturb the comparison, because delay and ratio are read from the behaviour over time, not from the level.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The tidal reference and its distance.</strong><span class="t"> Which gauge, at what distance from the area, with which time and range corrections and from which source they are derived.</span></span></li>
  <li><span class="k">02</span><span><strong>A gauge in the area.</strong><span class="t"> Where the area is far from the reference gauge, a temporary instrument in the area or at its edge, running for the whole acquisition, so that the corrections are derived from data instead of from a chart. NOAA requires its temporary gauges to record from at least three hours before acquisition starts to three hours after it ends.</span></span></li>
  <li><span class="k">03</span><span><strong>The tide in the uncertainty budget.</strong><span class="t"> A value in centimetres for the tidal item in the TVU, with the way it was estimated.</span></span></li>
  <li><span class="k">04</span><span><strong>The time of every line and the tide applied.</strong><span class="t"> In the line log, so that every crossing and every step can be re-read against the phase of the tide.</span></span></li>
  <li><span class="k">05</span><span><strong>Crossings read against phase.</strong><span class="t"> Crossing differences reported also as a function of the time elapsed between the two lines, not only as an overall statistic.</span></span></li>
  <li><span class="k">06</span><span><strong>GNSS water level as a check.</strong><span class="t"> Where the vessel has adequate GNSS vertical positioning, the derived water level compared line by line with the tide applied; if the reduction is to the ellipsoid, the separation model with its uncertainty.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A tidal reduction subtracts the height of the water measured in one place from a depth measured in another. If the two places are far apart, the difference between the two tides stays in the data, with the period of the tide and an amplitude that depends mostly on the delay. The tolerance absorbs it like any other item, and the crossline check sees only part of it. A specification that states which gauge the reduction uses, with which corrections and with what uncertainty, turns an implicit choice into a number that can be checked.</p>

<h3>References</h3>

<ul>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, Edition 6.0.0, September 2020: Table 1, total vertical uncertainty for Special Order with a = 0.25 m and b = 0.0075 and for Order 1a with a = 0.5 m and b = 0.013, at the 95% confidence level; section 4.3, uncertainty of tidal reductions in the TVU calculation and preference for observed values.</li>
  <li>NOAA Office of Coast Survey, <em>Hydrographic Survey Specifications and Deliverables</em>, March 2022: section 4.1.6, error of reduction with time differences and range ratios, typically 0.10 m at 95%; section 4.2.1, recording period of temporary tide gauges.</li>
</ul>

<div class="callout">
  <p>CLEGAR reviews specifications and survey data on behalf of the client. If you have a survey to reduce with a distant tide gauge, or crossline differences nobody can explain, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'dune-o-artefatto',
        'topic': 'advisory',
        'date': '2026-12-02',
        'slug': {'it': 'dune-o-artefatto-di-moto',
                 'en': 'dunes-or-motion-artefact'},
        'title': {
            'it': 'Dune o artefatto: le ondulazioni che seguono la nave invece del fondale',
            'en': 'Dunes or artefact: undulations that follow the vessel instead of the seabed',
        },
        'meta_title': {
            'it': 'Dune o artefatto di moto | Insights',
            'en': 'Dunes or motion artefact | Insights',
        },
        'desc': {
            'it': ("Come un residuo di heave al periodo d'incontro con le onde disegna sul multibeam un campo "
                   'di dune conforme alla tolleranza, la prova delle linee reciproche che lo distingue da un '
                   'fondale vero, e che cosa chiedere nella specifica.'),
            'en': ('How a heave residual at the wave encounter period draws a field of dunes on multibeam '
                   'data that meets the tolerance, the reciprocal-line test that tells it from a real seabed, '
                   'and what to ask for in the specification.'),
        },
        'abstract': {
            'it': ('Un campo di dune alto 15 cm, conforme alla S-44, con un passo di 13,5 m sulle linee verso '
                   'nord-ovest e di 20,4 m su quelle verso sud-est. Un fondale non cambia passo secondo il '
                   "verso della nave: quel passo è la velocità per il periodo d'incontro con l'onda, e una "
                   'linea reciproca basta a dimostrarlo.'),
            'en': ('A field of dunes 15 cm high, compliant with S-44, with a spacing of 13.5 m on the lines '
                   'heading north-west and 20.4 m on those heading south-east. A seabed does not change its '
                   'spacing with the direction of the vessel: that spacing is speed times the encounter '
                   'period with the swell, and one reciprocal line is enough to prove it.'),
        },
        'body': {
            'it': """
<p class="lede">Il rapporto di interpretazione descrive un campo di dune lungo 3 km di tracciato: creste parallele, passo fra 13 e 21 m, altezza di 15 cm. Il dato è conforme alla S-44, il ground model riporta l'area come fondale mobile, e chi progetta la posa chiede uno studio di mobilità e un rilievo di ripetizione. Ma le stesse ondulazioni, lette linea per linea, cambiano passo secondo il verso in cui andava la nave. Un fondale non sa da che parte arriva chi lo misura.</p>

<p>Questo articolo mostra come un residuo del moto della nave diventa una forma del fondale, la prova geometrica che lo distingue da una duna vera, perché la tolleranza non lo ferma, quali obiezioni si sentono e che cosa chiedere nella specifica.</p>

<h2>Da dove viene un'ondulazione che non c'è</h2>

<p>Un multibeam misura la profondità rispetto al trasduttore, e il trasduttore sale e scende con la nave. Il sensore di moto misura quel movimento e il processing lo sottrae. Se la sottrazione non è perfetta – un filtro dell'heave impostato male, una latenza fra sensore e sonda, un braccio di leva sbagliato – resta un residuo, e il residuo ha il ritmo del moto della nave. Nel settore queste firme si chiamano comunemente «wobbles», e Hughes Clarke le descrive come errori che variano con i periodi dello spettro delle onde.</p>

<p>Un residuo di heave sposta in quota l'intero ping, e quindi disegna sul fondale bande perpendicolari alla rotta che attraversano tutta la fascia. La distanza fra due bande è lo spazio che la nave percorre mentre il moto compie un ciclo: la velocità moltiplicata per il periodo d'incontro, cioè il periodo con cui la nave incontra le creste dell'onda. Sulla griglia le bande hanno l'aspetto di creste parallele a passo regolare: l'aspetto di un campo di dune.</p>

<p>Il periodo d'incontro non è il periodo dell'onda. Una nave che va incontro al mare incontra le creste più spesso, una che lo ha di poppa meno spesso. In acque profonde un'onda di periodo T ha lunghezza L = gT²/2π e si propaga alla velocità c = L/T. Una nave che naviga a velocità V lungo la direzione di propagazione la incontra con periodo L/(c + V) se va incontro al mare e L/(c − V) se lo ha di poppa. Di traverso il periodo d'incontro resta T.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Rilievo multibeam di un tracciato di cavo a 45 m di profondità, con linee principali orientate NO–SE e linee di controllo NE–SO. Durante l'acquisizione c'è un'onda lunga da nord-ovest con periodo di 7 s. A quella profondità è un'onda di acque profonde – la sua lunghezza, 76,5 m, è meno del doppio della profondità – e si propaga a 10,9 m/s. La nave acquisisce a 4,5 nodi, cioè 2,32 m/s. Le linee verso nord-ovest vanno incontro al mare, quelle verso sud-est lo hanno di poppa, le linee di controllo lo prendono di traverso.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Linee</th><th>Mare</th><th class="num">Periodo d'incontro (s)</th><th class="num">Passo previsto (m)</th><th class="num">Passo misurato (m)</th></tr>
</thead>
<tbody>
<tr><td>verso NO</td><td>di prua</td><td class="num">5,78</td><td class="num">13,4</td><td class="num">13,5</td></tr>
<tr><td>verso SE</td><td>di poppa</td><td class="num">8,88</td><td class="num">20,6</td><td class="num">20,4</td></tr>
<tr><td>NE–SO</td><td>di traverso</td><td class="num">7,00</td><td class="num">16,2</td><td class="num">16,3</td></tr>
</tbody>
</table>
</div>

<p>Il passo previsto è la velocità della nave moltiplicata per il periodo d'incontro, ricavato soltanto dal periodo dell'onda e dalla velocità: nessun dato del rilievo entra nel calcolo. Il passo misurato è quello delle ondulazioni sulle superfici delle singole linee. In tutte e tre le righe previsto e misurato differiscono al più di 0,2 m.</p>

<h2>Perché una duna vera non può farlo</h2>

<p>Due fatti, ciascuno dei quali basta da solo.</p>

<p>Il primo: una linea e la sua reciproca, sulla stessa traccia, attraversano le stesse creste con lo stesso angolo. Il passo apparente di una duna vera è quindi lo stesso nei due versi, e le creste cadono negli stessi punti. Qui il passo è 13,5 m in un verso e 20,4 m nell'altro, e le creste delle due linee non coincidono.</p>

<p>Il secondo: le creste sono perpendicolari alla rotta in tutte e tre le direzioni. Sulle linee principali corrono NE–SO, sulle linee di controllo NO–SE. Un campo di dune ha un solo orientamento: una linea di controllo che corre parallela alle creste viste sulle linee principali dovrebbe trovare un fondale quasi piatto, e invece trova ondulazioni con un passo di 16,3 m, perpendicolari a sé stessa. Le ondulazioni seguono la rotta della nave, non una direzione geografica.</p>

<p>È la logica delle passate reciproche già vista nel witnessing di una calibrazione, dove separano il roll dalla velocità del suono: un errore legato alla nave cambia con il verso di navigazione, una forma del fondale no. Qui la si applica lungo la linea invece che di traverso.</p>

<h2>Perché la tolleranza non lo ferma</h2>

<p>A 45 m di profondità la S-44 ammette per l'Order 1a un'incertezza verticale totale di 0,77 m al 95%: la radice di 0,5² + (0,013 × 45)². Le ondulazioni sono alte 15 cm, cinque volte meno. Ogni scandaglio è conforme, e il QC del contractor lo dichiara correttamente.</p>

<div class="pull"><strong>15 cm</strong><span>l'altezza delle dune: un quinto della tolleranza verticale nello stesso punto, e abbastanza per entrare nel ground model come fondale mobile</span></div>

<p>La tolleranza limita l'errore di ciascun punto preso da solo. L'interpretazione invece legge la forma, cioè il rapporto fra punti vicini. Un errore della stessa ampiezza ma casuale produrrebbe un fondale rugoso, che nessuno scambierebbe per un campo di dune; un errore periodico e ordinato in bande disegna una struttura. Un dato può quindi rispettare la tolleranza in ogni punto e restituire una forma che sul fondale non c'è.</p>

<h2>Le obiezioni</h2>

<p>La prima: l'heave è compensato, e il sensore di moto è stato calibrato. La compensazione toglie il moto misurato; il residuo è ciò che resta, e dipende da filtro, latenza e bracci di leva, non soltanto dalla taratura del sensore. Si verifica direttamente: il passo diviso per la velocità dà un periodo, e quel periodo si confronta con il picco dello spettro dell'heave registrato dal sensore di moto sulla stessa linea. Nell'esempio, 13,5 m a 2,32 m/s fanno 5,8 s.</p>

<p>La seconda: le dune ci sono, si vedono anche sul side scan. Se il side scan le mostra negli stessi punti il discorso cambia, perché un sonar trainato non porta con sé il residuo di heave del multibeam. Ma l'assenza nel side scan non basta a escluderle: con 15 cm di altezza su un passo fra 13 e 21 m la pendenza massima è di circa 2° nel caso più ripido, poca per produrre un'ombra. Per questo la prova decisiva resta quella geometrica.</p>

<p>La terza: dune vere possono avere quel passo, è una coincidenza. Possono avere qualsiasi passo, ma non uno che cambia con il verso della nave sulla stessa traccia. Una coincidenza spiega un numero; non spiega tre numeri previsti in anticipo da una sola formula.</p>

<p>La quarta: il residuo si toglie in processing, con un filtro lungo la linea. Si può, ed è la cura. Ma un filtro che toglie le lunghezze d'onda fra 13 e 21 m toglie anche un fondale vero con quel passo. Il report di processing deve dire che cosa è stato filtrato e con quali parametri: altrimenti la griglia pulita non dice più se le dune non ci sono o se sono state tolte.</p>

<h2>La griglia che nasconde la prova</h2>

<p>La prova sta nelle superfici delle singole linee. Nella griglia finale le linee nei due versi e le linee di controllo si sovrappongono e vengono mediate: bande di passo diverso si sommano in un disegno a reticolo, l'ampiezza cala, e ciò che resta somiglia ancora di più a un fondale irregolare. Chi riceve soltanto la griglia non può fare la verifica, perché la grandezza che la rende possibile – il verso in cui andava la nave – nella griglia non c'è più.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Le superfici per linea.</strong><span class="t"> Oltre alla griglia finale, una superficie per ciascuna linea, con direzione e velocità riportate nel registro delle linee.</span></span></li>
  <li><span class="k">02</span><span><strong>Linee reciproche dove il fondale ha forme.</strong><span class="t"> Dove l'interpretazione a bordo riporta forme di fondo regolari, almeno una coppia di linee reciproche sulla stessa traccia e una linea trasversale, acquisite prima che la nave lasci l'area.</span></span></li>
  <li><span class="k">03</span><span><strong>Il dato del sensore di moto.</strong><span class="t"> Heave, rollio e beccheggio registrati, con il filtro dell'heave e i suoi parametri, così che il periodo delle ondulazioni si possa confrontare con quello del moto.</span></span></li>
  <li><span class="k">04</span><span><strong>Il residuo di moto come criterio.</strong><span class="t"> Su un tratto di fondale piatto, l'ampiezza massima accettata delle ondulazioni lungo la linea, scritta in centimetri accanto alla tolleranza S-44, che da sola non la limita.</span></span></li>
  <li><span class="k">05</span><span><strong>I filtri dichiarati.</strong><span class="t"> Ogni filtro applicato lungo la linea, con le lunghezze d'onda che rimuove, nel report di processing.</span></span></li>
  <li><span class="k">06</span><span><strong>La prova nel rapporto di interpretazione.</strong><span class="t"> Per ogni campo di forme di fondo, la verifica che passo e orientamento non dipendono dalla direzione della nave.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un fondale ha un orientamento e un passo che non dipendono da chi lo misura. Un residuo di moto ha il passo della nave – velocità per periodo d'incontro – e cambia con la rotta. Distinguere le due cose costa una linea reciproca, una trasversale e un confronto che chiunque può fare, purché riceva le superfici per linea. Senza quel confronto, una forma che sta nel dato e non sul fondale arriva nel ground model con il nome di una duna, e da lì nelle decisioni di progetto.</p>

<h3>Riferimenti</h3>

<ul>
  <li>J. E. Hughes Clarke, «Dynamic motion residuals in swath sonar data: ironing out the creases», <em>International Hydrographic Review</em>, vol. 4, n. 1, 2003, pp. 6–23.</li>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, edizione 6.2.0, ottobre 2024: incertezza verticale totale dell'Order 1a con a = 0,5 m e b = 0,013, al livello di confidenza del 95%.</li>
</ul>

<div class="callout">
  <p>CLEGAR rilegge dati e interpretazioni prima che diventino un ground model. Se avete un'anomalia che nessuno sa spiegare, o un campo di forme di fondo da confermare prima della progettazione, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The interpretation report describes a field of dunes along 3 km of route: parallel crests, a spacing between 13 and 21 m, a height of 15 cm. The data is compliant with S-44, the ground model reports the area as mobile seabed, and the installation designer asks for a mobility study and a repeat survey. But the same undulations, read line by line, change spacing with the direction in which the vessel was sailing. A seabed does not know which way the vessel measuring it is coming from.</p>

<p>This article shows how a residual of the vessel's motion becomes a seabed form, the geometric test that tells it from a real dune, why the tolerance does not stop it, which objections come up and what to ask for in the specification.</p>

<h2>Where an undulation that is not there comes from</h2>

<p>A multibeam measures depth relative to the transducer, and the transducer rises and falls with the vessel. The motion sensor measures that movement and processing subtracts it. If the subtraction is not perfect – a badly set heave filter, a latency between sensor and sounder, a wrong lever arm – a residual remains, and the residual keeps the rhythm of the vessel's motion. In the industry these signatures are commonly called “wobbles”, and Hughes Clarke describes them as errors that vary with the periods of the wave spectrum.</p>

<p>A heave residual shifts the whole ping up or down, and so draws on the seabed bands perpendicular to the track that run across the whole swath. The distance between two bands is the distance the vessel covers while the motion completes one cycle: speed multiplied by the encounter period, that is the period at which the vessel meets the wave crests. On the grid the bands look like parallel crests at a regular spacing: they look like a field of dunes.</p>

<p>The encounter period is not the wave period. A vessel heading into the sea meets the crests more often, one with the sea astern less often. In deep water a wave of period T has length L = gT²/2π and travels at speed c = L/T. A vessel sailing at speed V along the direction of propagation meets it with period L/(c + V) when heading into the sea and L/(c − V) with the sea astern. Across the sea the encounter period stays T.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>A multibeam survey of a cable route in 45 m of water, with main lines running NW–SE and cross lines running NE–SW. During acquisition there is a swell from the north-west with a period of 7 s. At that depth it is a deep-water wave – its length, 76.5 m, is less than twice the water depth – and it travels at 10.9 m/s. The vessel acquires at 4.5 knots, that is 2.32 m/s. The lines heading north-west run into the sea, those heading south-east have it astern, the cross lines take it on the beam.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Lines</th><th>Sea</th><th class="num">Encounter period (s)</th><th class="num">Predicted spacing (m)</th><th class="num">Measured spacing (m)</th></tr>
</thead>
<tbody>
<tr><td>heading NW</td><td>ahead</td><td class="num">5.78</td><td class="num">13.4</td><td class="num">13.5</td></tr>
<tr><td>heading SE</td><td>astern</td><td class="num">8.88</td><td class="num">20.6</td><td class="num">20.4</td></tr>
<tr><td>NE–SW</td><td>on the beam</td><td class="num">7.00</td><td class="num">16.2</td><td class="num">16.3</td></tr>
</tbody>
</table>
</div>

<p>The predicted spacing is the vessel speed multiplied by the encounter period, derived only from the wave period and the speed: no survey data enters the calculation. The measured spacing is that of the undulations on the surfaces of the individual lines. In all three rows predicted and measured differ by 0.2 m at most.</p>

<h2>Why a real dune cannot do this</h2>

<p>Two facts, each of which is enough on its own.</p>

<p>The first: a line and its reciprocal, on the same track, cross the same crests at the same angle. The apparent spacing of a real dune is therefore the same in both directions, and the crests fall in the same places. Here the spacing is 13.5 m one way and 20.4 m the other, and the crests of the two lines do not coincide.</p>

<p>The second: the crests are perpendicular to the track in all three directions. On the main lines they run NE–SW, on the cross lines NW–SE. A dune field has a single orientation: a cross line running parallel to the crests seen on the main lines should find an almost flat seabed, and instead it finds undulations with a spacing of 16.3 m, perpendicular to itself. The undulations follow the vessel's track, not a geographic direction.</p>

<p>It is the logic of the reciprocal passes already seen in witnessing a calibration, where they separate roll from sound velocity: an error tied to the vessel changes with the direction of travel, a seabed form does not. Here it is applied along the line instead of across it.</p>

<h2>Why the tolerance does not stop it</h2>

<p>In 45 m of water S-44 allows Order 1a a total vertical uncertainty of 0.77 m at 95%: the square root of 0.5² + (0.013 × 45)². The undulations are 15 cm high, five times less. Every sounding is compliant, and the contractor's QC correctly says so.</p>

<div class="pull"><strong>15 cm</strong><span>the height of the dunes: one fifth of the vertical tolerance at the same point, and enough to enter the ground model as mobile seabed</span></div>

<p>The tolerance limits the error of each point taken on its own. Interpretation instead reads the shape, that is the relationship between neighbouring points. An error of the same size but random would produce a rough seabed, which nobody would mistake for a dune field; an error that is periodic and ordered in bands draws a structure. Data can therefore meet the tolerance at every point and return a shape that is not on the seabed.</p>

<h2>The objections</h2>

<p>The first: heave is compensated, and the motion sensor has been calibrated. Compensation removes the measured motion; the residual is what is left, and it depends on filter, latency and lever arms, not only on the calibration of the sensor. It can be checked directly: the spacing divided by the speed gives a period, and that period is compared with the peak of the heave spectrum recorded by the motion sensor on the same line. In the example, 13.5 m at 2.32 m/s gives 5.8 s.</p>

<p>The second: the dunes are there, they show on the side scan too. If the side scan shows them in the same places the picture changes, because a towed sonar does not carry the multibeam's heave residual. But their absence from the side scan is not enough to rule them out: with a height of 15 cm over a spacing between 13 and 21 m the maximum slope is about 2° in the steepest case, too little to cast a shadow. That is why the decisive test remains the geometric one.</p>

<p>The third: real dunes can have that spacing, it is a coincidence. They can have any spacing, but not one that changes with the vessel's direction on the same track. A coincidence explains one number; it does not explain three numbers predicted in advance by a single formula.</p>

<p>The fourth: the residual is removed in processing, with an along-track filter. It can be, and that is the cure. But a filter that removes wavelengths between 13 and 21 m also removes a real seabed with that spacing. The processing report has to state what was filtered and with which parameters: otherwise the clean grid no longer says whether the dunes are absent or have been taken out.</p>

<h2>The grid that hides the evidence</h2>

<p>The evidence lies in the surfaces of the individual lines. In the final grid the lines in both directions and the cross lines overlap and are averaged: bands of different spacing add up into a cross-hatched pattern, the amplitude drops, and what remains looks even more like an irregular seabed. Whoever receives only the grid cannot run the check, because the quantity that makes it possible – the direction the vessel was sailing – is no longer in the grid.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Surfaces per line.</strong><span class="t"> Besides the final grid, one surface for each line, with direction and speed recorded in the line log.</span></span></li>
  <li><span class="k">02</span><span><strong>Reciprocal lines where the seabed has forms.</strong><span class="t"> Where the interpretation on board reports regular bedforms, at least one pair of reciprocal lines on the same track and one cross line, acquired before the vessel leaves the area.</span></span></li>
  <li><span class="k">03</span><span><strong>The motion sensor data.</strong><span class="t"> Recorded heave, roll and pitch, with the heave filter and its parameters, so that the period of the undulations can be compared with that of the motion.</span></span></li>
  <li><span class="k">04</span><span><strong>Motion residual as a criterion.</strong><span class="t"> Over a stretch of flat seabed, the maximum accepted amplitude of along-track undulations, written in centimetres next to the S-44 tolerance, which on its own does not limit it.</span></span></li>
  <li><span class="k">05</span><span><strong>Filters declared.</strong><span class="t"> Every along-track filter applied, with the wavelengths it removes, in the processing report.</span></span></li>
  <li><span class="k">06</span><span><strong>The test in the interpretation report.</strong><span class="t"> For every bedform field, the check that spacing and orientation do not depend on the vessel's direction.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A seabed has an orientation and a spacing that do not depend on who measures it. A motion residual has the vessel's spacing – speed times encounter period – and changes with the track. Telling the two apart costs one reciprocal line, one cross line and a comparison anyone can make, provided they receive the surfaces per line. Without that comparison, a shape that lives in the data and not on the seabed reaches the ground model under the name of a dune, and from there the design decisions.</p>

<h3>References</h3>

<ul>
  <li>J. E. Hughes Clarke, “Dynamic motion residuals in swath sonar data: ironing out the creases”, <em>International Hydrographic Review</em>, vol. 4, no. 1, 2003, pp. 6–23.</li>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, Edition 6.2.0, October 2024: total vertical uncertainty for Order 1a with a = 0.5 m and b = 0.013, at the 95% confidence level.</li>
</ul>

<div class="callout">
  <p>CLEGAR reviews data and interpretations before they become a ground model. If you have an anomaly nobody can explain, or a bedform field to confirm before design, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'precisione-usbl',
        'topic': 'owners',
        'date': '2026-11-30',
        'slug': {'it': 'la-precisione-di-un-usbl',
                 'en': 'usbl-accuracy-figure'},
        'title': {
            'it': 'Lo 0,2% della distanza obliqua: che cosa promette la precisione di un USBL',
            'en': '0.2% of slant range: what a USBL accuracy figure promises',
        },
        'meta_title': {
            'it': 'La precisione di un USBL | Insights',
            'en': 'USBL accuracy figures | Insights',
        },
        'desc': {
            'it': ('Perché la stessa precisione dichiarata di un USBL rispetta o rompe una tolleranza al 95% '
                   'secondo la statistica con cui è scritta, come si converte, e che cosa chiedere nella '
                   'specifica e controllare a bordo.'),
            'en': ('Why the same declared USBL accuracy meets or breaks a 95% tolerance depending on the '
                   'statistic it is written in, how to convert it, and what to ask for in the specification '
                   'and check on board.'),
        },
        'abstract': {
            'it': ("L'offerta dichiara un USBL allo 0,2% della distanza obliqua, la specifica chiede 5 m al 95%. "
                   'Letto come 95%, il numero copre tutto il tracciato. Letto come il CEP50 che la scheda '
                   'tecnica dichiara, si ferma a 1.203 m di distanza obliqua e lascia fuori tolleranza 24 km '
                   'di tracciato su 60.'),
            'en': ('The proposal declares a USBL at 0.2% of slant range; the specification asks for 5 m at 95%. '
                   'Read as 95%, the figure covers the whole route. Read as the CEP50 the datasheet states, it '
                   'stops at a slant range of 1,203 m and leaves 24 km of route out of tolerance out of 60.'),
        },
        'body': {
            'it': """
<p class="lede">La specifica chiede la posizione del veicolo trainato con un'incertezza orizzontale di 5 m al 95%. L'offerta dichiara un USBL con una precisione dello 0,2% della distanza obliqua: a 1.800 m fanno 3,6 m, e la verifica sembra fatta. Ma se quello 0,2% è un CEP50 – il raggio che contiene metà delle posizioni – al 95% lo stesso sistema dà 7,5 m, e la tolleranza si rompe già intorno agli 800 m di profondità.</p>

<p>Questo articolo mostra che cosa dice davvero una precisione espressa in percentuale della distanza obliqua, come la si porta al 95%, quali obiezioni si sentono quando lo si chiede, che cosa controllare a bordo e che cosa scrivere nella specifica.</p>

<h2>Che cosa dice una percentuale della distanza obliqua</h2>

<p>Un USBL misura distanza e direzione del bersaglio da un'antenna montata sotto lo scafo. La distanza si misura bene – una scheda tecnica diffusa dichiara 20 mm – mentre un errore sulla direzione, che è un angolo, sposta la posizione calcolata di una quantità proporzionale alla distanza. Per questo la precisione si dichiara in percentuale della distanza obliqua, cioè della distanza in linea retta fra antenna e bersaglio: lo 0,2% vuol dire 2 m a 1.000 m.</p>

<p>La percentuale da sola, però, non è un numero completo. L'errore di posizione in pianta è una nuvola di punti attorno alla posizione vera, e un raggio dice qualcosa soltanto insieme alla quota di punti che contiene. Le schede tecniche non usano tutte la stessa statistica. Una dichiara la precisione assoluta come CEP50, il raggio che contiene il 50% delle posizioni. Un'altra dichiara la ripetibilità come 1 DRMS, la radice dell'errore quadratico medio in pianta, e accanto lo stesso valore come 1 sigma: 0,2% e 0,14%, in rapporto di circa √2, che è il rapporto fra DRMS e sigma per asse. La specifica, come la S-44 dell'IHO, ragiona invece al 95%.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Statistica dichiarata</th><th class="num">Posizioni dentro il raggio</th><th class="num">Fattore per passare al 95%</th></tr>
</thead>
<tbody>
<tr><td>sigma per asse</td><td class="num">39,3%</td><td class="num">2,45</td></tr>
<tr><td>CEP50</td><td class="num">50,0%</td><td class="num">2,08</td></tr>
<tr><td>1 DRMS</td><td class="num">63,2%</td><td class="num">1,73</td></tr>
<tr><td>2 DRMS</td><td class="num">98,2%</td><td class="num">0,87</td></tr>
<tr><td>raggio al 95%</td><td class="num">95,0%</td><td class="num">1,00</td></tr>
</tbody>
</table>
</div>

<p>I fattori valgono per un errore circolare – distribuzione normale, stessa dispersione in tutte le direzioni – e si ricavano da una sola formula: la quota di posizioni entro un raggio pari a k volte la sigma è 1 − e<sup>−k²/2</sup>. Lo stesso «0,2%» può quindi voler dire, al 95%, lo 0,17% o lo 0,49% della distanza obliqua, secondo la statistica con cui è stato scritto.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Rilievo geofisico di un tracciato di cavo lungo 60 km, che scende con pendenza costante da 200 a 1.200 m di profondità. Side scan e sub-bottom profiler stanno su un veicolo trainato vicino al fondale, posizionato con l'USBL della nave. Con il layback che serve a tenere il veicolo alla quota di lavoro, nell'esempio la distanza obliqua vale una volta e mezza la profondità: 1.800 m in fondo al tracciato. La specifica chiede 5 m al 95%. L'offerta dichiara lo 0,2% della distanza obliqua senza dire con quale statistica, e la scheda tecnica del sistema lo dà come CEP50.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Profondità (m)</th><th class="num">Distanza obliqua (m)</th><th class="num">0,2% letto come 95% (m)</th><th class="num">0,2% come CEP50, al 95% (m)</th><th class="num">Errore allungato, al 95% (m)</th></tr>
</thead>
<tbody>
<tr><td class="num">400</td><td class="num">600</td><td class="num">1,20</td><td class="num">2,49</td><td class="num">3,49</td></tr>
<tr><td class="num">600</td><td class="num">900</td><td class="num">1,80</td><td class="num">3,74</td><td class="num">5,23</td></tr>
<tr><td class="num">800</td><td class="num">1.200</td><td class="num">2,40</td><td class="num">4,99</td><td class="num">6,97</td></tr>
<tr><td class="num">1.000</td><td class="num">1.500</td><td class="num">3,00</td><td class="num">6,24</td><td class="num">8,72</td></tr>
<tr><td class="num">1.200</td><td class="num">1.800</td><td class="num">3,60</td><td class="num">7,48</td><td class="num">10,46</td></tr>
</tbody>
</table>
</div>

<p>Letto come 95%, lo 0,2% rispetta i 5 m su tutto il tracciato, e li rispetterebbe fino a 1.667 m di profondità. Letto per quello che la scheda dichiara, li rispetta fino a una distanza obliqua di 1.203 m, cioè fino a circa 800 m di profondità, che il tracciato raggiunge al chilometro 36. Gli ultimi 23,9 km restano fuori tolleranza.</p>

<div class="pull"><strong>24 km</strong><span>il tratto di tracciato fuori tolleranza quando lo stesso 0,2% si legge come CEP50 e non al 95%</span></div>

<p>L'ultima colonna toglie l'assunzione dell'errore circolare. Con un layback lungo il bersaglio è basso sull'orizzonte visto dall'antenna: un errore sull'angolo di elevazione sposta poco la posizione in pianta, mentre un errore sulla direzione orizzontale la sposta per intero. La nuvola si allunga di traverso rispetto alla congiungente fra nave e veicolo. Al limite di un errore tutto su un asse, il fattore fra CEP50 e 95% sale da 2,08 a 2,91, e il limite scende a 574 m di profondità: 37,6 km fuori tolleranza. Il caso circolare è quindi il più favorevole al contractor, non il più prudente.</p>

<h2>L'heading, che la percentuale può non contenere</h2>

<p>Per trasformare una direzione misurata dall'antenna in coordinate serve l'orientamento dell'antenna: heading, rollio e beccheggio. Un errore di heading ruota la posizione del bersaglio attorno all'antenna, e la sposta di una quantità pari alla distanza orizzontale moltiplicata per l'errore angolare: 0,1° a 1.000 m di distanza orizzontale sono 1,75 m. Se la percentuale dichiarata comprenda i sensori di assetto o li presupponga perfetti dipende dalla scheda, e va chiesto per iscritto. Conta perché quell'errore non è casuale: lungo una linea resta costante, e mediare più posizioni non lo riduce.</p>

<h2>Le obiezioni</h2>

<p>La prima: lo 0,2% è un valore prudente, in campo si fa meglio. Le schede stesse legano il valore a condizioni precise: una di quelle diffuse lo dichiara in geometria verticale e con un rapporto segnale/rumore assegnato. Un tracciato con layback lungo non è in geometria verticale, e il rumore della nave in navigazione abbassa il rapporto segnale/rumore. In campo si può fare meglio o peggio; lo si sa misurando, non presumendo.</p>

<p>La seconda: la verifica in mare lo ha dimostrato, le posizioni su un transponder fermo stanno tutte entro un metro. La dispersione attorno alla media è ripetibilità, che infatti le schede dichiarano separata dalla precisione assoluta. Un errore costante – heading, allineamento dell'antenna, velocità del suono – sposta tutta la nuvola senza allargarla. È lo stesso limite già visto nell'accettazione della mobilitazione: un errore costante non si vede confrontando la misura con sé stessa. La precisione assoluta richiede un riferimento indipendente, come la posizione nota del transponder.</p>

<p>La terza: il 95% non è la convenzione con cui il settore scrive le schede degli USBL. Può darsi; ma la specifica deve dire una cosa sola, e la conversione la deve fare qualcuno. Chi la fa meglio è chi conosce il sistema, cioè il contractor, in offerta, dove il committente può ancora confrontarla con quella dei concorrenti.</p>

<p>La quarta: basta accorciare il layback. È il rimedio, infatti. Ma un layback più corto si ottiene rallentando o appesantendo il traino, e cambia la produzione giornaliera, quindi la durata del tratto profondo. È un parametro di programma: va deciso in offerta, non scoperto a bordo al chilometro 36.</p>

<h2>Che cosa si controlla a bordo</h2>

<p>La distanza obliqua cambia lungo il tracciato con la profondità, e lungo la stessa linea con velocità e corrente, che allungano o accorciano il layback. Il rappresentante del committente la legge ogni giorno nel registro delle linee e la confronta con il limite dichiarato in offerta: 1.203 m nell'esempio. Un tratto acquisito oltre il limite non è per forza da rifare – dipende da che cosa la specifica prevede per quel caso – ma va segnalato nel giorno in cui viene acquisito, quando la nave è ancora sul tracciato, e non nel report finale.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La statistica accanto a ogni numero.</strong><span class="t"> Ogni precisione di posizionamento con la statistica in cui è espressa – CEP50, DRMS, sigma, 95% – distinguendo ripetibilità e precisione assoluta, e con le condizioni in cui vale.</span></span></li>
  <li><span class="k">02</span><span><strong>La conversione al 95%, fatta dal contractor.</strong><span class="t"> Il bilancio d'errore della posizione del veicolo trainato al 95%, con i termini acustici, di heading e di assetto, e con l'assunzione sulla forma dell'errore.</span></span></li>
  <li><span class="k">03</span><span><strong>La distanza obliqua massima.</strong><span class="t"> Il valore oltre il quale la tolleranza non è più rispettata, e il layback e la velocità con cui il contractor prevede di restarci sotto nel tratto più profondo.</span></span></li>
  <li><span class="k">04</span><span><strong>La distanza obliqua registrata.</strong><span class="t"> Per ogni posizione, nel dato consegnato e nel registro giornaliero, così che il controllo a bordo sia una lettura e non una stima.</span></span></li>
  <li><span class="k">05</span><span><strong>La verifica alla distanza di lavoro.</strong><span class="t"> Una verifica della precisione assoluta contro un riferimento indipendente, alla distanza obliqua dei tratti più profondi e non soltanto a quella della calibrazione.</span></span></li>
  <li><span class="k">06</span><span><strong>Che cosa succede oltre il limite.</strong><span class="t"> Se il tratto si rifà, si accetta con una tolleranza dichiarata o si acquisisce con un altro metodo, deciso prima della partenza.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Una precisione in percentuale della distanza obliqua non è una proprietà del sistema da mettere accanto alla tolleranza: cresce con la distanza, e la tolleranza la taglia in un punto preciso. Dove la taglia dipende dalla statistica con cui il numero è scritto. Chiedere quella statistica in offerta trasforma una riga di scheda tecnica in un limite operativo, che a bordo si legge ogni giorno nel registro delle linee.</p>

<h3>Riferimenti</h3>

<ul>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, edizione 6.2.0, ottobre 2024: incertezze espresse al livello di confidenza del 95%.</li>
  <li>IMCA S 017, <em>Guidance on vessel USBL systems for use in offshore survey, positioning and DP operations</em>, Rev. 1.1, aprile 2024: specifica, accuratezza ottenibile e accettazione dei sistemi USBL di bordo.</li>
  <li>IOGP Report 624-01, <em>Common industry technical specification for the calibration and verification of USBL positioning systems</em>, versione 1.0, dicembre 2019.</li>
</ul>

<div class="callout">
  <p>CLEGAR rappresenta i committenti a bordo e in banchina, e legge le offerte prima che diventino contratti. Se state scrivendo i requisiti di posizionamento di una campagna in acque profonde, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The specification asks for the position of the towed vehicle with a horizontal uncertainty of 5 m at 95%. The proposal declares a USBL with an accuracy of 0.2% of slant range: at 1,800 m that is 3.6 m, and the check seems done. But if that 0.2% is a CEP50 – the radius containing half of the positions – the same system gives 7.5 m at 95%, and the tolerance breaks at around 800 m of water depth.</p>

<p>This article shows what an accuracy expressed as a percentage of slant range actually says, how to bring it to 95%, which objections come up when it is asked for, what to check on board and what to write into the specification.</p>

<h2>What a percentage of slant range says</h2>

<p>A USBL measures the range and direction of the target from a transducer mounted under the hull. Range is measured well – a widely used datasheet states 20 mm – while an error in direction, which is an angle, moves the computed position by an amount proportional to the range. That is why accuracy is stated as a percentage of slant range, the straight-line distance between transducer and target: 0.2% means 2 m at 1,000 m.</p>

<p>The percentage alone, however, is not a complete figure. A horizontal position error is a cloud of points around the true position, and a radius says something only together with the share of points it contains. Datasheets do not all use the same statistic. One states absolute accuracy as CEP50, the radius containing 50% of the positions. Another states repeatability as 1 DRMS, the root mean square horizontal error, and next to it the same value as 1 sigma: 0.2% and 0.14%, in a ratio of about √2, which is the ratio between DRMS and sigma per axis. The specification, like IHO S-44, works at 95% instead.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Statistic declared</th><th class="num">Positions within the radius</th><th class="num">Factor to convert to 95%</th></tr>
</thead>
<tbody>
<tr><td>sigma per axis</td><td class="num">39.3%</td><td class="num">2.45</td></tr>
<tr><td>CEP50</td><td class="num">50.0%</td><td class="num">2.08</td></tr>
<tr><td>1 DRMS</td><td class="num">63.2%</td><td class="num">1.73</td></tr>
<tr><td>2 DRMS</td><td class="num">98.2%</td><td class="num">0.87</td></tr>
<tr><td>radius at 95%</td><td class="num">95.0%</td><td class="num">1.00</td></tr>
</tbody>
</table>
</div>

<p>The factors hold for a circular error – normal distribution, same spread in every direction – and all follow from one formula: the share of positions within a radius of k times sigma is 1 − e<sup>−k²/2</sup>. The same “0.2%” can therefore mean, at 95%, 0.17% or 0.49% of slant range, depending on the statistic it was written in.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>A geophysical survey of a 60 km cable route descending at a constant gradient from 200 to 1,200 m of water depth. Side scan and sub-bottom profiler are on a vehicle towed close to the seabed, positioned by the vessel's USBL. With the layback needed to keep the vehicle at working altitude, in the example the slant range is one and a half times the water depth: 1,800 m at the deep end of the route. The specification asks for 5 m at 95%. The proposal declares 0.2% of slant range without saying in which statistic, and the system's datasheet gives it as CEP50.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Water depth (m)</th><th class="num">Slant range (m)</th><th class="num">0.2% read as 95% (m)</th><th class="num">0.2% as CEP50, at 95% (m)</th><th class="num">Elongated error, at 95% (m)</th></tr>
</thead>
<tbody>
<tr><td class="num">400</td><td class="num">600</td><td class="num">1.20</td><td class="num">2.49</td><td class="num">3.49</td></tr>
<tr><td class="num">600</td><td class="num">900</td><td class="num">1.80</td><td class="num">3.74</td><td class="num">5.23</td></tr>
<tr><td class="num">800</td><td class="num">1,200</td><td class="num">2.40</td><td class="num">4.99</td><td class="num">6.97</td></tr>
<tr><td class="num">1,000</td><td class="num">1,500</td><td class="num">3.00</td><td class="num">6.24</td><td class="num">8.72</td></tr>
<tr><td class="num">1,200</td><td class="num">1,800</td><td class="num">3.60</td><td class="num">7.48</td><td class="num">10.46</td></tr>
</tbody>
</table>
</div>

<p>Read as 95%, the 0.2% meets 5 m along the whole route, and would meet it down to 1,667 m of water depth. Read as what the datasheet states, it meets it up to a slant range of 1,203 m, that is down to about 800 m of water depth, which the route reaches at kilometre 36. The last 23.9 km stay out of tolerance.</p>

<div class="pull"><strong>24 km</strong><span>the stretch of route out of tolerance when the same 0.2% is read as CEP50 rather than at 95%</span></div>

<p>The last column removes the assumption of a circular error. With a long layback the target sits low on the horizon as seen from the transducer: an error in the elevation angle moves the horizontal position little, while an error in horizontal direction moves it in full. The cloud stretches across the line joining vessel and vehicle. In the limit of an error entirely along one axis, the factor between CEP50 and 95% rises from 2.08 to 2.91, and the limit falls to 574 m of water depth: 37.6 km out of tolerance. The circular case is therefore the most favourable to the contractor, not the most cautious.</p>

<h2>Heading, which the percentage may not contain</h2>

<p>Turning a direction measured at the transducer into coordinates requires the orientation of the transducer: heading, roll and pitch. A heading error rotates the target position around the transducer, and moves it by the horizontal distance multiplied by the angular error: 0.1° at a horizontal distance of 1,000 m is 1.75 m. Whether the declared percentage includes the attitude sensors or assumes them perfect depends on the datasheet, and has to be asked in writing. It matters because that error is not random: along a line it stays constant, and averaging more positions does not reduce it.</p>

<h2>The objections</h2>

<p>The first: 0.2% is a cautious figure, and in the field the system does better. The datasheets themselves tie the figure to precise conditions: one of the widely used ones states it in vertical geometry and at a given signal-to-noise ratio. A route with a long layback is not in vertical geometry, and the noise of a vessel under way lowers the signal-to-noise ratio. In the field the system may do better or worse; the way to know is to measure, not to presume.</p>

<p>The second: the sea check proved it, the positions on a stationary transponder all fall within a metre. The spread around the mean is repeatability, which datasheets indeed state separately from absolute accuracy. A constant error – heading, transducer alignment, sound velocity – shifts the whole cloud without widening it. It is the same limit already seen in mobilisation acceptance: a constant error cannot be seen by comparing the measurement with itself. Absolute accuracy requires an independent reference, such as the known position of the transponder.</p>

<p>The third: 95% is not the convention in which the industry writes USBL datasheets. That may be so; but the specification has to say one thing, and someone has to do the conversion. The one best placed to do it is whoever knows the system, that is the contractor, in the proposal, where the client can still compare it with the competitors'.</p>

<p>The fourth: just shorten the layback. That is indeed the remedy. But a shorter layback is obtained by slowing down or weighting the tow, and it changes daily production, hence the duration of the deep stretch. It is a schedule parameter: it has to be decided in the proposal, not discovered on board at kilometre 36.</p>

<h2>What is checked on board</h2>

<p>Slant range changes along the route with water depth, and along the same line with speed and current, which lengthen or shorten the layback. The client representative reads it every day in the line log and compares it with the limit declared in the proposal: 1,203 m in the example. A stretch acquired beyond the limit does not necessarily have to be rerun – that depends on what the specification provides for the case – but it has to be flagged on the day it is acquired, while the vessel is still on the route, and not in the final report.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The statistic next to every figure.</strong><span class="t"> Every positioning accuracy with the statistic it is expressed in – CEP50, DRMS, sigma, 95% – separating repeatability from absolute accuracy, and with the conditions under which it holds.</span></span></li>
  <li><span class="k">02</span><span><strong>The conversion to 95%, done by the contractor.</strong><span class="t"> The error budget of the towed vehicle position at 95%, with the acoustic, heading and attitude terms, and with the assumption on the shape of the error.</span></span></li>
  <li><span class="k">03</span><span><strong>The maximum slant range.</strong><span class="t"> The value beyond which the tolerance is no longer met, and the layback and speed with which the contractor plans to stay below it on the deepest stretch.</span></span></li>
  <li><span class="k">04</span><span><strong>Slant range recorded.</strong><span class="t"> For every position, in the delivered data and in the daily log, so that the check on board is a reading and not an estimate.</span></span></li>
  <li><span class="k">05</span><span><strong>Verification at working range.</strong><span class="t"> A check of absolute accuracy against an independent reference, at the slant range of the deepest stretches and not only at that of the calibration.</span></span></li>
  <li><span class="k">06</span><span><strong>What happens beyond the limit.</strong><span class="t"> Whether the stretch is rerun, accepted with a declared tolerance or acquired by another method, decided before sailing.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>An accuracy expressed as a percentage of slant range is not a property of the system to set beside the tolerance: it grows with range, and the tolerance cuts it at a precise point. Where it cuts depends on the statistic the figure is written in. Asking for that statistic in the proposal turns a line of a datasheet into an operating limit, which on board is read every day in the line log.</p>

<h3>References</h3>

<ul>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, Edition 6.2.0, October 2024: uncertainties expressed at the 95% confidence level.</li>
  <li>IMCA S 017, <em>Guidance on vessel USBL systems for use in offshore survey, positioning and DP operations</em>, Rev. 1.1, April 2024: specification, achievable accuracy and acceptance of vessel USBL systems.</li>
  <li>IOGP Report 624-01, <em>Common industry technical specification for the calibration and verification of USBL positioning systems</em>, version 1.0, December 2019.</li>
</ul>

<div class="callout">
  <p>CLEGAR represents clients on board and on the quay, and reads proposals before they become contracts. If you are writing the positioning requirements for a deep-water campaign, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'ricambi-a-bordo',
        'topic': 'excellence',
        'date': '2026-11-27',
        'slug': {'it': 'quanti-ricambi-a-bordo',
                 'en': 'how-many-spares-on-board'},
        'title': {
            'it': 'Quanti ricambi a bordo: perché «uno di ciascuno» non è una misura',
            'en': 'How many spares on board: why “one of each” is not a measure',
        },
        'meta_title': {
            'it': 'Quanti ricambi a bordo | Insights',
            'en': 'How many spares on board | Insights',
        },
        'desc': {
            'it': ('Perché la stessa regola sui ricambi protegge in modo molto diverso due componenti '
                   'con lo stesso MTBF, come si calcola la probabilità di un fermo per mancanza del pezzo, '
                   'e che cosa chiedere nella specifica prima che la nave parta.'),
            'en': ('Why the same spares rule protects two components with the same MTBF very differently, '
                   'how to compute the probability of a stop for want of a part, '
                   'and what to ask for in the specification before the vessel sails.'),
        },
        'abstract': {
            'it': ('Un ricambio per ogni componente critico, scrive il piano di mobilitazione. Per un '
                   'componente montato in un solo esemplare la probabilità di restare senza pezzo in una '
                   'campagna di 42 giorni è dello 0,5%. Per un modulo montato in dodici esemplari, con lo '
                   'stesso MTBF, è del 34%. La regola è la stessa, la protezione no.'),
            'en': ('One spare for each critical component, says the mobilisation plan. For a component '
                   'installed once, the probability of running out of parts in a 42-day campaign is 0.5%. '
                   'For a module installed twelve times, with the same MTBF, it is 34%. The rule is the '
                   'same; the protection is not.'),
        },
        'body': {
            'it': """
<p class="lede">Il piano di mobilitazione dichiara un ricambio a bordo per ogni componente critico, e la specifica chiedeva soltanto «ricambi adeguati per l'intera campagna». La regola sembra prudente e uguale per tutti. Per un componente montato in un solo esemplare, la probabilità di restare senza pezzo in 42 giorni è dello 0,5%. Per un modulo montato in dodici esemplari, con lo stesso MTBF, è del 34%.</p>

<p>Questo articolo mostra da che cosa dipende quella probabilità, come si calcola con dati che il contractor possiede già, quali obiezioni si sentono quando lo si chiede, e che cosa scrivere nella specifica perché «adeguati» diventi un numero.</p>

<h2>Da che cosa dipende un fermo per mancanza del pezzo</h2>

<p>Un componente si ferma quando si guasta e a bordo non c'è più un ricambio. Il numero di guasti attesi durante la campagna dipende da tre grandezze: il tasso di guasto di un esemplare, quanti esemplari sono installati, e per quante ore funzionano. Se il tasso è costante – l'assunzione con cui un MTBF si traduce in un tasso – un esemplare si guasta in media una volta ogni MTBF ore, e n esemplari identici n volte più spesso.</p>

<p>Il numero medio di guasti in T ore di funzionamento è quindi m = n · T / MTBF. Con un tasso costante, il numero di guasti segue la distribuzione di Poisson: la probabilità di k guasti è e<sup>−m</sup> · m<sup>k</sup> / k!. Con s ricambi a bordo, il fermo arriva al guasto numero s + 1, e la probabilità di almeno un fermo è quella di avere più di s guasti: 1 meno la somma delle probabilità da 0 a s guasti.</p>

<p>La regola «uno di ciascuno» fissa s = 1 e ignora n. Ma n entra nel calcolo con lo stesso peso dell'MTBF: dodici esemplari con un MTBF di 10.000 ore si guastano quanto un esemplare solo con un MTBF di 833 ore.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Campagna di rilievo geofisico per un parco eolico, 42 giorni in mare con acquisizione su 24 ore: 1.008 ore di funzionamento. Due componenti dichiarati critici, entrambi con un MTBF di 10.000 ore e un ricambio a bordo. Il primo è il transceiver del sistema di posizionamento acustico, montato in un solo esemplare. Il secondo è un modulo di digitalizzazione dello streamer, montato in dodici esemplari. La specifica dell'esempio non accetta l'acquisizione con un modulo spento: un modulo guasto ferma la linea.</p>

<p>Per il transceiver m = 1 · 1.008 / 10.000 = 0,10 guasti attesi, e la probabilità di più di un guasto è dello 0,5%. Per i moduli m = 12 · 1.008 / 10.000 = 1,21 guasti attesi: con un ricambio, la probabilità di restare senza pezzo almeno una volta è del 34,1%.</p>

<div class="pull"><strong>34%</strong><span>la probabilità di un fermo per mancanza del pezzo con «un ricambio per componente», per un modulo montato in dodici esemplari</span></div>

<p>Quanto costa un fermo dipende da quanto tempo serve perché il pezzo arrivi a bordo. Nella tabella ogni guasto senza ricambio ferma l'acquisizione per un tempo fisso: 2 giorni per un sito sottocosta servito da un porto vicino, 6 giorni per un sito lontano, dove il pezzo va spedito, sdoganato e portato in mare. I giorni persi attesi sono quel tempo moltiplicato per il numero medio di guasti che restano senza ricambio.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Ricambi a bordo</th><th class="num">Probabilità di almeno un fermo</th><th class="num">Giorni persi attesi, pezzo in 2 giorni</th><th class="num">Giorni persi attesi, pezzo in 6 giorni</th></tr>
</thead>
<tbody>
<tr><td class="num">0</td><td class="num">70,2%</td><td class="num">2,42</td><td class="num">7,26</td></tr>
<tr><td class="num">1</td><td class="num">34,1%</td><td class="num">1,02</td><td class="num">3,05</td></tr>
<tr><td class="num">2</td><td class="num">12,3%</td><td class="num">0,33</td><td class="num">1,00</td></tr>
<tr><td class="num">3</td><td class="num">3,5%</td><td class="num">0,09</td><td class="num">0,27</td></tr>
<tr><td class="num">4</td><td class="num">0,8%</td><td class="num">0,02</td><td class="num">0,06</td></tr>
</tbody>
</table>
</div>

<p>Con un ricambio, il sito lontano perde in media tre giorni di nave su 42. Con tre ricambi la probabilità di un fermo scende al 3,5% e i giorni persi attesi a 0,27. La protezione che il transceiver ottiene con un ricambio solo, i moduli la ottengono con tre o quattro.</p>

<h2>Il livello che conta è la campagna</h2>

<p>Fissare un obiettivo per componente non basta. Con dieci componenti critici, ciascuno con il 5% di probabilità di fermo e guasti indipendenti fra loro, la probabilità che la campagna si fermi almeno una volta per un pezzo mancante è 1 − 0,95<sup>10</sup> = 40,1%. Con l'1% per componente scende al 9,6%. È la stessa aritmetica del merge bias, già vista per i path paralleli di un programma: più eventi devono andare tutti bene, e le probabilità si moltiplicano. L'obiettivo va fissato sulla campagna e poi ripartito sui componenti, non il contrario.</p>

<h2>Le obiezioni</h2>

<p>La prima: i ricambi sono un rischio del contractor, perché il guasto è off-hire. Lo sono per il costo della giornata, che la classificazione del tempo nave attribuisce al contractor. Non lo sono per la data. Il giorno perso resta perso anche se non si paga: la finestra meteo si consuma, il contractor successivo aspetta, e la milestone che dipende dal rilievo slitta. Un fermo off-hire sposta il costo, non il programma.</p>

<p>La seconda: l'MTBF è un dato del costruttore, e il contractor non può fare di meglio. L'MTBF dichiarato si riferisce a condizioni di riferimento, che la IEC 61709 descrive proprio per poterle convertire alle condizioni d'uso. Uno streamer trainato, avvolto e svolto sul verricello, non lavora in quelle condizioni, e il tasso di guasto in mare è di solito più alto. Il dato migliore è la storia del contractor: ore di funzionamento e guasti dello stesso componente nelle campagne precedenti. Il calcolo regge male un dato sbagliato: con un MTBF di 5.000 ore invece di 10.000, tre ricambi lasciano il 22,5% di probabilità di fermo, e per scendere sotto il 5% ne servono cinque.</p>

<p>La terza: il tasso di guasto non è costante. Dopo la mobilitazione i guasti sono più frequenti, per montaggi, connettori e movimentazione; verso fine vita lo sono di nuovo, per usura. Entrambi gli effetti alzano il numero di guasti rispetto al modello a tasso costante, che quindi dà una stima ottimistica, non prudente. Le prove in banchina e il periodo di prova in mare servono anche a far emergere i guasti precoci prima che contino.</p>

<p>La quarta: un modulo spento non ferma davvero il rilievo. Dipende da che cosa la specifica accetta come acquisizione degradata. Se accetta un modulo spento, il fermo arriva un guasto più tardi, e con un ricambio la probabilità scende dal 34,1% al 12,3%: la riga dei due ricambi nella tabella. Ma quel modulo spento è un vuoto nel dato, e va deciso prima, nella specifica, non a bordo sotto la pressione della finestra meteo.</p>

<p>La quinta: i ricambi costano. È vero, e il calcolo non lo nega: lo rende confrontabile. Il costo di un ricambio in più si mette accanto ai giorni persi attesi che evita – nell'esempio, da 3,05 a 1,00 giorni passando da uno a due ricambi nel sito lontano – e la decisione resta economica, ma presa con un numero invece che con una regola.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>L'elenco dei componenti critici con gli esemplari installati.</strong><span class="t"> Per ciascuno, quanti ne monta il sistema e quanti ne servono per acquisire secondo la specifica.</span></span></li>
  <li><span class="k">02</span><span><strong>Il tasso di guasto, con la sua fonte.</strong><span class="t"> La storia di flotta del contractor – ore di funzionamento e guasti – dove esiste, e il dato del costruttore solo dove non esiste, dichiarato come tale.</span></span></li>
  <li><span class="k">03</span><span><strong>Il tempo di arrivo del pezzo dal sito.</strong><span class="t"> Non dal magazzino al porto, ma dal magazzino a bordo, per il sito della campagna e con i mezzi di trasferimento previsti.</span></span></li>
  <li><span class="k">04</span><span><strong>Un obiettivo sulla campagna.</strong><span class="t"> La probabilità massima di un fermo per mancanza del pezzo sull'intera campagna, ripartita dal contractor sui componenti.</span></span></li>
  <li><span class="k">05</span><span><strong>L'acquisizione degradata, scritta prima.</strong><span class="t"> Quanti moduli o canali spenti la specifica accetta, per quanto tempo e con quale effetto sul deliverable.</span></span></li>
  <li><span class="k">06</span><span><strong>Il calcolo nel piano di mobilitazione.</strong><span class="t"> Numero di ricambi per componente con la probabilità che ne risulta, verificato in readiness review contro quello che c'è davvero a bordo.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>«Un ricambio per componente» conta i componenti, non i guasti. I guasti dipendono da quanti esemplari lavorano, per quante ore e con quale tasso, e il tempo che costano dipende da quanto è lontano il magazzino. Sono tutti dati che il contractor ha già prima di partire. Chiederli nella specifica trasforma «ricambi adeguati» in una probabilità che si può leggere, discutere e verificare in banchina.</p>

<h3>Riferimenti</h3>

<ul>
  <li>C. C. Sherbrooke, <em>Optimal Inventory Modeling of Systems: Multi-Echelon Techniques</em>, 2ª ed., Kluwer Academic Publishers, 2004: dimensionamento dei ricambi con domanda di Poisson.</li>
  <li>IEC 61709:2017, <em>Electric components – Reliability – Reference conditions for failure rates and stress models for conversion</em>: tassi di guasto in condizioni di riferimento e conversione alle condizioni d'uso.</li>
  <li>IEC 60300-3-12:2011, <em>Dependability management – Part 3-12: Application guide – Integrated logistic support</em>: il supporto logistico, ricambi compresi, come parte della gestione dell'affidabilità.</li>
</ul>

<div class="callout">
  <p>CLEGAR affianca i committenti nella preparazione delle campagne, dalla specifica alla verifica in banchina di ciò che il piano di mobilitazione dichiara. Se state per scrivere che cosa il contractor deve avere a bordo, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The mobilisation plan declares one spare on board for each critical component, and the specification only asked for “adequate spares for the whole campaign”. The rule looks prudent and the same for everything. For a component installed once, the probability of running out of parts in 42 days is 0.5%. For a module installed twelve times, with the same MTBF, it is 34%.</p>

<p>This article shows what that probability depends on, how to compute it with data the contractor already holds, which objections come up when it is asked for, and what to write into the specification so that “adequate” becomes a number.</p>

<h2>What a stop for want of a part depends on</h2>

<p>A component stops the work when it fails and there is no spare left on board. The number of failures expected during the campaign depends on three quantities: the failure rate of one unit, how many units are installed, and for how many hours they run. If the rate is constant – the assumption under which an MTBF translates into a rate – one unit fails on average once every MTBF hours, and n identical units n times as often.</p>

<p>The mean number of failures in T operating hours is therefore m = n · T / MTBF. With a constant rate, the number of failures follows the Poisson distribution: the probability of k failures is e<sup>−m</sup> · m<sup>k</sup> / k!. With s spares on board, the stop comes at failure number s + 1, and the probability of at least one stop is that of more than s failures: 1 minus the sum of the probabilities of 0 to s failures.</p>

<p>The “one of each” rule sets s = 1 and ignores n. But n enters the calculation with the same weight as the MTBF: twelve units with an MTBF of 10,000 hours fail as often as a single unit with an MTBF of 833 hours.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>A geophysical survey campaign for a wind farm, 42 days at sea with acquisition around the clock: 1,008 operating hours. Two components declared critical, both with an MTBF of 10,000 hours and one spare on board. The first is the transceiver of the acoustic positioning system, installed once. The second is a digitiser module of the streamer, installed twelve times. The specification in the example does not accept acquisition with a module down: a failed module stops the line.</p>

<p>For the transceiver m = 1 · 1,008 / 10,000 = 0.10 expected failures, and the probability of more than one failure is 0.5%. For the modules m = 12 · 1,008 / 10,000 = 1.21 expected failures: with one spare, the probability of running out of parts at least once is 34.1%.</p>

<div class="pull"><strong>34%</strong><span>the probability of a stop for want of a part with “one spare per component”, for a module installed twelve times</span></div>

<p>What a stop costs depends on how long it takes for the part to reach the vessel. In the table every failure without a spare stops acquisition for a fixed time: 2 days for a nearshore site served by a nearby port, 6 days for a distant site, where the part has to be shipped, cleared through customs and taken out to sea. The expected days lost are that time multiplied by the mean number of failures left without a spare.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Spares on board</th><th class="num">Probability of at least one stop</th><th class="num">Expected days lost, part in 2 days</th><th class="num">Expected days lost, part in 6 days</th></tr>
</thead>
<tbody>
<tr><td class="num">0</td><td class="num">70.2%</td><td class="num">2.42</td><td class="num">7.26</td></tr>
<tr><td class="num">1</td><td class="num">34.1%</td><td class="num">1.02</td><td class="num">3.05</td></tr>
<tr><td class="num">2</td><td class="num">12.3%</td><td class="num">0.33</td><td class="num">1.00</td></tr>
<tr><td class="num">3</td><td class="num">3.5%</td><td class="num">0.09</td><td class="num">0.27</td></tr>
<tr><td class="num">4</td><td class="num">0.8%</td><td class="num">0.02</td><td class="num">0.06</td></tr>
</tbody>
</table>
</div>

<p>With one spare, the distant site loses on average three vessel days out of 42. With three spares the probability of a stop falls to 3.5% and the expected days lost to 0.27. The protection the transceiver gets from a single spare, the modules get from three or four.</p>

<h2>The level that matters is the campaign</h2>

<p>Setting a target per component is not enough. With ten critical components, each with a 5% probability of a stop and failures independent of one another, the probability that the campaign stops at least once for a missing part is 1 − 0.95<sup>10</sup> = 40.1%. At 1% per component it falls to 9.6%. It is the same arithmetic as merge bias, already seen for the parallel paths of a schedule: several events must all go well, and the probabilities multiply. The target is set on the campaign and then allocated to the components, not the other way round.</p>

<h2>The objections</h2>

<p>The first: spares are the contractor's risk, because a breakdown is off-hire. They are for the cost of the day, which the classification of vessel time assigns to the contractor. They are not for the date. The lost day stays lost even if nobody pays for it: the weather window is used up, the next contractor waits, and the milestone that depends on the survey slips. An off-hire stop moves the cost, not the schedule.</p>

<p>The second: the MTBF is a manufacturer's figure, and the contractor cannot do better. The declared MTBF refers to reference conditions, which IEC 61709 describes precisely so that they can be converted to the conditions of use. A towed streamer, wound on and off the winch, does not work in those conditions, and the failure rate at sea is usually higher. The best figure is the contractor's own history: operating hours and failures of the same component on previous campaigns. The calculation copes badly with a wrong input: with an MTBF of 5,000 hours instead of 10,000, three spares leave a 22.5% probability of a stop, and getting below 5% takes five.</p>

<p>The third: the failure rate is not constant. After mobilisation failures are more frequent, from assembly, connectors and handling; towards the end of life they are again, from wear. Both effects raise the number of failures above the constant-rate model, which therefore gives an optimistic estimate, not a cautious one. Quayside tests and the sea trial period also serve to bring early failures out before they count.</p>

<p>The fourth: a module down does not really stop the survey. That depends on what the specification accepts as degraded acquisition. If it accepts one module down, the stop comes one failure later, and with one spare the probability falls from 34.1% to 12.3%: the two-spares row of the table. But that module down is a gap in the data, and it has to be decided beforehand, in the specification, not on board under the pressure of the weather window.</p>

<p>The fifth: spares cost money. True, and the calculation does not deny it: it makes it comparable. The cost of one more spare is set against the expected days lost it avoids – in the example, from 3.05 to 1.00 days going from one to two spares at the distant site – and the decision remains an economic one, but taken with a number instead of a rule.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The list of critical components with the units installed.</strong><span class="t"> For each, how many the system carries and how many are needed to acquire to specification.</span></span></li>
  <li><span class="k">02</span><span><strong>The failure rate, with its source.</strong><span class="t"> The contractor's fleet history – operating hours and failures – where it exists, and the manufacturer's figure only where it does not, declared as such.</span></span></li>
  <li><span class="k">03</span><span><strong>The time for a part to arrive from the site.</strong><span class="t"> Not from the warehouse to the port, but from the warehouse to the vessel, for the campaign site and with the planned transfer means.</span></span></li>
  <li><span class="k">04</span><span><strong>A target on the campaign.</strong><span class="t"> The maximum probability of a stop for want of a part over the whole campaign, allocated by the contractor to the components.</span></span></li>
  <li><span class="k">05</span><span><strong>Degraded acquisition, written beforehand.</strong><span class="t"> How many modules or channels down the specification accepts, for how long and with what effect on the deliverable.</span></span></li>
  <li><span class="k">06</span><span><strong>The calculation in the mobilisation plan.</strong><span class="t"> Number of spares per component with the resulting probability, checked at the readiness review against what is actually on board.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>“One spare per component” counts components, not failures. Failures depend on how many units are working, for how many hours and at what rate, and the time they cost depends on how far away the warehouse is. These are all figures the contractor has before sailing. Asking for them in the specification turns “adequate spares” into a probability that can be read, discussed and checked at the quayside.</p>

<h3>References</h3>

<ul>
  <li>C. C. Sherbrooke, <em>Optimal Inventory Modeling of Systems: Multi-Echelon Techniques</em>, 2nd ed., Kluwer Academic Publishers, 2004: sizing spares with Poisson demand.</li>
  <li>IEC 61709:2017, <em>Electric components – Reliability – Reference conditions for failure rates and stress models for conversion</em>: failure rates at reference conditions and conversion to the conditions of use.</li>
  <li>IEC 60300-3-12:2011, <em>Dependability management – Part 3-12: Application guide – Integrated logistic support</em>: logistic support, spares included, as part of dependability management.</li>
</ul>

<div class="callout">
  <p>CLEGAR supports clients in preparing campaigns, from the specification to checking at the quayside what the mobilisation plan declares. If you are about to write what the contractor must have on board, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'earned-schedule',
        'topic': 'pm',
        'date': '2026-11-25',
        'slug': {'it': 'spi-che-torna-a-uno',
                 'en': 'an-spi-that-returns-to-one'},
        'title': {
            'it': 'Un SPI che torna a 1: il ritardo che l’earned value smette di vedere',
            'en': 'An SPI that returns to 1: the delay earned value stops seeing',
        },
        'meta_title': {
            'it': 'Un SPI che torna a 1 | Insights',
            'en': 'An SPI that returns to 1 | Insights',
        },
        'desc': {
            'it': ('Perché l’SPI di un progetto in ritardo risale verso 1 dopo la data di fine prevista, '
                   'perché una soglia scritta sull’SPI smette di scattare quando il ritardo è più grande, '
                   'e che cosa chiedere nei rapporti di avanzamento per leggere il ritardo in settimane.'),
            'en': ('Why the SPI of a late project climbs back towards 1 after the planned finish date, '
                   'why a threshold written on the SPI stops triggering when the delay is at its largest, '
                   'and what to ask for in progress reports so that the delay is read in weeks.'),
        },
        'abstract': {
            'it': ('Una campagna pianificata in dieci settimane ne dura tredici. Alla dodicesima '
                   'settimana il rapporto di avanzamento riporta un SPI di 0,98, e la soglia del '
                   'recovery plan, fissata a 0,90, ha smesso di scattare da due settimane. Calcolato '
                   'in tempo invece che in denaro, lo stesso indice vale 0,79 e dice due settimane e '
                   'mezza di ritardo.'),
            'en': ('A campaign planned for ten weeks takes thirteen. In week twelve the progress report '
                   'shows an SPI of 0.98, and the recovery plan threshold, set at 0.90, stopped '
                   'triggering two weeks earlier. Computed in time instead of money, the same index is '
                   '0.79 and shows a delay of two and a half weeks.'),
        },
        'body': {
            'it': """
<p class="lede">Dodicesima settimana di una campagna pianificata in dieci. Il rapporto di avanzamento del contractor riporta un SPI di 0,98, e il contratto chiede un recovery plan solo quando l'indice scende sotto 0,90. Il numero è calcolato correttamente, e la campagna finirà con tre settimane di ritardo. Da due settimane la soglia non scatta più, ed è proprio il periodo in cui il ritardo è più grande.</p>

<p>Questo articolo mostra perché l'SPI di un progetto in ritardo torna verso 1 da solo, come si calcola lo stesso indice in tempo invece che in denaro, quali obiezioni si sentono quando lo si propone, e che cosa scrivere nella specifica dei rapporti di avanzamento perché il ritardo si legga in settimane.</p>

<h2>Perché l'SPI torna a 1</h2>

<p>Nell'earned value management il programma si traduce in una curva di planned value (PV): quanto lavoro, misurato nel budget, si prevede di aver completato a ogni data. L'earned value (EV) è il lavoro effettivamente completato, misurato con lo stesso budget. L'indice di schedule è il loro rapporto, SPI = EV / PV, e la varianza è la loro differenza, SV = EV − PV.</p>

<p>Il PV, però, smette di crescere alla data di fine prevista, quando raggiunge il budget a completamento (BAC). Da lì in poi l'SPI vale EV / BAC: non confronta più il lavoro fatto con quello previsto a quella data, ma con il lavoro totale. È la percentuale di completamento, e a fine lavori vale 1 per qualunque progetto, in tempo o in ritardo. Allo stesso modo la SV torna a zero. Walt Lipke, che nel 2003 ha proposto l'alternativa descritta qui sotto, lo indica come il difetto noto degli indici di schedule in denaro: a fine progetto SV = 0 e SPI = 1, anche quando il progetto ha finito in ritardo.</p>

<p>Il difetto non è soltanto finale. Già prima della data prevista, quando la curva del PV si appiattisce perché restano le attività di chiusura, il PV cresce più lentamente e l'SPI risale, anche se il lavoro procede allo stesso ritmo di prima.</p>

<h2>Lo stesso indice, in tempo</h2>

<p>L'earned schedule (ES) fa la domanda opposta: non quanto lavoro manca rispetto alla data di oggi, ma in quale data il programma prevedeva di arrivare al lavoro fatto finora. Si cerca sulla curva del PV l'ultimo periodo C in cui il PV non supera l'EV, e si interpola linearmente dentro il periodo successivo: ES = C + (EV − PV<sub>C</sub>) / (PV<sub>C+1</sub> − PV<sub>C</sub>).</p>

<p>Con il tempo trascorso, l'actual time (AT), si ottengono gli indici in tempo: SV(t) = ES − AT, in settimane, e SPI(t) = ES / AT. L'ES non supera mai la durata prevista (PD), mentre l'AT continua a crescere: per un progetto in ritardo l'SPI(t) resta sotto 1 fino all'ultimo giorno. Il rapporto PD / SPI(t) dà inoltre una stima della durata finale, se il ritmo resta quello misurato.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Campagna di rilievo geofisico per un parco eolico, con una durata prevista di 10 settimane e un budget a completamento di 2.000 k€. Il contractor riporta l'avanzamento a settimana, con le regole di misura dell'EV concordate al kick-off. La produzione resta sotto il ritmo previsto fin dalla seconda settimana, e la campagna finisce alla tredicesima.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Settimana</th><th class="num">PV (k€)</th><th class="num">EV (k€)</th><th class="num">SPI</th><th class="num">ES (settimane)</th><th class="num">SPI(t)</th><th class="num">PD / SPI(t) (settimane)</th></tr>
</thead>
<tbody>
<tr><td class="num">1</td><td class="num">100</td><td class="num">100</td><td class="num">1,00</td><td class="num">1,00</td><td class="num">1,00</td><td class="num">10,0</td></tr>
<tr><td class="num">2</td><td class="num">300</td><td class="num">250</td><td class="num">0,83</td><td class="num">1,75</td><td class="num">0,88</td><td class="num">11,4</td></tr>
<tr><td class="num">3</td><td class="num">550</td><td class="num">400</td><td class="num">0,73</td><td class="num">2,40</td><td class="num">0,80</td><td class="num">12,5</td></tr>
<tr><td class="num">4</td><td class="num">800</td><td class="num">600</td><td class="num">0,75</td><td class="num">3,20</td><td class="num">0,80</td><td class="num">12,5</td></tr>
<tr><td class="num">5</td><td class="num">1.050</td><td class="num">800</td><td class="num">0,76</td><td class="num">4,00</td><td class="num">0,80</td><td class="num">12,5</td></tr>
<tr><td class="num">6</td><td class="num">1.300</td><td class="num">950</td><td class="num">0,73</td><td class="num">4,60</td><td class="num">0,77</td><td class="num">13,0</td></tr>
<tr><td class="num">7</td><td class="num">1.550</td><td class="num">1.150</td><td class="num">0,74</td><td class="num">5,40</td><td class="num">0,77</td><td class="num">13,0</td></tr>
<tr><td class="num">8</td><td class="num">1.750</td><td class="num">1.350</td><td class="num">0,77</td><td class="num">6,20</td><td class="num">0,78</td><td class="num">12,9</td></tr>
<tr><td class="num">9</td><td class="num">1.900</td><td class="num">1.550</td><td class="num">0,82</td><td class="num">7,00</td><td class="num">0,78</td><td class="num">12,9</td></tr>
<tr><td class="num">10</td><td class="num">2.000</td><td class="num">1.700</td><td class="num">0,85</td><td class="num">7,75</td><td class="num">0,78</td><td class="num">12,9</td></tr>
<tr><td class="num">11</td><td class="num">2.000</td><td class="num">1.850</td><td class="num">0,93</td><td class="num">8,67</td><td class="num">0,79</td><td class="num">12,7</td></tr>
<tr><td class="num">12</td><td class="num">2.000</td><td class="num">1.950</td><td class="num">0,98</td><td class="num">9,50</td><td class="num">0,79</td><td class="num">12,6</td></tr>
<tr><td class="num">13</td><td class="num">2.000</td><td class="num">2.000</td><td class="num">1,00</td><td class="num">10,00</td><td class="num">0,77</td><td class="num">13,0</td></tr>
</tbody>
</table>
</div>

<p>Dalla terza all'ottava settimana i due indici dicono la stessa cosa: l'SPI sta fra 0,73 e 0,77, l'SPI(t) fra 0,77 e 0,80, e la campagna produce a circa tre quarti del ritmo previsto. Poi si separano. Dalla nona settimana la curva del PV si appiattisce e l'SPI risale, mentre l'SPI(t), che misura il ritmo rispetto al programma, resta fra 0,78 e 0,79. Dalla decima il PV è fermo a 2.000 k€, e l'SPI diventa la percentuale di completamento.</p>

<p>Alla dodicesima settimana la SV vale −50 k€, il 2,5% del budget: sembra un residuo. La SV(t) vale −2,5 settimane. E la stima di durata ottenuta con l'SPI, PD / SPI, dà 10,3 settimane: una data già passata da quasi due settimane. Quella ottenuta con l'SPI(t) sta fra 12,5 e 13,0 settimane dalla terza settimana in poi.</p>

<div class="pull"><strong>0,98</strong><span>l'SPI alla dodicesima settimana di una campagna pianificata in dieci, che finirà con tre settimane di ritardo</span></div>

<h2>La soglia che smette di scattare</h2>

<p>Il contratto dell'esempio chiede un recovery plan quando l'SPI scende sotto 0,90. La soglia scatta dalla seconda alla decima settimana e smette alla undicesima, quando l'SPI arriva a 0,93: il ritardo in quel momento è di 2,3 settimane, e alla fine sarà di 3. L'SPI(t) resta sotto 0,90 dalla seconda settimana all'ultima.</p>

<p>Una soglia sull'SPI non è sbagliata in sé. Diventa cieca nell'ultimo tratto del programma, che è anche quello in cui un ritardo costa di più: la nave è ancora in mare, le attività successive sono già pianificate sulla data contrattuale, e il recovery plan ha meno tempo per servire.</p>

<h2>Le obiezioni</h2>

<p>La prima: l'SPI è l'indicatore che chiede il contratto, ed è uno standard. È corretto, e fino all'ottava settimana dell'esempio dice la stessa cosa dell'SPI(t). Il problema non è l'indice, ma l'uso di un rapporto fra due grandezze in denaro come misura di un ritardo in tempo. L'earned schedule si calcola con gli stessi PV ed EV che il contractor riporta già: non chiede dati nuovi, solo un calcolo in più.</p>

<p>La seconda: il ritardo si legge sul programma, non sugli indici. Il programma resta lo strumento principale, e l'earned schedule non lo sostituisce. Serve a controllarlo: la data di fine che il contractor dichiara aggiornando il programma si confronta con PD / SPI(t). Se il programma dice dieci settimane e mezza e l'indice dice tredici, il programma assume un recupero di ritmo che va dimostrato. Ma un ES calcolato su tutto il progetto misura il volume di lavoro, non il critical path: lavoro non critico fatto in anticipo può compensare un ritardo sul path vincolante. Lipke ha descritto nel 2006 come applicare l'earned schedule alle sole attività del critical path; dove il path vincolante è uno solo e riconoscibile, l'indice si calcola anche su quelle.</p>

<p>La terza: la stima PD / SPI(t) è troppo semplice. Assume che il resto del lavoro proceda al ritmo misurato finora, e se la causa del ritardo sparisce – il meteo migliora, uno strumento viene sostituito – sovrastima la durata. Per questo è un controllo incrociato, non una data da firmare. Nell'esempio il ritmo non cambia, e dalla terza settimana la stima resta fra 12,5 e 13,0 settimane, contro una durata effettiva di 13.</p>

<p>La quarta: il ritardo è dovuto al meteo, e il rischio meteo è del committente. Può essere vero, ma è un'altra domanda. L'SPI(t) misura di quanto si è in ritardo, non chi ne risponde: chi paga una giornata di weather standby lo decide la classificazione del tempo nave, non un indice di avanzamento.</p>

<p>La quinta: la baseline è stata aggiornata. Con una nuova baseline il PV si ricalcola, e sia l'SPI sia l'SPI(t) ripartono vicini a 1. Misurano lo scostamento dal piano nuovo, non dalla data contrattuale. Il rapporto deve dire su quale baseline sono calcolati, e riportare anche il ritardo rispetto a quella originale.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Il ritardo in settimane, accanto all'SPI.</strong><span class="t"> ES, SV(t) e SPI(t) in ogni rapporto di avanzamento, calcolati con gli stessi PV ed EV, e la formula dell'interpolazione scritta nella specifica.</span></span></li>
  <li><span class="k">02</span><span><strong>La soglia sull'indice in tempo.</strong><span class="t"> Il recovery plan si lega all'SPI(t) o a una SV(t) in settimane, non all'SPI, che nell'ultimo tratto del programma risale da solo.</span></span></li>
  <li><span class="k">03</span><span><strong>Le regole di misura dell'EV, decise al kick-off.</strong><span class="t"> Quando un chilometro di linea o un deliverable si considera completato: senza regole scritte prima, ogni indice è una stima del contractor.</span></span></li>
  <li><span class="k">04</span><span><strong>La stima di durata come controllo.</strong><span class="t"> PD / SPI(t) accanto alla data di fine del programma aggiornato, con la spiegazione della differenza quando supera una settimana.</span></span></li>
  <li><span class="k">05</span><span><strong>L'indice sul path vincolante.</strong><span class="t"> Dove una milestone dipende da un path solo, l'earned schedule si calcola anche sulle attività di quel path.</span></span></li>
  <li><span class="k">06</span><span><strong>La baseline dichiarata.</strong><span class="t"> Ogni indice dice su quale baseline è calcolato, e il ritardo rispetto alla baseline originale resta nel rapporto anche dopo una revisione.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>L'SPI confronta denaro con denaro, e alla data di fine prevista il denaro pianificato è finito: da lì in poi l'indice misura quanto lavoro manca, non quanto tempo si è perso. Calcolato in tempo, con gli stessi dati, lo stesso indice resta fermo sul ritardo fino all'ultimo giorno. Chiederlo nella specifica non costa nulla al contractor, e lega il recovery plan a un numero che non migliora da solo.</p>

<h3>Riferimenti</h3>

<ul>
  <li>W. Lipke, «Schedule is Different», <em>The Measurable News</em>, estate 2003, pp. 31–34: earned schedule, SV(t) e SPI(t).</li>
  <li>K. Henderson, «Further Developments in Earned Schedule», <em>The Measurable News</em>, primavera 2004, pp. 15–22: stima della durata finale con PD / SPI(t).</li>
  <li>W. Lipke, «Applying Earned Schedule to Critical Path Analysis and More», <em>The Measurable News</em>, autunno 2006, pp. 26–30: earned schedule sulle attività del critical path.</li>
  <li>PMI, <em>Practice Standard for Earned Value Management</em>, 2005: earned schedule come pratica emergente.</li>
</ul>

<div class="callout">
  <p>CLEGAR affianca i committenti nel controllo di programmi e rapporti di avanzamento dei contractor, dalla specifica alla lettura settimanale. Se state per scrivere come vi verrà riportato l'avanzamento di una campagna, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">Week twelve of a campaign planned for ten. The contractor's progress report shows an SPI of 0.98, and the contract calls for a recovery plan only when the index falls below 0.90. The number is correctly computed, and the campaign will finish three weeks late. The threshold stopped triggering two weeks ago, in exactly the period when the delay is at its largest.</p>

<p>This article shows why the SPI of a late project returns towards 1 on its own, how the same index is computed in time instead of money, which objections come up when it is proposed, and what to write into the specification of progress reports so that the delay is read in weeks.</p>

<h2>Why the SPI returns to 1</h2>

<p>In earned value management the schedule is translated into a planned value (PV) curve: how much work, measured in budget, is expected to be complete at each date. Earned value (EV) is the work actually completed, measured against the same budget. The schedule index is their ratio, SPI = EV / PV, and the variance is their difference, SV = EV − PV.</p>

<p>PV, however, stops growing at the planned finish date, when it reaches the budget at completion (BAC). From then on the SPI equals EV / BAC: it no longer compares the work done with the work planned for that date, but with the total work. It is the percentage complete, and at the end it equals 1 for any project, on time or late. In the same way SV returns to zero. Walt Lipke, who in 2003 proposed the alternative described below, points to this as the known flaw of schedule indicators in money: at project end SV = 0 and SPI = 1, even when the project finished late.</p>

<p>The flaw is not confined to the end. Before the planned date, when the PV curve flattens because only closing activities remain, PV grows more slowly and the SPI rises, even if the work proceeds at the same pace as before.</p>

<h2>The same index, in time</h2>

<p>Earned schedule (ES) asks the opposite question: not how much work is missing against today's date, but on which date the schedule expected to reach the work done so far. On the PV curve one finds the last period C in which PV does not exceed EV, and interpolates linearly within the next period: ES = C + (EV − PV<sub>C</sub>) / (PV<sub>C+1</sub> − PV<sub>C</sub>).</p>

<p>With the time elapsed, the actual time (AT), the indicators in time follow: SV(t) = ES − AT, in weeks, and SPI(t) = ES / AT. ES never exceeds the planned duration (PD), while AT keeps growing: for a late project SPI(t) stays below 1 up to the last day. The ratio PD / SPI(t) also gives an estimate of the final duration, if the pace stays as measured.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>A geophysical survey campaign for a wind farm, with a planned duration of 10 weeks and a budget at completion of €2,000k. The contractor reports progress weekly, with the EV measurement rules agreed at kick-off. Production stays below the planned pace from the second week, and the campaign finishes in week thirteen.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Week</th><th class="num">PV (€k)</th><th class="num">EV (€k)</th><th class="num">SPI</th><th class="num">ES (weeks)</th><th class="num">SPI(t)</th><th class="num">PD / SPI(t) (weeks)</th></tr>
</thead>
<tbody>
<tr><td class="num">1</td><td class="num">100</td><td class="num">100</td><td class="num">1.00</td><td class="num">1.00</td><td class="num">1.00</td><td class="num">10.0</td></tr>
<tr><td class="num">2</td><td class="num">300</td><td class="num">250</td><td class="num">0.83</td><td class="num">1.75</td><td class="num">0.88</td><td class="num">11.4</td></tr>
<tr><td class="num">3</td><td class="num">550</td><td class="num">400</td><td class="num">0.73</td><td class="num">2.40</td><td class="num">0.80</td><td class="num">12.5</td></tr>
<tr><td class="num">4</td><td class="num">800</td><td class="num">600</td><td class="num">0.75</td><td class="num">3.20</td><td class="num">0.80</td><td class="num">12.5</td></tr>
<tr><td class="num">5</td><td class="num">1,050</td><td class="num">800</td><td class="num">0.76</td><td class="num">4.00</td><td class="num">0.80</td><td class="num">12.5</td></tr>
<tr><td class="num">6</td><td class="num">1,300</td><td class="num">950</td><td class="num">0.73</td><td class="num">4.60</td><td class="num">0.77</td><td class="num">13.0</td></tr>
<tr><td class="num">7</td><td class="num">1,550</td><td class="num">1,150</td><td class="num">0.74</td><td class="num">5.40</td><td class="num">0.77</td><td class="num">13.0</td></tr>
<tr><td class="num">8</td><td class="num">1,750</td><td class="num">1,350</td><td class="num">0.77</td><td class="num">6.20</td><td class="num">0.78</td><td class="num">12.9</td></tr>
<tr><td class="num">9</td><td class="num">1,900</td><td class="num">1,550</td><td class="num">0.82</td><td class="num">7.00</td><td class="num">0.78</td><td class="num">12.9</td></tr>
<tr><td class="num">10</td><td class="num">2,000</td><td class="num">1,700</td><td class="num">0.85</td><td class="num">7.75</td><td class="num">0.78</td><td class="num">12.9</td></tr>
<tr><td class="num">11</td><td class="num">2,000</td><td class="num">1,850</td><td class="num">0.93</td><td class="num">8.67</td><td class="num">0.79</td><td class="num">12.7</td></tr>
<tr><td class="num">12</td><td class="num">2,000</td><td class="num">1,950</td><td class="num">0.98</td><td class="num">9.50</td><td class="num">0.79</td><td class="num">12.6</td></tr>
<tr><td class="num">13</td><td class="num">2,000</td><td class="num">2,000</td><td class="num">1.00</td><td class="num">10.00</td><td class="num">0.77</td><td class="num">13.0</td></tr>
</tbody>
</table>
</div>

<p>From the third to the eighth week the two indices say the same thing: the SPI lies between 0.73 and 0.77, the SPI(t) between 0.77 and 0.80, and the campaign is producing at about three quarters of the planned pace. Then they part. From the ninth week the PV curve flattens and the SPI rises, while the SPI(t), which measures the pace against the schedule, stays between 0.78 and 0.79. From the tenth, PV is fixed at €2,000k, and the SPI becomes the percentage complete.</p>

<p>In week twelve SV is −€50k, 2.5% of the budget: it looks like a remainder. SV(t) is −2.5 weeks. And the duration estimate obtained with the SPI, PD / SPI, gives 10.3 weeks: a date already almost two weeks in the past. The one obtained with the SPI(t) lies between 12.5 and 13.0 weeks from the third week onwards.</p>

<div class="pull"><strong>0.98</strong><span>the SPI in week twelve of a campaign planned for ten, which will finish three weeks late</span></div>

<h2>The threshold that stops triggering</h2>

<p>The contract in the example calls for a recovery plan when the SPI falls below 0.90. The threshold triggers from the second to the tenth week and stops in the eleventh, when the SPI reaches 0.93: the delay at that point is 2.3 weeks, and at the end it will be 3. The SPI(t) stays below 0.90 from the second week to the last.</p>

<p>A threshold on the SPI is not wrong in itself. It goes blind in the last stretch of the schedule, which is also where a delay costs most: the vessel is still at sea, the following activities are already planned around the contractual date, and the recovery plan has less time to be of use.</p>

<h2>The objections</h2>

<p>The first: the SPI is the indicator the contract asks for, and it is a standard. Correct, and up to the eighth week of the example it says the same thing as the SPI(t). The problem is not the index, but the use of a ratio between two quantities in money as a measure of a delay in time. Earned schedule is computed from the same PV and EV the contractor already reports: it needs no new data, only one more calculation.</p>

<p>The second: delay is read from the schedule, not from indices. The schedule remains the primary tool, and earned schedule does not replace it. It serves to check it: the finish date the contractor declares when updating the schedule is compared with PD / SPI(t). If the schedule says ten and a half weeks and the index says thirteen, the schedule assumes a recovery of pace that has to be demonstrated. But an ES computed over the whole project measures the volume of work, not the critical path: non-critical work done early can offset a delay on the driving path. Lipke described in 2006 how to apply earned schedule to the critical path activities alone; where the driving path is a single, recognisable one, the index is computed on those activities as well.</p>

<p>The third: the PD / SPI(t) estimate is too simple. It assumes the remaining work proceeds at the pace measured so far, and if the cause of the delay goes away – the weather improves, an instrument is replaced – it overestimates the duration. That is why it is a cross-check, not a date to sign. In the example the pace does not change, and from the third week the estimate stays between 12.5 and 13.0 weeks, against an actual duration of 13.</p>

<p>The fourth: the delay is due to weather, and weather risk sits with the client. That may be true, but it is a different question. The SPI(t) measures how late the work is, not who answers for it: who pays for a day of weather standby is decided by the classification of vessel time, not by a progress index.</p>

<p>The fifth: the baseline has been updated. With a new baseline PV is recomputed, and both the SPI and the SPI(t) restart close to 1. They measure the deviation from the new plan, not from the contractual date. The report must state which baseline they are computed on, and also show the delay against the original one.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The delay in weeks, next to the SPI.</strong><span class="t"> ES, SV(t) and SPI(t) in every progress report, computed from the same PV and EV, with the interpolation formula written into the specification.</span></span></li>
  <li><span class="k">02</span><span><strong>The threshold on the index in time.</strong><span class="t"> The recovery plan is tied to the SPI(t) or to an SV(t) in weeks, not to the SPI, which rises on its own in the last stretch of the schedule.</span></span></li>
  <li><span class="k">03</span><span><strong>The EV measurement rules, decided at kick-off.</strong><span class="t"> When a kilometre of line or a deliverable counts as complete: without rules written in advance, every index is an estimate by the contractor.</span></span></li>
  <li><span class="k">04</span><span><strong>The duration estimate as a check.</strong><span class="t"> PD / SPI(t) next to the finish date of the updated schedule, with an explanation of the difference when it exceeds one week.</span></span></li>
  <li><span class="k">05</span><span><strong>The index on the driving path.</strong><span class="t"> Where a milestone depends on a single path, earned schedule is also computed on the activities of that path.</span></span></li>
  <li><span class="k">06</span><span><strong>The baseline stated.</strong><span class="t"> Every index states which baseline it is computed on, and the delay against the original baseline stays in the report even after a revision.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>The SPI compares money with money, and at the planned finish date the planned money has run out: from then on the index measures how much work is left, not how much time has been lost. Computed in time, from the same data, the same index stays on the delay up to the last day. Asking for it in the specification costs the contractor nothing, and ties the recovery plan to a number that does not improve on its own.</p>

<h3>References</h3>

<ul>
  <li>W. Lipke, “Schedule is Different”, <em>The Measurable News</em>, Summer 2003, pp. 31–34: earned schedule, SV(t) and SPI(t).</li>
  <li>K. Henderson, “Further Developments in Earned Schedule”, <em>The Measurable News</em>, Spring 2004, pp. 15–22: estimating the final duration with PD / SPI(t).</li>
  <li>W. Lipke, “Applying Earned Schedule to Critical Path Analysis and More”, <em>The Measurable News</em>, Fall 2006, pp. 26–30: earned schedule on the critical path activities.</li>
  <li>PMI, <em>Practice Standard for Earned Value Management</em>, 2005: earned schedule as an emerging practice.</li>
</ul>

<div class="callout">
  <p>CLEGAR supports clients in checking contractors' schedules and progress reports, from the specification to the weekly reading. If you are about to write how the progress of a campaign will be reported to you, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'controllo-a-campione',
        'topic': 'advisory',
        'date': '2026-11-23',
        'slug': {'it': 'controllo-a-campione-di-un-deliverable',
                 'en': 'spot-checking-a-deliverable'},
        'title': {
            'it': 'Il controllo a campione: che cosa dice un campione senza errori',
            'en': 'Spot checks: what a sample with no errors actually says',
        },
        'meta_title': {
            'it': 'Il controllo a campione di un deliverable | Insights',
            'en': 'Spot-checking a deliverable | Insights',
        },
        'desc': {
            'it': ('Perché trenta contatti controllati senza trovare errori lasciano possibile che uno su '
                   'dieci sia sbagliato, perché un campione del 5% non garantisce una percentuale, e come si '
                   'scrive nella specifica un controllo a campione che dimostra qualcosa.'),
            'en': ('Why thirty contacts checked without finding an error still allow one in ten to be '
                   'wrong, why a 5% sample does not guarantee a percentage, and how to write a spot check '
                   'into the specification so that it proves something.'),
        },
        'abstract': {
            'it': ('Il contractor consegna una lista di 2.400 contatti e dichiara di averne verificati 30 '
                   'senza trovare errori. Con quel risultato resta compatibile, al 95%, una lista con 228 '
                   'contatti sbagliati: il 9,5%. Per dimostrare che gli errori restano sotto il 2% servono '
                   '149 contatti controllati, estratti a caso dal committente.'),
            'en': ('The contractor delivers a list of 2,400 contacts and states that 30 were checked '
                   'without finding errors. That result is still compatible, at 95%, with a list holding '
                   '228 wrong contacts: 9.5%. To show that errors stay below 2% takes 149 checked '
                   'contacts, drawn at random by the client.'),
        },
        'body': {
            'it': """
<p class="lede">Una lista di 2.400 contatti sul fondale, consegnata con il rapporto di interpretazione di un rilievo per un parco eolico. Nella sezione sul controllo qualità il contractor scrive di averne verificati 30, ricontrollandone classe e altezza, senza trovare errori. La frase è vera, e dice meno di quanto sembri: con quel risultato resta compatibile, al 95% di confidenza, una lista in cui un contatto su dieci è sbagliato.</p>

<p>Questo articolo mostra che cosa dimostra un controllo a campione e che cosa no, perché un campione espresso in percentuale del lotto non garantisce una percentuale di errori, quali obiezioni si sentono quando lo si fa notare, e che cosa scrivere nella specifica perché la verifica del committente dica qualcosa.</p>

<h2>Che cosa dimostra un campione senza errori</h2>

<p>Se in una lista è sbagliata una quota p dei contatti, e se ne controllano n estratti a caso, la probabilità di non trovarne nessuno sbagliato è (1 − p)<sup>n</sup>. Un campione senza errori esclude, al 95% di confidenza, soltanto le quote per cui quella probabilità scende sotto il 5%. La quota più alta che resta compatibile è il limite superiore: 1 − 0,05<sup>1/n</sup>.</p>

<p>Il limite vale circa 3/n. È la «regola del tre», descritta da Hanley e Lippman-Hand nel 1983 per interpretare gli studi clinici in cui l'evento temuto non si era mai verificato. Con 30 contatti il limite è il 9,5%: il controllo non ha trovato errori, ma non ha escluso che sulla lista ce ne siano 228.</p>

<p>Il calcolo tratta il lotto come se fosse infinito, e per un lotto finito è prudente. Se su 2.400 contatti ne fossero sbagliati esattamente 48, un campione di 149 non ne troverebbe nessuno con probabilità del 4,5%, non del 4,9%: per dimostrare la stessa soglia ne basterebbero 144. Il margine è piccolo finché il campione è piccolo rispetto al lotto.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Rilievo geofisico di un sito eolico, con side scan sonar e multibeam. Il deliverable è una lista di 2.400 contatti interpretati come massi, ciascuno con posizione, altezza e classe. La lista serve a scegliere la posizione delle fondazioni e a dimensionare la campagna di rimozione dei massi. Il committente decide di poter accettare fino al 2% di contatti sbagliati, cioè 48. Un contatto è sbagliato se un interprete indipendente, sugli stessi dati, gli assegna una classe diversa, o ne misura un'altezza che differisce di oltre 0,3 m.</p>

<p>La tabella riporta, per campioni di dimensioni diverse e tutti senza errori, la quota di contatti sbagliati che resta compatibile con il risultato, e quanti contatti sono sulla lista di 2.400.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Contatti controllati, nessun errore trovato</th><th class="num">Limite superiore al 95% (%)</th><th class="num">Contatti sbagliati ancora possibili su 2.400</th></tr>
</thead>
<tbody>
<tr><td class="num">30</td><td class="num">9,5</td><td class="num">228</td></tr>
<tr><td class="num">60</td><td class="num">4,9</td><td class="num">117</td></tr>
<tr><td class="num">120</td><td class="num">2,5</td><td class="num">59</td></tr>
<tr><td class="num">149</td><td class="num">2,0</td><td class="num">48</td></tr>
<tr><td class="num">300</td><td class="num">1,0</td><td class="num">24</td></tr>
</tbody>
</table>
</div>

<p>Il primo campione che porta il limite sotto il 2% è di 149 contatti, cinque volte quelli della relazione. Ed è il minimo: basta trovarne uno sbagliato perché la soglia non sia più dimostrata. Se si vuole ammettere un errore nel campione ne servono 236, se se ne ammettono due 313.</p>

<div class="pull"><strong>9,5%</strong><span>di contatti sbagliati ancora compatibili, al 95%, con 30 contatti controllati senza trovare errori</span></div>

<h2>Il 5% non è un piano di campionamento</h2>

<p>Nelle specifiche il controllo a campione si scrive spesso come percentuale: il committente verifica il 5% degli elementi consegnati. Ma il limite dipende da quanti elementi si controllano, e quasi per niente da quanti ce ne sono nel lotto. Su una lista di 600 contatti il 5% sono 30, e il limite resta al 9,5%. Su 2.400 sono 120, e il limite scende al 2,5%. Su 12.000 sono 600, e scende allo 0,5%.</p>

<p>Moltiplicando ciascun limite per il proprio lotto, i tre casi danno quasi lo stesso numero: 57, 59 e 60 contatti sbagliati ancora possibili. Un campione del 5% senza errori limita il numero di errori nel lotto – circa 3 diviso 0,05 – non la loro quota. Se l'uso del dato chiede una quota, la dimensione del campione si ricava dalla quota, non dal lotto.</p>

<h2>Che cosa dice la norma</h2>

<p>Il campionamento per attributi ha due norme ISO. La ISO 2859-1, la cui terza edizione è del 2026, indicizza i piani per livello di qualità accettabile (AQL) ed è pensata per una serie continua di lotti dallo stesso fornitore: il committente è protetto dalle regole che, quando la qualità peggiora da un lotto all'altro, fanno passare a un controllo più severo. Una lista di contatti consegnata una volta sola non ha un lotto successivo a cui applicarle.</p>

<p>Per i lotti isolati c'è la ISO 2859-2, nell'edizione del 2020, che indicizza i piani per qualità limite (LQ): la quota di difettosi che il committente vuole avere poca probabilità di accettare. Per i suoi piani quella probabilità, il rischio del committente, sta di norma sotto il 10%. È la domanda dell'esempio posta dal lato giusto: non quanti errori il fornitore può avere in media, ma quale lotto il committente non vuole accettare. Con un rischio del 10% invece del 5%, la soglia del 2% si dimostra con 114 contatti senza errori invece di 149.</p>

<h2>Le obiezioni</h2>

<p>La prima: il campione l'ha scelto il contractor, fra i contatti più rappresentativi. Il calcolo vale soltanto per un campione estratto a caso; un campione scelto, da chiunque lo scelga, dice qualcosa sui contatti scelti e niente sulla lista. L'estrazione la fa il committente, dopo la consegna, su tutta la lista, e registra come l'ha fatta – il generatore e il seme – perché chiunque possa rifarla.</p>

<p>La seconda: gli errori trovati si correggono. Correggerli sistema quei contatti, non la stima sul resto. Se fra 149 contatti se ne trovano 2 sbagliati, la stima per la lista è l'1,3%, cioè 32 contatti: corretti i 2 trovati, ne restano circa 30. E il limite superiore sale al 4,2%, oltre la soglia. La lista non è dimostrata, e si rilavora il processo che l'ha prodotta – l'interprete, la zona, il criterio – non i due contatti.</p>

<p>La terza: gli errori non sono distribuiti a caso, si concentrano. Spesso è vero, e il limite riguarda la lista intera, non le sue parti. Se 600 contatti stanno in una zona di sand wave, dove i massi si confondono con le creste, e lì è sbagliato il 6% contro lo 0,5% nel resto, sulla lista intera gli errori sono l'1,9%: sotto la soglia. Un campione casuale di 149 contatti ne prende in media 37 da quella zona, e circa una volta su dieci non vi trova nessun errore. Se in quella zona ci sono fondazioni, la zona è un lotto a sé, con il proprio campione.</p>

<p>La quarta: il controllo ha verificato la lista. Un campione estratto dalla lista trova i contatti sbagliati che ci sono, non i massi che mancano. Per le omissioni il campione si estrae dall'area: celle scelte a caso, reinterpretate da capo da un interprete indipendente, e confrontate con la lista. L'aritmetica è la stessa, cambia ciò che si conta.</p>

<p>La quinta: 149 contatti sono troppi. Se il ricontrollo di un contatto richiede tre minuti, 149 contatti sono meno di otto ore di lavoro, contro una campagna di rimozione dei massi dimensionata su quella lista. E il numero non cresce con il lotto: per una lista di 12.000 contatti ne servirebbero 148.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Che cosa è un errore, scritto prima.</strong><span class="t"> Classe diversa da quella di un interprete indipendente, altezza che differisce di oltre una soglia, posizione fuori di oltre una distanza data: criteri misurabili, non un giudizio espresso a campione finito.</span></span></li>
  <li><span class="k">02</span><span><strong>La quota da dimostrare e il rischio accettato.</strong><span class="t"> Il 2% al 95% dell'esempio, oppure la qualità limite e il rischio del committente nei termini della ISO 2859-2. La dimensione del campione si ricava da lì: 149 contatti senza errori, non il 5% della lista.</span></span></li>
  <li><span class="k">03</span><span><strong>L'estrazione casuale fatta dal committente.</strong><span class="t"> Dopo la consegna, su tutto il lotto, con il generatore e il seme registrati perché l'estrazione si possa rifare.</span></span></li>
  <li><span class="k">04</span><span><strong>Un lotto per ogni uso.</strong><span class="t"> Le zone in cui il dato decide qualcosa di diverso – le posizioni delle fondazioni, il tracciato di un cavo – si campionano a parte.</span></span></li>
  <li><span class="k">05</span><span><strong>Due campioni, non uno.</strong><span class="t"> Uno dalla lista, per i contatti sbagliati; uno dall'area, per i massi che mancano.</span></span></li>
  <li><span class="k">06</span><span><strong>La regola di rifiuto, decisa prima.</strong><span class="t"> Se il limite supera la soglia si rilavora il lotto e si ricampiona da capo. Correggere gli elementi trovati nel campione non basta.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un controllo a campione senza errori sembra una prova di qualità, ma dice soltanto quali quote di errore ha escluso. Con 30 contatti ha escluso poco: resta possibile fino al 9,5%. La dimensione del campione si ricava da quanto il committente vuole dimostrare, non da una percentuale del lotto, e l'estrazione la fa chi deve fidarsi del risultato. Scritto così nella specifica, lo stesso controllo costa una giornata e dice se la lista si può usare.</p>

<h3>Riferimenti</h3>

<ul>
  <li>ISO 2859-1:2026, <em>Sampling procedures for inspection by attributes – Part 1: Sampling schemes indexed by acceptance quality limit (AQL) for lot-by-lot inspection</em>: piani indicizzati per AQL, serie continue di lotti, regole di passaggio.</li>
  <li>ISO 2859-2:2020, <em>Sampling procedures for inspection by attributes – Part 2: Sampling plans indexed by limiting quality (LQ) for isolated lot inspection</em>: lotti isolati, qualità limite, rischio del committente.</li>
  <li>J. A. Hanley, A. Lippman-Hand, «If nothing goes wrong, is everything all right? Interpreting zero numerators», <em>JAMA</em>, 249(13), 1983, pp. 1743–1745: la regola del tre.</li>
  <li>C. J. Clopper, E. S. Pearson, «The use of confidence or fiducial limits illustrated in the case of the binomial», <em>Biometrika</em>, 26(4), 1934, pp. 404–413: limite superiore con errori trovati nel campione.</li>
</ul>

<div class="callout">
  <p>CLEGAR verifica per i committenti i deliverable dei contractor, dalla specifica del controllo alla sua esecuzione. Se state per ricevere una lista di contatti, o per scrivere come la verificherete, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">A list of 2,400 seabed contacts, delivered with the interpretation report of a survey for a wind farm. In the quality control section the contractor writes that 30 were verified, by rechecking their class and height, and no errors were found. The sentence is true, and it says less than it seems: that result is still compatible, at 95% confidence, with a list in which one contact in ten is wrong.</p>

<p>This article shows what a spot check proves and what it does not, why a sample expressed as a percentage of the lot does not guarantee a percentage of errors, which objections come up when this is pointed out, and what to write into the specification so that the client's check says something.</p>

<h2>What a sample with no errors proves</h2>

<p>If a share p of the contacts in a list is wrong, and n of them are checked at random, the probability of finding none wrong is (1 − p)<sup>n</sup>. A sample with no errors rules out, at 95% confidence, only the shares for which that probability falls below 5%. The highest share still compatible is the upper bound: 1 − 0.05<sup>1/n</sup>.</p>

<p>The bound is roughly 3/n. This is the “rule of three”, described by Hanley and Lippman-Hand in 1983 to interpret clinical studies in which the event of concern had never occurred. With 30 contacts the bound is 9.5%: the check found no errors, but it did not rule out that the list holds 228 of them.</p>

<p>The calculation treats the lot as if it were infinite, and for a finite lot it is conservative. If exactly 48 of 2,400 contacts were wrong, a sample of 149 would find none with a probability of 4.5%, not 4.9%: 144 would be enough to show the same threshold. The margin is small as long as the sample is small compared with the lot.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>A geophysical survey of a wind farm site, with side scan sonar and multibeam. The deliverable is a list of 2,400 contacts interpreted as boulders, each with position, height and class. The list is used to choose the foundation positions and to size the boulder clearance campaign. The client decides it can accept up to 2% wrong contacts, that is 48. A contact is wrong if an independent interpreter, working on the same data, assigns it a different class, or measures a height that differs by more than 0.3 m.</p>

<p>The table shows, for samples of different sizes all with no errors, the share of wrong contacts still compatible with the result, and how many contacts that is on the list of 2,400.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Contacts checked, no errors found</th><th class="num">95% upper bound (%)</th><th class="num">Wrong contacts still possible out of 2,400</th></tr>
</thead>
<tbody>
<tr><td class="num">30</td><td class="num">9.5</td><td class="num">228</td></tr>
<tr><td class="num">60</td><td class="num">4.9</td><td class="num">117</td></tr>
<tr><td class="num">120</td><td class="num">2.5</td><td class="num">59</td></tr>
<tr><td class="num">149</td><td class="num">2.0</td><td class="num">48</td></tr>
<tr><td class="num">300</td><td class="num">1.0</td><td class="num">24</td></tr>
</tbody>
</table>
</div>

<p>The first sample that brings the bound below 2% is 149 contacts, five times those in the report. And that is the minimum: finding a single wrong one is enough for the threshold to be no longer shown. Allowing one error in the sample takes 236; allowing two takes 313.</p>

<div class="pull"><strong>9.5%</strong><span>of wrong contacts still compatible, at 95%, with 30 contacts checked without finding an error</span></div>

<h2>5% is not a sampling plan</h2>

<p>In specifications the spot check is often written as a percentage: the client verifies 5% of the items delivered. But the bound depends on how many items are checked, and hardly at all on how many there are in the lot. On a list of 600 contacts 5% is 30, and the bound stays at 9.5%. On 2,400 it is 120, and the bound falls to 2.5%. On 12,000 it is 600, and it falls to 0.5%.</p>

<p>Multiplying each bound by its own lot, the three cases give almost the same number: 57, 59 and 60 wrong contacts still possible. A 5% sample with no errors limits the number of errors in the lot – roughly 3 divided by 0.05 – not their share. If the use of the data calls for a share, the sample size is derived from the share, not from the lot.</p>

<h2>What the standards say</h2>

<p>Sampling by attributes has two ISO standards. ISO 2859-1, whose third edition dates from 2026, indexes its plans by acceptance quality limit (AQL) and is designed for a continuing series of lots from the same supplier: the client is protected by the rules that switch to tighter inspection when quality worsens from one lot to the next. A list of contacts delivered once has no next lot to apply them to.</p>

<p>For isolated lots there is ISO 2859-2, in its 2020 edition, which indexes its plans by limiting quality (LQ): the share of defectives the client wants a low probability of accepting. For its plans that probability, the consumer's risk, is usually below 10%. It is the question of the example asked from the right side: not how many errors the supplier may have on average, but which lot the client does not want to accept. With a 10% risk instead of 5%, the 2% threshold is shown by 114 contacts with no errors instead of 149.</p>

<h2>The objections</h2>

<p>The first: the contractor chose the sample, among the most representative contacts. The calculation holds only for a sample drawn at random; a chosen sample, whoever chooses it, says something about the contacts chosen and nothing about the list. The client makes the draw, after delivery, over the whole list, and records how it was made – the generator and the seed – so that anyone can repeat it.</p>

<p>The second: errors found are corrected. Correcting them fixes those contacts, not the estimate for the rest. If 2 wrong contacts are found among 149, the estimate for the list is 1.3%, that is 32 contacts: with the 2 found corrected, about 30 remain. And the upper bound rises to 4.2%, above the threshold. The list is not shown to be acceptable, and what gets reworked is the process that produced it – the interpreter, the area, the criterion – not the two contacts.</p>

<p>The third: errors are not spread at random, they cluster. Often true, and the bound concerns the whole list, not its parts. If 600 contacts lie in an area of sand waves, where boulders are confused with crests, and 6% of them are wrong there against 0.5% elsewhere, errors over the whole list are 1.9%: below the threshold. A random sample of 149 contacts takes on average 37 from that area, and about one time in ten finds no error there. If there are foundations in that area, the area is a lot of its own, with its own sample.</p>

<p>The fourth: the check verified the list. A sample drawn from the list finds the wrong contacts that are in it, not the boulders that are missing. For omissions the sample is drawn from the area: cells chosen at random, reinterpreted from scratch by an independent interpreter, and compared with the list. The arithmetic is the same; what is counted changes.</p>

<p>The fifth: 149 contacts are too many. If rechecking a contact takes three minutes, 149 contacts are less than eight hours of work, against a boulder clearance campaign sized on that list. And the number does not grow with the lot: a list of 12,000 contacts would need 148.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>What counts as an error, written in advance.</strong><span class="t"> A class different from that of an independent interpreter, a height that differs by more than a threshold, a position off by more than a given distance: measurable criteria, not a judgement made once the sample is finished.</span></span></li>
  <li><span class="k">02</span><span><strong>The share to be shown and the accepted risk.</strong><span class="t"> The 2% at 95% of the example, or the limiting quality and consumer's risk in the terms of ISO 2859-2. The sample size is derived from there: 149 contacts with no errors, not 5% of the list.</span></span></li>
  <li><span class="k">03</span><span><strong>A random draw made by the client.</strong><span class="t"> After delivery, over the whole lot, with the generator and the seed recorded so that the draw can be repeated.</span></span></li>
  <li><span class="k">04</span><span><strong>One lot for each use.</strong><span class="t"> Areas where the data decides something different – the foundation positions, a cable route – are sampled separately.</span></span></li>
  <li><span class="k">05</span><span><strong>Two samples, not one.</strong><span class="t"> One from the list, for wrong contacts; one from the area, for missing boulders.</span></span></li>
  <li><span class="k">06</span><span><strong>The rejection rule, decided in advance.</strong><span class="t"> If the bound exceeds the threshold the lot is reworked and sampled again from scratch. Correcting the items found in the sample is not enough.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A spot check with no errors looks like proof of quality, but it says only which error shares it has ruled out. With 30 contacts it has ruled out little: up to 9.5% remains possible. The sample size is derived from what the client wants to show, not from a percentage of the lot, and the draw is made by whoever has to rely on the result. Written that way into the specification, the same check costs a day and says whether the list can be used.</p>

<h3>References</h3>

<ul>
  <li>ISO 2859-1:2026, <em>Sampling procedures for inspection by attributes – Part 1: Sampling schemes indexed by acceptance quality limit (AQL) for lot-by-lot inspection</em>: plans indexed by AQL, continuing series of lots, switching rules.</li>
  <li>ISO 2859-2:2020, <em>Sampling procedures for inspection by attributes – Part 2: Sampling plans indexed by limiting quality (LQ) for isolated lot inspection</em>: isolated lots, limiting quality, consumer's risk.</li>
  <li>J. A. Hanley, A. Lippman-Hand, “If nothing goes wrong, is everything all right? Interpreting zero numerators”, <em>JAMA</em>, 249(13), 1983, pp. 1743–1745: the rule of three.</li>
  <li>C. J. Clopper, E. S. Pearson, “The use of confidence or fiducial limits illustrated in the case of the binomial”, <em>Biometrika</em>, 26(4), 1934, pp. 404–413: upper bound when errors are found in the sample.</li>
</ul>

<div class="callout">
  <p>CLEGAR verifies contractor deliverables for clients, from the specification of the check to carrying it out. If you are about to receive a list of contacts, or to write how you will verify it, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'deriva-zero-cpt',
        'topic': 'owners',
        'date': '2026-11-20',
        'slug': {'it': 'deriva-dello-zero-di-un-cpt',
                 'en': 'cpt-zero-drift'},
        'title': {
            'it': 'La deriva dello zero di un CPT: che cosa si legge dopo ogni prova, finché il pontone è sul punto',
            'en': 'Zero drift in a CPT: what to read after every test, while the pontoon is still on location',
        },
        'meta_title': {
            'it': 'La deriva dello zero di un CPT | Insights',
            'en': 'Zero drift in a CPT | Insights',
        },
        'desc': {
            'it': ('Perché uno spostamento dello zero di 60 kPa è trascurabile nella sabbia densa e '
                   'dimezza l’affidabilità della resistenza al taglio nell’argilla tenera, che cosa può '
                   'decidere a bordo chi assiste alla campagna e quale soglia scrivere nella specifica.'),
            'en': ('Why a 60 kPa zero shift is negligible in dense sand but halves the reliability of the '
                   'shear strength in soft clay, what the person witnessing the campaign can decide on '
                   'board, and which threshold to write into the specification.'),
        },
        'abstract': {
            'it': ('Le letture di riferimento di un CPT, prima e dopo la prova, differiscono di 60 kPa. '
                   'Nella sabbia densa è lo 0,6% del dato. Nell’argilla tenera, a 2 m sotto il fondale, '
                   'vuol dire una resistenza al taglio sovrastimata del 50%, da una prova che l’edizione '
                   '2012 della ISO 22476-1 metteva in seconda classe.'),
            'en': ('The reference readings of a CPT, before and after the test, differ by 60 kPa. In '
                   'dense sand that is 0.6% of the data. In soft clay, 2 m below the seabed, it means a '
                   'shear strength overestimated by 50%, from a test that the 2012 edition of ISO 22476-1 '
                   'placed in the second class.'),
        },
        'body': {
            'it': """
<p class="lede">Il log di un CPT spinto fino a 10 m sotto il fondale riporta in testa la lettura di riferimento della resistenza di punta presa prima della prova, e in coda quella presa dopo. Differiscono di 60 kPa. In una sabbia densa sarebbero lo 0,6% del valore misurato. Nell'argilla tenera dei primi metri vogliono dire una resistenza al taglio non drenata sovrastimata della metà – e la prova, per l'edizione 2012 della ISO 22476-1, rientrava comunque nella seconda classe.</p>

<p>Questo articolo mostra perché lo stesso numero pesa così diversamente nei due terreni, che cosa può decidere con quelle due letture chi assiste alla campagna per il committente, finché il pontone è ancora sul punto, e che cosa scrivere nella specifica.</p>

<h2>Due letture per ogni prova</h2>

<p>Il cono di un CPT misura forze con celle di carico, e l'uscita di una cella a carico nullo non è stabile: si sposta con la temperatura, con un sovraccarico, con il terreno che entra nel filtro. Per questo la ISO 22476-1 prevede una lettura di riferimento – l'uscita stabile del sensore subito prima che il cono entri nel terreno e subito dopo che ne è uscito – e chiama deriva dello zero la differenza, in valore assoluto, fra le due. Il profilo si calcola a partire dalla prima lettura; la seconda dice di quanto, durante la prova, quel punto di partenza si è spostato.</p>

<p>Le due letture dicono quanto, non quando. Lo spostamento può essere avvenuto nei primi minuti, mentre il cono si porta alla temperatura dell'acqua, oppure negli ultimi metri, per un sovraccarico. Nel primo caso l'errore pesa su tutto il profilo, nel secondo soltanto sul tratto finale.</p>

<h2>Lo stesso spostamento in due terreni</h2>

<p>In una sabbia densa la resistenza di punta si misura in MPa: su 10 MPa, 60 kPa sono lo 0,6%. Nell'argilla tenera la grandezza che serve è un'altra. Dalla resistenza di punta corretta per la pressione interstiziale si sottrae la tensione verticale totale del terreno sovrastante, e si ottiene la resistenza netta; dividendo per un fattore di cono N<sub>kt</sub>, ricavato empiricamente, si ottiene la resistenza al taglio non drenata s<sub>u</sub>. Secondo Robertson e Cabal N<sub>kt</sub> sta tipicamente fra 10 e 18.</p>

<p>Uno spostamento dello zero della resistenza di punta passa per intero nella resistenza netta, perché le due correzioni non lo toccano. E nei primi metri di un'argilla normalmente consolidata la resistenza netta è di un centinaio di kPa: lo spostamento si misura contro quella, non contro i MPa della sabbia.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Approdo di un cavo: prove CPTU da un pontone in 8 m d'acqua, ciascuna spinta fino a 10 m sotto il fondale. I primi 10 m sono argilla tenera normalmente consolidata, con peso di volume di 16 kN/m³ e una resistenza al taglio non drenata che cresce da 5 kPa al fondale di 1,5 kPa per metro. N<sub>kt</sub> vale 15. Il cono ha un fondo scala di 50 MPa, scelto perché più al largo il tracciato attraversa sabbie dense.</p>

<p>In una delle prove la lettura di riferimento finale della resistenza di punta è più alta di 60 kPa di quella iniziale. Lo spostamento è avvenuto nei primi minuti: la lettura iniziale era stata presa prima che il cono raggiungesse la temperatura dell'acqua. Tutto il profilo risulta quindi più alto di 60 kPa.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Profondità sotto il fondale (m)</th><th class="num">Resistenza netta vera (kPa)</th><th class="num">s<sub>u</sub> vera (kPa)</th><th class="num">s<sub>u</sub> con lo zero spostato di 60 kPa (kPa)</th><th class="num">Sovrastima di s<sub>u</sub> (%)</th></tr>
</thead>
<tbody>
<tr><td class="num">2</td><td class="num">120</td><td class="num">8</td><td class="num">12</td><td class="num">50</td></tr>
<tr><td class="num">4</td><td class="num">165</td><td class="num">11</td><td class="num">15</td><td class="num">36</td></tr>
<tr><td class="num">6</td><td class="num">210</td><td class="num">14</td><td class="num">18</td><td class="num">29</td></tr>
<tr><td class="num">8</td><td class="num">255</td><td class="num">17</td><td class="num">21</td><td class="num">24</td></tr>
<tr><td class="num">10</td><td class="num">300</td><td class="num">20</td><td class="num">24</td><td class="num">20</td></tr>
</tbody>
</table>
</div>

<p>L'errore su s<sub>u</sub> è lo stesso a ogni profondità: 60 / 15 = 4 kPa. Pesa di più dove s<sub>u</sub> è più piccola, cioè vicino al fondale: a 2 m è la metà del valore vero, a 10 m un quinto. E va nel verso meno prudente, perché l'argilla risulta più resistente di quanto sia.</p>

<div class="pull"><strong>50%</strong><span>di sovrastima della resistenza al taglio a 2 m sotto il fondale, da una prova che l'edizione 2012 della ISO 22476-1 metteva in seconda classe</span></div>

<h2>Che cosa dice la norma</h2>

<p>Nell'edizione 2012 della ISO 22476-1 le prove si assegnavano a quattro classi di applicazione. Per la resistenza di punta la classe 1 ammetteva 35 kPa o il 5% del valore misurato, il maggiore dei due; la classe 2 ammetteva 100 kPa o il 5%. Nella pratica la verifica si faceva sulla deriva dello zero. Con 60 kPa la prova dell'esempio rientrava nella classe 2, che la guida di buona pratica degli operatori neozelandesi indica come obiettivo ragionevole nella maggior parte delle situazioni, riservando la classe 1 ai terreni da tenero a molto tenero.</p>

<p>Il 5% supera 35 kPa soltanto oltre 700 kPa di resistenza di punta, e 100 kPa soltanto oltre 2 MPa. Nell'esempio la resistenza di punta corretta non supera i 460 kPa, che raggiunge a 10 m: conta soltanto la soglia fissa in kPa, uguale a ogni profondità, e il suo peso su s<sub>u</sub> dipende dal terreno. Anche la classe 1 lascia a 2 m un errore possibile di 35 / 15 = 2,3 kPa, il 29% di s<sub>u</sub>.</p>

<p>L'edizione 2022 ha sostituito le classi di applicazione con due grandezze: la classe del penetrometro, che viene dalla calibrazione in laboratorio, e la categoria della prova, che dipende anche dalla deriva dello zero e si conosce soltanto a prova finita. Le soglie dell'edizione vigente stanno nella sua tabella 3. Il meccanismo non cambia: una soglia in kPa pesa in proporzione inversa al valore che si misura. La norma copre le prove a terra e sottocosta, e per quelle offshore rimanda alla ISO 19901-8; l'esempio, in 8 m d'acqua, sta nel campo della prima.</p>

<h2>Che cosa si decide a bordo</h2>

<p>Le due letture si conoscono quando il cono esce dal terreno, con il pontone ancora sul punto. È il momento in cui una prova si ripete al costo di qualche ora: si controlla e si pulisce il cono, lo si lascia arrivare alla temperatura dell'acqua e si spinge di nuovo, a breve distanza dal primo foro. A pontone smobilitato la stessa prova richiede una nuova mobilitazione.</p>

<p>Il rappresentante del committente può prendere questa decisione in giornata a due condizioni: che la soglia sia scritta prima, in kPa, e che il log con le due letture gli arrivi a fine spinta, non nel Factual Report. Senza la prima condizione la decisione diventa una trattativa; senza la seconda arriva quando la ripetizione costa una campagna.</p>

<h2>Le obiezioni</h2>

<p>La prima: la prova è in classe. Lo è, e la classe dice quanto è grande l'errore ammesso, non se è accettabile per l'uso che se ne farà. Una soglia in kPa fissi vale lo stesso nella sabbia e nell'argilla; nell'esempio la classe 2 è compatibile con il 50% di sovrastima di s<sub>u</sub> a 2 m.</p>

<p>La seconda: la deriva si corregge in processing, per esempio distribuendola linearmente lungo la prova. Ma niente dice che lo spostamento sia cresciuto in modo lineare, e le due letture non dicono quando è avvenuto. Nell'esempio è avvenuto all'inizio: la correzione lineare toglierebbe a 2 m soltanto 12 dei 60 kPa, e s<sub>u</sub> resterebbe sovrastimata di 3,2 kPa, il 40%. Corretta così, la prova sembra migliore di quanto sia.</p>

<p>La terza: il cono è accurato allo 0,1% del fondo scala. È un ordine di grandezza corrente per i coni moderni, secondo Robertson e Cabal. Ma lo 0,1% di 50 MPa sono 50 kPa, cioè 3,3 kPa su s<sub>u</sub> a ogni profondità. E un'accuratezza misurata in laboratorio non comprende ciò che succede in campo fra la prima e la seconda lettura.</p>

<p>La quarta: N<sub>kt</sub> si tara sulle prove di laboratorio. La taratura corregge un rapporto, non uno spostamento costante. Con un campione a 6 m, s<sub>u</sub> di 14 kPa e una resistenza netta letta di 270 kPa, la taratura dà N<sub>kt</sub> = 19,3. Con quel valore s<sub>u</sub> torna giusta a 6 m, ma a 2 m resta sovrastimata del 17% e a 10 m diventa sottostimata del 7%. L'errore non sparisce: cambia il gradiente di s<sub>u</sub> con la profondità, che è proprio ciò che il progetto usa.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Le due letture, non soltanto la differenza.</strong><span class="t"> Prima e dopo ogni prova, con il segno, l'ora e il punto in cui sono state prese – al fondale o in superficie. La norma definisce la deriva come valore assoluto, e il valore assoluto non dice in che verso il profilo è sbagliato.</span></span></li>
  <li><span class="k">02</span><span><strong>Una soglia ricavata dall'uso del dato.</strong><span class="t"> Se a 2 m il progetto tollera un errore del 25% su s<sub>u</sub>, cioè 2 kPa, con N<sub>kt</sub> 15 la deriva ammessa sulla resistenza di punta è 30 kPa. È più severa della classe 1 dell'edizione 2012, e lo è perché l'uso lo richiede.</span></span></li>
  <li><span class="k">03</span><span><strong>Il tempo di stabilizzazione prima della lettura iniziale.</strong><span class="t"> La lettura si prende dopo che il cono ha raggiunto la temperatura dell'acqua; se il cono misura la temperatura, la si registra insieme alla lettura.</span></span></li>
  <li><span class="k">04</span><span><strong>Un cono con il fondo scala adatto ai terreni attesi.</strong><span class="t"> Se lo stesso tracciato attraversa argille tenere e sabbie dense, un cono di portata ridotta per le prime invece di un cono da 50 MPa per tutto, e una calibrazione sull'intervallo di valori che si misura davvero.</span></span></li>
  <li><span class="k">05</span><span><strong>La regola di ripetizione, decisa prima.</strong><span class="t"> Oltre la soglia la prova si ripete finché il pontone è sul punto, e il rappresentante del committente la può chiedere senza aspettare il rapporto.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Una soglia scritta in kPa sembra un requisito di precisione, ma il suo peso dipende dal terreno: nella sabbia densa 60 kPa sono lo 0,6% del dato, nell'argilla tenera la metà della resistenza al taglio vicino al fondale. Le due letture che ogni CPT produce dicono di quanto si è spostato lo zero mentre il pontone è ancora sul punto. Leggerle lì costa qualche minuto per prova. Leggerle nel Factual Report, nell'esempio, lascia nel progetto un'argilla più resistente di quanto sia.</p>

<h3>Riferimenti</h3>

<ul>
  <li>ISO 22476-1:2022, <em>Geotechnical investigation and testing – Field testing – Part 1: Electrical cone and piezocone penetration test</em>: lettura di riferimento e deriva dello zero, classe del penetrometro e categoria della prova, campo di applicazione a terra e sottocosta.</li>
  <li>M. Holtrigter, A. Thorp, «CETANZ best practice for CPT testing in NZ», New Zealand Geotechnical Society: le classi di applicazione dell'edizione 2012 e la classe 2 come obiettivo corrente.</li>
  <li>G. Scholey, «Technical note on calibration for cone penetration testing in soft soils», <em>Proceedings of the 7th International Conference on Geotechnical and Geophysical Site Characterization</em>, Barcellona, 2024: cause della deriva dello zero e limiti della correzione lineare.</li>
  <li>P. K. Robertson, K. Cabal, <em>Guide to Cone Penetration Testing</em>, 7ª ed., Gregg Drilling, 2022: letture a carico nullo e temperatura, accuratezza dei coni, intervallo di N<sub>kt</sub>.</li>
</ul>

<div class="callout">
  <p>CLEGAR assiste i committenti durante le campagne in mare, dalla specifica alla verifica a bordo. Se state preparando una campagna geotecnica sottocosta, o leggendo i log di una in corso, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The log of a CPT pushed to 10 m below the seabed shows at the top the reference reading of the cone resistance taken before the test, and at the bottom the one taken after it. They differ by 60 kPa. In dense sand that would be 0.6% of the measured value. In the soft clay of the first few metres it means an undrained shear strength overestimated by half – and the test, under the 2012 edition of ISO 22476-1, still fell within the second class.</p>

<p>This article shows why the same number weighs so differently in the two soils, what the person witnessing the campaign for the client can decide with those two readings while the pontoon is still on location, and what to write into the specification.</p>

<h2>Two readings for every test</h2>

<p>The cone of a CPT measures forces with load cells, and the output of a load cell at zero load is not stable: it shifts with temperature, with an overload, with soil getting into the filter. That is why ISO 22476-1 provides for a reference reading – the stable output of the sensor just before the cone enters the ground and just after it leaves it – and calls zero drift the absolute difference between the two. The profile is computed from the first reading; the second says by how much that starting point moved during the test.</p>

<p>The two readings say how much, not when. The shift may have happened in the first minutes, while the cone settles to the water temperature, or in the last few metres, because of an overload. In the first case the error affects the whole profile, in the second only the final stretch.</p>

<h2>The same shift in two soils</h2>

<p>In dense sand cone resistance is measured in MPa: out of 10 MPa, 60 kPa is 0.6%. In soft clay the quantity that matters is a different one. From the cone resistance corrected for pore pressure the total vertical stress of the overlying soil is subtracted, giving the net cone resistance; dividing by an empirically derived cone factor N<sub>kt</sub> gives the undrained shear strength s<sub>u</sub>. According to Robertson and Cabal, N<sub>kt</sub> typically lies between 10 and 18.</p>

<p>A zero shift in the cone resistance passes in full into the net cone resistance, because neither correction touches it. And in the first few metres of a normally consolidated clay the net cone resistance is around a hundred kPa: the shift is measured against that, not against the MPa of the sand.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>A cable landfall: CPTU tests from a pontoon in 8 m of water, each pushed to 10 m below the seabed. The first 10 m are soft normally consolidated clay, with a unit weight of 16 kN/m³ and an undrained shear strength that grows from 5 kPa at the seabed by 1.5 kPa per metre. N<sub>kt</sub> is 15. The cone has a full scale of 50 MPa, chosen because further offshore the route crosses dense sands.</p>

<p>In one of the tests the final reference reading of the cone resistance is 60 kPa higher than the initial one. The shift happened in the first minutes: the initial reading had been taken before the cone reached the water temperature. The whole profile is therefore 60 kPa too high.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Depth below seabed (m)</th><th class="num">True net cone resistance (kPa)</th><th class="num">True s<sub>u</sub> (kPa)</th><th class="num">s<sub>u</sub> with the zero shifted by 60 kPa (kPa)</th><th class="num">Overestimate of s<sub>u</sub> (%)</th></tr>
</thead>
<tbody>
<tr><td class="num">2</td><td class="num">120</td><td class="num">8</td><td class="num">12</td><td class="num">50</td></tr>
<tr><td class="num">4</td><td class="num">165</td><td class="num">11</td><td class="num">15</td><td class="num">36</td></tr>
<tr><td class="num">6</td><td class="num">210</td><td class="num">14</td><td class="num">18</td><td class="num">29</td></tr>
<tr><td class="num">8</td><td class="num">255</td><td class="num">17</td><td class="num">21</td><td class="num">24</td></tr>
<tr><td class="num">10</td><td class="num">300</td><td class="num">20</td><td class="num">24</td><td class="num">20</td></tr>
</tbody>
</table>
</div>

<p>The error in s<sub>u</sub> is the same at every depth: 60 / 15 = 4 kPa. It weighs most where s<sub>u</sub> is smallest, that is near the seabed: at 2 m it is half the true value, at 10 m a fifth. And it goes in the less conservative direction, because the clay comes out stronger than it is.</p>

<div class="pull"><strong>50%</strong><span>overestimate of the shear strength 2 m below the seabed, from a test that the 2012 edition of ISO 22476-1 placed in the second class</span></div>

<h2>What the standard says</h2>

<p>In the 2012 edition of ISO 22476-1 tests were assigned to four application classes. For cone resistance, class 1 allowed 35 kPa or 5% of the measured value, whichever is larger; class 2 allowed 100 kPa or 5%. In practice the check was made on the zero drift. At 60 kPa the test in the example fell within class 2, which the best practice guideline of the New Zealand CPT contractors describes as a reasonable target in most situations, keeping class 1 for soft to very soft soils.</p>

<p>The 5% exceeds 35 kPa only above 700 kPa of cone resistance, and 100 kPa only above 2 MPa. In the example the corrected cone resistance does not exceed 460 kPa, reached at 10 m: only the fixed threshold in kPa counts, the same at every depth, and its weight on s<sub>u</sub> depends on the soil. Even class 1 leaves at 2 m a possible error of 35 / 15 = 2.3 kPa, 29% of s<sub>u</sub>.</p>

<p>The 2022 edition replaced the application classes with two quantities: the cone penetrometer class, which comes from laboratory calibration, and the test category, which also depends on the zero drift and is known only once the test is over. The thresholds of the current edition are in its Table 3. The mechanism does not change: a threshold in kPa weighs in inverse proportion to the value being measured. The standard covers onshore and nearshore tests, and for offshore ones refers to ISO 19901-8; the example, in 8 m of water, falls within the scope of the former.</p>

<h2>What is decided on board</h2>

<p>The two readings are known when the cone leaves the ground, with the pontoon still on location. That is the moment when a test can be repeated at the cost of a few hours: the cone is checked and cleaned, left to reach the water temperature, and pushed again a short distance from the first hole. Once the pontoon has demobilised, the same test requires a new mobilisation.</p>

<p>The client representative can take this decision within the day on two conditions: that the threshold is written in advance, in kPa, and that the log with the two readings reaches them at the end of the push, not in the Factual Report. Without the first condition the decision becomes a negotiation; without the second it comes when a repeat costs a campaign.</p>

<h2>The objections</h2>

<p>The first: the test is within class. It is, and the class says how large the allowed error is, not whether it is acceptable for the use the data will be put to. A threshold in fixed kPa is the same in sand and in clay; in the example class 2 is compatible with a 50% overestimate of s<sub>u</sub> at 2 m.</p>

<p>The second: the drift can be corrected in processing, for instance by spreading it linearly along the test. But nothing says the shift grew linearly, and the two readings do not say when it happened. In the example it happened at the start: a linear correction would remove at 2 m only 12 of the 60 kPa, and s<sub>u</sub> would remain overestimated by 3.2 kPa, 40%. Corrected that way, the test looks better than it is.</p>

<p>The third: the cone is accurate to 0.1% of full scale. That is a common order of magnitude for modern cones, according to Robertson and Cabal. But 0.1% of 50 MPa is 50 kPa, that is 3.3 kPa on s<sub>u</sub> at every depth. And an accuracy measured in the laboratory does not include what happens in the field between the first reading and the second.</p>

<p>The fourth: N<sub>kt</sub> is calibrated against laboratory tests. Calibration corrects a ratio, not a constant shift. With a sample at 6 m, an s<sub>u</sub> of 14 kPa and a net cone resistance read as 270 kPa, calibration gives N<sub>kt</sub> = 19.3. With that value s<sub>u</sub> is right again at 6 m, but at 2 m it remains overestimated by 17% and at 10 m it becomes underestimated by 7%. The error does not disappear: it changes the gradient of s<sub>u</sub> with depth, which is exactly what the design uses.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Both readings, not just the difference.</strong><span class="t"> Before and after every test, with their sign, the time and the point where they were taken – at the seabed or at the surface. The standard defines the drift as an absolute value, and an absolute value does not say in which direction the profile is wrong.</span></span></li>
  <li><span class="k">02</span><span><strong>A threshold derived from the use of the data.</strong><span class="t"> If at 2 m the design tolerates a 25% error on s<sub>u</sub>, that is 2 kPa, with N<sub>kt</sub> of 15 the allowed drift on cone resistance is 30 kPa. It is stricter than class 1 of the 2012 edition, and it is so because the use requires it.</span></span></li>
  <li><span class="k">03</span><span><strong>The stabilisation time before the initial reading.</strong><span class="t"> The reading is taken once the cone has reached the water temperature; if the cone measures temperature, it is recorded together with the reading.</span></span></li>
  <li><span class="k">04</span><span><strong>A cone with a full scale suited to the expected soils.</strong><span class="t"> If the same route crosses soft clays and dense sands, a lower-capacity cone for the former instead of a 50 MPa cone for everything, and a calibration over the range of values actually measured.</span></span></li>
  <li><span class="k">05</span><span><strong>The repeat rule, decided in advance.</strong><span class="t"> Beyond the threshold the test is repeated while the pontoon is on location, and the client representative can call for it without waiting for the report.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A threshold written in kPa looks like a precision requirement, but its weight depends on the soil: in dense sand 60 kPa is 0.6% of the data, in soft clay half the shear strength near the seabed. The two readings that every CPT produces say how far the zero moved while the pontoon is still on location. Reading them there costs a few minutes per test. Reading them in the Factual Report, in the example, leaves in the design a clay stronger than it is.</p>

<h3>References</h3>

<ul>
  <li>ISO 22476-1:2022, <em>Geotechnical investigation and testing – Field testing – Part 1: Electrical cone and piezocone penetration test</em>: reference reading and zero drift, cone penetrometer class and test category, scope onshore and nearshore.</li>
  <li>M. Holtrigter, A. Thorp, “CETANZ best practice for CPT testing in NZ”, New Zealand Geotechnical Society: the application classes of the 2012 edition and class 2 as the usual target.</li>
  <li>G. Scholey, “Technical note on calibration for cone penetration testing in soft soils”, <em>Proceedings of the 7th International Conference on Geotechnical and Geophysical Site Characterization</em>, Barcelona, 2024: causes of zero drift and the limits of linear correction.</li>
  <li>P. K. Robertson, K. Cabal, <em>Guide to Cone Penetration Testing</em>, 7th ed., Gregg Drilling, 2022: zero load readings and temperature, cone accuracy, range of N<sub>kt</sub>.</li>
</ul>

<div class="callout">
  <p>CLEGAR supports clients during campaigns at sea, from the specification to verification on board. If you are preparing a nearshore geotechnical campaign, or reading the logs of one under way, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'coda-processing',
        'topic': 'excellence',
        'date': '2026-11-18',
        'slug': {'it': 'la-coda-fra-acquisizione-e-processing',
                 'en': 'the-queue-between-acquisition-and-processing'},
        'title': {
            'it': 'La coda fra acquisizione e processing: quanti giorni passano prima che qualcuno guardi il dato',
            'en': 'The queue between acquisition and processing: how many days pass before anyone looks at the data',
        },
        'meta_title': {
            'it': 'La coda fra acquisizione e processing | Insights',
            'en': 'The queue between acquisition and processing | Insights',
        },
        'desc': {
            'it': ('Perché un processing più lento dell’acquisizione non sposta soltanto la consegna, '
                   'ma allunga ogni giorno l’attesa prima che un difetto venga visto, e quale '
                   'indicatore chiedere nel daily report per misurarla.'),
            'en': ('Why processing slower than acquisition does not just move the delivery date, but '
                   'lengthens every day the wait before a defect is seen, and which indicator to ask '
                   'for in the daily report to measure it.'),
        },
        'abstract': {
            'it': ('Acquisizione a 120 km al giorno, processing a 80: entrambi in linea con il '
                   'programma. Fra le due fasi si forma una coda, e al giorno 8 la linea appena '
                   'acquisita aspetta cinque giorni prima che qualcuno la apra. Un difetto che solo il '
                   'processing vede ha intanto 600 km di dati.'),
            'en': ('Acquisition at 120 km a day, processing at 80: both on schedule. A queue builds '
                   'up between the two, and on day 8 the line just acquired waits five days before '
                   'anyone opens it. A defect only processing can see has meanwhile 600 km of data.'),
        },
        'body': {
            'it': """
<p class="lede">Il daily report della nave dice 120 km acquisiti, in linea con il programma. Il report del processing dice 80 km elaborati, in linea con il suo programma. Hanno ragione entrambi. Eppure al giorno 8 la linea appena acquisita aspetterà cinque giorni prima che qualcuno la apra, e un difetto che soltanto il processing può vedere avrà intanto accumulato 600 km di dati.</p>

<p>Nessuna delle due fasi è in ritardo. Il ritardo sta fra le due, in una coda che nessun indicatore misura. Questo articolo mostra come cresce quella coda, che cosa costa – non la data di consegna, che è nel programma, ma il tempo che passa prima che un difetto venga visto – e che cosa chiedere nella specifica.</p>

<h2>Due programmi in regola</h2>

<p>In un rilievo geofisico la produzione si misura a bordo, in chilometri di linea al giorno. Il processing – correzioni, mosaici, interpretazione, verifica del criterio di riconoscimento – lavora sulle stesse linee con un proprio ritmo e un proprio programma. Il contractor lo pianifica sapendo che finirà dopo la smobilitazione, e fissa di conseguenza la consegna dei dati elaborati. Fin qui non c'è niente di scorretto.</p>

<p>Che il ritmo di una catena di lavoro lo fissi la fase più lenta è il punto di partenza della teoria dei vincoli di Goldratt. Qui interessa una conseguenza che si guarda meno: davanti alla fase più lenta si forma una coda. Se il processing è più lento dell'acquisizione, la differenza non sposta soltanto la fine dei lavori; si accumula ogni giorno fra le due fasi. E la linea appena acquisita non viene elaborata quando arriva: aspetta che si smaltisca tutto ciò che ha davanti.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Rilievo del tracciato di un cavo con side scan sonar, multibeam e sub-bottom profiler: 1.800 km di linee, acquisiti a 120 km al giorno in 15 giorni. Il processing lavora sulle linee del giorno prima, in ordine di arrivo, e ne elabora 80 km al giorno. Per semplicità l'esempio non ha giornate di meteo né guasti: le due fasi procedono al ritmo previsto.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Giorno</th><th class="num">Km acquisiti</th><th class="num">Km elaborati</th><th class="num">Km in coda</th><th class="num">Attesa della linea appena acquisita (giorni)</th></tr>
</thead>
<tbody>
<tr><td class="num">1</td><td class="num">120</td><td class="num">0</td><td class="num">120</td><td class="num">1,5</td></tr>
<tr><td class="num">3</td><td class="num">360</td><td class="num">160</td><td class="num">200</td><td class="num">2,5</td></tr>
<tr><td class="num">5</td><td class="num">600</td><td class="num">320</td><td class="num">280</td><td class="num">3,5</td></tr>
<tr><td class="num">8</td><td class="num">960</td><td class="num">560</td><td class="num">400</td><td class="num">5,0</td></tr>
<tr><td class="num">10</td><td class="num">1.200</td><td class="num">720</td><td class="num">480</td><td class="num">6,0</td></tr>
<tr><td class="num">12</td><td class="num">1.440</td><td class="num">880</td><td class="num">560</td><td class="num">7,0</td></tr>
<tr><td class="num">15</td><td class="num">1.800</td><td class="num">1.120</td><td class="num">680</td><td class="num">8,5</td></tr>
</tbody>
</table>
</div>

<p>L'attesa è la coda divisa per il ritmo del processing: la linea appena acquisita viene aperta quando sono stati elaborati tutti i chilometri che la precedono. Cresce di mezza giornata per ogni giorno di acquisizione, perché ogni giorno entrano in coda 40 km che il processing non smaltisce: 120 in entrata, 80 in uscita. L'ultima linea del rilievo aspetta otto giorni e mezzo.</p>

<p>Il processing completo finisce al giorno 23,5: 1.800 km a 80 al giorno, cominciati con un giorno di ritardo. È la data che il contractor ha messo in programma, e la rispetta.</p>

<h2>Che cosa costa la coda</h2>

<p>Al giorno 8 il towfish viene recuperato per una riparazione e rimesso in acqua. Da quel momento il side scan registra un rumore elettrico che a bordo non salta all'occhio: l'immagine c'è su tutta la portata. Ma oltre una certa distanza dalla linea un masso delle dimensioni richieste non si distingue più dal rumore, e le linee non soddisfano il criterio di riconoscimento. Lo stabilisce il processing, quando verifica il criterio sui dati. Le linee vanno rifatte.</p>

<p>Con la coda dell'esempio, la prima linea difettosa viene aperta al giorno 13. Nei cinque giorni intermedi la nave ha acquisito 600 km con lo stesso difetto: cinque giorni di nave da rifare, su un rilievo di quindici. Se il processing avesse tenuto il passo, con un giorno di attesa, il difetto sarebbe emerso al giorno 9, dopo 120 km: un giorno di nave.</p>

<div class="pull"><strong>600 km</strong><span>acquisiti con il difetto prima che qualcuno lo veda, con l'acquisizione e il processing entrambi in linea con il proprio programma</span></div>

<p>Nell'esempio la nave è ancora sul posto, e il rimedio costa giorni di acquisizione. Ma il processing apre la linea acquisita al giorno 9,3 solo al giorno 15, l'ultimo di acquisizione: qualunque difetto cominci dopo emerge a nave smobilitata. Riguarda gli ultimi 680 km, più di un terzo del rilievo.</p>

<p>La relazione è semplice: i chilometri esposti a un difetto sono la produzione giornaliera per l'attesa. La produzione la si vuole alta; l'attesa è l'unico dei due fattori che si può ridurre senza rallentare la nave. Nella teoria delle code la relazione fra coda, flusso e attesa è la legge di Little, che però vale in regime stazionario. Con un processing più lento dell'acquisizione un regime stazionario non c'è: la coda cresce finché la nave non smette di acquisire.</p>

<h2>Tre modi di organizzare lo stesso lavoro</h2>

<div class="tablewrap">
<table>
<thead>
<tr><th>Organizzazione del processing</th><th class="num">Attesa al giorno 8 (giorni)</th><th class="num">Km esposti al difetto</th><th class="num">Giorni nave da rifare</th><th class="num">Fine del processing completo (giorno)</th></tr>
</thead>
<tbody>
<tr><td>A. 80 km al giorno, in ordine di arrivo</td><td class="num">5</td><td class="num">600</td><td class="num">5</td><td class="num">23,5</td></tr>
<tr><td>B. Quick-look in ordine di arrivo, processing completo con la capacità restante</td><td class="num">1</td><td class="num">120</td><td class="num">1</td><td class="num">29,1</td></tr>
<tr><td>C. 120 km al giorno</td><td class="num">1</td><td class="num">120</td><td class="num">1</td><td class="num">16,0</td></tr>
</tbody>
</table>
</div>

<p>Il quick-look di B è un passaggio ridotto: soltanto le verifiche che scoprono i difetti più costosi, fra cui il criterio di riconoscimento. Nell'esempio richiede un quarto del tempo del processing completo, e tenere il passo con 120 km al giorno ne assorbe il 37,5% della capacità: 120 / (80 × 4). Il processing completo prosegue con il resto, 50 km al giorno, e dopo l'ultima linea torna a 80. Il lavoro totale cresce di un quarto, e la consegna slitta di 5,6 giorni.</p>

<p>C costa capacità in più: una persona o un turno. B costa giorni a terra: sposta la consegna di 5,6 giorni per non rischiare quattro giorni di nave. Se il difetto non arriva, B ha soltanto allungato la consegna. È un'assicurazione, e si valuta come tale: il suo costo è certo, il danno che evita no.</p>

<h2>Le obiezioni</h2>

<p>La prima: il QC di bordo vede i difetti. Ne vede molti – copertura, quota del towfish, qualità dell'immagine linea per linea. Non vede ciò che emerge soltanto con le verifiche del processing: il criterio di riconoscimento applicato ai dati, il confronto fra linee adiacenti, le correzioni definitive. L'esempio riguarda questa classe di difetti; per le altre la coda costa soltanto tempo a terra.</p>

<p>La seconda: il meteo fa recuperare. Un giorno di standby lascia al processing un giorno per smaltire 80 km di coda, e l'attesa scende di un giorno. Aiuta, ma la coda si riduce quando il mare non permette di lavorare, non quando lo si decide; e nelle settimane di bel tempo continua a crescere di 40 km al giorno.</p>

<p>La terza: la consegna è rispettata. È vero, e il contratto pure. Ma la data di consegna dice quando il processing finisce, non quando comincia a guardare un dato. Le due misure si equivalgono soltanto se le due fasi hanno lo stesso ritmo.</p>

<p>La quarta: il difetto si corregge in processing. Alcuni sì, e allora la coda costa soltanto tempo a terra. Il rumore dell'esempio no: un masso che il sonar non ha distinto dal rumore non si ricostruisce dopo. Per questa classe di difetti il costo si paga in tempo nave, ed è proporzionale all'attesa.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>L'attesa nel daily report, accanto alla produzione.</strong><span class="t"> Ogni giorno, la data di acquisizione della linea più vecchia non ancora passata dal processing, o dal quick-look. È un numero solo, e dice da quanti giorni ci sono dati acquisiti che nessuno ha guardato.</span></span></li>
  <li><span class="k">02</span><span><strong>Una soglia sull'attesa, non sul metodo.</strong><span class="t"> Per esempio due giorni, che al ritmo dell'esempio valgono 240 km esposti. Come rispettarla – più capacità, un quick-look, un altro ordine di lavoro – lo decide il contractor; un processing a 80 km al giorno la supera già al giorno 2.</span></span></li>
  <li><span class="k">03</span><span><strong>Il contenuto del quick-look, scritto.</strong><span class="t"> Quali verifiche si fanno subito: almeno quelle i cui difetti non si correggono in processing, a cominciare dal criterio di riconoscimento.</span></span></li>
  <li><span class="k">04</span><span><strong>La data di consegna dichiarata di conseguenza.</strong><span class="t"> Se il quick-look allunga il processing completo, lo si sa in gara invece di scoprirlo dopo.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un indicatore di produzione dice quanti chilometri si sono acquisiti; uno di processing dice quanti se ne sono elaborati. Nessuno dei due dice da quanti giorni un dato aspetta di essere guardato, ed è lì che, fra due fasi entrambe in regola, si accumula il rischio. Misurarlo costa una riga del daily report. Non misurarlo, nell'esempio, costa quattro giorni di nave.</p>

<h3>Riferimenti</h3>

<ul>
  <li>J. D. C. Little, «A Proof for the Queuing Formula: L = λW», <em>Operations Research</em>, 9(3), 1961, pp. 383–387: la relazione fra coda, flusso e attesa, dimostrata per processi stazionari.</li>
  <li>E. M. Goldratt, J. Cox, <em>The Goal</em>, North River Press, 1984: la fase più lenta come vincolo dell'intera catena di lavoro.</li>
</ul>

<div class="callout">
  <p>CLEGAR aiuta a misurare e migliorare le operazioni marine. Se state scrivendo la specifica di un rilievo, o leggendo i report di uno in corso, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The vessel's daily report says 120 km acquired, on schedule. The processing report says 80 km processed, on its own schedule. Both are right. And yet on day 8 the line just acquired will wait five days before anyone opens it, and a defect that only processing can see will meanwhile have built up 600 km of data.</p>

<p>Neither phase is late. The delay lies between the two, in a queue that no indicator measures. This article shows how that queue grows, what it costs – not the delivery date, which is in the schedule, but the time that passes before a defect is seen – and what to ask for in the specification.</p>

<h2>Two schedules, both met</h2>

<p>In a geophysical survey production is measured on board, in kilometres of line per day. Processing – corrections, mosaics, interpretation, checking the recognition criterion – works on the same lines at its own pace and to its own schedule. The contractor plans it knowing that it will finish after demobilisation, and sets the delivery of the processed data accordingly. So far nothing is wrong.</p>

<p>That the pace of a chain of work is set by its slowest stage is the starting point of Goldratt's theory of constraints. What matters here is a consequence that gets less attention: a queue forms in front of the slowest stage. If processing is slower than acquisition, the difference does not just move the end of the work; it builds up every day between the two phases. And the line just acquired is not processed when it arrives: it waits for everything ahead of it to be cleared.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>Survey of a cable route with side scan sonar, multibeam and sub-bottom profiler: 1,800 km of lines, acquired at 120 km a day over 15 days. Processing works on the previous day's lines, in order of arrival, and processes 80 km a day. For simplicity the example has no weather days and no breakdowns: both phases run at the planned pace.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Day</th><th class="num">Km acquired</th><th class="num">Km processed</th><th class="num">Km in the queue</th><th class="num">Wait for the line just acquired (days)</th></tr>
</thead>
<tbody>
<tr><td class="num">1</td><td class="num">120</td><td class="num">0</td><td class="num">120</td><td class="num">1.5</td></tr>
<tr><td class="num">3</td><td class="num">360</td><td class="num">160</td><td class="num">200</td><td class="num">2.5</td></tr>
<tr><td class="num">5</td><td class="num">600</td><td class="num">320</td><td class="num">280</td><td class="num">3.5</td></tr>
<tr><td class="num">8</td><td class="num">960</td><td class="num">560</td><td class="num">400</td><td class="num">5.0</td></tr>
<tr><td class="num">10</td><td class="num">1,200</td><td class="num">720</td><td class="num">480</td><td class="num">6.0</td></tr>
<tr><td class="num">12</td><td class="num">1,440</td><td class="num">880</td><td class="num">560</td><td class="num">7.0</td></tr>
<tr><td class="num">15</td><td class="num">1,800</td><td class="num">1,120</td><td class="num">680</td><td class="num">8.5</td></tr>
</tbody>
</table>
</div>

<p>The wait is the queue divided by the processing pace: the line just acquired is opened once all the kilometres ahead of it have been processed. It grows by half a day for every day of acquisition, because every day 40 km join the queue that processing does not clear: 120 in, 80 out. The last line of the survey waits eight and a half days.</p>

<p>Full processing ends on day 23.5: 1,800 km at 80 a day, started one day late. That is the date the contractor put in the schedule, and it is met.</p>

<h2>What the queue costs</h2>

<p>On day 8 the towfish is recovered for a repair and redeployed. From then on the side scan records electrical noise that does not stand out on board: the image is there across the whole range. But beyond a certain distance from the line a boulder of the required size can no longer be told apart from the noise, and the lines do not meet the recognition criterion. Processing establishes this when it checks the criterion against the data. The lines have to be rerun.</p>

<p>With the queue in the example, the first defective line is opened on day 13. In the five days in between the vessel has acquired 600 km with the same defect: five vessel days to rerun, on a fifteen-day survey. Had processing kept pace, with a one-day wait, the defect would have surfaced on day 9, after 120 km: one vessel day.</p>

<div class="pull"><strong>600 km</strong><span>acquired with the defect before anyone sees it, with acquisition and processing both on their own schedule</span></div>

<p>In the example the vessel is still on site, and the remedy costs days of acquisition. But processing opens the line acquired on day 9.3 only on day 15, the last day of acquisition: any defect that starts later surfaces after demobilisation. That covers the last 680 km, more than a third of the survey.</p>

<p>The relationship is simple: the kilometres exposed to a defect are the daily production times the wait. Production is meant to be high; the wait is the only one of the two factors that can be reduced without slowing the vessel down. In queueing theory the relationship between queue, flow and wait is Little's law, which however holds in a steady state. With processing slower than acquisition there is no steady state: the queue grows until the vessel stops acquiring.</p>

<h2>Three ways of organising the same work</h2>

<div class="tablewrap">
<table>
<thead>
<tr><th>How processing is organised</th><th class="num">Wait on day 8 (days)</th><th class="num">Km exposed to the defect</th><th class="num">Vessel days to rerun</th><th class="num">End of full processing (day)</th></tr>
</thead>
<tbody>
<tr><td>A. 80 km a day, in order of arrival</td><td class="num">5</td><td class="num">600</td><td class="num">5</td><td class="num">23.5</td></tr>
<tr><td>B. Quick-look in order of arrival, full processing with the remaining capacity</td><td class="num">1</td><td class="num">120</td><td class="num">1</td><td class="num">29.1</td></tr>
<tr><td>C. 120 km a day</td><td class="num">1</td><td class="num">120</td><td class="num">1</td><td class="num">16.0</td></tr>
</tbody>
</table>
</div>

<p>The quick-look in B is a reduced pass: only the checks that find the most expensive defects, the recognition criterion among them. In the example it takes a quarter of the time of full processing, and keeping pace with 120 km a day uses 37.5% of the capacity: 120 / (80 × 4). Full processing carries on with the rest, 50 km a day, and after the last line goes back to 80. Total work grows by a quarter, and delivery slips by 5.6 days.</p>

<p>C costs extra capacity: one more person or one more shift. B costs days ashore: it moves delivery by 5.6 days so as not to risk four vessel days. If the defect never comes, B has only lengthened the delivery. It is insurance, and it is judged as such: its cost is certain, the damage it avoids is not.</p>

<h2>The objections</h2>

<p>The first: onboard QC sees defects. It sees many – coverage, towfish altitude, image quality line by line. It does not see what emerges only from the processing checks: the recognition criterion applied to the data, the comparison between adjacent lines, the final corrections. The example concerns this class of defects; for the others the queue only costs time ashore.</p>

<p>The second: weather lets processing catch up. A standby day gives processing a day to clear 80 km of queue, and the wait drops by one day. It helps, but the queue shrinks when the sea stops the work, not when anyone decides; and in the weeks of good weather it keeps growing by 40 km a day.</p>

<p>The third: delivery is on time. True, and so is the contract. But the delivery date says when processing finishes, not when it starts looking at a piece of data. The two measures amount to the same thing only if both phases run at the same pace.</p>

<p>The fourth: the defect can be corrected in processing. Some can, and then the queue only costs time ashore. The noise in the example cannot: a boulder the sonar did not tell apart from the noise cannot be reconstructed afterwards. For this class of defects the cost is paid in vessel time, and it is proportional to the wait.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The wait in the daily report, next to production.</strong><span class="t"> Every day, the acquisition date of the oldest line not yet through processing, or through the quick-look. It is a single number, and it says for how many days there have been acquired data that nobody has looked at.</span></span></li>
  <li><span class="k">02</span><span><strong>A threshold on the wait, not on the method.</strong><span class="t"> Two days, for instance, which at the pace of the example means 240 km exposed. How to meet it – more capacity, a quick-look, a different order of work – is for the contractor to decide; processing at 80 km a day exceeds it as early as day 2.</span></span></li>
  <li><span class="k">03</span><span><strong>The content of the quick-look, in writing.</strong><span class="t"> Which checks are made straight away: at least those whose defects cannot be corrected in processing, starting with the recognition criterion.</span></span></li>
  <li><span class="k">04</span><span><strong>The delivery date stated accordingly.</strong><span class="t"> If the quick-look lengthens full processing, that is known at tender rather than discovered later.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A production indicator says how many kilometres have been acquired; a processing indicator says how many have been processed. Neither says for how many days a piece of data has been waiting to be looked at, and that is where, between two phases both on schedule, the risk builds up. Measuring it costs one line in the daily report. Not measuring it, in the example, costs four vessel days.</p>

<h3>References</h3>

<ul>
  <li>J. D. C. Little, “A Proof for the Queuing Formula: L = λW”, <em>Operations Research</em>, 9(3), 1961, pp. 383–387: the relationship between queue, flow and wait, proved for stationary processes.</li>
  <li>E. M. Goldratt, J. Cox, <em>The Goal</em>, North River Press, 1984: the slowest stage as the constraint on the whole chain of work.</li>
</ul>

<div class="callout">
  <p>CLEGAR helps measure and improve marine operations. If you are writing the specification for a survey, or reading the reports of one under way, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'profilo-velocita-suono',
        'topic': 'geoscience',
        'date': '2026-11-16',
        'slug': {'it': 'profilo-velocita-del-suono-scaduto',
                 'en': 'stale-sound-velocity-profile'},
        'title': {
            'it': 'Un profilo di velocità del suono scaduto: come si riconosce dai dati, non dall’orologio',
            'en': 'A stale sound velocity profile: recognising it in the data, not by the clock',
        },
        'meta_title': {
            'it': 'Un profilo di velocità del suono scaduto | Insights',
            'en': 'A stale sound velocity profile | Insights',
        },
        'desc': {
            'it': ('Perché un profilo di velocità del suono invecchia senza che la sonda al trasduttore '
                   'se ne accorga, come lo si riconosce dai dati linea per linea, e che cosa chiedere '
                   'nella specifica perché qualcuno lo guardi mentre la nave è ancora sul posto.'),
            'en': ('Why a sound velocity profile goes stale without the probe at the transducer noticing, '
                   'how to recognise it in the data line by line, and what to ask for in the '
                   'specification so that someone looks while the vessel is still on site.'),
        },
        'abstract': {
            'it': ('Il termoclino scende di dieci metri in una giornata, la sonda al trasduttore non cambia '
                   'lettura e il profilo resta quello del mattino. Su un fondale piano a 40 m, bordo e '
                   'centro dello swath finiscono a 0,38 m di distanza. La firma è nel dato: simmetrica, '
                   'cresce con le ore e torna a zero con il profilo nuovo.'),
            'en': ('The thermocline sinks ten metres in a day, the probe at the transducer does not change '
                   'its reading and the profile stays the morning one. Over a flat seabed at 40 m, the edge '
                   'and the centre of the swath end up 0.38 m apart. The signature is in the data: '
                   'symmetric, growing with the hours and back to zero with a new profile.'),
        },
        'body': {
            'it': """
<p class="lede">Alle sei del mattino il contractor cala la sonda e misura il profilo di velocità del suono. La specifica chiede un profilo ogni dodici ore, e la sonda montata al trasduttore misura in continuo la velocità del suono a quella profondità: per tutta la giornata segna lo stesso valore del profilo. Alle quattro del pomeriggio un profilo nuovo mostra che l'acqua sotto è cambiata da ore. Nei dati di quelle dieci ore, su un fondale piano, il bordo dello swath e il centro sono a 0,38 m di distanza.</p>

<p>Il profilo era in regola con la specifica, e la sonda non ha dato allarmi. Questo articolo mostra perché un profilo invecchia senza che la sonda al trasduttore se ne accorga, come lo si riconosce dai dati invece che dall'orologio, che cosa si recupera in processing e che cosa chiedere nella specifica.</p>

<h2>A che cosa serve il profilo</h2>

<p>Per ogni fascio un multibeam misura un tempo di andata e ritorno e un angolo di partenza. Per trasformarli in un punto sul fondo, il processing ricostruisce il percorso del suono nella colonna d'acqua, strato per strato: dove la velocità cambia il fascio si piega, e il punto che ne risulta dipende da dove il profilo dice che la velocità cambia. Al nadir il fascio scende in verticale e non si piega: un profilo sbagliato sbaglia solo la velocità media, e quindi la scala della profondità. Un fascio esterno attraversa il termoclino in obliquo, si piega, e un termoclino messo alla quota sbagliata gli fa sbagliare la curva oltre che la velocità.</p>

<p>L'articolo sul witnessing di una calibrazione ha mostrato che questo errore è simmetrico rispetto al nadir, e che due passate reciproche lo separano dal roll. Qui la domanda è un'altra: non come lo si isola in una prova di un'ora, ma come se ne accorge un rilievo che dura settimane, mentre l'acqua cambia.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali.</p>

<p>Fondale piano a 40 m, trasduttori a 4 m di immersione, fasci utili fino a 60 gradi dal nadir: circa 60 m per lato. La colonna d'acqua ha due strati: sopra il termoclino il suono viaggia a 1510 m/s, sotto a 1490 m/s. Il profilo delle 6:00 mette il termoclino a 12 m. Durante la giornata il vento rimescola lo strato superficiale e il termoclino scende di un metro all'ora, fino a 22 m alle 16:00. La velocità sopra il termoclino non cambia: alla profondità dei trasduttori resta 1510 m/s.</p>

<p>Ricostruendo il percorso dei fasci una volta con l'acqua vera e una volta con il profilo delle 6:00:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Ore dal profilo</th><th class="num">Termoclino</th><th class="num">Errore al nadir</th><th class="num">Errore a 60°</th><th class="num">Differenza fra bordo e nadir</th><th class="num">Quota della TVU, Order 1a</th><th class="num">Quota della TVU, Special Order</th></tr>
</thead>
<tbody>
<tr><td class="num">0</td><td class="num">12 m</td><td class="num">0,00</td><td class="num">0,00</td><td class="num">0,00</td><td class="num">0%</td><td class="num">0%</td></tr>
<tr><td class="num">2</td><td class="num">14 m</td><td class="num">−0,03</td><td class="num">+0,05</td><td class="num">0,08</td><td class="num">7%</td><td class="num">13%</td></tr>
<tr><td class="num">4</td><td class="num">16 m</td><td class="num">−0,05</td><td class="num">+0,10</td><td class="num">0,15</td><td class="num">14%</td><td class="num">26%</td></tr>
<tr><td class="num">6</td><td class="num">18 m</td><td class="num">−0,08</td><td class="num">+0,15</td><td class="num">0,23</td><td class="num">21%</td><td class="num">38%</td></tr>
<tr><td class="num">8</td><td class="num">20 m</td><td class="num">−0,11</td><td class="num">+0,20</td><td class="num">0,31</td><td class="num">28%</td><td class="num">51%</td></tr>
<tr><td class="num">10</td><td class="num">22 m</td><td class="num">−0,13</td><td class="num">+0,25</td><td class="num">0,38</td><td class="num">35%</td><td class="num">64%</td></tr>
</tbody>
</table>
</div>

<p>Errori in metri: negativo vuol dire che il dato è meno profondo del vero, positivo che è più profondo. Le quote sono l'errore a 60° diviso per la TVU ammessa a 40 m dalla IHO S-44: 0,72 m per l'Order 1a, 0,39 m per lo Special Order.</p>

<div class="pull"><strong>0,38 m</strong><span>la differenza fra bordo e centro dello swath su un fondale piano, dopo dieci ore, con la sonda al trasduttore che non ha visto cambiare niente</span></div>

<p>Dopo dieci ore il fondale piano esce dal processing incurvato: al centro 13 cm più alto del vero, ai bordi 25 cm più basso. Lo hanno tutte le linee del pomeriggio, con lo stesso segno e la stessa forma.</p>

<h2>Perché la sonda non lo vede</h2>

<p>La sonda al trasduttore misura la velocità del suono in un punto solo: alla profondità a cui è montata. Serve al multibeam per formare i fasci alla partenza, ed è un buon allarme quando cambia l'acqua in superficie – una pioggia, l'acqua di un fiume, il riscaldamento di una giornata calma. Nell'esempio cambia la quota del termoclino, non la velocità sopra di esso: la sonda legge 1510 m/s alle 6:00 e 1510 m/s alle 16:00, d'accordo con il profilo per tutta la giornata. Il confronto fra sonda e profilo controlla l'acqua alla profondità dei trasduttori, non i trentasei metri sotto.</p>

<p>Non lo vede nemmeno la regola delle dodici ore. Una frequenza a orario presuppone che l'acqua cambi con un ritmo noto; un termoclino che scende di un metro all'ora, o un fronte di marea che passa, non lo rispettano. La S-44 non fissa ogni quanto misurare un profilo: fissa l'incertezza verticale ammessa, e lascia a chi scrive la specifica il modo di rispettarla.</p>

<h2>Come si riconosce dai dati</h2>

<p>Un profilo scaduto lascia nel dato una firma con tre caratteristiche. Prese insieme, la distinguono dalle altre cause.</p>

<p><strong>È simmetrica.</strong> Il bordo di dritta e quello di sinistra si spostano nello stesso verso. Un errore di roll li sposta in versi opposti.</p>

<p><strong>Cresce con le ore dal profilo, non con la posizione.</strong> Misurando linea per linea, su tratti di fondale piano, la differenza fra la profondità media dei fasci esterni e quella dei fasci vicini al nadir, nell'esempio la si vede salire di circa 4 cm all'ora.</p>

<p><strong>Torna a zero quando entra un profilo nuovo.</strong> Il fondale non sa a che ora è stato misurato il profilo: se la differenza fra bordo e nadir cala di colpo alla prima linea elaborata con il profilo nuovo, la causa era l'acqua.</p>

<p>Nessuna delle tre richiede strumenti in più: bastano il dato già acquisito e l'ora del profilo applicato a ogni linea. Con una soglia di 0,15 m sulla differenza fra bordo e nadir, nell'esempio il profilo nuovo sarebbe stato chiesto alla quarta ora, con l'errore al bordo a 0,10 m invece che a 0,25.</p>

<h2>Le obiezioni</h2>

<p>La prima: il fondale non è piano. È vero quasi ovunque, ed è il motivo per cui il controllo si fa sui tratti in cui lo è, e si legge nel tempo invece che nel singolo valore. La morfologia cambia con la posizione, non con le ore dal profilo, e non torna a zero quando ne entra uno nuovo. Dove mancano tratti piani, lo stesso confronto si fa nelle sovrapposizioni fra linee adiacenti acquisite a ore diverse dal profilo: lo stesso fondale, visto dai fasci esterni di entrambe, deve dare la stessa profondità.</p>

<p>La seconda: l'errore è dentro la TVU. Nell'Order 1a sì: dopo dieci ore l'errore al bordo vale il 35% della TVU ammessa. Ma la TVU è il bilancio di tutte le fonti – posizionamento, marea, moti della nave, immersione dei trasduttori – e questa, da sola, ne vale un terzo. Non è nemmeno un errore casuale che la media di molti fasci riduce: ha lo stesso segno su ogni linea di un pomeriggio intero, e un modello del fondale lo eredita tutto. In Special Order, lo stesso profilo porta l'errore al bordo al 64% della TVU.</p>

<p>La terza: le crossline lo trovano. Lo trovano se sono state acquisite con un'acqua diversa da quella delle linee che incrociano, e solo nei punti di incrocio; ridotte a una percentuale di incroci entro tolleranza, come si è visto nell'articolo sul crossline check, possono nasconderlo. La firma descritta sopra si legge su ogni linea, il giorno stesso.</p>

<p>La quarta: si corregge in processing. Spesso sì, ed è un motivo in più per accorgersene presto. Rielaborare il dato con un altro profilo non richiede di tornare in mare, purché si siano conservati tempi e angoli dei fasci e purché esista un profilo che descriva l'acqua di quelle ore. Nell'esempio, alla quinta ora, con il profilo delle 6:00 l'errore al bordo è di +0,12 m; con quello delle 16:00 è di −0,12 m: i due profili sono equidistanti nel tempo, e scegliere il più vicino non aiuta. Interpolando fra i due, l'errore scende sotto il centimetro.</p>

<p>L'interpolazione funziona qui perché il termoclino è sceso con regolarità. Se un fronte fosse passato in un'ora, fra due profili a dieci ore di distanza non ci sarebbe stato niente da interpolare. Il dato si recupera con i profili che sono stati misurati, non con quelli che si sarebbero potuti misurare.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Un criterio sul dato, oltre che sull'orologio.</strong><span class="t"> Un profilo nuovo quando la differenza fra bordo e nadir su un tratto piano supera una soglia dichiarata, quando la sonda al trasduttore si scosta dal profilo, e comunque entro un intervallo massimo.</span></span></li>
  <li><span class="k">02</span><span><strong>Il profilo applicato a ogni linea, registrato con la sua ora.</strong><span class="t"> Senza, nessuno può controllare dopo con quale acqua è stata elaborata una linea.</span></span></li>
  <li><span class="k">03</span><span><strong>La firma del profilo nel QC giornaliero.</strong><span class="t"> La differenza fra bordo e nadir, linea per linea, in funzione delle ore dal profilo, separata per dritta e sinistra. È un grafico, e si legge in un minuto mentre la nave è ancora sul posto.</span></span></li>
  <li><span class="k">04</span><span><strong>Un profilo prima e uno dopo ogni blocco di linee.</strong><span class="t"> Il profilo di fine blocco costa pochi minuti e rende possibile l'interpolazione; senza, il dato di quelle ore si corregge soltanto con un'assunzione sull'acqua.</span></span></li>
  <li><span class="k">05</span><span><strong>Tempi e angoli dei fasci conservati, insieme ai profili grezzi.</strong><span class="t"> La correzione in processing è possibile solo se il dato grezzo esiste ancora quando ci si accorge che serve.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un profilo di velocità del suono descrive l'acqua di un'ora. La regola a orario dice quando è stato misurato, la sonda al trasduttore dice se è cambiata l'acqua in superficie; nessuna delle due dice se l'acqua sotto è ancora quella. Lo dice il dato, che porta su ogni linea la forma del profilo sbagliato: basta chiedere che qualcuno la guardi mentre la nave è ancora sul posto.</p>

<h3>Riferimenti</h3>

<ul>
  <li>International Hydrographic Organization, S-44, <em>Standards for Hydrographic Surveys</em>, Edition 6.1.0, 2022: Table 1, coefficienti a e b della TVU per Order 1a e Special Order.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce verifica indipendente per rilievi geofisici e batimetrici offshore. Se state scrivendo la specifica di un rilievo multibeam, o state rileggendo il QC di uno in corso, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">At six in the morning the contractor lowers the probe and measures the sound velocity profile. The specification asks for a profile every twelve hours, and the probe mounted at the transducer measures sound velocity continuously at that depth: all day long it reads the same value as the profile. At four in the afternoon a new profile shows that the water below changed hours ago. In the data from those ten hours, over a flat seabed, the edge of the swath and the centre are 0.38 m apart.</p>

<p>The profile complied with the specification, and the probe raised no alarm. This article shows why a profile goes stale without the probe at the transducer noticing, how to recognise it in the data rather than by the clock, what can be recovered in processing and what to ask for in the specification.</p>

<h2>What the profile is for</h2>

<p>For each beam a multibeam measures a two-way travel time and a launch angle. To turn them into a point on the seabed, processing reconstructs the path of the sound through the water column, layer by layer: where the velocity changes the beam bends, and the resulting point depends on where the profile says the velocity changes. At nadir the beam goes straight down and does not bend: a wrong profile only gets the mean velocity wrong, and therefore the depth scale. An outer beam crosses the thermocline at a slant and bends, and a thermocline placed at the wrong depth gets its curve wrong as well as its velocity.</p>

<p>The article on witnessing a calibration showed that this error is symmetric about nadir, and that two reciprocal passes separate it from roll. The question here is a different one: not how to isolate it in a one-hour test, but how a survey lasting weeks notices it while the water changes.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the mechanism, not taken from real projects.</p>

<p>Flat seabed at 40 m, transducers at 4 m draught, usable beams out to 60 degrees from nadir: about 60 m each side. The water column has two layers: above the thermocline sound travels at 1510 m/s, below it at 1490 m/s. The 06:00 profile puts the thermocline at 12 m. During the day the wind mixes the surface layer and the thermocline sinks by one metre an hour, reaching 22 m at 16:00. The velocity above the thermocline does not change: at transducer depth it stays at 1510 m/s.</p>

<p>Reconstructing the beam paths once with the true water and once with the 06:00 profile:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Hours since profile</th><th class="num">Thermocline</th><th class="num">Error at nadir</th><th class="num">Error at 60°</th><th class="num">Edge minus nadir</th><th class="num">Share of TVU, Order 1a</th><th class="num">Share of TVU, Special Order</th></tr>
</thead>
<tbody>
<tr><td class="num">0</td><td class="num">12 m</td><td class="num">0.00</td><td class="num">0.00</td><td class="num">0.00</td><td class="num">0%</td><td class="num">0%</td></tr>
<tr><td class="num">2</td><td class="num">14 m</td><td class="num">−0.03</td><td class="num">+0.05</td><td class="num">0.08</td><td class="num">7%</td><td class="num">13%</td></tr>
<tr><td class="num">4</td><td class="num">16 m</td><td class="num">−0.05</td><td class="num">+0.10</td><td class="num">0.15</td><td class="num">14%</td><td class="num">26%</td></tr>
<tr><td class="num">6</td><td class="num">18 m</td><td class="num">−0.08</td><td class="num">+0.15</td><td class="num">0.23</td><td class="num">21%</td><td class="num">38%</td></tr>
<tr><td class="num">8</td><td class="num">20 m</td><td class="num">−0.11</td><td class="num">+0.20</td><td class="num">0.31</td><td class="num">28%</td><td class="num">51%</td></tr>
<tr><td class="num">10</td><td class="num">22 m</td><td class="num">−0.13</td><td class="num">+0.25</td><td class="num">0.38</td><td class="num">35%</td><td class="num">64%</td></tr>
</tbody>
</table>
</div>

<p>Errors in metres: negative means the data are shallower than the truth, positive that they are deeper. The shares are the error at 60° divided by the TVU allowed at 40 m by IHO S-44: 0.72 m for Order 1a, 0.39 m for Special Order.</p>

<div class="pull"><strong>0.38 m</strong><span>the difference between the edge and the centre of the swath over a flat seabed, after ten hours, with the probe at the transducer having seen nothing change</span></div>

<p>After ten hours the flat seabed comes out of processing curved: 13 cm shallower than the truth at the centre, 25 cm deeper at the edges. Every line of the afternoon has it, with the same sign and the same shape.</p>

<h2>Why the probe does not see it</h2>

<p>The probe at the transducer measures sound velocity at a single point: the depth at which it is mounted. The multibeam needs it to form the beams at launch, and it is a good alarm when the water at the surface changes – rain, river water, the warming of a calm day. In the example it is the depth of the thermocline that changes, not the velocity above it: the probe reads 1510 m/s at 06:00 and 1510 m/s at 16:00, in agreement with the profile all day. Comparing probe and profile checks the water at transducer depth, not the thirty-six metres below.</p>

<p>Nor does the twelve-hour rule see it. A fixed interval assumes that the water changes at a known pace; a thermocline sinking a metre an hour, or a tidal front passing through, does not keep to it. S-44 does not set how often a profile must be measured: it sets the allowed vertical uncertainty, and leaves it to whoever writes the specification to decide how it is met.</p>

<h2>How to recognise it in the data</h2>

<p>A stale profile leaves a signature in the data with three features. Taken together, they set it apart from other causes.</p>

<p><strong>It is symmetric.</strong> The starboard and port edges move in the same direction. A roll error moves them in opposite directions.</p>

<p><strong>It grows with the hours since the profile, not with position.</strong> Measuring line by line, over stretches of flat seabed, the difference between the mean depth of the outer beams and that of the beams near nadir, in the example it rises by about 4 cm an hour.</p>

<p><strong>It drops back to zero when a new profile comes in.</strong> The seabed does not know what time the profile was measured: if the edge-minus-nadir difference falls abruptly on the first line processed with the new profile, the cause was the water.</p>

<p>None of the three needs extra equipment: the data already acquired and the time of the profile applied to each line are enough. With a threshold of 0.15 m on the edge-minus-nadir difference, in the example a new profile would have been called for in the fourth hour, with the edge error at 0.10 m rather than 0.25.</p>

<h2>The objections</h2>

<p>The first: the seabed is not flat. That is true almost everywhere, and it is why the check is made on the stretches where it is, and read over time rather than as a single value. Morphology changes with position, not with hours since the profile, and it does not drop back to zero when a new one comes in. Where flat stretches are missing, the same comparison can be made in the overlap between adjacent lines acquired at different hours since the profile: the same seabed, seen by the outer beams of both, must give the same depth.</p>

<p>The second: the error is within TVU. For Order 1a it is: after ten hours the edge error is 35% of the allowed TVU. But TVU is the budget for every source – positioning, tide, vessel motion, transducer draught – and this one, on its own, is worth a third of it. Nor is it a random error that averaging many beams reduces: it has the same sign on every line of a whole afternoon, and a seabed model inherits all of it. For Special Order, the same profile takes the edge error to 64% of the TVU.</p>

<p>The third: the crosslines will find it. They find it if they were acquired in different water from the lines they cross, and only at the crossing points; reduced to a percentage of crossings within tolerance, as the article on the crossline check showed, they can hide it. The signature described above can be read on every line, the same day.</p>

<p>The fourth: it can be corrected in processing. Often it can, which is one more reason to notice early. Reprocessing the data with another profile does not require going back to sea, provided the beam travel times and angles have been kept and provided there is a profile that describes the water at those hours. In the example, in the fifth hour, the edge error is +0.12 m with the 06:00 profile and −0.12 m with the 16:00 one: the two profiles are equally far away in time, and choosing the nearer one does not help. Interpolating between them brings the error below one centimetre.</p>

<p>Interpolation works here because the thermocline sank steadily. Had a front passed through in an hour, there would have been nothing to interpolate between two profiles ten hours apart. Data are recovered with the profiles that were measured, not with the ones that could have been.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>A criterion on the data, as well as on the clock.</strong><span class="t"> A new profile when the edge-minus-nadir difference over a flat stretch exceeds a stated threshold, when the probe at the transducer departs from the profile, and in any case within a maximum interval.</span></span></li>
  <li><span class="k">02</span><span><strong>The profile applied to each line, recorded with its time.</strong><span class="t"> Without it, nobody can check afterwards which water a line was processed with.</span></span></li>
  <li><span class="k">03</span><span><strong>The profile signature in the daily QC.</strong><span class="t"> The edge-minus-nadir difference, line by line, against hours since the profile, separately for starboard and port. It is a chart, and it takes a minute to read while the vessel is still on site.</span></span></li>
  <li><span class="k">04</span><span><strong>A profile before and one after each block of lines.</strong><span class="t"> The end-of-block profile costs a few minutes and makes interpolation possible; without it, the data from those hours can only be corrected with an assumption about the water.</span></span></li>
  <li><span class="k">05</span><span><strong>Beam travel times and angles kept, together with the raw profiles.</strong><span class="t"> Correction in processing is possible only if the raw data still exist when it turns out to be needed.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A sound velocity profile describes the water of one hour. The fixed interval says when it was measured, the probe at the transducer says whether the water at the surface has changed; neither says whether the water below is still the same. The data say it, carrying the shape of the wrong profile on every line: all it takes is to ask that someone looks at it while the vessel is still on site.</p>

<h3>References</h3>

<ul>
  <li>International Hydrographic Organization, S-44, <em>Standards for Hydrographic Surveys</em>, Edition 6.1.0, 2022: Table 1, TVU coefficients a and b for Order 1a and Special Order.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides independent verification for offshore geophysical and bathymetric surveys. If you are writing the specification for a multibeam survey, or reviewing the QC of one under way, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'merge-bias',
        'topic': 'pm',
        'date': '2026-10-28',
        'slug': {'it': 'dove-i-path-paralleli-si-incontrano',
                 'en': 'where-parallel-paths-meet'},
        'title': {
            'it': 'Dove i path paralleli si incontrano: tre path almeno all’80%, una milestone al 56%',
            'en': 'Where parallel paths meet: three paths at 80% or better, one milestone at 56%',
        },
        'meta_title': {
            'it': 'Dove i path paralleli si incontrano | Insights',
            'en': 'Where parallel paths meet | Insights',
        },
        'desc': {
            'it': ('Perché tre path che finiscono in tempo quattro volte su cinque danno una milestone '
                   'in tempo poco più di una volta su due, perché il float non lo mostra, e che cosa '
                   'chiedere perché il numero compaia prima del noleggio della nave.'),
            'en': ('Why three paths that each finish on time four times out of five give a milestone '
                   'that is on time little more than one time in two, why float does not show it, and '
                   'what to ask for so that the number appears before the vessel is chartered.'),
        },
        'abstract': {
            'it': ('Tre path paralleli, ciascuno con almeno l’80% di probabilità di finire in tempo, '
                   'confluiscono nell’inizio di una campagna geotecnica. La probabilità che siano '
                   'pronti tutti e tre è il prodotto: 56%. Il path che la abbassa di più è quello con '
                   'più float.'),
            'en': ('Three parallel paths, each with at least an 80% chance of finishing on time, feed the '
                   'start of a geotechnical campaign. The probability that all three are ready is the '
                   'product: 56%. The path that pulls it down most is the one with the most float.'),
        },
        'body': {
            'it': """
<p class="lede">La nave geotecnica è noleggiata dal giorno 70. Per cominciare le servono tre cose: le carte del rilievo geofisico con le posizioni dei CPT, la clearance UXO delle stesse posizioni e l'autorizzazione dell'autorità marittima. Il programma le mostra tutte pronte in tempo, con almeno dieci giorni di margine, e l'analisi di rischio di ciascun path dà una probabilità fra l'80 e l'86% di finire entro il giorno 70. La probabilità che siano pronte tutte e tre è del 56%.</p>

<p>Nessuno dei tre path contiene un errore. Il difetto sta nel punto in cui si incontrano, e non compare in un programma letto path per path. Questo articolo mostra da dove viene quel 56%, perché il margine in giorni non lo rivela, che cosa serve per riportarlo sopra l'80%, e che cosa chiedere perché il numero compaia prima del noleggio e non il giorno in cui la nave resta in standby.</p>

<h2>Un esempio pratico</h2>

<p>I valori sono sintetici – costruiti per illustrare il metodo, non tratti da progetti reali.</p>

<p>Un parco eolico in fase di site investigation. Tre path paralleli, affidati a soggetti diversi, confluiscono in una sola milestone: l'inizio della campagna geotecnica, con la nave noleggiata dal giorno 70 dal kick-off. Per ogni path la durata è stimata con un minimo, un valore più probabile e un massimo; per i due rilievi l'intervallo tiene conto del meteo, per l'autorizzazione dei tempi di istruttoria.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Path</th><th class="num">Minimo</th><th class="num">Più probabile</th><th class="num">Massimo</th><th class="num">Margine al giorno 70</th><th class="num">Probabilità entro il giorno 70</th></tr>
</thead>
<tbody>
<tr><td>A – Rilievo geofisico, fino alle carte delle posizioni CPT</td><td class="num">52</td><td class="num">60</td><td class="num">80</td><td class="num">10</td><td class="num">82%</td></tr>
<tr><td>B – Rilievo UXO e clearance delle posizioni</td><td class="num">48</td><td class="num">58</td><td class="num">80</td><td class="num">12</td><td class="num">86%</td></tr>
<tr><td>C – Autorizzazione alle indagini geotecniche</td><td class="num">45</td><td class="num">55</td><td class="num">86</td><td class="num">15</td><td class="num">80%</td></tr>
</tbody>
</table>
</div>

<p>Durate in giorni dal kick-off. Le probabilità vengono da una distribuzione triangolare costruita sui tre valori, e sono arrotondate al punto percentuale; i calcoli che seguono partono dai valori arrotondati.</p>

<h2>Il conto si fa nel punto di incontro</h2>

<p>La nave può cominciare solo se tutti e tre i path sono finiti. Se i loro ritardi sono indipendenti, la probabilità che non ritardi nessuno è il prodotto delle tre probabilità:</p>

<p><strong>0,82 × 0,86 × 0,80 = 0,56</strong></p>

<div class="pull"><strong>56%</strong><span>la probabilità che il giorno 70 la nave geotecnica trovi pronte tutte e tre le cose che le servono per cominciare</span></div>

<p>Preso da solo, nessun path è a rischio: il meno sicuro finisce in tempo quattro volte su cinque. Ma alla milestone basta che ne ritardi uno, e i path che possono ritardare sono tre. Il GAO Schedule Assessment Guide chiama questo effetto merge bias: nel punto in cui i path paralleli si incontrano il rischio si moltiplica, la probabilità di essere in tempo diminuisce con ogni path che vi confluisce, ed è una delle ragioni per cui anche un programma ben costruito tende a finire più tardi della data che mostra.</p>

<h2>Perché il margine non lo mostra</h2>

<p>Il programma integrato mostra il path A come critical path, con dieci giorni di margine prima della nave, e il path C come il più tranquillo, con quindici giorni di float. Letto così, l'autorizzazione è il path di cui preoccuparsi meno. È invece quello con la probabilità più bassa.</p>

<p>Il margine misura la distanza fra il valore più probabile e la data. Non dice quanto si allunga la durata quando le cose vanno storte. Di solito un'istruttoria si chiude in 55 giorni, ma una richiesta di integrazioni o il parere di un altro ente possono portarla a 86: trentuno giorni oltre il valore più probabile, contro i venti del rilievo geofisico. Quindici giorni di margine coprono meno della metà di quei trentuno; i dieci del rilievo geofisico coprono la metà esatta dei suoi venti. Per questo il path con più float è quello che arriva in tempo meno spesso.</p>

<h2>Le obiezioni</h2>

<p>La prima: i path non sono indipendenti. I due rilievi lavorano nello stesso mare e nella stessa stagione, e una settimana di mare grosso li ferma entrambi. È vero, e la dipendenza va nel verso favorevole: se i ritardi di A e B tendono a coincidere, la probabilità che arrivino in tempo entrambi è più alta del prodotto. Il caso limite è che coincidano del tutto: allora A e B sono pronti insieme con la probabilità del meno sicuro dei due, l'82%, e il conto diventa 0,82 × 0,80 = 0,66. L'autorizzazione non dipende dal meteo e resta indipendente comunque. La probabilità vera sta quindi fra il 56 e il 66%: in ogni caso lontana dall'80% che ciascun path, da solo, lascia intendere.</p>

<p>La seconda: le probabilità dei path sono stime, e stime diverse danno un numero diverso. Anche questo è vero, ed è un motivo per farle, non per lasciarle fuori. Un programma deterministico non evita la stima: la fa senza dichiararla, mostrando una data senza dire con quale probabilità verrà rispettata. Cambiare le stime di qualche punto cambia il risultato di qualche punto; non cambia il fatto che tre probabilità intorno all'80%, moltiplicate fra loro, diano poco più della metà.</p>

<p>La terza: la nave può cominciare dalle posizioni già pronte. Questa non è un'obiezione, ma la prima delle soluzioni, e conviene vederla con i numeri.</p>

<h2>Spostare la data, o cambiare che cosa la nave aspetta</h2>

<p>La soluzione più ovvia è ritardare l'inizio della nave. Rifacendo il prodotto con le probabilità dei tre path a ciascuna data:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Inizio della nave (giorno)</th><th class="num">A</th><th class="num">B</th><th class="num">C</th><th class="num">Milestone in tempo</th></tr>
</thead>
<tbody>
<tr><td class="num">70</td><td class="num">82%</td><td class="num">86%</td><td class="num">80%</td><td class="num">56%</td></tr>
<tr><td class="num">72</td><td class="num">89%</td><td class="num">91%</td><td class="num">85%</td><td class="num">69%</td></tr>
<tr><td class="num">74</td><td class="num">94%</td><td class="num">95%</td><td class="num">89%</td><td class="num">79%</td></tr>
<tr><td class="num">75</td><td class="num">96%</td><td class="num">96%</td><td class="num">90%</td><td class="num">83%</td></tr>
</tbody>
</table>
</div>

<p>Per superare l'80% la nave deve cominciare il giorno 75: cinque giorni di ritardo su tutto ciò che viene dopo la campagna geotecnica, decisi prima ancora di sapere se servivano.</p>

<p>L'alternativa è chiedersi che cosa serva davvero alla nave il giorno 70. Non le serve il rilievo geofisico completo: le servono le carte delle prime posizioni che andrà a indagare. Se il processing consegna per primo il blocco che le contiene, il path A finisce sei giorni prima per quella parte, e la sua probabilità di essere pronto entro il giorno 70 sale dall'82 al 97%. Allo stesso modo, la domanda di autorizzazione si può presentare dieci giorni prima, su un'area che contiene tutte le posizioni possibili invece che sull'elenco definitivo: la probabilità del path C sale dall'80 al 97%.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Intervento</th><th class="num">A</th><th class="num">B</th><th class="num">C</th><th class="num">Milestone al giorno 70</th></tr>
</thead>
<tbody>
<tr><td>Nessuno</td><td class="num">82%</td><td class="num">86%</td><td class="num">80%</td><td class="num">56%</td></tr>
<tr><td>Solo le carte del primo blocco</td><td class="num">97%</td><td class="num">86%</td><td class="num">80%</td><td class="num">67%</td></tr>
<tr><td>Solo la domanda anticipata</td><td class="num">82%</td><td class="num">86%</td><td class="num">97%</td><td class="num">68%</td></tr>
<tr><td>Entrambi</td><td class="num">97%</td><td class="num">86%</td><td class="num">97%</td><td class="num">81%</td></tr>
</tbody>
</table>
</div>

<p>Nessuno dei due interventi, da solo, porta la milestone oltre il 70%: migliorare un path lascia com'è il più debole degli altri due, e nel prodotto quello pesa quanto prima. Insieme la portano all'81% senza spostare la nave. Il primo agisce sul critical path; il secondo sul path con più float, che un programma letto per margini non avrebbe indicato.</p>

<p>Il resto del rilievo geofisico non smette di essere un predecessore: lo diventa di posizioni che la nave raggiungerà settimane dopo. Il punto di incontro non sparisce, si sposta dove c'è il tempo per assorbire un ritardo. È ciò che suggerisce anche il GAO: esaminare le attività che hanno molti predecessori, per verificare se servono tutti e se una logica diversa può collegarne qualcuno ad altre attività.</p>

<h2>Che cosa chiedere nella pianificazione</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Un'analisi di rischio del programma, non solo un programma.</strong><span class="t"> Per ogni path che confluisce in una milestone con conseguenze contrattuali – un noleggio, una finestra meteo, una consegna – la durata minima, più probabile e massima, e da che cosa dipende ciascuna.</span></span></li>
  <li><span class="k">02</span><span><strong>La probabilità dichiarata sulla milestone, non sui path.</strong><span class="t"> La domanda è con quale probabilità la nave trova tutto pronto il giorno in cui comincia il noleggio, non se ogni path ha margine. Con il metodo dichiarato: il prodotto per pochi path indipendenti, una simulazione Monte Carlo sul programma quando i path sono molti o collegati.</span></span></li>
  <li><span class="k">03</span><span><strong>Le dipendenze fra i path dichiarate.</strong><span class="t"> Quali path condividono una causa di ritardo – il meteo, la stessa nave, la stessa squadra di processing – e come sono state trattate. Trattare come indipendenti due path che ritardano insieme abbassa la probabilità calcolata; trattarli come legati quando non lo sono la alza.</span></span></li>
  <li><span class="k">04</span><span><strong>I predecessori della milestone verificati uno per uno.</strong><span class="t"> Per ciascuno: serve tutto, o ne basta una parte? Una milestone legata a un deliverable intero, quando ne basta un blocco, aggiunge un path al punto di incontro senza motivo.</span></span></li>
  <li><span class="k">05</span><span><strong>Il calcolo rifatto quando un path cambia.</strong><span class="t"> Un ritardo su un path che aveva margine non sposta nessuna data nel programma, ma abbassa la probabilità nel punto di incontro. È lì che va letto.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un programma letto path per path risponde, per ciascuno, alla domanda "è in tempo?". Nel punto in cui i path si incontrano la domanda cambia: non se ciascuno è in tempo, ma se lo sono tutti insieme. Tre risposte rassicuranti alla prima domanda possono dare, alla seconda, poco più di un lancio di moneta.</p>

<h3>Riferimenti</h3>

<ul>
  <li>U.S. Government Accountability Office, GAO-16-89G, <em>Schedule Assessment Guide: Best Practices for Project Schedules</em>, dicembre 2015: Best Practice 2, paragrafo "Path Convergence"; Best Practice 8, paragrafo "Merge Bias and Schedule Underestimation".</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce project management e technical assurance per campagne offshore. Se state costruendo il programma di una campagna con più contractor, o state rivedendo quello che vi è stato consegnato, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The geotechnical vessel is chartered from day 70. To start work it needs three things: the geophysical survey charts with the CPT locations, UXO clearance of the same locations, and the permit from the maritime authority. The schedule shows all three ready in time, each with at least ten days of margin, and the risk analysis of each path gives a probability between 80 and 86% of finishing by day 70. The probability that all three are ready is 56%.</p>

<p>None of the three paths contains an error. The defect lies at the point where they meet, and it does not appear in a schedule read one path at a time. This article shows where that 56% comes from, why margin in days does not reveal it, what it takes to bring it back above 80%, and what to ask for so that the number appears before the charter is signed and not on the day the vessel goes on standby.</p>

<h2>A worked example</h2>

<p>The figures are synthetic – built to illustrate the method, not taken from real projects.</p>

<p>An offshore wind farm at site investigation stage. Three parallel paths, awarded to different parties, feed a single milestone: the start of the geotechnical campaign, with the vessel chartered from day 70 after kick-off. For each path the duration is estimated as a minimum, a most likely value and a maximum; for the two surveys the range accounts for weather, for the permit for the authority's review time.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Path</th><th class="num">Minimum</th><th class="num">Most likely</th><th class="num">Maximum</th><th class="num">Margin to day 70</th><th class="num">Probability by day 70</th></tr>
</thead>
<tbody>
<tr><td>A – Geophysical survey, up to the CPT location charts</td><td class="num">52</td><td class="num">60</td><td class="num">80</td><td class="num">10</td><td class="num">82%</td></tr>
<tr><td>B – UXO survey and clearance of the locations</td><td class="num">48</td><td class="num">58</td><td class="num">80</td><td class="num">12</td><td class="num">86%</td></tr>
<tr><td>C – Permit for the geotechnical investigation</td><td class="num">45</td><td class="num">55</td><td class="num">86</td><td class="num">15</td><td class="num">80%</td></tr>
</tbody>
</table>
</div>

<p>Durations in days from kick-off. The probabilities come from a triangular distribution built on the three values, rounded to the nearest percentage point; the calculations that follow start from the rounded values.</p>

<h2>The calculation belongs where the paths meet</h2>

<p>The vessel can start only if all three paths are complete. If their delays are independent, the probability that none of them is late is the product of the three probabilities:</p>

<p><strong>0.82 × 0.86 × 0.80 = 0.56</strong></p>

<div class="pull"><strong>56%</strong><span>the probability that on day 70 the geotechnical vessel finds all three things it needs to start work ready</span></div>

<p>Taken on its own, no path is at risk: the least certain finishes on time four times out of five. But one late path is enough to make the milestone late, and there are three paths that can be late. The GAO Schedule Assessment Guide calls this effect merge bias: at the point where parallel paths meet, risk multiplies, the probability of being on time falls with every path that converges there, and it is one of the reasons why even a well-built schedule tends to finish later than the date it shows.</p>

<h2>Why the margin does not show it</h2>

<p>The integrated schedule shows path A as the critical path, with ten days of margin before the vessel, and path C as the most comfortable, with fifteen days of float. Read that way, the permit is the path to worry about least. It is in fact the one with the lowest probability.</p>

<p>Margin measures the distance between the most likely value and the date. It does not say how far the duration stretches when things go wrong. A permit review usually closes in 55 days, but a request for further information or an opinion from another body can take it to 86: thirty-one days beyond the most likely value, against twenty for the geophysical survey. Fifteen days of margin cover less than half of those thirty-one; the ten days of the geophysical survey cover exactly half of its twenty. That is why the path with the most float is the one that arrives on time least often.</p>

<h2>The objections</h2>

<p>The first: the paths are not independent. The two surveys work in the same sea and the same season, and a week of heavy weather stops both. That is true, and the dependence works in the favourable direction: if the delays of A and B tend to coincide, the probability that both arrive on time is higher than the product. The limiting case is that they coincide entirely: then A and B are ready together with the probability of the less certain of the two, 82%, and the calculation becomes 0.82 × 0.80 = 0.66. The permit does not depend on weather and remains independent regardless. The true probability therefore lies between 56 and 66%: in any case far from the 80% that each path, on its own, suggests.</p>

<p>The second: the path probabilities are estimates, and different estimates give a different number. That is also true, and it is a reason to make them, not to leave them out. A deterministic schedule does not avoid the estimate: it makes it without declaring it, showing a date without saying with what probability it will be met. Changing the estimates by a few points changes the result by a few points; it does not change the fact that three probabilities around 80%, multiplied together, give little more than half.</p>

<p>The third: the vessel can start on the locations that are already ready. That is not an objection but the first of the solutions, and it is worth looking at with numbers.</p>

<h2>Move the date, or change what the vessel waits for</h2>

<p>The obvious solution is to start the vessel later. Redoing the product with the probabilities of the three paths at each date:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Vessel start (day)</th><th class="num">A</th><th class="num">B</th><th class="num">C</th><th class="num">Milestone on time</th></tr>
</thead>
<tbody>
<tr><td class="num">70</td><td class="num">82%</td><td class="num">86%</td><td class="num">80%</td><td class="num">56%</td></tr>
<tr><td class="num">72</td><td class="num">89%</td><td class="num">91%</td><td class="num">85%</td><td class="num">69%</td></tr>
<tr><td class="num">74</td><td class="num">94%</td><td class="num">95%</td><td class="num">89%</td><td class="num">79%</td></tr>
<tr><td class="num">75</td><td class="num">96%</td><td class="num">96%</td><td class="num">90%</td><td class="num">83%</td></tr>
</tbody>
</table>
</div>

<p>To get above 80% the vessel has to start on day 75: five days of delay on everything that follows the geotechnical campaign, decided before anyone knows whether they were needed.</p>

<p>The alternative is to ask what the vessel actually needs on day 70. It does not need the complete geophysical survey: it needs the charts for the first locations it will investigate. If processing delivers the block containing them first, path A finishes six days earlier for that part, and its probability of being ready by day 70 rises from 82 to 97%. In the same way, the permit application can be filed ten days earlier, for an area that contains every possible location rather than for the final list: the probability of path C rises from 80 to 97%.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Action</th><th class="num">A</th><th class="num">B</th><th class="num">C</th><th class="num">Milestone at day 70</th></tr>
</thead>
<tbody>
<tr><td>None</td><td class="num">82%</td><td class="num">86%</td><td class="num">80%</td><td class="num">56%</td></tr>
<tr><td>First-block charts only</td><td class="num">97%</td><td class="num">86%</td><td class="num">80%</td><td class="num">67%</td></tr>
<tr><td>Early application only</td><td class="num">82%</td><td class="num">86%</td><td class="num">97%</td><td class="num">68%</td></tr>
<tr><td>Both</td><td class="num">97%</td><td class="num">86%</td><td class="num">97%</td><td class="num">81%</td></tr>
</tbody>
</table>
</div>

<p>Neither action on its own takes the milestone above 70%: improving one path leaves the weaker of the other two as it was, and in the product it weighs as much as before. Together they bring it to 81% without moving the vessel. The first acts on the critical path; the second on the path with the most float, which a schedule read by margins would not have pointed to.</p>

<p>The rest of the geophysical survey does not stop being a predecessor: it becomes one for locations the vessel will reach weeks later. The merge point does not disappear; it moves to where there is time to absorb a delay. This is also what the GAO recommends: examining activities with many predecessors, to check whether all of them are needed and whether different logic can link some of them to other activities.</p>

<h2>What to ask for in planning</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>A schedule risk analysis, not just a schedule.</strong><span class="t"> For every path feeding a milestone with contractual consequences – a charter, a weather window, a delivery – the minimum, most likely and maximum duration, and what each one depends on.</span></span></li>
  <li><span class="k">02</span><span><strong>The probability stated for the milestone, not for the paths.</strong><span class="t"> The question is with what probability the vessel finds everything ready on the day the charter starts, not whether each path has margin. With the method stated: the product for a few independent paths, a Monte Carlo simulation of the schedule when the paths are many or linked.</span></span></li>
  <li><span class="k">03</span><span><strong>Dependencies between paths declared.</strong><span class="t"> Which paths share a cause of delay – weather, the same vessel, the same processing team – and how they were treated. Treating as independent two paths that are late together lowers the calculated probability; treating them as linked when they are not raises it.</span></span></li>
  <li><span class="k">04</span><span><strong>The milestone's predecessors checked one by one.</strong><span class="t"> For each: is all of it needed, or is part of it enough? A milestone tied to a whole deliverable, when one block of it is enough, adds a path to the merge point for no reason.</span></span></li>
  <li><span class="k">05</span><span><strong>The calculation redone when a path changes.</strong><span class="t"> A delay on a path that had margin moves no date in the schedule, but it lowers the probability at the merge point. That is where it has to be read.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A schedule read one path at a time answers, for each path, the question "is it on time?". At the point where the paths meet, the question changes: not whether each one is on time, but whether all of them are together. Three reassuring answers to the first question can give, to the second, little better than a coin toss.</p>

<h3>References</h3>

<ul>
  <li>U.S. Government Accountability Office, GAO-16-89G, <em>Schedule Assessment Guide: Best Practices for Project Schedules</em>, December 2015: Best Practice 2, section "Path Convergence"; Best Practice 8, section "Merge Bias and Schedule Underestimation".</li>
</ul>

<div class="callout">
  <p>CLEGAR provides project management and technical assurance for offshore campaigns. If you are building the schedule for a campaign with several contractors, or reviewing one you have been given, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'spaziatura-linee',
        'topic': 'geoscience',
        'date': '2026-10-26',
        'slug': {'it': 'spaziatura-delle-linee',
                 'en': 'survey-line-spacing'},
        'title': {
            'it': 'La spaziatura delle linee: la striscia in cui un masso non si vede, con la copertura al 100%',
            'en': 'Line spacing: the strip where a boulder goes unseen at 100% coverage',
        },
        'meta_title': {
            'it': 'La spaziatura delle linee | Insights',
            'en': 'Survey line spacing | Insights',
        },
        'desc': {
            'it': ('Perché un rilievo side scan al 100% di copertura può lasciare un quinto del blocco '
                   'visto solo da troppo vicino, perché stringere le linee non basta, e che cosa scrivere '
                   'nella specifica perché qualcuno copra la striscia sotto ogni linea.'),
            'en': ('Why a side scan survey at 100% coverage can leave a fifth of the block seen only from '
                   'too close, why tightening the lines is not enough, and what to write in the '
                   'specification so that someone covers the strip beneath every line.'),
        },
        'abstract': {
            'it': ('Un masso basso si riconosce dall’ombra, e l’ombra si accorcia avvicinandosi alla '
                   'linea. Con linee a 140 m e la copertura completa, il 20% del blocco è visto solo da '
                   'una distanza a cui un masso di 0,5 m fa un’ombra più corta di 1 m. Non sta fra le '
                   'linee, ma sotto.'),
            'en': ('A low boulder is recognised by its shadow, and the shadow shortens closer to the line. '
                   'With lines 140 m apart and full coverage, 20% of the block is seen only from a distance '
                   'at which a 0.5 m boulder casts a shadow shorter than 1 m. It is not between the lines, '
                   'but beneath them.'),
        },
        'body': {
            'it': """
<p class="lede">La specifica chiede di individuare tutti i massi alti almeno 0,5 m in un blocco destinato alle fondazioni di un parco eolico, con il side scan sonar al 100% di copertura. Il rapporto finale dichiara la copertura raggiunta, e la mappa lo conferma: nessun buco fra una linea e l'altra. Eppure un quinto del blocco è stato visto soltanto in condizioni in cui un masso di quell'altezza difficilmente si riconosce. Quella parte non sta fra le linee, ma sotto.</p>

<p>La percentuale di copertura dice quanta parte del fondale è entrata almeno una volta nella portata del sonar. Non dice a quale distanza dalla linea, ed è la distanza a decidere se un oggetto di una data altezza si vede. Questo articolo mostra dove sta la striscia che la copertura conta come vista, quanto è larga, perché stringere le linee non basta a eliminarla, e che cosa scrivere nella specifica perché qualcuno la copra.</p>

<h2>Un masso basso si riconosce dall'ombra</h2>

<p>Il side scan sonar è trainato a pochi metri dal fondo e guarda di lato. Un masso restituisce un'eco forte, ma un'eco forte la restituisce anche un fondale grossolano: ciò che lo distingue è l'ombra che proietta dalla parte opposta al sonar, dalla cui lunghezza si ricava anche l'altezza. Con il towfish a quota H sul fondo e un oggetto alto h a distanza orizzontale x dalla verticale del towfish, su un fondale piano, l'ombra è lunga:</p>

<p><strong>L = x × h / (H − h)</strong></p>

<p>L'ombra cresce in proporzione alla distanza dalla linea. Lontano dal sonar il suono arriva radente e l'ombra è lunga; vicino alla verticale scende ripido e l'ombra si accorcia fino quasi a sparire. Con il towfish a 7,5 m dal fondo, un masso di 0,5 m proietta:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Distanza dalla linea (m)</th><th class="num">Lunghezza dell'ombra (m)</th></tr>
</thead>
<tbody>
<tr><td class="num">5</td><td class="num">0,36</td></tr>
<tr><td class="num">10</td><td class="num">0,71</td></tr>
<tr><td class="num">14</td><td class="num">1,00</td></tr>
<tr><td class="num">25</td><td class="num">1,79</td></tr>
<tr><td class="num">50</td><td class="num">3,57</td></tr>
<tr><td class="num">75</td><td class="num">5,36</td></tr>
</tbody>
</table>
</div>

<p>A 5 m dalla linea l'ombra di un masso di mezzo metro è lunga 36 cm; sul bordo della portata supera i 5 m. Lo stesso masso, nello stesso rilievo, è evidente o quasi invisibile secondo la linea da cui lo si guarda.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma la geometria è quella di qualsiasi rilievo side scan.</p>

<p>Blocco di 2,8 × 4 km, profondità fra 25 e 45 m. Side scan con portata di 75 m per lato, towfish a 7,5 m dal fondo, velocità di 4 nodi. In gara il contractor ha dichiarato che il proprio interprete riconosce con affidabilità un masso di 0,5 m quando l'ombra è lunga almeno 1 m. Per la formula, l'ombra arriva a 1 m a 14 m dalla linea: entro 14 m per lato, cioè in una striscia larga 28 m centrata su ogni linea, la linea stessa non soddisfa il criterio.</p>

<p>Il contractor pianifica linee distanti 140 m. Le fasce di due linee vicine, larghe 150 m ciascuna, si sovrappongono per 10 m, e la copertura è completa. Ma la striscia sotto ogni linea dista 140 m dalle linee vicine, quasi il doppio della loro portata: nessun'altra linea la vede.</p>

<div class="pull"><strong>20%</strong><span>del blocco visto solo da una distanza a cui un masso di 0,5 m fa un'ombra più corta di 1 m, con la copertura al 100%</span></div>

<p>Sono 28 m ogni 140, cioè 2,24 km² su 11,2.</p>

<h2>Stringere le linee non basta</h2>

<p>La reazione istintiva è ridurre la spaziatura. La tabella mostra che cosa succede:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Spaziatura (m)</th><th class="num">Linee</th><th class="num">Km di linea</th><th class="num">Fascia / spaziatura</th><th class="num">Blocco visto solo da vicino</th></tr>
</thead>
<tbody>
<tr><td class="num">140</td><td class="num">21</td><td class="num">84</td><td class="num">107%</td><td class="num">20%</td></tr>
<tr><td class="num">100</td><td class="num">29</td><td class="num">116</td><td class="num">150%</td><td class="num">28%</td></tr>
<tr><td class="num">70</td><td class="num">41</td><td class="num">164</td><td class="num">214%</td><td class="num">0%</td></tr>
</tbody>
</table>
</div>

<p>A 100 m la parte del blocco vista solo da vicino aumenta invece di diminuire. Il motivo è geometrico: la striscia sotto una linea viene vista da un'altra linea soltanto se quella è entro la sua portata, cioè a non più di 75 m. Finché la spaziatura resta sopra la portata, avvicinare le linee non fa vedere la striscia da lontano: aggiunge strisce, una per linea, sempre larghe 28 m, su intervalli più corti.</p>

<p>Sotto i 75 m il problema sparisce di colpo. Con linee a 70 m ogni punto del blocco si trova a più di 14 m da almeno una linea che lo ha entro la portata: anche il punto sulla verticale di una linea è a 70 m dalle due vicine, dove l'ombra di un masso di 0,5 m è lunga 5 m. I 5 m di margine fra spaziatura e portata assorbono lo scostamento laterale del towfish rispetto alla rotta. È, nei fatti, una copertura al 200%, e costa 164 km di linea invece di 84: il 95% in più.</p>

<h2>Le obiezioni del contractor</h2>

<p>La prima: il bordo della portata è la parte peggiore del sonar, e a 70 m un masso piccolo si perde. Va verificato, non supposto. Con 75 m di portata il sonar può emettere al massimo 10 impulsi al secondo, perché prima di emettere il successivo deve attendere l'eco dal bordo; a 4 nodi la nave avanza di 0,21 m fra un impulso e l'altro. Con un fascio orizzontale di 0,3 gradi, il valore del sonar dell'esempio, l'impronta a 70 m è larga 0,37 m, e un masso di 0,5 m viene colpito da 4 impulsi consecutivi. In questa configurazione il bordo regge; a velocità maggiori o con portate più lunghe il conto va rifatto.</p>

<p>La seconda: il criterio di 1 m è prudente, e un interprete esperto riconosce ombre più corte. Può darsi, e allora la striscia si restringe ma non sparisce: con un'ombra minima di 0,5 m il limite scende a 7 m dalla linea, la striscia a 14 m e, con linee a 140 m, la parte del blocco vista solo da vicino al 10%. Il criterio decide la larghezza della striscia, non la sua esistenza, e per questo va scritto: un contractor che lo dichiara in gara si impegna su una spaziatura, uno che non lo dichiara no.</p>

<p>La terza è la più seria: sulla stessa linea passa anche la nave, e il multibeam vede proprio la striscia sotto la rotta. È vero, ed è una soluzione legittima, a due condizioni. La prima è che la specifica lo dica: se è il multibeam a individuare i massi nella striscia, il suo dato va esaminato a quello scopo e con un criterio, non soltanto grigliato per la batimetria. La seconda è che il multibeam ci riesca alla profondità del blocco. Alla verticale, l'impronta sul fondale di un fascio di 1 grado è larga 0,44 m a 25 m di profondità e 0,79 m a 45 m: nella parte profonda del blocco il masso è più piccolo dell'impronta che dovrebbe rivelarlo. Non vuol dire che non si veda; vuol dire che va dimostrato, per esempio su un oggetto noto alla profondità massima, invece di essere dato per scontato.</p>

<h2>Che cosa dice lo standard</h2>

<p>Molte specifiche di rilievi offshore riprendono il lessico di IHO S-44, che è scritto per la sicurezza della navigazione. Lo standard tiene distinte tre grandezze: la feature detection, cioè la capacità di un sistema di rilevare oggetti di una data dimensione; la feature search, cioè la parte dell'area esplorata con un metodo sistematico per individuare oggetti; e la copertura batimetrica. Della copertura al 100% precisa che non garantisce misure di profondità continue. Della capacità di rilevamento dice che va valutato l'intero sistema – strumenti, metodi, procedure e persone – e non lo strumento da solo. E per l'Exclusive Order, il più severo, prevede una feature search al 200%, che si può ottenere sovrapponendo adeguatamente le linee.</p>

<p>Una percentuale di copertura misura quanta area è stata percorsa, non che cosa vi si sarebbe visto. Lo standard tiene separate le due cose; una specifica che scrive soltanto «100% di copertura» le fonde in una.</p>

<h2>Che cosa chiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>L'oggetto da individuare, con il criterio di riconoscimento.</strong><span class="t"> La dimensione del bersaglio e, per il side scan, la lunghezza minima dell'ombra o il numero di impulsi sull'oggetto che l'interprete considera affidabili. Senza un criterio la spaziatura non si può controllare.</span></span></li>
  <li><span class="k">02</span><span><strong>La spaziatura ricavata dal criterio, non dalla portata.</strong><span class="t"> Il contractor indica a quale distanza dalla linea il criterio smette di essere soddisfatto, e come viene coperta la striscia che resta: da un'altra linea che la abbia entro la portata, o da un altro strumento.</span></span></li>
  <li><span class="k">03</span><span><strong>Se la striscia la copre il multibeam, dichiararlo e dimostrarlo.</strong><span class="t"> Con un criterio di individuazione per il multibeam e una prova sul bersaglio alla profondità massima del blocco, non con la sola batimetria grigliata.</span></span></li>
  <li><span class="k">04</span><span><strong>Quota del towfish e velocità fra i parametri controllati.</strong><span class="t"> La quota decide la larghezza della striscia, la velocità il numero di impulsi sull'oggetto al bordo della portata. Fuori dai valori dichiarati il conto va rifatto.</span></span></li>
  <li><span class="k">05</span><span><strong>Una mappa di rilevabilità oltre a quella di copertura.</strong><span class="t"> Per ogni cella, la distanza maggiore da cui è stata vista entro la portata. Le celle viste solo da vicino sono la striscia di questo articolo, e su una mappa si riconoscono a colpo d'occhio.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>La copertura risponde alla domanda «il sonar è passato di qui?». La specifica ha bisogno della risposta a un'altra: «da qui, un masso di 0,5 m si sarebbe visto?». Nell'esempio le due risposte coincidono sull'80% del blocco e divergono nel 20% che sta esattamente sotto le linee, dove a intuito i dati dovrebbero essere migliori.</p>

<h3>Riferimenti</h3>

<ul>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, edizione 6.2.0, ottobre 2024: glossario (feature detection, feature search, copertura batimetrica), sezione 3.3 sulla valutazione dell'intero sistema, sezioni 3.4 e 3.5 sulla feature search al 200% per sovrapposizione e sulla copertura al 100%, tabella 1.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce QC indipendente e technical assurance su dataset geofisici per sviluppatori, contractor e asset owner dell'offshore. Se state redigendo la specifica di un rilievo, o valutando la proposta tecnica di un contractor, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The specification asks for every boulder at least 0.5 m high to be identified across a block intended for wind farm foundations, with side scan sonar at 100% coverage. The final report states the coverage was achieved, and the map confirms it: no gaps between one line and the next. Yet a fifth of the block was seen only under conditions in which a boulder of that height is hard to recognise. That part is not between the lines, but beneath them.</p>

<p>The coverage percentage says how much of the seabed came within the sonar's range at least once. It does not say at what distance from the line, and distance is what decides whether an object of a given height can be seen. This article shows where the strip that coverage counts as seen lies, how wide it is, why tightening the lines does not remove it, and what to write in the specification so that someone covers it.</p>

<h2>A low boulder is recognised by its shadow</h2>

<p>Side scan sonar is towed a few metres above the seabed and looks sideways. A boulder returns a strong echo, but so does coarse seabed: what sets it apart is the shadow it casts on the side away from the sonar, and the length of that shadow also gives its height. With the towfish at altitude H above the seabed and an object of height h at horizontal distance x from the point beneath the towfish, on a flat seabed, the shadow is:</p>

<p><strong>L = x × h / (H − h)</strong></p>

<p>The shadow grows in proportion to the distance from the line. Far from the sonar the sound arrives at a grazing angle and the shadow is long; close to the vertical it comes down steeply and the shadow shortens until it almost disappears. With the towfish 7.5 m above the seabed, a 0.5 m boulder casts:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Distance from the line (m)</th><th class="num">Shadow length (m)</th></tr>
</thead>
<tbody>
<tr><td class="num">5</td><td class="num">0.36</td></tr>
<tr><td class="num">10</td><td class="num">0.71</td></tr>
<tr><td class="num">14</td><td class="num">1.00</td></tr>
<tr><td class="num">25</td><td class="num">1.79</td></tr>
<tr><td class="num">50</td><td class="num">3.57</td></tr>
<tr><td class="num">75</td><td class="num">5.36</td></tr>
</tbody>
</table>
</div>

<p>Five metres from the line, the shadow of a half-metre boulder is 36 cm long; at the edge of the range it exceeds 5 m. The same boulder, in the same survey, is obvious or nearly invisible depending on the line it is seen from.</p>

<h2>A worked example</h2>

<p>The figures below are synthetic – built to illustrate the mechanism, not taken from real projects – but the geometry is that of any side scan survey.</p>

<p>A block of 2.8 × 4 km, water depths between 25 and 45 m. Side scan with a range of 75 m per side, towfish 7.5 m above the seabed, speed 4 knots. In the tender the contractor stated that its interpreter reliably recognises a 0.5 m boulder when the shadow is at least 1 m long. By the formula, the shadow reaches 1 m at 14 m from the line: within 14 m on each side, that is in a strip 28 m wide centred on every line, the line itself does not meet the criterion.</p>

<p>The contractor plans lines 140 m apart. The swaths of two adjacent lines, 150 m wide each, overlap by 10 m, and coverage is complete. But the strip beneath each line is 140 m from the neighbouring lines, almost twice their range: no other line sees it.</p>

<div class="pull"><strong>20%</strong><span>of the block seen only from a distance at which a 0.5 m boulder casts a shadow shorter than 1 m, at 100% coverage</span></div>

<p>That is 28 m in every 140, or 2.24 km² out of 11.2.</p>

<h2>Tightening the lines is not enough</h2>

<p>The instinctive reaction is to reduce the spacing. The table shows what happens:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Spacing (m)</th><th class="num">Lines</th><th class="num">Line km</th><th class="num">Swath / spacing</th><th class="num">Block seen only from close</th></tr>
</thead>
<tbody>
<tr><td class="num">140</td><td class="num">21</td><td class="num">84</td><td class="num">107%</td><td class="num">20%</td></tr>
<tr><td class="num">100</td><td class="num">29</td><td class="num">116</td><td class="num">150%</td><td class="num">28%</td></tr>
<tr><td class="num">70</td><td class="num">41</td><td class="num">164</td><td class="num">214%</td><td class="num">0%</td></tr>
</tbody>
</table>
</div>

<p>At 100 m the share of the block seen only from close goes up instead of down. The reason is geometric: the strip beneath one line is seen by another line only if that line is within its range, that is no more than 75 m away. As long as the spacing stays above the range, bringing the lines closer does not let anyone see the strip from further away: it adds strips, one per line, still 28 m wide, over shorter intervals.</p>

<p>Below 75 m the problem disappears at once. With lines 70 m apart, every point in the block lies more than 14 m from at least one line that has it within range: even the point directly beneath a line is 70 m from both neighbours, where the shadow of a 0.5 m boulder is 5 m long. The 5 m margin between spacing and range absorbs the towfish's lateral offset from the planned track. In practice it is 200% coverage, and it costs 164 line km instead of 84: 95% more.</p>

<h2>The contractor's objections</h2>

<p>The first: the edge of the range is the worst part of the sonar, and at 70 m a small boulder gets lost. That has to be checked, not assumed. With a 75 m range the sonar can transmit at most 10 pulses per second, because before transmitting the next it has to wait for the echo from the edge; at 4 knots the vessel moves 0.21 m between one pulse and the next. With a horizontal beam of 0.3 degrees, the value of the sonar in the example, the footprint at 70 m is 0.37 m wide, and a 0.5 m boulder is hit by 4 consecutive pulses. In this configuration the edge holds; at higher speeds or with longer ranges the calculation has to be redone.</p>

<p>The second: the 1 m criterion is conservative, and an experienced interpreter recognises shorter shadows. Perhaps, and then the strip narrows but does not disappear: with a minimum shadow of 0.5 m the limit falls to 7 m from the line, the strip to 14 m and, with lines 140 m apart, the share of the block seen only from close to 10%. The criterion decides how wide the strip is, not whether it exists, and that is why it has to be written down: a contractor who states it in the tender commits to a spacing, one who does not, does not.</p>

<p>The third is the most serious: the vessel runs along the same line, and the multibeam sees exactly the strip beneath the track. That is true, and it is a legitimate solution, on two conditions. The first is that the specification says so: if the multibeam is what identifies boulders in the strip, its data has to be examined for that purpose and against a criterion, not just gridded for bathymetry. The second is that the multibeam can do it at the depth of the block. Directly beneath the vessel, the seabed footprint of a 1 degree beam is 0.44 m wide at 25 m depth and 0.79 m at 45 m: in the deeper part of the block the boulder is smaller than the footprint that is supposed to reveal it. That does not mean it cannot be seen; it means it has to be demonstrated, for example on a known object at the maximum depth, rather than taken for granted.</p>

<h2>What the standard says</h2>

<p>Many offshore survey specifications borrow the vocabulary of IHO S-44, which is written for safety of navigation. The standard keeps three quantities apart: feature detection, the ability of a system to detect objects of a defined size; feature search, the extent of the area surveyed with a systematic method of identifying objects; and bathymetric coverage. Of 100% coverage it states that it does not guarantee continuous depth measurements. Of detection ability it says that the entire system has to be assessed – equipment, methods, procedures and personnel – not the instrument alone. And for Exclusive Order, the most demanding, it requires a 200% feature search, which can be achieved by adequately overlapping the lines.</p>

<p>A coverage percentage measures how much area has been run over, not what would have been seen there. The standard keeps the two apart; a specification that says only “100% coverage” merges them into one.</p>

<h2>What to ask for in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The object to be identified, with the recognition criterion.</strong><span class="t"> The target size and, for side scan, the minimum shadow length or the number of pulses on the object that the interpreter considers reliable. Without a criterion the spacing cannot be checked.</span></span></li>
  <li><span class="k">02</span><span><strong>Spacing derived from the criterion, not from the range.</strong><span class="t"> The contractor states at what distance from the line the criterion stops being met, and how the remaining strip is covered: by another line that has it within range, or by another instrument.</span></span></li>
  <li><span class="k">03</span><span><strong>If the multibeam covers the strip, state it and demonstrate it.</strong><span class="t"> With a detection criterion for the multibeam and a test on the target at the maximum depth of the block, not with gridded bathymetry alone.</span></span></li>
  <li><span class="k">04</span><span><strong>Towfish altitude and speed among the controlled parameters.</strong><span class="t"> Altitude decides the width of the strip, speed the number of pulses on the object at the edge of the range. Outside the declared values the calculation has to be redone.</span></span></li>
  <li><span class="k">05</span><span><strong>A detectability map as well as a coverage map.</strong><span class="t"> For each cell, the greatest distance within range from which it was seen. Cells seen only from close are the strip in this article, and on a map they stand out at a glance.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>Coverage answers the question “did the sonar pass over here?”. The specification needs the answer to a different one: “from here, would a 0.5 m boulder have been seen?”. In the example the two answers agree over 80% of the block and diverge over the 20% that lies exactly beneath the lines, where intuition says the data should be best.</p>

<h3>References</h3>

<ul>
  <li>IHO, S-44 <em>Standards for Hydrographic Surveys</em>, Edition 6.2.0, October 2024: glossary (feature detection, feature search, bathymetric coverage), section 3.3 on assessing the entire system, sections 3.4 and 3.5 on 200% feature search by overlap and on 100% coverage, Table 1.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides independent QC and technical assurance on geophysical datasets for offshore developers, contractors and asset owners. If you are drafting a survey specification, or assessing a contractor's technical proposal, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'parere-tecnico-controversia',
        'topic': 'advisory',
        'date': '2026-10-23',
        'slug': {'it': 'parere-tecnico-in-una-controversia',
                 'en': 'technical-opinion-in-a-dispute'},
        'title': {
            'it': 'Il parere tecnico in una controversia: che cosa lo rende utilizzabile',
            'en': 'A technical opinion in a dispute: what makes it usable',
        },
        'meta_title': {
            'it': 'Il parere tecnico in una controversia | Insights',
            'en': 'A technical opinion in a dispute | Insights',
        },
        'desc': {
            'it': ('Perché due periti che applicano lo stesso metodo agli stessi registri arrivano a '
                   'numeri diversi, dove sta la scelta che decide il risultato, e che cosa deve '
                   'contenere un parere perché il tribunale possa usarlo.'),
            'en': ('Why two experts applying the same method to the same records reach different '
                   'figures, where the choice that decides the result lies, and what an opinion must '
                   'contain for the tribunal to be able to use it.'),
        },
        'abstract': {
            'it': ('Il contractor chiede 50 ore per la minore resa dell’aratro in un tratto con massi; '
                   'il consulente del committente risponde 20. Stesso metodo, stessi registri: cambia '
                   'il tratto preso come riferimento. Metà della richiesta misura la differenza fra '
                   'sabbia e argilla, non i massi, e un parere utilizzabile lo mostra.'),
            'en': ('The contractor claims 50 hours for the plough’s lower progress through a section '
                   'with boulders; the client’s expert answers 20. Same method, same records: what '
                   'changes is the section taken as the reference. Half the claim measures the difference '
                   'between sand and clay, not the boulders, and a usable opinion shows it.'),
        },
        'body': {
            'it': """
<p class="lede">Il contractor chiede 50 ore di spread per la minore resa dell'aratro in un tratto di tracciato con massi. Il consulente del committente risponde che le ore sono 20. Davanti al tribunale arbitrale ci sono due numeri ricavati dagli stessi registri, con lo stesso metodo, e nessuno dei due rapporti dice perché differiscono.</p>

<p>Un parere tecnico in una controversia non serve a chi lo commissiona: serve a chi deve decidere, e chi decide di solito non è un tecnico. Un parere che arriva a un numero senza mostrare la scelta da cui il numero dipende lascia il tribunale con due cifre e nessun criterio per preferirne una. Questo articolo prende un caso di perdita di produttività e mostra dove sta quella scelta, quanto pesa, e come si scrive un parere che la mette sul tavolo invece di nasconderla.</p>

<h2>Il metodo è lo stesso, il riferimento no</h2>

<p>Per quantificare una perdita di produttività uno dei metodi più diffusi è il measured mile: si misura la resa in un periodo o in un tratto non disturbato dall'evento contestato, la si confronta con la resa nel tratto disturbato, e la differenza, convertita in ore, è la perdita. La raccomandazione AACE 25R-03 lo descrive come confronto fra periodi disturbati e periodi non disturbati di lavoro simile. Le ultime due parole fanno tutto il lavoro.</p>

<p>Il metodo, infatti, non dice quale tratto è il riferimento. Lo sceglie chi fa il calcolo, e se il tratto scelto differisce da quello disturbato per qualcosa oltre all'evento contestato, la differenza finisce dentro la perdita e viene attribuita all'evento. Due periti che applicano correttamente lo stesso metodo agli stessi registri arrivano a numeri diversi perché hanno scelto riferimenti diversi. Se i rapporti non lo dicono, la controversia sembra una disputa sul metodo, ed è invece una disputa su un tratto di cavo.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma lo schema si ripresenta in ogni richiesta di compenso per perdita di produttività.</p>

<p>Interramento con aratro di un cavo di export lungo un tracciato da KP 0 a KP 44. Fra KP 18 e KP 30 l'aratro incontra massi che il contractor sostiene non prevedibili, e chiede il compenso per la minore resa. Le ore di aratura sono contate allo stesso modo in tutti i tratti: dall'ingresso all'uscita, fermi per la rimozione dei massi compresi, fermi per meteo esclusi.</p>
<div class="tablewrap">
<table>
<thead>
<tr><th>Tratto</th><th>Terreno</th><th>Massi</th><th class="num">Lunghezza (m)</th><th class="num">Ore di aratura</th><th class="num">Resa (m/h)</th></tr>
</thead>
<tbody>
<tr><td>KP 2–8</td><td>sabbia</td><td>no</td><td class="num">6.000</td><td class="num">15</td><td class="num">400</td></tr>
<tr><td>KP 18–30</td><td>argilla consistente</td><td>sì</td><td class="num">12.000</td><td class="num">80</td><td class="num">150</td></tr>
<tr><td>KP 32–38</td><td>argilla consistente</td><td>no</td><td class="num">6.000</td><td class="num">30</td><td class="num">200</td></tr>
<tr><td>KP 38–44</td><td>argilla consistente</td><td>no</td><td class="num">6.000</td><td class="num">25</td><td class="num">240</td></tr>
</tbody>
</table>
</div>

<p>La richiesta del contractor prende come riferimento KP 2–8, il tratto più veloce del tracciato. A 400 m/h i 12.000 m del tratto con massi avrebbero richiesto 30 ore; ne sono servite 80; la perdita richiesta è 50 ore. Il tratto di riferimento però non differisce da quello con massi solo per i massi: è in sabbia, mentre KP 18–30 è in argilla consistente, la stessa unità del ground model che si ritrova fra KP 32 e KP 44 senza massi.</p>

<p>Rifacendo il calcolo con gli stessi registri, e cambiando soltanto il tratto di riferimento, si ottiene questo.</p>
<div class="tablewrap">
<table>
<thead>
<tr><th>Tratto di riferimento</th><th class="num">Resa (m/h)</th><th class="num">Ore attese per 12.000 m</th><th class="num">Ore perse</th></tr>
</thead>
<tbody>
<tr><td>KP 2–8, sabbia (richiesta del contractor)</td><td class="num">400</td><td class="num">30</td><td class="num">50</td></tr>
<tr><td>KP 32–38, argilla</td><td class="num">200</td><td class="num">60</td><td class="num">20</td></tr>
<tr><td>KP 38–44, argilla</td><td class="num">240</td><td class="num">50</td><td class="num">30</td></tr>
<tr><td>KP 32–44, argilla, i due tratti insieme</td><td class="num">218</td><td class="num">55</td><td class="num">25</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>25 ore</strong><span>delle 50 richieste misurano la differenza fra sabbia e argilla, non i massi</span></div>

<p>Con i due tratti in argilla presi insieme, 12.000 m in 55 ore, la perdita attribuibile ai massi è 25 ore: la metà della richiesta. L'altra metà è la differenza di resa fra sabbia e argilla, che con i massi non ha niente a che fare. Presi uno per uno, i tratti in argilla danno 20 e 30 ore. È questo intervallo, non un numero solo, il risultato che un parere utilizzabile consegna, insieme alla ragione per cui il riferimento in sabbia ne sta fuori.</p>

<h2>Il controllo incrociato</h2>

<p>Un risultato ricavato da un confronto fra tratti si può controllare con un dato che non dipende dal confronto. I rapporti giornalieri registrano 17 ore di fermo dell'aratro per la rimozione di massi fra KP 18 e KP 30. Sono un minimo, non il totale: i massi rallentano l'aratro anche fra un fermo e l'altro. L'intervallo da 20 a 30 ore sta sopra quel minimo, come deve. Le 50 ore richieste vorrebbero dire che, oltre alle 17 ore di fermo, i massi hanno rallentato l'avanzamento per altre 33 ore – mentre la differenza di terreno spiega quella parte senza bisogno dei massi.</p>

<h2>Le obiezioni che arriveranno</h2>

<p>La prima, del contractor: l'argilla fra KP 18 e KP 30 è più dura di quella fra KP 32 e KP 44, quindi il riferimento in argilla è troppo favorevole. È una questione di fatto, e il parere la tratta come tale: confronta i dati del site investigation nei tre tratti e dice se li distinguono. Se non li distinguono, l'obiezione resta un'affermazione. Se li distinguono, l'intervallo si allarga – ma qualunque riferimento in argilla dà una resa lontana dai 400 m/h della sabbia, e la conclusione resta: una parte consistente della richiesta non dipende dai massi.</p>

<p>La seconda arriva dall'altra parte, ed è un limite del riferimento in argilla: i tratti fra KP 32 e KP 44 sono stati arati dopo quello con i massi, con una squadra che aveva più pratica del terreno. Se l'effetto di apprendimento c'è, rende il riferimento più veloce e la perdita calcolata più alta, quindi gioca a favore di chi chiede il compenso. Il parere lo dichiara, con il verso dell'errore: un'incertezza dichiarata con la sua direzione si può pesare, una taciuta si scopre in udienza.</p>

<p>La terza: il measured mile è un metodo riconosciuto, quindi il risultato del contractor è corretto. Il metodo è riconosciuto, ed è proprio per questo che la discussione non deve vertere sul metodo. Il risultato dipende dalla somiglianza fra i tratti confrontati, che non è una proprietà del metodo ma una scelta di chi lo applica, e va motivata come ogni altro dato del calcolo.</p>

<h2>Che cosa il parere non decide</h2>

<p>Il parere non stabilisce se i massi fossero prevedibili, né a chi spetti il rischio del terreno: quelle sono questioni di contratto, e le decide il tribunale. Il parere fornisce i numeri per ciascuna risposta possibile. Se il rischio dei massi è del committente, la perdita è da 20 a 30 ore. Se il contractor sostiene che anche l'argilla era imprevedibile, quella è un'altra richiesta, con un altro fondamento contrattuale, e va dimostrata a parte – non si può farla entrare per la porta del measured mile.</p>

<p>Le IBA Rules sull'assunzione delle prove nell'arbitrato internazionale chiedono al rapporto del perito di parte, fra l'altro, la descrizione delle istruzioni ricevute, i fatti su cui si basa, e i metodi, le prove e le informazioni usati per arrivare alle conclusioni, con i documenti su cui si fonda. Un parere può contenere tutte quelle voci e tacere comunque quale tratto ha usato come riferimento e perché: la lista è rispettata, e il tribunale resta senza un criterio.</p>

<h2>Che cosa rende un parere utilizzabile</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La domanda, scritta.</strong><span class="t"> Quante ore di aratura sono attribuibili ai massi fra KP 18 e KP 30, e non «quanto vale la richiesta». Un parere che risponde a una domanda più larga di quella posta finisce per decidere questioni di contratto che non gli competono.</span></span></li>
  <li><span class="k">02</span><span><strong>I dati e la loro definizione.</strong><span class="t"> Quali registri, quali tratti, e come sono contate le ore – fermi compresi o esclusi – in modo identico per tutti i tratti confrontati. Senza la definizione, due rese non si confrontano.</span></span></li>
  <li><span class="k">03</span><span><strong>La scelta che decide il risultato, con le alternative.</strong><span class="t"> Il tratto di riferimento, la ragione della scelta, e il risultato che darebbero gli altri tratti candidati. È la tabella che permette al tribunale di vedere dove stanno i due periti e perché.</span></span></li>
  <li><span class="k">04</span><span><strong>Un controllo indipendente dal confronto.</strong><span class="t"> Le ore di fermo registrate, o un altro dato che non dipende dalla scelta del riferimento. Se il risultato sta fuori dai limiti che quel dato impone, il riferimento è sbagliato.</span></span></li>
  <li><span class="k">05</span><span><strong>Le incertezze con il loro verso.</strong><span class="t"> L'effetto di apprendimento, le differenze di terreno non risolte dai dati: per ciascuna, se fa crescere o calare la perdita calcolata. Un intervallo con le sue ragioni regge in udienza meglio di un numero solo.</span></span></li>
</ul>

<p>C'è infine una condizione che si pone prima, nella specifica, e non a controversia aperta: il rapporto giornaliero deve registrare per ogni turno il KP di inizio e di fine e le ore di aratura, con i fermi classificati per causa. Senza quei registri non c'è measured mile possibile, né per chi chiede né per chi risponde.</p>

<h2>Il punto di fondo</h2>

<p>Nell'esempio la richiesta e la risposta usano lo stesso metodo e gli stessi registri, e differiscono di un fattore due e mezzo per una sola scelta: quale tratto rappresenta il lavoro non disturbato. Un parere che mostra quella scelta, le alternative e il loro effetto dà al tribunale un criterio. Uno che la nasconde gli dà soltanto un altro numero.</p>

<p>Davanti a qualunque parere tecnico, il proprio o quello di controparte, la domanda da porre è quindi: quale scelta, se fosse fatta diversamente, cambierebbe il risultato – e il parere lo dice?</p>

<h3>Riferimenti</h3>

<ul>
  <li>AACE International, Recommended Practice 25R-03, <em>Estimating Lost Labor Productivity in Construction Claims</em> (2004): classifica i metodi di stima della perdita di produttività per affidabilità; il measured mile confronta periodi disturbati e non disturbati di lavoro simile.</li>
  <li>International Bar Association, <em>IBA Rules on the Taking of Evidence in International Arbitration</em>, adottate il 17 dicembre 2020, articolo 5.2: contenuto del rapporto del perito di parte.</li>
</ul>

<div class="callout">
  <p>CLEGAR redige pareri tecnici indipendenti su progetti marini e offshore, e rilegge quelli di controparte cercando la scelta da cui dipende il risultato. Se avete davanti una richiesta di compenso, o dovete impostare i registri che la renderanno discutibile sui fatti, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The contractor claims 50 hours of spread time for the plough's lower progress through a section of route with boulders. The client's expert answers that the hours are 20. Before the arbitral tribunal there are two figures drawn from the same records, with the same method, and neither report says why they differ.</p>

<p>A technical opinion in a dispute does not serve whoever commissions it: it serves whoever has to decide, and whoever decides is usually not a technician. An opinion that reaches a figure without showing the choice the figure depends on leaves the tribunal with two numbers and no criterion for preferring one. This article takes a lost productivity case and shows where that choice lies, how much it weighs, and how to write an opinion that puts it on the table instead of hiding it.</p>

<h2>The method is the same, the reference is not</h2>

<p>To quantify lost productivity, one of the most widely used methods is the measured mile: progress is measured over a period or section not disturbed by the disputed event, it is compared with progress in the disturbed section, and the difference, converted into hours, is the loss. AACE Recommended Practice 25R-03 describes it as a comparison between impacted and unimpacted periods of similar work. The last two words do all the work.</p>

<p>The method does not say which section is the reference. Whoever does the calculation chooses it, and if the chosen section differs from the disturbed one in anything besides the disputed event, that difference ends up inside the loss and is attributed to the event. Two experts correctly applying the same method to the same records reach different figures because they chose different references. If the reports do not say so, the dispute looks like an argument about method, when it is in fact an argument about a stretch of cable.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the pattern recurs in every claim for lost productivity.</p>

<p>Plough burial of an export cable along a route from KP 0 to KP 44. Between KP 18 and KP 30 the plough meets boulders which the contractor maintains were unforeseeable, and it claims compensation for the lower progress. Ploughing hours are counted the same way in every section: from entry to exit, stops for boulder removal included, weather stops excluded.</p>
<div class="tablewrap">
<table>
<thead>
<tr><th>Section</th><th>Soil</th><th>Boulders</th><th class="num">Length (m)</th><th class="num">Ploughing hours</th><th class="num">Progress (m/h)</th></tr>
</thead>
<tbody>
<tr><td>KP 2–8</td><td>sand</td><td>no</td><td class="num">6,000</td><td class="num">15</td><td class="num">400</td></tr>
<tr><td>KP 18–30</td><td>stiff clay</td><td>yes</td><td class="num">12,000</td><td class="num">80</td><td class="num">150</td></tr>
<tr><td>KP 32–38</td><td>stiff clay</td><td>no</td><td class="num">6,000</td><td class="num">30</td><td class="num">200</td></tr>
<tr><td>KP 38–44</td><td>stiff clay</td><td>no</td><td class="num">6,000</td><td class="num">25</td><td class="num">240</td></tr>
</tbody>
</table>
</div>

<p>The contractor's claim takes KP 2–8, the fastest section of the route, as its reference. At 400 m/h the 12,000 m of the boulder section would have taken 30 hours; they took 80; the claimed loss is 50 hours. But the reference section does not differ from the boulder section only in the boulders: it is in sand, while KP 18–30 is in stiff clay, the same ground model unit found between KP 32 and KP 44 without boulders.</p>

<p>Redoing the calculation with the same records, and changing only the reference section, gives this.</p>
<div class="tablewrap">
<table>
<thead>
<tr><th>Reference section</th><th class="num">Progress (m/h)</th><th class="num">Expected hours for 12,000 m</th><th class="num">Hours lost</th></tr>
</thead>
<tbody>
<tr><td>KP 2–8, sand (contractor's claim)</td><td class="num">400</td><td class="num">30</td><td class="num">50</td></tr>
<tr><td>KP 32–38, clay</td><td class="num">200</td><td class="num">60</td><td class="num">20</td></tr>
<tr><td>KP 38–44, clay</td><td class="num">240</td><td class="num">50</td><td class="num">30</td></tr>
<tr><td>KP 32–44, clay, both sections together</td><td class="num">218</td><td class="num">55</td><td class="num">25</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>25 hours</strong><span>of the 50 claimed measure the difference between sand and clay, not the boulders</span></div>

<p>With the two clay sections taken together, 12,000 m in 55 hours, the loss attributable to the boulders is 25 hours: half the claim. The other half is the difference in progress between sand and clay, which has nothing to do with the boulders. Taken one at a time, the clay sections give 20 and 30 hours. That range, not a single figure, is the result a usable opinion delivers, together with the reason the sand reference falls outside it.</p>

<h2>The cross-check</h2>

<p>A result drawn from a comparison between sections can be checked against a fact that does not depend on the comparison. The daily reports record 17 hours of plough stops for boulder removal between KP 18 and KP 30. They are a floor, not the total: boulders slow the plough between one stop and the next as well. The range of 20 to 30 hours sits above that floor, as it should. The 50 hours claimed would mean that, on top of the 17 hours of stops, the boulders slowed progress by another 33 hours – while the difference in soil explains that part without any need for the boulders.</p>

<h2>The objections that will come</h2>

<p>The first, from the contractor: the clay between KP 18 and KP 30 is stiffer than between KP 32 and KP 44, so the clay reference is too favourable. It is a question of fact, and the opinion treats it as one: it compares the site investigation data in the three sections and says whether they tell them apart. If they do not, the objection remains an assertion. If they do, the range widens – but any clay reference gives progress far from the 400 m/h of the sand, and the conclusion stands: a substantial part of the claim does not depend on the boulders.</p>

<p>The second comes from the other side, and is a limit of the clay reference: the sections between KP 32 and KP 44 were ploughed after the boulder section, by a crew with more practice in that ground. If the learning effect is there, it makes the reference faster and the calculated loss higher, so it works in favour of the claimant. The opinion states it, with the direction of the error: an uncertainty stated with its direction can be weighed; one left unsaid is discovered at the hearing.</p>

<p>The third: the measured mile is a recognised method, so the contractor's result is correct. The method is recognised, and that is exactly why the argument should not be about the method. The result depends on how similar the compared sections are, which is not a property of the method but a choice of whoever applies it, and it has to be justified like any other input to the calculation.</p>

<h2>What the opinion does not decide</h2>

<p>The opinion does not establish whether the boulders were foreseeable, nor who bears the ground risk: those are contractual questions, and the tribunal decides them. The opinion provides the figures for each possible answer. If the boulder risk lies with the client, the loss is 20 to 30 hours. If the contractor maintains that the clay too was unforeseeable, that is a different claim, on a different contractual basis, and has to be proven separately – it cannot be brought in through the door of the measured mile.</p>

<p>The IBA Rules on the Taking of Evidence in International Arbitration require a party-appointed expert's report to contain, among other things, a description of the instructions received, the facts on which it is based, and the methods, evidence and information used in arriving at the conclusions, with the documents it relies on. An opinion can contain every one of those items and still not say which section it used as the reference and why: the list is satisfied, and the tribunal is left without a criterion.</p>

<h2>What makes an opinion usable</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The question, in writing.</strong><span class="t"> How many ploughing hours are attributable to the boulders between KP 18 and KP 30, not "what is the claim worth". An opinion that answers a wider question than the one asked ends up deciding contractual matters that are not its to decide.</span></span></li>
  <li><span class="k">02</span><span><strong>The data and their definition.</strong><span class="t"> Which records, which sections, and how the hours are counted – stops included or excluded – identically for every section compared. Without the definition, two progress rates cannot be compared.</span></span></li>
  <li><span class="k">03</span><span><strong>The choice that decides the result, with the alternatives.</strong><span class="t"> The reference section, the reason for choosing it, and the result the other candidate sections would give. It is the table that lets the tribunal see where the two experts stand and why.</span></span></li>
  <li><span class="k">04</span><span><strong>A check independent of the comparison.</strong><span class="t"> The recorded stop hours, or another fact that does not depend on the choice of reference. If the result falls outside the limits that fact sets, the reference is wrong.</span></span></li>
  <li><span class="k">05</span><span><strong>The uncertainties with their direction.</strong><span class="t"> The learning effect, the ground differences the data do not resolve: for each, whether it raises or lowers the calculated loss. A range with its reasons holds up at a hearing better than a single figure.</span></span></li>
</ul>

<p>Finally, there is a condition that is set earlier, in the specification, and not once the dispute is open: the daily report must record for every shift the start and end KP and the ploughing hours, with stops classified by cause. Without those records no measured mile is possible, either for the claimant or for the respondent.</p>

<h2>The underlying point</h2>

<p>In the example the claim and the response use the same method and the same records, and differ by a factor of two and a half because of a single choice: which section represents undisturbed work. An opinion that shows that choice, the alternatives and their effect gives the tribunal a criterion. One that hides it gives it only another number.</p>

<p>Faced with any technical opinion, one's own or the other side's, the question to ask is therefore: which choice, if made differently, would change the result – and does the opinion say so?</p>

<h3>References</h3>

<ul>
  <li>AACE International, Recommended Practice 25R-03, <em>Estimating Lost Labor Productivity in Construction Claims</em> (2004): ranks the methods for estimating lost productivity by reliability; the measured mile compares impacted and unimpacted periods of similar work.</li>
  <li>International Bar Association, <em>IBA Rules on the Taking of Evidence in International Arbitration</em>, adopted on 17 December 2020, Article 5.2: contents of the party-appointed expert's report.</li>
</ul>

<div class="callout">
  <p>CLEGAR prepares independent technical opinions on marine and offshore projects, and reviews those of the other side looking for the choice the result depends on. If you are facing a claim, or need to set up the records that will let it be argued on the facts, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'rappresentante-a-bordo',
        'topic': 'owners',
        'date': '2026-10-21',
        'slug': {'it': 'che-cosa-decide-il-rappresentante-a-bordo',
                 'en': 'what-the-client-representative-decides-on-board'},
        'title': {
            'it': 'Che cosa decide in giornata un rappresentante a bordo: il tratto da rifare prima di lasciare l’area',
            'en': 'What a client representative decides on board within the day: the segment to rerun before leaving the area',
        },
        'meta_title': {
            'it': 'Che cosa decide il rappresentante a bordo | Insights',
            'en': 'What the client representative decides on board | Insights',
        },
        'desc': {
            'it': ('Perché la decisione su un tratto di dato fuori specifica costa meno se si prende '
                   'in giornata, che cosa si verifica a bordo prima di accettare una promessa di '
                   'post-processing, e che cosa scrivere nella specifica.'),
            'en': ('Why a decision on a segment of out-of-specification data costs less when it is '
                   'taken within the day, what is checked on board before accepting a promise of '
                   'post-processing, and what to write in the specification.'),
        },
        'abstract': {
            'it': ('Per diciotto minuti il posizionamento perde le correzioni, e il contractor assicura '
                   'che il post-processing recupererà il tratto. Rifarlo subito costa 1,3 ore di nave; '
                   'rifarlo dopo aver atteso il risultato ne costa 4,5. A bordo la scelta non si prende '
                   'a intuito: dipende da un dato che si controlla in pochi minuti.'),
            'en': ('For eighteen minutes the positioning loses its corrections, and the contractor '
                   'assures that post-processing will recover the segment. Rerunning it at once costs '
                   '1.3 vessel hours; rerunning it after waiting for the result costs 4.5. On board the '
                   'choice is not a hunch: it turns on a fact that can be checked in minutes.'),
        },
        'body': {
            'it': """
<p class="lede">Alle 14:10 il sistema di posizionamento perde le correzioni in tempo reale, e le riacquista alle 14:28. Il contractor comunica che il tratto verrà recuperato in post-processing e propone di proseguire. Il rappresentante del committente a bordo ha davanti una decisione che nessuno a terra prenderà al suo posto, perché quando a terra se ne parlerà la nave sarà altrove.</p>

<p>Di un rappresentante a bordo si descrivono di solito i compiti: controfirmare il rapporto giornaliero, assistere alle calibrazioni, seguire il QC dei dati. Si dice meno che cosa può decidere, e quanto costa una decisione rinviata. Questo articolo prende un caso solo e lo segue fino in fondo: un tratto di linea fuori specifica, e la scelta fra rifarlo subito e aspettare che il post-processing lo recuperi.</p>

<h2>Perché la decisione ha una scadenza</h2>

<p>Il costo di rifare un tratto di linea non è fisso. È il tempo per acquisirlo più il tempo per tornarci, e il secondo termine cresce man mano che la nave si allontana. Alla fine della linea il tratto è a pochi chilometri; un giorno dopo la nave lavora su un altro blocco del corridoio; dopo la smobilitazione rifarlo richiede una nave in mare apposta, e di solito non si rifà.</p>

<p>Il risultato del post-processing, invece, arriva tardi per costruzione. Un post-processing PPP si basa su orbite e orologi precisi dei satelliti: i prodotti rapid dell'International GNSS Service (IGS) sono disponibili circa 17 ore dopo la fine del giorno UTC, i final circa 13 giorni dopo la fine della settimana. Esistono prodotti più rapidi, anche commerciali, e metodi che non ne dipendono, ma il risultato arriva comunque ore dopo la fine della linea, non prima. Chi aspetta di sapere se il recupero è riuscito decide quando rifare il tratto costa già di più.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma la situazione si ripresenta in ogni campagna che lavora con correzioni in tempo reale.</p>

<p>Rilievo di un corridoio di cavo con multibeam a scafo, acquisito a 4 nodi, cioè 7,408 km/h. La specifica chiede un'incertezza orizzontale di posizionamento non superiore a 1,0 m al 95%. Dalle 14:10 alle 14:28 il sistema perde le correzioni e l'incertezza stimata dal sistema stesso sale a 2,5 m: diciotto minuti di linea, 18 / 60 × 7,408 = 2,2 km di dato fuori specifica.</p>

<p>Per rifarlo si acquisisce il tratto con 0,5 km di sovrapposizione a ciascun capo, 3,2 km in tutto, che a 4 nodi richiedono 0,43 ore. A questo si aggiungono un line turn con run-in, 0,25 ore, e il transito di andata e ritorno a 10 nodi, cioè 18,52 km/h. Alla fine della linea la nave è a 6 km dal tratto. Trenta ore dopo, quando nell'esempio il contractor consegna il tratto rielaborato, la nave lavora su un blocco a 35 km.</p>
<div class="tablewrap">
<table>
<thead>
<tr><th>Voce</th><th class="num">Subito, a fine linea</th><th class="num">Dopo 30 ore</th></tr>
</thead>
<tbody>
<tr><td>Distanza dal tratto (km)</td><td class="num">6</td><td class="num">35</td></tr>
<tr><td>Transito andata e ritorno a 10 nodi (h)</td><td class="num">0,65</td><td class="num">3,78</td></tr>
<tr><td>Line turn e run-in (h)</td><td class="num">0,25</td><td class="num">0,25</td></tr>
<tr><td>Tratto di 3,2 km a 4 nodi (h)</td><td class="num">0,43</td><td class="num">0,43</td></tr>
<tr><td>Tempo nave per rifare il tratto (h)</td><td class="num">1,33</td><td class="num">4,46</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>4,5 ore</strong><span>di nave per rifare il tratto dopo aver atteso il post-processing, contro 1,3 decidendo a fine linea</span></div>

<p>Aspettare non costa sempre 4,5 ore: le costa solo se il recupero non riesce. Se riesce, il tratto è buono e non si rifà niente. Il confronto corretto è quindi fra 1,33 ore certe e 4,46 ore moltiplicate per la probabilità che il recupero fallisca. Le due quantità si equivalgono quando quella probabilità vale 1,33 / 4,46, circa il 30%. Sopra il 30% conviene rifare subito, sotto conviene aspettare.</p>

<h2>Che cosa si controlla in pochi minuti</h2>

<p>Nessuno a bordo sa stimare una probabilità di recupero con quella precisione, e non serve. La probabilità dipende in larga parte da un fatto che si verifica subito: se il ricevitore ha registrato le osservazioni grezze per tutto l'intervallo, con un margine prima e dopo. Il post-processing lavora su quelle. Se mancano, o hanno buchi proprio nei diciotto minuti, non c'è niente da rielaborare e la probabilità di fallimento è uno: il tratto va rifatto adesso.</p>

<p>Se le osservazioni ci sono e sono continue, la probabilità scende molto, e aspettare diventa ragionevole – a una condizione: che il risultato arrivi mentre la nave è ancora vicina. È lì che una decisione presa in giornata diventa una scadenza, e non un atto di fiducia.</p>

<p>La verifica richiede al contractor pochi minuti: l'elenco dei file grezzi del ricevitore con orario di inizio e di fine. È una domanda che il rappresentante può fare prima che la nave lasci la linea, e la risposta decide la questione meglio di qualunque stima.</p>

<h2>Le obiezioni che arriveranno</h2>

<p>La prima: il post-processing recupera sempre questi tratti. Spesso è vero, e l'esempio non lo nega: con le osservazioni grezze registrate, aspettare è la scelta più economica. L'obiezione però risponde a un'altra domanda. La questione a bordo non è se il recupero di solito riesca, ma se in questo intervallo esistono i dati che lo rendono possibile – e la risposta si può avere prima di decidere.</p>

<p>La seconda: con prodotti più rapidi il risultato arriva in poche ore. In quel caso la nave è più vicina, il costo dell'attesa scende, e aspettare conviene più spesso. È un motivo in più per scrivere la scadenza nella specifica: a decidere quanto costa aspettare non è il metodo di elaborazione, ma il momento in cui il risultato arriva rispetto alla posizione della nave.</p>

<p>La terza: il rappresentante non ha l'autorità per ordinare lavoro aggiuntivo, che è una variazione e si decide a terra. È corretto, ed è la ragione per cui la decisione va preparata nel contratto. Se la specifica stabilisce che il dato fuori criterio si rifà prima di lasciare l'area, il rappresentante non ordina niente: applica una regola già firmata. Chi paga le ore del reline è una questione di contratto, come per ogni altra categoria di tempo nave – l'articolo sulla classificazione del tempo nave tratta proprio quella. Qui conta un'altra cosa: se il recupero fallisce, le 3,1 ore di differenza si perdono, a carico di chiunque siano.</p>

<h2>Che cosa resta a terra</h2>

<p>L'esempio mostra la distinzione che vale anche per il resto del lavoro di un rappresentante. A bordo si decide ciò che si confronta con un criterio scritto e si verifica sul posto: un dato rispetto a una soglia, la presenza dei file da cui dipende una promessa, una scadenza rispetto alla posizione della nave. A terra si decide ciò che cambia lo scope, il costo o il programma oltre quanto il contratto ha previsto. Una specifica che non traccia questo confine lascia il rappresentante a scegliere fra due errori: decidere ciò che non gli compete, o rinviare a terra ciò che a terra arriva troppo tardi.</p>

<h2>Cosa richiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Il criterio di accettazione misurabile a bordo.</strong><span class="t"> Una soglia sull'incertezza di posizionamento che il sistema registra in continuo, non un giudizio da formulare a fine campagna. Se il criterio si verifica solo in ufficio, a bordo non c'è niente da decidere.</span></span></li>
  <li><span class="k">02</span><span><strong>La regola sul dato fuori criterio.</strong><span class="t"> Si rifà prima di lasciare l'area, salvo che il contractor dimostri il recupero entro una scadenza fissata. Con la regola scritta, il reline non è una variazione ma l'applicazione del contratto.</span></span></li>
  <li><span class="k">03</span><span><strong>La scadenza legata alla posizione della nave.</strong><span class="t"> Il risultato del post-processing va consegnato prima che la nave si sposti oltre una distanza, o un numero di ore, indicati nella specifica. Una scadenza fissata alla consegna finale equivale a non averne una.</span></span></li>
  <li><span class="k">04</span><span><strong>La registrazione continua delle osservazioni grezze.</strong><span class="t"> Per tutta l'acquisizione, con l'elenco dei file e dei loro orari disponibile al rappresentante su richiesta. È la condizione da cui dipende ogni promessa di recupero.</span></span></li>
  <li><span class="k">05</span><span><strong>Il confine fra ciò che si decide a bordo e ciò che va a terra.</strong><span class="t"> Scritto, con il nome di chi a terra risponde e il tempo entro cui risponde. Una decisione rinviata senza un tempo di risposta diventa una decisione presa dal programma della nave.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Il valore di un rappresentante a bordo non sta nelle firme, ma nelle decisioni che si possono prendere solo mentre la nave è ancora lì. Nell'esempio la stessa decisione costa 1,3 ore a fine linea e 4,5 trenta ore dopo, e il dato che la risolve – le osservazioni grezze registrate o no – è disponibile in pochi minuti.</p>

<p>Per ogni promessa di recupero che arriva a bordo la domanda da porre è quindi questa: da quali dati dipende, esistono già, e quando sapremo se ha funzionato rispetto a dove sarà la nave?</p>

<h3>Riferimenti</h3>

<ul>
  <li>International GNSS Service (IGS), pagina dei prodotti: orbite e orologi rapid disponibili circa 17 ore dopo la fine del giorno UTC precedente; final generati settimanalmente, circa 13 giorni dopo la fine della settimana di soluzione.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce rappresentanti del committente a bordo e prepara le specifiche che danno loro un criterio da applicare in giornata. Se state impostando una campagna, o definendo che cosa il vostro rappresentante potrà decidere in mare, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">At 14:10 the positioning system loses its real-time corrections, and regains them at 14:28. The contractor reports that the segment will be recovered in post-processing and proposes to carry on. The client representative on board faces a decision nobody ashore will take for them, because by the time it is discussed ashore the vessel will be elsewhere.</p>

<p>The duties of a representative on board are usually listed: countersigning the daily report, witnessing calibrations, following data QC. Less is said about what they can decide, and what a deferred decision costs. This article takes a single case and follows it through: a segment of line out of specification, and the choice between rerunning it at once and waiting for post-processing to recover it.</p>

<h2>Why the decision has a deadline</h2>

<p>The cost of rerunning a segment of line is not fixed. It is the time to acquire it plus the time to get back to it, and the second term grows as the vessel moves away. At the end of the line the segment is a few kilometres off; a day later the vessel is working another block of the corridor; after demobilisation, rerunning it takes a vessel sent out for the purpose, and usually it is not rerun.</p>

<p>The post-processing result, on the other hand, comes late by construction. PPP post-processing relies on precise satellite orbits and clocks: the rapid products of the International GNSS Service (IGS) are available about 17 hours after the end of the UTC day, the final ones about 13 days after the end of the week. Faster products exist, commercial ones included, and methods that do not depend on them, but the result still comes hours after the end of the line, not before. Whoever waits to learn whether the recovery worked decides when rerunning the segment already costs more.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the situation recurs in every campaign working with real-time corrections.</p>

<p>A cable corridor survey with hull-mounted multibeam, acquired at 4 knots, that is 7.408 km/h. The specification requires a horizontal positioning uncertainty no greater than 1.0 m at 95%. From 14:10 to 14:28 the system loses its corrections and the uncertainty it estimates rises to 2.5 m: eighteen minutes of line, 18 / 60 × 7.408 = 2.2 km of data out of specification.</p>

<p>To rerun it, the segment is acquired with 0.5 km of overlap at each end, 3.2 km in all, which at 4 knots takes 0.43 hours. To that are added a line turn with run-in, 0.25 hours, and the transit there and back at 10 knots, that is 18.52 km/h. At the end of the line the vessel is 6 km from the segment. Thirty hours later, when in the example the contractor delivers the reprocessed segment, the vessel is working a block 35 km away.</p>
<div class="tablewrap">
<table>
<thead>
<tr><th>Item</th><th class="num">At once, end of line</th><th class="num">After 30 hours</th></tr>
</thead>
<tbody>
<tr><td>Distance from the segment (km)</td><td class="num">6</td><td class="num">35</td></tr>
<tr><td>Transit there and back at 10 knots (h)</td><td class="num">0.65</td><td class="num">3.78</td></tr>
<tr><td>Line turn and run-in (h)</td><td class="num">0.25</td><td class="num">0.25</td></tr>
<tr><td>Segment of 3.2 km at 4 knots (h)</td><td class="num">0.43</td><td class="num">0.43</td></tr>
<tr><td>Vessel time to rerun the segment (h)</td><td class="num">1.33</td><td class="num">4.46</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>4.5 hours</strong><span>of vessel time to rerun the segment after waiting for post-processing, against 1.3 when decided at the end of the line</span></div>

<p>Waiting does not always cost 4.5 hours: it costs them only if the recovery fails. If it succeeds, the segment is good and nothing is rerun. The right comparison is therefore between 1.33 certain hours and 4.46 hours multiplied by the probability that the recovery fails. The two are equal when that probability is 1.33 / 4.46, about 30%. Above 30% rerunning at once pays, below it waiting does.</p>

<h2>What can be checked in minutes</h2>

<p>Nobody on board can estimate a recovery probability that precisely, and there is no need to. The probability depends largely on a fact that can be checked at once: whether the receiver logged raw observations for the whole interval, with a margin before and after. Post-processing works on those. If they are missing, or have gaps in exactly those eighteen minutes, there is nothing to reprocess and the probability of failure is one: the segment is rerun now.</p>

<p>If the observations are there and continuous, the probability drops sharply, and waiting becomes reasonable – on one condition: that the result arrives while the vessel is still close. That is where a decision taken within the day becomes a deadline, and not an act of trust.</p>

<p>The check takes the contractor a few minutes: the list of the receiver's raw files with their start and end times. It is a question the representative can ask before the vessel leaves the line, and the answer settles the matter better than any estimate.</p>

<h2>The objections that will come</h2>

<p>The first: post-processing always recovers these segments. Often true, and the example does not deny it: with raw observations logged, waiting is the cheaper choice. But the objection answers another question. The question on board is not whether recovery usually works, but whether, for this interval, the data that make it possible exist – and that can be answered before deciding.</p>

<p>The second: with faster products the result comes in a few hours. In that case the vessel is closer, the cost of waiting falls, and waiting pays more often. All the more reason to write the deadline into the specification: what sets the cost of waiting is not the processing method, but when the result arrives relative to where the vessel is.</p>

<p>The third: the representative has no authority to order additional work, which is a variation and is decided ashore. Correct, and it is why the decision has to be prepared in the contract. If the specification states that out-of-criterion data are rerun before leaving the area, the representative orders nothing: they apply a rule already signed. Who pays for the reline hours is a matter of contract, as for any other category of vessel time – the article on classifying vessel time deals with exactly that. What matters here is something else: if the recovery fails, the 3.1 hours of difference are lost, whoever bears them.</p>

<h2>What stays ashore</h2>

<p>The example shows the line that holds for the rest of a representative's work too. On board, what is decided is what can be compared with a written criterion and checked on the spot: a figure against a threshold, the presence of the files a promise depends on, a deadline against the vessel's position. Ashore, what is decided is what changes scope, cost or schedule beyond what the contract foresaw. A specification that does not draw this line leaves the representative choosing between two mistakes: deciding what is not theirs to decide, or deferring ashore what reaches the shore too late.</p>

<h2>What to require in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>An acceptance criterion measurable on board.</strong><span class="t"> A threshold on the positioning uncertainty that the system records continuously, not a judgement to be formed at the end of the campaign. If the criterion can only be checked in the office, there is nothing to decide on board.</span></span></li>
  <li><span class="k">02</span><span><strong>The rule for out-of-criterion data.</strong><span class="t"> It is rerun before leaving the area, unless the contractor demonstrates recovery by a set deadline. With the rule written, the reline is not a variation but the application of the contract.</span></span></li>
  <li><span class="k">03</span><span><strong>A deadline tied to the vessel's position.</strong><span class="t"> The post-processing result is delivered before the vessel moves beyond a distance, or a number of hours, stated in the specification. A deadline set at final delivery is the same as none.</span></span></li>
  <li><span class="k">04</span><span><strong>Continuous logging of raw observations.</strong><span class="t"> Throughout acquisition, with the list of files and their times available to the representative on request. It is the condition every promise of recovery depends on.</span></span></li>
  <li><span class="k">05</span><span><strong>The line between what is decided on board and what goes ashore.</strong><span class="t"> Written down, with the name of who answers ashore and the time within which they answer. A decision deferred without a response time becomes a decision taken by the vessel's schedule.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>The value of a representative on board lies not in the signatures but in the decisions that can only be taken while the vessel is still there. In the example the same decision costs 1.3 hours at the end of the line and 4.5 thirty hours later, and the fact that settles it – raw observations logged or not – is available in minutes.</p>

<p>For every promise of recovery made on board, the question to ask is therefore this: which data does it depend on, do they already exist, and when will we know whether it worked, relative to where the vessel will be?</p>

<h3>References</h3>

<ul>
  <li>International GNSS Service (IGS), products page: rapid orbits and clocks available about 17 hours after the end of the previous UTC day; final products generated weekly, about 13 days after the end of the solution week.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides client representatives on board and prepares the specifications that give them a criterion to apply within the day. If you are setting up a campaign, or defining what your representative will be able to decide at sea, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'lessons-learned',
        'topic': 'excellence',
        'date': '2026-10-19',
        'slug': {'it': 'lessons-learned-che-si-usano',
                 'en': 'lessons-learned-that-get-used'},
        'title': {
            'it': 'Le lessons learned che nessuno rilegge, e come si scrive una nota che verrà usata',
            'en': 'The lessons learned nobody rereads, and how to write a note that will be used',
        },
        'meta_title': {
            'it': 'Lessons learned che si usano | Insights',
            'en': 'Lessons learned that get used | Insights',
        },
        'desc': {
            'it': ('Perché una lezione registrata come percentuale di ritardo sbaglia quando la si '
                   'applica al progetto successivo, e come si scrive una nota che arriva nel '
                   'documento in cui si prende la decisione.'),
            'en': ('Why a lesson recorded as a percentage overrun goes wrong when it is applied to the '
                   'next project, and how to write a note that reaches the document in which the '
                   'decision is taken.'),
        },
        'abstract': {
            'it': ('A fine campagna il registro dice: l’acquisizione ha richiesto il 31% in più del '
                   'previsto. È un dato esatto. Applicato al progetto successivo, con linee più '
                   'corte, sottostima la durata di 76 ore – mentre lo stesso errore, scritto come '
                   'trenta minuti in più per ogni line turn, dà la durata corretta.'),
            'en': ('At the end of a campaign the register says: acquisition took 31% longer than '
                   'planned. It is an exact figure. Applied to the next project, with shorter lines, '
                   'it underestimates the duration by 76 hours – while the same error, written as '
                   'thirty extra minutes per line turn, gives the right duration.'),
        },
        'body': {
            'it': """
<p class="lede">A chiusura di una campagna, nel lessons learned register compare una riga come questa: «L'acquisizione ha richiesto il 31% in più del previsto: nei prossimi progetti maggiorare del 31% le durate di acquisizione». Il dato è corretto e misurato. Applicato al progetto successivo, però, porta a un errore di tre giorni.</p>

<p>Delle lessons learned si dice di solito che nessuno le rilegge. È vero, ma c'è un secondo problema, più costoso perché ha l'aspetto di un uso corretto: una nota che registra un risultato – una percentuale, un ritardo, un costo – viene applicata a un progetto diverso da quello in cui è nata, e ne trascina con sé la geometria.</p>

<h2>Perché il registro non viene riletto</h2>

<p>Il registro si compila al close-out, quando chi ha seguito la campagna ricorda ancora che cosa è successo. La decisione che la nota dovrebbe influenzare – la durata a programma, la production rate in una valutazione di gara – si prende invece mesi dopo, spesso da persone diverse e in un altro documento. Chi prepara la gara successiva non va a cercare nell'archivio: lavora sul proprio modello di stima delle durate.</p>

<p>È lo schema descritto anche dalla sesta edizione del PMBOK Guide del PMI: il lessons learned register è un output del processo Manage Project Knowledge e, alla chiusura del progetto, il suo contenuto viene trasferito nel repository dell'organizzazione. Quello che nessun registro garantisce è il percorso inverso, dal repository al documento in cui si prende la decisione successiva.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma il meccanismo si ripresenta ogni volta che una nota registra una percentuale.</p>

<p>Progetto 1: rilievo geofisico di un'area con un sistema trainato, side scan sonar e sub-bottom profiler. Sessanta linee da 10 km, per un totale di 600 km, acquisite a 4 nodi, ossia 7,408 km/h: 600 / 7,408 = 81,0 ore in linea. Il programma prevedeva un line turn per linea, da 15 minuti. In mare ne sono serviti 45: con il towfish in acqua la nave deve virare con un raggio ampio, e dopo la virata serve un run-in, il tratto di avvicinamento in cui il towfish si stabilizza in quota e in rotta prima dello start of line.</p>

<p>Le durate sono al netto di meteo e guasti, che il daily report registra in voci separate. La durata pianificata era 81,0 + 60 × 0,25 = 96,0 ore; quella effettiva 81,0 + 60 × 0,75 = 126,0 ore. Trenta ore in più, il 31%: è questa la riga che finisce nel registro.</p>

<p>Progetto 2, un anno dopo: stesso sistema, stessa profondità, stessa lunghezza di cavo filato (cable out), ma un'area di forma diversa. Le linee sono 240 da 2,5 km: sempre 600 km, sempre 81,0 ore in linea. Il modello di stima usa ancora 15 minuti per line turn, e il planner applica la nota del progetto 1.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Voce</th><th class="num">Progetto 1</th><th class="num">Progetto 2</th></tr>
</thead>
<tbody>
<tr><td>Linee (n.)</td><td class="num">60</td><td class="num">240</td></tr>
<tr><td>Lunghezza di linea (km)</td><td class="num">10,0</td><td class="num">2,5</td></tr>
<tr><td>Chilometri di linea</td><td class="num">600</td><td class="num">600</td></tr>
<tr><td>Tempo in linea (h)</td><td class="num">81,0</td><td class="num">81,0</td></tr>
<tr><td>Line turn pianificati, 15 min (h)</td><td class="num">15,0</td><td class="num">60,0</td></tr>
<tr><td>Durata pianificata (h)</td><td class="num">96,0</td><td class="num">141,0</td></tr>
<tr><td>Quota dei line turn sulla durata pianificata (%)</td><td class="num">16</td><td class="num">43</td></tr>
<tr><td>Line turn effettivi, 45 min (h)</td><td class="num">45,0</td><td class="num">180,0</td></tr>
<tr><td>Durata effettiva (h)</td><td class="num">126,0</td><td class="num">261,0</td></tr>
<tr><td>Scostamento (%)</td><td class="num">+31</td><td class="num">+85</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>+31%</strong><span>lo scostamento registrato nella nota, che sul progetto successivo diventa +85%</span></div>

<p>Con la nota in percentuale, la durata prevista per il progetto 2 è 141,0 × 1,31 = 184,7 ore. Quella effettiva è 261,0: mancano 76,3 ore, cioè 3,2 giorni di nave in operazioni continue. La stessa lezione formulata diversamente – «trenta minuti in più per ogni line turn» – dà 141,0 + 240 × 0,5 = 261,0 ore: esattamente la durata reale.</p>

<h2>Perché la percentuale non è trasferibile</h2>

<p>La durata di acquisizione è la somma di due termini: il tempo in linea, che dipende dai chilometri, e il tempo dei line turn, che dipende dal numero di linee. Nel progetto 1 l'errore stava interamente nel secondo termine. La percentuale lo divide per la durata totale e in questo modo lo lega alla geometria di quel progetto: il 31% vale solo dove i line turn pesano quanto pesavano lì.</p>

<p>Nel progetto 1 i line turn erano il 16% della durata pianificata, nel progetto 2 il 43%. A parità di chilometri, linee lunghe un quarto quadruplicano i line turn, e con loro le ore perse. La nota in percentuale non era sbagliata: misurava un rapporto in cui solo uno dei due termini si trasferisce da un progetto all'altro.</p>

<h2>Le obiezioni prevedibili</h2>

<p>La prima: 45 minuti valgono per quella nave e quel sistema, non per il contractor successivo. È vero, ed è proprio per questo che la nota deve registrare le condizioni in cui il valore è stato misurato. Non va copiata nell'offerta di un altro contractor: serve a porgli una domanda – quale durata di line turn assumete, e con quanto cable out? – e a riconoscere un valore di 15 minuti quando compare. Se nel progetto successivo la profondità è minore e il cable out più corto, si accorcia anche il run-in: una nota espressa per line turn si può correggere, una percentuale no.</p>

<p>La seconda: la durata dei line turn la conosce il contractor, ed è un rischio suo. Dipende dal contratto. In un contratto a day rate le ore in più le paga il committente. In un lump sum le ha prezzate il contractor, ma in gara il committente confronta anche le durate: un'offerta che assume line turn da 15 minuti appare più breve di una che ne assume 45, e rischia di vincere per la ragione sbagliata.</p>

<p>La terza: le linee si possono acquisire in skip-line, saltandone una a ogni virata, così che la nave viri con il raggio ampio richiesto dal sistema trainato senza dover compiere un giro completo. È vero, e cambia la durata del line turn. Per questo la nota registra anche il line plan con cui le linee sono state acquisite: un valore misurato con uno schema non è confrontabile con un piano che ne usa un altro.</p>

<h2>Come si scrive una nota che verrà usata</h2>

<p>Il primo problema – nessuno la rilegge – non si risolve con un registro più ordinato, ma scegliendo dove la nota va a finire. Una nota viene letta se sta nel documento in cui si prende la decisione successiva: la tabella dei parametri del modello di stima, la checklist di valutazione delle offerte, la specifica tecnica. Il secondo si risolve con la forma: un parametro, non un risultato.</p>

<p>Riscritta così, la riga del progetto 1 diventa: durata del line turn con sistema trainato, run-in compreso; pianificata 15 minuti, misurata 45, come media dei 60 line turn ricavata dagli orari di end of line e start of line; valida per il cable out, la velocità e il line plan del progetto, riportati nella nota; da inserire nella tabella dei parametri del modello di stima, sotto la responsabilità di una persona indicata per nome.</p>

<h2>Cosa richiedere</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Ogni nota espressa come parametro, non come risultato.</strong><span class="t"> Il valore pianificato, quello misurato e l'unità a cui si riferisce: per line turn, per linea, per campione, per giornata. Un risultato in percentuale si porta dietro la geometria del progetto che l'ha prodotto.</span></span></li>
  <li><span class="k">02</span><span><strong>Le condizioni da cui il valore dipende.</strong><span class="t"> Sistema, cable out, profondità, line plan: tutto ciò che, se cambia, rende il valore non più confrontabile.</span></span></li>
  <li><span class="k">03</span><span><strong>Il documento in cui la nota confluisce.</strong><span class="t"> Il modello di stima delle durate, la checklist di gara, la specifica tecnica. Una nota che non ha un posto nel documento della decisione successiva resta in archivio.</span></span></li>
  <li><span class="k">04</span><span><strong>Nella richiesta d'offerta, la production rate scomposta.</strong><span class="t"> Velocità di acquisizione, durata del line turn run-in compreso, numero di linee. Una production rate espressa in chilometri al giorno nasconde la seconda voce.</span></span></li>
  <li><span class="k">05</span><span><strong>Nel daily report, gli orari di start of line e end of line.</strong><span class="t"> Senza questi la durata dei line turn non si può misurare, e la nota per il progetto successivo torna a essere un'impressione.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Una lezione è utile se cambia una decisione futura, e una decisione futura si prende su un progetto diverso. Il 31% era un dato esatto per il progetto 1; trasferito, sbagliava di 76 ore. Lo stesso errore, scritto come trenta minuti in più per ogni line turn, dava la durata corretta del progetto 2.</p>

<p>Prima di chiudere il registro, a ogni riga va quindi posta una domanda: su un progetto con una geometria diversa, chi la legge saprebbe che cosa cambiare, e in quale documento?</p>

<h3>Riferimenti</h3>

<ul>
  <li>PMI, <em>A Guide to the Project Management Body of Knowledge</em> (PMBOK Guide), sesta edizione, 2017 – processo 4.4 Manage Project Knowledge e lessons learned register.</li>
</ul>

<div class="callout">
  <p>CLEGAR aiuta i committenti a misurare le proprie campagne e a riportare quanto hanno insegnato nelle specifiche e nei modelli di stima del progetto successivo. Se state chiudendo una campagna, o preparando la gara per la prossima, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">At the end of a campaign the lessons learned register carries one line: "Acquisition took 31% longer than planned: on future projects increase acquisition durations by 31%." It is true, it is measured, and applied to the next project it is three days out.</p>

<p>Lessons learned have two faults, and usually only the first is discussed: nobody rereads them. The second costs more, because it looks like correct use. A note that records an outcome – a percentage, a delay, a cost – is, when reread, applied to a project other than the one it came from, and it carries the geometry of the first one with it.</p>

<h2>Why the register is not reread</h2>

<p>The register is filled in at close-out, while whoever ran the campaign still knows what happened. The decision the note ought to change – the duration in the schedule, the production rate in a tender evaluation – is taken months later, often by other people, in another document. Whoever prepares the next tender does not open the archive: they open their own duration model.</p>

<p>The pattern is the one also described by PMI's PMBOK Guide, in its sixth edition: the lessons learned register is an output of the Manage Project Knowledge process, and at project closure its content is transferred to the organisation's repository. The step no register guarantees is the return trip: from the repository to the document in which the next decision is taken.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the mechanism appears every time a note records a percentage.</p>

<p>Project 1: a geophysical survey of an area with a towed system, side scan sonar and sub-bottom profiler. Sixty lines of 10 km, 600 line km in all, acquired at 4 knots, that is 7.408 km/h: 600 / 7.408 = 81.0 hours on line. The schedule assumed one line turn per line, of 15 minutes. At sea each took 45: with the system in the water the vessel turns wide, and after the turn a run-in is needed for the towfish to settle in height and heading before start of line.</p>

<p>The durations exclude weather and breakdowns, which the daily report records under their own headings. The planned duration was 81.0 + 60 × 0.25 = 96.0 hours; the actual one 81.0 + 60 × 0.75 = 126.0 hours. Thirty hours more, 31%: that is the line that goes into the register.</p>

<p>Project 2, a year later: same system, same water depth, same length of cable out, but an area of a different shape. There are 240 lines of 2.5 km: still 600 km, still 81.0 hours on line. The duration model still uses 15 minutes per turn, and the planner applies the note from project 1.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Item</th><th class="num">Project 1</th><th class="num">Project 2</th></tr>
</thead>
<tbody>
<tr><td>Lines (no.)</td><td class="num">60</td><td class="num">240</td></tr>
<tr><td>Line length (km)</td><td class="num">10.0</td><td class="num">2.5</td></tr>
<tr><td>Line kilometres</td><td class="num">600</td><td class="num">600</td></tr>
<tr><td>Time on line (h)</td><td class="num">81.0</td><td class="num">81.0</td></tr>
<tr><td>Planned turns, 15 min (h)</td><td class="num">15.0</td><td class="num">60.0</td></tr>
<tr><td>Planned duration (h)</td><td class="num">96.0</td><td class="num">141.0</td></tr>
<tr><td>Share of turns in planned duration (%)</td><td class="num">16</td><td class="num">43</td></tr>
<tr><td>Actual turns, 45 min (h)</td><td class="num">45.0</td><td class="num">180.0</td></tr>
<tr><td>Actual duration (h)</td><td class="num">126.0</td><td class="num">261.0</td></tr>
<tr><td>Overrun (%)</td><td class="num">+31</td><td class="num">+85</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>+31%</strong><span>the overrun the note recorded, which on the next project becomes +85%</span></div>

<p>With the percentage note, the forecast duration of project 2 is 141.0 × 1.31 = 184.7 hours. The actual one is 261.0: 76.3 hours short, 3.2 days of vessel time at continuous operations. The same lesson written another way – "thirty extra minutes per turn" – gives 141.0 + 240 × 0.5 = 261.0 hours: the exact duration.</p>

<h2>Why the percentage does not transfer</h2>

<p>Acquisition duration is the sum of two terms: time on line, which depends on the kilometres, and turn time, which depends on the number of lines. The error on project 1 lay entirely in the second term. The percentage divides it by the total duration, and so ties it to the geometry of that project: 31% holds only where turns weigh as much as they did there.</p>

<p>On project 1 the turns were 16% of the planned duration, on project 2 43%. For the same kilometres, lines a quarter as long multiply the turns by four, and with them the hours lost. The percentage note was not wrong: it measured a ratio in which only one of the two terms carries over from one project to the next.</p>

<h2>The objections that will come</h2>

<p>The first: 45 minutes holds for that vessel and that system, not for the next contractor. True, and that is why the note records the conditions under which the value was measured. It is not copied into another contractor's bid: it is used to ask them a question – what turn time do you assume, and with how much cable out? – and to recognise a 15-minute value when it appears. If on the next project the water is shallower and the cable out shorter, the run-in shortens too: with a per-turn note it can be corrected, with a percentage it cannot.</p>

<p>The second: the contractor knows its turn times, and they are its risk. That depends on the contract. On a day rate, the extra hours are paid by the client. On a lump sum the contractor has priced them, but at tender the client also compares durations: a bid assuming 15-minute turns looks shorter than one assuming 45, and may win for the wrong reason.</p>

<p>The third: lines can be run skipping one at each turn, so that the vessel turns with the wide radius the towed system needs without having to sail a loop. True, and it changes the turn time. That is why the note also records the pattern in which the lines were run: a value measured with one pattern cannot be compared with a plan that uses another.</p>

<h2>How to write a note that will be used</h2>

<p>The first fault – nobody rereads – is corrected by where the note ends up, not by a tidier register. A note is read if it sits in the document in which the next decision is taken: the parameter table of the duration model, the tender evaluation checklist, the specification. The second fault is corrected by its form: a parameter, not an outcome.</p>

<p>Rewritten that way, the line from project 1 becomes: turn time with a towed system, including run-in; planned 15 minutes, measured 45, mean of the 60 turns taken from the end-of-line and start-of-line times; valid for the cable out, speed and line pattern of the project, which the note records; to be entered in the parameter table of the duration model, by a person named in the note.</p>

<h2>What to require</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Every note written as a parameter, not as an outcome.</strong><span class="t"> The planned value, the measured one and the unit it refers to: per turn, per line, per sample, per day. An outcome expressed as a percentage carries the geometry of the project that produced it.</span></span></li>
  <li><span class="k">02</span><span><strong>The conditions the value depends on.</strong><span class="t"> System, cable out, water depth, line pattern: everything that, if it changes, makes the value no longer comparable.</span></span></li>
  <li><span class="k">03</span><span><strong>The document the note goes into.</strong><span class="t"> The duration model, the tender checklist, the specification. A note with no place in the document of the next decision stays in the archive.</span></span></li>
  <li><span class="k">04</span><span><strong>In the request for tender, the production rate broken down.</strong><span class="t"> Acquisition speed, turn time including run-in, number of lines. A production rate given in kilometres per day hides the second item.</span></span></li>
  <li><span class="k">05</span><span><strong>In the daily report, the start-of-line and end-of-line times.</strong><span class="t"> Without them turn time cannot be measured, and the note for the next project goes back to being an impression.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A lesson is useful if it changes a future decision, and a future decision is taken on a different project. The 31% was an exact figure for project 1; carried over, it was 76 hours out. The same error, written as thirty extra minutes per turn, gave the right duration for project 2.</p>

<p>The question to ask of every line in the register, before closing it, is therefore this: on a project with a different geometry, would whoever reads it know what to change, and in which document?</p>

<h3>References</h3>

<ul>
  <li>PMI, <em>A Guide to the Project Management Body of Knowledge</em> (PMBOK Guide), sixth edition, 2017 – process 4.4 Manage Project Knowledge and the lessons learned register.</li>
</ul>

<div class="callout">
  <p>CLEGAR helps clients measure their own campaigns and carry what they taught into the specifications and duration models of the next project. If you are closing out a campaign, or preparing the tender for the next one, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'interfacce-contractor',
        'topic': 'pm',
        'date': '2026-10-16',
        'slug': {'it': 'interfacce-fra-contractor',
                 'en': 'interfaces-between-contractors'},
        'title': {
            'it': 'Le interfacce fra contractor: dove si rompono e chi le tiene',
            'en': 'Interfaces between contractors: where they break and who holds them',
        },
        'meta_title': {
            'it': 'Le interfacce fra contractor | Insights',
            'en': 'Interfaces between contractors | Insights',
        },
        'desc': {
            'it': ('Perché due contratti separati possono fissare la stessa data per una consegna '
                   'e intendere due cose diverse, e perché l’interfaccia fra due contractor la può '
                   'tenere soltanto il committente.'),
            'en': ('Why two separate contracts can set the same date for a handover and mean two '
                   'different things by it, and why only the client can hold the interface between '
                   'two contractors.'),
        },
        'abstract': {
            'it': ('Il rapporto di rilievo è dovuto al giorno 120, e i dati vanno all’installatore '
                   'entro il giorno 120: le date coincidono. Ma un contratto intende la bozza e '
                   'l’altro i dati definitivi, e fra le due ci sono venti giorni che nessun programma '
                   'mostra – e di cui risponde soltanto il committente.'),
            'en': ('The survey report is due on day 120, and the data are due to the installer by '
                   'day 120: the dates coincide. But one contract means the draft and the other the '
                   'final data, and between the two lie twenty days that no schedule shows – and for '
                   'which only the client answers.'),
        },
        'body': {
            'it': """
<p class="lede">Nel contratto del contractor di rilievo, la consegna del rapporto sul tracciato è fissata al giorno 120. Nel contratto dell'installatore del cavo, i dati del rilievo gli vanno forniti entro il giorno 120. Le due date coincidono, e nessuno dei due programmi segnala un problema. Il problema c'è, e vale venti giorni.</p>

<p>Quando un committente acquista per lotti separati – il rilievo da un contractor, l'installazione da un altro – i due contractor non hanno un contratto fra loro. Ciascuno ha un contratto con il committente, scritto in un momento diverso e da chi seguiva quel lotto. L'interfaccia fra i due esiste solo nella sovrapposizione di due testi, e nessuno dei due la descrive per intero.</p>

<h2>La stessa parola in due contratti</h2>

<p>Un'interfaccia si rompe raramente perché qualcuno è in ritardo. Si rompe più spesso perché la stessa parola – «consegna», «dati del rilievo», «contatti» – indica una cosa in un contratto e un'altra nell'altro. Ciascun contractor rispetta il proprio testo, ciascun programma è coerente con il proprio contratto, e la differenza compare soltanto il giorno in cui l'uno passa qualcosa all'altro.</p>

<p>Per questo confrontare le date dei due programmi non basta. Una data dice quando qualcosa viene consegnato; non dice se ciò che viene consegnato è ciò che serve a chi lo riceve. La domanda da porre a ogni interfaccia è un'altra: in quale giorno la cosa esiste nella forma che il contratto di chi la riceve richiede?</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma la struttura contrattuale è ricorrente.</p>

<p>Un cavo di esportazione per un parco eolico. Il contratto A, con il contractor di rilievo, viene aggiudicato al giorno 0. Il contratto B, con l'installatore, al giorno 40. I giorni sono contati da un'origine comune.</p>

<p>Il contratto A prevede che il rapporto sul tracciato sia consegnato in Rev A entro il giorno 120. Il committente ha dieci giorni per i commenti, il contractor altri dieci per emettere la Rev 0: 120 + 10 + 10 = 140. Il rapporto comprende l'elenco dei massi (boulder) di almeno 1,0 m entro 100 m dal tracciato. Il programma del contractor di rilievo mostra la Rev A al giorno 112, otto giorni prima della data contrattuale.</p>

<p>Il contratto B, scritto più tardi, elenca fra le informazioni a carico del committente «i dati definitivi del rilievo del tracciato», da fornire entro il giorno 120, e il piano di rimozione dei massi, che l'installatore avvia al giorno 150. Il suo mezzo di interro richiede di liberare dai massi di almeno 0,5 m un corridoio largo 20 m.</p>

<p>Il terzo passaggio va nell'altro verso. L'installatore termina la posa al giorno 260 e consegna le posizioni as-laid entro 14 giorni, cioè al giorno 274. Il contractor di rilievo esegue il rilievo post-posa, mobilita al giorno 285 e gli servono quelle posizioni tre giorni prima, al giorno 282, per pianificare le linee.</p>

<p>Messe in un registro, le tre interfacce danno questo:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Interfaccia</th><th>Da → a</th><th class="num">Consegna da contratto (giorno)</th><th class="num">Serve entro (giorno)</th><th class="num">Scarto apparente (giorni)</th><th class="num">Disponibile come serve (giorno)</th><th class="num">Scarto reale (giorni)</th></tr>
</thead>
<tbody>
<tr><td>Rapporto sul tracciato</td><td>A → B</td><td class="num">120</td><td class="num">120</td><td class="num">0</td><td class="num">140</td><td class="num">−20</td></tr>
<tr><td>Massi da 0,5 m</td><td>A → B</td><td class="num">120</td><td class="num">150</td><td class="num">+30</td><td class="num">165</td><td class="num">−15</td></tr>
<tr><td>Posizioni as-laid</td><td>B → A</td><td class="num">274</td><td class="num">282</td><td class="num">+8</td><td class="num">274</td><td class="num">+8</td></tr>
</tbody>
</table>
</div>

<p>Lo scarto apparente confronta le date scritte nei due contratti; quello reale confronta la data di cui ha bisogno chi riceve con il giorno in cui la cosa esiste nella forma che il suo contratto chiede.</p>

<div class="pull"><strong>−20 giorni</strong><span>su un'interfaccia che nei due programmi cade lo stesso giorno</span></div>

<p>Nella prima riga il contratto B chiede i dati definitivi, e i dati definitivi sono la Rev 0: esistono al giorno 140, non al 120. Nella seconda il contratto A non produce affatto ciò che il contratto B richiede, perché si ferma ai massi da 1,0 m. Se ne accorge chi legge la Rev 0, al giorno 140; ripetere la selezione dei contatti sui dati esistenti con il limite di 0,5 m richiede una variante di 25 giorni, e l'elenco arriva al giorno 165, quindici giorni dopo l'avvio del piano di rimozione. La seconda riga è la più insidiosa: sulla carta mostra trenta giorni di margine. Solo la terza è come sembra.</p>

<h2>Chi è in ritardo</h2>

<p>Al giorno 120 il contractor di rilievo consegna la Rev A, come prevede il suo contratto: non è inadempiente. L'installatore non riceve i dati definitivi che il suo contratto gli promette entro quella data, e può chiedere una proroga per il ritardo che ne subisce. Nel contratto B l'unica parte in ritardo è il committente.</p>

<p>È il meccanismo comune dei contratti che elencano informazioni da fornire al contractor: nel Red Book FIDIC del 2017, per esempio, i disegni e le istruzioni in ritardo sono trattati alla Sub-Clause 1.9, e la proroga dei tempi alla 8.5. Che cosa si possa chiedere, e con quali preavvisi, lo dice il testo di ogni contratto; ma il committente non ha nessuno verso cui girare il ritardo, perché il contractor che lo ha generato ha rispettato il proprio.</p>

<p>Da qui la risposta alla seconda domanda del titolo. Un'interfaccia fra due lotti la tiene il committente, perché è l'unica parte che firma entrambi i contratti. Non è una scelta organizzativa: nessun altro ha lo strumento per farlo.</p>

<h2>Le obiezioni che arriveranno</h2>

<p>La prima: l'installatore può cominciare sulla Rev A, che al giorno 120 esiste. Tecnicamente sì, e spesso conviene. Ma il contratto B non lo obbliga, e se fra Rev A e Rev 0 cambia qualcosa, il lavoro rifatto è a carico del committente. Se si vuole che l'installatore parta sulla Rev A, va scritto nel contratto B, insieme alla regola per le modifiche fra le due revisioni.</p>

<p>La seconda: il programma del contractor di rilievo mostra la Rev A al giorno 112, quindi otto giorni di margine ci sono. Sono otto giorni del programma, non del contratto: il contractor può consegnare al giorno 120 senza alcuna inadempienza. Un registro delle interfacce costruito sulle date dei programmi conta margini che nessuno ha l'obbligo di rispettare.</p>

<p>La terza: ripetere la selezione dei contatti a 0,5 m sui dati esistenti è un lavoro d'ufficio, e 25 giorni sono prudenti. Dipende da come sono stati acquisiti i dati. Se frequenza e portata del sonar a scansione laterale, fissate nel contratto A per massi da 1,0 m, non risolvono un oggetto da 0,5 m, la selezione non si ripete: serve un rilievo nuovo, con una nave da rimobilitare. L'esempio assume il caso favorevole, in cui i dati bastano.</p>

<h2>Lo stesso registro, al giorno 40</h2>

<p>Il giorno utile per costruire il registro è quello dell'aggiudicazione del secondo contratto: è il primo in cui entrambi i testi esistono, e l'ultimo in cui correggere l'uno o l'altro non costa una variante a lavoro avviato.</p>

<p>Al giorno 40 il contractor di rilievo non ha ancora acquisito un metro di dato. Aggiungere il limite di 0,5 m al suo scope, e verificare che la configurazione del sonar lo consenta, significa ricevere i massi da 0,5 m con la Rev 0 al giorno 140: dieci giorni prima che servano, invece che quindici dopo. Per la prima riga la scelta è fra due definizioni – la Rev A al giorno 120 con una regola per le modifiche, oppure la Rev 0 al giorno 140 – e si verifica sul programma dell'installatore quale delle due regge. In entrambi i casi la data scritta nel contratto B è quella in cui la cosa esiste davvero.</p>

<h2>Cosa richiedere nella gestione delle interfacce</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Un registro delle interfacce tenuto dal committente.</strong><span class="t"> Aperto all'aggiudicazione del secondo contratto e aggiornato a ogni variante. Nessun contractor può tenerlo al suo posto, perché nessuno vede l'altro contratto.</span></span></li>
  <li><span class="k">02</span><span><strong>La definizione di ciò che passa, citata da entrambi i contratti.</strong><span class="t"> Parola per parola: revisione, contenuto, soglie, formato. È nel confronto fra le due citazioni che si trova lo scarto, non nel confronto fra le date.</span></span></li>
  <li><span class="k">03</span><span><strong>Le date contrattuali, non quelle dei programmi.</strong><span class="t"> Il margine che un contractor si tiene nel proprio programma non è un obbligo, e non va contato come margine dell'interfaccia.</span></span></li>
  <li><span class="k">04</span><span><strong>Il ciclo di revisione contato come durata.</strong><span class="t"> Commenti del committente e riemissione sono giorni di calendario: nell'esempio separano la consegna dai dati definitivi di venti giorni.</span></span></li>
  <li><span class="k">05</span><span><strong>Un responsabile per ogni interfaccia, dalla parte del committente.</strong><span class="t"> Una persona che conosce entrambi i contratti e che ha il compito di confrontarli, non di inoltrare documenti.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Due programmi coerenti con i rispettivi contratti possono essere incompatibili fra loro, e nessuno dei due lo mostra. L'incompatibilità sta nelle parole, non nelle date: per trovarla bisogna leggere i due testi uno accanto all'altro.</p>

<p>Nell'esempio, due interfacce su tre erano in ritardo senza che nessun contractor fosse inadempiente. Il ritardo era già scritto al giorno 40, ed era il committente l'unico in grado di leggerlo.</p>

<h3>Riferimenti</h3>

<ul>
  <li>FIDIC, <em>Conditions of Contract for Construction</em> (Red Book), edizione 2017 – Sub-Clause 1.9 sui disegni e le istruzioni in ritardo, Sub-Clause 8.5 sulla proroga dei tempi di completamento.</li>
</ul>

<div class="callout">
  <p>CLEGAR segue la pianificazione e il controllo di campagne marine per conto del committente, comprese le interfacce fra contractor diversi. Se state preparando contratti separati per lo stesso progetto, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">In the survey contractor's contract, delivery of the route survey report is set for day 120. In the cable installer's contract, the survey data are to be furnished by day 120. The two dates coincide, and neither schedule flags a problem. There is one, and it is worth twenty days.</p>

<p>When a client procures in separate packages – the survey from one contractor, the installation from another – the two contractors have no contract with each other. Each has a contract with the client, written at a different time and by whoever was handling that package. The interface between them exists only where two texts overlap, and neither describes it in full.</p>

<h2>The same word in two contracts</h2>

<p>An interface rarely breaks because someone is late. It breaks more often because the same word – "delivery", "survey data", "contacts" – means one thing in one contract and another in the other. Each contractor complies with its own text, each schedule is consistent with its own contract, and the difference appears only on the day one passes something to the other.</p>

<p>That is why comparing the dates of the two schedules is not enough. A date says when something is delivered; it does not say whether what is delivered is what the recipient needs. The question to ask of every interface is a different one: on what day does the thing exist in the form the recipient's contract requires?</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the contractual structure is a recurring one.</p>

<p>An export cable for a wind farm. Contract A, with the survey contractor, is awarded on day 0. Contract B, with the installer, on day 40. Days are counted from a common origin.</p>

<p>Contract A requires the route survey report to be delivered at Rev A by day 120. The client has ten days for comments, the contractor another ten to issue Rev 0: 120 + 10 + 10 = 140. The report includes the list of boulders of 1.0 m and above within 100 m of the route. The survey contractor's schedule shows Rev A on day 112, eight days before the contractual date.</p>

<p>Contract B, written later, lists among the client-furnished information "the final route survey data", to be provided by day 120, and the boulder clearance plan, which the installer starts on day 150. Its burial tool requires a 20 m wide corridor cleared of boulders of 0.5 m and above.</p>

<p>The third handover runs the other way. The installer completes the lay on day 260 and delivers the as-laid positions within 14 days, that is on day 274. The survey contractor carries out the post-lay survey, mobilises on day 285 and needs those positions three days earlier, on day 282, to plan the lines.</p>

<p>Set out in a register, the three interfaces give this:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Interface</th><th>From → to</th><th class="num">Contractual delivery (day)</th><th class="num">Needed by (day)</th><th class="num">Apparent margin (days)</th><th class="num">Available as needed (day)</th><th class="num">Real margin (days)</th></tr>
</thead>
<tbody>
<tr><td>Route survey report</td><td>A → B</td><td class="num">120</td><td class="num">120</td><td class="num">0</td><td class="num">140</td><td class="num">−20</td></tr>
<tr><td>Boulders from 0.5 m</td><td>A → B</td><td class="num">120</td><td class="num">150</td><td class="num">+30</td><td class="num">165</td><td class="num">−15</td></tr>
<tr><td>As-laid positions</td><td>B → A</td><td class="num">274</td><td class="num">282</td><td class="num">+8</td><td class="num">274</td><td class="num">+8</td></tr>
</tbody>
</table>
</div>

<p>The apparent margin compares the dates written in the two contracts; the real one compares the date the recipient needs with the day the thing exists in the form its contract asks for.</p>

<div class="pull"><strong>−20 days</strong><span>on an interface that falls on the same day in both schedules</span></div>

<p>In the first row contract B asks for the final data, and the final data are Rev 0: they exist on day 140, not on day 120. In the second, contract A does not produce what contract B requires at all, because it stops at boulders of 1.0 m. Whoever reads Rev 0 notices on day 140; repeating the contact picking on the existing data with a 0.5 m threshold takes a 25-day variation, and the list arrives on day 165, fifteen days after the clearance plan starts. The second row is the most insidious: on paper it shows thirty days of margin. Only the third is what it seems.</p>

<h2>Who is late</h2>

<p>On day 120 the survey contractor delivers Rev A, as its contract requires: it is not in default. The installer does not receive the final data its contract promises by that date, and can claim an extension for the delay it suffers as a result. Under contract B the only party that is late is the client.</p>

<p>This is the common mechanism of contracts that list information to be furnished to the contractor: in the 2017 FIDIC Red Book, for instance, delayed drawings and instructions are dealt with under Sub-Clause 1.9, and extension of time under 8.5. What can be claimed, and with what notice, is set by the text of each contract; but the client has no one to pass the delay on to, because the contractor that caused it complied with its own.</p>

<p>Hence the answer to the second question in the title. An interface between two packages is held by the client, because it is the only party that signs both contracts. It is not an organisational choice: nobody else has the means to do it.</p>

<h2>The objections that will come</h2>

<p>The first: the installer can start on Rev A, which exists on day 120. Technically yes, and it is often worth doing. But contract B does not oblige it to, and if something changes between Rev A and Rev 0, the rework is for the client's account. If the installer is to start on Rev A, that has to be written into contract B, together with the rule for changes between the two revisions.</p>

<p>The second: the survey contractor's schedule shows Rev A on day 112, so there are eight days of margin. They are eight days of the schedule, not of the contract: the contractor can deliver on day 120 without any default. An interface register built on schedule dates counts margins nobody is obliged to keep.</p>

<p>The third: repeating the contact picking at 0.5 m on the existing data is office work, and 25 days is cautious. It depends on how the data were acquired. If the side scan sonar frequency and range, set in contract A for 1.0 m boulders, do not resolve a 0.5 m object, the picking cannot be repeated: a new survey is needed, with a vessel to remobilise. The example assumes the favourable case, in which the data are enough.</p>

<h2>The same register, on day 40</h2>

<p>The day to build the register is the award of the second contract: it is the first day on which both texts exist, and the last on which correcting one or the other does not cost a variation on work already under way.</p>

<p>On day 40 the survey contractor has not yet acquired a metre of data. Adding the 0.5 m threshold to its scope, and checking that the sonar configuration allows it, means receiving the 0.5 m boulders with Rev 0 on day 140: ten days before they are needed, instead of fifteen after. For the first row the choice is between two definitions – Rev A on day 120 with a rule for changes, or Rev 0 on day 140 – and the installer's schedule shows which of the two holds. Either way, the date written into contract B is the one on which the thing actually exists.</p>

<h2>What to require in interface management</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>An interface register held by the client.</strong><span class="t"> Opened at the award of the second contract and updated with every variation. No contractor can hold it in the client's place, because none of them sees the other contract.</span></span></li>
  <li><span class="k">02</span><span><strong>The definition of what is handed over, quoted from both contracts.</strong><span class="t"> Word for word: revision, content, thresholds, format. The gap is found by comparing the two quotations, not by comparing the dates.</span></span></li>
  <li><span class="k">03</span><span><strong>Contractual dates, not schedule dates.</strong><span class="t"> The margin a contractor keeps in its own schedule is not an obligation, and must not be counted as margin on the interface.</span></span></li>
  <li><span class="k">04</span><span><strong>The review cycle counted as a duration.</strong><span class="t"> Client comments and reissue are calendar days: in the example they put twenty days between delivery and the final data.</span></span></li>
  <li><span class="k">05</span><span><strong>An owner for every interface, on the client's side.</strong><span class="t"> A person who knows both contracts and whose job is to compare them, not to forward documents.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>Two schedules each consistent with its own contract can be incompatible with each other, and neither shows it. The incompatibility lies in the words, not in the dates: finding it means reading the two texts side by side.</p>

<p>In the example, two interfaces out of three were late without any contractor being in default. The delay was already written on day 40, and the client was the only party able to read it.</p>

<h3>References</h3>

<ul>
  <li>FIDIC, <em>Conditions of Contract for Construction</em> (Red Book), 2017 edition – Sub-Clause 1.9 on delayed drawings or instructions, Sub-Clause 8.5 on extension of time for completion.</li>
</ul>

<div class="callout">
  <p>CLEGAR handles the planning and control of marine campaigns on the client's behalf, including the interfaces between different contractors. If you are preparing separate contracts for the same project, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'due-diligence-dataset',
        'topic': 'advisory',
        'date': '2026-10-14',
        'slug': {'it': 'due-diligence-su-un-dataset-ereditato',
                 'en': 'due-diligence-on-an-inherited-dataset'},
        'title': {
            'it': 'Due diligence su un dataset ereditato: la copertura di un cavo ha una data',
            'en': 'Due diligence on an inherited dataset: a cable’s burial cover has a date',
        },
        'meta_title': {
            'it': 'Due diligence su un dataset ereditato | Insights',
            'en': 'Due diligence on an inherited dataset | Insights',
        },
        'desc': {
            'it': ('Perché il rapporto as-built di un cavo descrive l’asset alla data del rilievo e '
                   'non a quella dell’acquisto, e quale forma del dato permette di aggiornarlo con '
                   'un solo rilievo batimetrico invece di ritracciare il cavo.'),
            'en': ('Why a cable as-built report describes the asset on the date of the survey and '
                   'not on the date of the acquisition, and which form of the data allows it to be '
                   'updated with a single bathymetric survey instead of re-tracking the cable.'),
        },
        'abstract': {
            'it': ('Il data room dice copertura minima 1,10 m, sopra il minimo di progetto in ogni '
                   'punto. Era vero nel 2021. Cinque anni di sand wave dopo, un rilievo batimetrico '
                   'e le quote del cavo trovano 850 m sotto il minimo – ed è possibile saperlo solo '
                   'perché quelle quote erano nel data room.'),
            'en': ('The data room says minimum cover 1.10 m, above the design minimum everywhere. '
                   'That was true in 2021. Five years of sand waves later, a bathymetric survey and '
                   'the cable levels find 850 m below the minimum – and that can be known only '
                   'because those levels were in the data room.'),
        },
        'body': {
            'it': """
<p class="lede">In una due diligence tecnica su un parco eolico in esercizio, il data room contiene il rapporto as-built del cavo di esportazione: copertura minima 1,10 m, sopra il minimo di progetto di 1,0 m in ogni punto. La frase è vera. Descrive però il 2021, e l'acquisto si firma nel 2026.</p>

<p>Un dataset che arriva insieme all'asset non descrive l'asset: descrive l'asset alla data in cui è stato acquisito. Per molte grandezze la differenza non conta, perché in cinque anni non cambiano. La copertura di un cavo interrato è diversa: è la differenza fra due superfici, e una delle due si muove.</p>

<h2>Una differenza fra due superfici</h2>

<p>La copertura è la distanza verticale fra il fondale e la sommità del cavo. Una volta interrato, il cavo resta dov'è. Il fondale no: in un campo di sand wave creste e avvallamenti migrano, e dove un avvallamento arriva sopra il cavo la copertura si riduce senza che il cavo si sia mosso.</p>

<p>Da qui una possibilità e un vincolo. La possibilità: se si conosce la quota assoluta della sommità del cavo, basta un rilievo batimetrico nuovo per aggiornare la copertura, senza ritrovare il cavo. Il vincolo: serve proprio la quota assoluta, riferita a un datum verticale dichiarato. Un rapporto che riporta soltanto la copertura – un numero per tratto, misurato rispetto al fondale di allora – non si aggiorna con nessun rilievo successivo. Per sapere quanta copertura resta bisogna allora ritrovare il cavo, con un sistema di tracciamento e una campagna molto più lunga di un rilievo batimetrico.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma le proporzioni sono quelle di un sito vero.</p>

<p>Il cavo di esportazione attraversa un campo di sand wave fra il KP 12 e il KP 20. Il criterio di progetto è una copertura minima di 1,0 m rispetto al fondale al momento dell'installazione. Il data room contiene il rapporto as-built del 2021 e anche il file delle quote della sommità del cavo, riferite al LAT. Il compratore fa eseguire un rilievo multibeam del corridoio.</p>

<p>Prima di sottrarre le due superfici serve un controllo. Due rilievi di anni e contractor diversi possono differire per una costante verticale – riduzione di marea, riferimento, immersione – che con il fondale non ha niente a che fare. Si confrontano quindi su un tratto che non si muove: fra il KP 8 e il KP 12 il fondale è grossolano, fuori dal campo di sand wave. Lì il rilievo nuovo risulta in media più profondo di 0,12 m, con una dispersione di 0,04 m: una costante, non un movimento del fondale. Si corregge prima di qualunque altro calcolo.</p>

<p>Per ogni chilometro la tabella riporta il punto di copertura minima nel 2026, con i valori del 2021 nello stesso punto:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>KP</th><th class="num">Copertura 2021 (m)</th><th class="num">Variazione del fondale, grezza (m)</th><th class="num">Variazione corretta (m)</th><th class="num">Copertura 2026 (m)</th><th class="num">Lunghezza sotto 1,0 m (m)</th></tr>
</thead>
<tbody>
<tr><td>12–13</td><td class="num">1,60</td><td class="num">−0,20</td><td class="num">−0,08</td><td class="num">1,52</td><td class="num">0</td></tr>
<tr><td>13–14</td><td class="num">1,35</td><td class="num">−0,75</td><td class="num">−0,63</td><td class="num">0,72</td><td class="num">320</td></tr>
<tr><td>14–15</td><td class="num">1,80</td><td class="num">+0,30</td><td class="num">+0,42</td><td class="num">2,22</td><td class="num">0</td></tr>
<tr><td>15–16</td><td class="num">1,25</td><td class="num">−0,62</td><td class="num">−0,50</td><td class="num">0,75</td><td class="num">260</td></tr>
<tr><td>16–17</td><td class="num">1,50</td><td class="num">−0,40</td><td class="num">−0,28</td><td class="num">1,22</td><td class="num">0</td></tr>
<tr><td>17–18</td><td class="num">1,10</td><td class="num">−0,35</td><td class="num">−0,23</td><td class="num">0,87</td><td class="num">90</td></tr>
<tr><td>18–19</td><td class="num">1,70</td><td class="num">−0,10</td><td class="num">+0,02</td><td class="num">1,72</td><td class="num">0</td></tr>
<tr><td>19–20</td><td class="num">1,45</td><td class="num">−0,70</td><td class="num">−0,58</td><td class="num">0,87</td><td class="num">180</td></tr>
<tr><td><strong>Totale</strong></td><td></td><td></td><td></td><td></td><td class="num"><strong>850</strong></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>850 m</strong><span>di cavo sotto la copertura minima, in un data room che lo dà conforme ovunque</span></div>

<p>In quattro chilometri su otto la copertura scende sotto il minimo in almeno un tratto, fino a 0,72 m fra il KP 13 e il KP 14. Il minimo del 2021, 1,10 m, stava fra il KP 17 e il KP 18, che oggi non è il tratto peggiore: il fondale non si abbassa dove la copertura era già bassa, ma dove arrivano gli avvallamenti.</p>

<p>La correzione della costante non è un dettaglio. Senza, gli stessi quattro chilometri darebbero 1180 m sotto il minimo invece di 850, il 39% in più: un errore del rilievo nuovo attribuito al fondale, nello stesso verso su tutto il tracciato.</p>

<h2>Le obiezioni che arriveranno</h2>

<p>La prima: il cavo è stato installato conforme, e il rapporto lo dimostra. È vero, e non è la domanda. Il rapporto dimostra come è stato eseguito il lavoro; la due diligence deve stabilire lo stato di ciò che si compra. Un cavo posato a regola d'arte può avere oggi 0,72 m di copertura: le due cose non si contraddicono, e l'acquisto riguarda la seconda.</p>

<p>La seconda: il progetto ha già tenuto conto della mobilità, fissando l'interramento rispetto a un livello di riferimento che il fondale non dovrebbe superare. In quel caso cambia l'oggetto del controllo, non il metodo: si confronta il fondale del 2026 con quel livello invece che con il fondale dell'installazione, e serve ancora una quota assoluta per farlo. Nell'esempio il criterio era riferito al fondale dell'installazione, e il rapporto lo dichiarava.</p>

<p>La terza: due rilievi diversi non si sottraggono così, e la differenza sta dentro le loro incertezze. La costante verticale è già stata tolta sul tratto stabile, con una dispersione residua di 0,04 m. Resta la posizione del cavo, nota dall'as-built con un'incertezza di 0,5 m: sul fianco di una sand wave inclinato di 8°, mezzo metro di errore in pianta vale 0,5 × tan 8° = 0,07 m in quota. Insieme fanno 0,08 m. Anche nei due punti meno netti, a 0,87 m, lo scarto dal minimo è di 0,13 m, più grande di quell'incertezza; nel punto peggiore è di 0,28 m.</p>

<h2>Che cosa produce la due diligence</h2>

<p>Non un giudizio sul cavo, ma un elenco: quattro tratti, la loro lunghezza, la copertura minima in ciascuno. È la forma in cui il dato serve a chi deve decidere se prevedere una protezione aggiuntiva, infittire i rilievi di monitoraggio o tenerne conto nella trattativa. Un rapporto che dice «conforme» non serve a nessuna delle tre cose, anche quando è vero.</p>

<p>E l'esempio è il caso fortunato. Se il data room avesse contenuto soltanto il rapporto di copertura, senza le quote del cavo, il rilievo multibeam avrebbe mostrato che il fondale si è mosso, ma non di quanto si è ridotta la copertura, perché manca uno dei due termini della sottrazione.</p>

<h2>Cosa richiedere nel data room</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La quota assoluta della sommità del cavo, non solo la copertura.</strong><span class="t"> Punto per punto, con il datum verticale dichiarato. È il dato che permette di aggiornare la copertura con un rilievo batimetrico invece che con un nuovo tracciamento.</span></span></li>
  <li><span class="k">02</span><span><strong>La superficie del fondale dell'as-built, in griglia.</strong><span class="t"> Nello stesso riferimento verticale delle quote del cavo. Senza, la copertura dichiarata non si ricostruisce e non si controlla.</span></span></li>
  <li><span class="k">03</span><span><strong>La data di ogni dataset, e tutti i rilievi successivi.</strong><span class="t"> I rilievi di monitoraggio intermedi dicono dove e quanto in fretta il fondale si muove, e permettono di distinguere un trend da un evento.</span></span></li>
  <li><span class="k">04</span><span><strong>L'incertezza di posizione del cavo, con il sistema usato per tracciarlo.</strong><span class="t"> Sui fianchi delle sand wave un errore in pianta diventa un errore in quota, e va messo accanto allo scarto dal minimo.</span></span></li>
  <li><span class="k">05</span><span><strong>Il criterio di progetto dell'interramento.</strong><span class="t"> Copertura rispetto al fondale dell'installazione, oppure rispetto a un livello di riferimento: decide con che cosa va confrontato il fondale di oggi.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un dataset ereditato si legge con due date: quella in cui è stato acquisito e quella in cui serve. Fra le due, ciò che si muove va rimisurato, e ciò che non si muove va chiesto in una forma che permetta di farlo.</p>

<p>Nell'esempio la seconda condizione decide tutto. Il rilievo nuovo costa lo stesso con o senza le quote del cavo, ma solo con le quote produce una risposta. Per questo la prima richiesta di una due diligence non riguarda i rilievi da fare, ma i dati che il venditore ha già.</p>

<h3>Riferimenti</h3>

<ul>
  <li>DNV-RP-0360, <em>Subsea power cables in shallow water</em> – raccomandazioni per tutte le fasi del ciclo di vita dei cavi sottomarini in acque basse.</li>
  <li>Carbon Trust, Offshore Wind Accelerator, <em>Cable Burial Risk Assessment</em> (CTC835, 2015) – metodo basato sul rischio per specificare la profondità di interramento.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce pareri tecnici indipendenti su dataset e deliverable marini, anche nel corso di una due diligence. Se state valutando un asset e quello che il suo data room dice davvero, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">In a technical due diligence on an operating wind farm, the data room contains the export cable as-built report: minimum cover 1.10 m, above the design minimum of 1.0 m everywhere. The statement is true. But it describes 2021, and the acquisition is signed in 2026.</p>

<p>A dataset that comes with the asset does not describe the asset: it describes the asset on the date it was acquired. For many quantities the difference does not matter, because they do not change in five years. The cover over a buried cable is different: it is the difference between two surfaces, and one of the two moves.</p>

<h2>A difference between two surfaces</h2>

<p>Cover is the vertical distance between the seabed and the top of the cable. Once buried, the cable stays where it is. The seabed does not: in a sand wave field crests and troughs migrate, and where a trough arrives over the cable the cover falls without the cable having moved.</p>

<p>Hence one opportunity and one constraint. The opportunity: if the absolute level of the top of the cable is known, a new bathymetric survey is enough to update the cover, without finding the cable again. The constraint: it has to be the absolute level, referred to a stated vertical datum. A report that gives only the cover – one number per section, measured against the seabed of the day – cannot be updated by any later survey. To know how much cover remains, the cable then has to be found again, with a tracking system and a campaign much longer than a bathymetric survey.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the proportions are those of a real site.</p>

<p>The export cable crosses a sand wave field between KP 12 and KP 20. The design criterion is a minimum cover of 1.0 m relative to the seabed at the time of installation. The data room contains the 2021 as-built report and also the file of cable top levels, referred to LAT. The buyer has a multibeam survey of the corridor carried out.</p>

<p>Before subtracting the two surfaces, one check is needed. Two surveys from different years and contractors can differ by a vertical constant – tidal reduction, reference, draft – that has nothing to do with the seabed. They are therefore compared over a section that does not move: between KP 8 and KP 12 the seabed is coarse, outside the sand wave field. There the new survey comes out 0.12 m deeper on average, with a scatter of 0.04 m: a constant, not a movement of the seabed. It is corrected before any other calculation.</p>

<p>For each kilometre the table gives the point of minimum cover in 2026, with the 2021 values at the same point:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>KP</th><th class="num">Cover 2021 (m)</th><th class="num">Seabed change, raw (m)</th><th class="num">Corrected change (m)</th><th class="num">Cover 2026 (m)</th><th class="num">Length below 1.0 m (m)</th></tr>
</thead>
<tbody>
<tr><td>12–13</td><td class="num">1.60</td><td class="num">−0.20</td><td class="num">−0.08</td><td class="num">1.52</td><td class="num">0</td></tr>
<tr><td>13–14</td><td class="num">1.35</td><td class="num">−0.75</td><td class="num">−0.63</td><td class="num">0.72</td><td class="num">320</td></tr>
<tr><td>14–15</td><td class="num">1.80</td><td class="num">+0.30</td><td class="num">+0.42</td><td class="num">2.22</td><td class="num">0</td></tr>
<tr><td>15–16</td><td class="num">1.25</td><td class="num">−0.62</td><td class="num">−0.50</td><td class="num">0.75</td><td class="num">260</td></tr>
<tr><td>16–17</td><td class="num">1.50</td><td class="num">−0.40</td><td class="num">−0.28</td><td class="num">1.22</td><td class="num">0</td></tr>
<tr><td>17–18</td><td class="num">1.10</td><td class="num">−0.35</td><td class="num">−0.23</td><td class="num">0.87</td><td class="num">90</td></tr>
<tr><td>18–19</td><td class="num">1.70</td><td class="num">−0.10</td><td class="num">+0.02</td><td class="num">1.72</td><td class="num">0</td></tr>
<tr><td>19–20</td><td class="num">1.45</td><td class="num">−0.70</td><td class="num">−0.58</td><td class="num">0.87</td><td class="num">180</td></tr>
<tr><td><strong>Total</strong></td><td></td><td></td><td></td><td></td><td class="num"><strong>850</strong></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>850 m</strong><span>of cable below minimum cover, in a data room that shows it compliant everywhere</span></div>

<p>In four kilometres out of eight the cover falls below the minimum over at least one stretch, down to 0.72 m between KP 13 and KP 14. The 2021 minimum, 1.10 m, lay between KP 17 and KP 18, which today is not the worst section: the seabed does not drop where the cover was already low, but where the troughs arrive.</p>

<p>Correcting the constant is not a detail. Without it, the same four kilometres would give 1180 m below the minimum instead of 850, 39% more: an error in the new survey attributed to the seabed, in the same direction along the whole route.</p>

<h2>The objections that will come</h2>

<p>The first: the cable was installed compliant, and the report proves it. True, and not the question. The report proves how the work was done; the due diligence has to establish the condition of what is being bought. A cable laid to the highest standard can have 0.72 m of cover today: the two do not contradict each other, and the acquisition concerns the second.</p>

<p>The second: the design already allowed for mobility, setting the burial relative to a reference level the seabed is not expected to go below. In that case the object of the check changes, not the method: the 2026 seabed is compared with that level instead of with the installation seabed, and an absolute level is still needed to do it. In the example the criterion referred to the installation seabed, and the report said so.</p>

<p>The third: two different surveys cannot simply be subtracted, and the difference lies within their uncertainties. The vertical constant has already been removed on the stable section, with a residual scatter of 0.04 m. That leaves the cable position, known from the as-built with an uncertainty of 0.5 m: on a sand wave flank sloping at 8°, half a metre of error in plan is worth 0.5 × tan 8° = 0.07 m in level. Together they come to 0.08 m. Even at the two least clear-cut points, at 0.87 m, the shortfall from the minimum is 0.13 m, larger than that uncertainty; at the worst point it is 0.28 m.</p>

<h2>What the due diligence produces</h2>

<p>Not a verdict on the cable, but a list: four sections, their length, the minimum cover in each. That is the form in which the data serves whoever has to decide whether to plan additional protection, survey more often or take it into account in the negotiation. A report that says "compliant" serves none of the three, even when it is true.</p>

<p>And the example is the lucky case. Had the data room contained only the cover report, without the cable levels, the multibeam survey would have shown that the seabed has moved, but not how much the cover has fallen, because one of the two terms of the subtraction is missing.</p>

<h2>What to require in the data room</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The absolute level of the top of the cable, not only the cover.</strong><span class="t"> Point by point, with the vertical datum stated. It is the data that allows the cover to be updated with a bathymetric survey instead of a new tracking campaign.</span></span></li>
  <li><span class="k">02</span><span><strong>The as-built seabed surface, as a grid.</strong><span class="t"> In the same vertical reference as the cable levels. Without it, the stated cover can be neither rebuilt nor checked.</span></span></li>
  <li><span class="k">03</span><span><strong>The date of every dataset, and every later survey.</strong><span class="t"> Intermediate monitoring surveys show where and how fast the seabed moves, and make it possible to tell a trend from an event.</span></span></li>
  <li><span class="k">04</span><span><strong>The position uncertainty of the cable, with the system used to track it.</strong><span class="t"> On sand wave flanks an error in plan becomes an error in level, and has to be set beside the shortfall from the minimum.</span></span></li>
  <li><span class="k">05</span><span><strong>The burial design criterion.</strong><span class="t"> Cover relative to the installation seabed, or relative to a reference level: it decides what today's seabed must be compared with.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>An inherited dataset is read with two dates: the one on which it was acquired and the one on which it is needed. Between them, what moves has to be measured again, and what does not move has to be requested in a form that allows it.</p>

<p>In the example the second condition decides everything. The new survey costs the same with or without the cable levels, but only with the levels does it produce an answer. That is why the first request of a due diligence is not about the surveys to be done, but about the data the seller already has.</p>

<h3>References</h3>

<ul>
  <li>DNV-RP-0360, <em>Subsea power cables in shallow water</em> – recommendations for all phases of the life cycle of subsea power cables in shallow water.</li>
  <li>Carbon Trust, Offshore Wind Accelerator, <em>Cable Burial Risk Assessment</em> (CTC835, 2015) – a risk-based method for specifying burial depth.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides independent technical opinions on marine datasets and deliverables, including in the course of a due diligence. If you are assessing an asset and what its data room really says, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'accettazione-mobilitazione',
        'topic': 'owners',
        'date': '2026-10-12',
        'slug': {'it': 'accettazione-della-mobilitazione',
                 'en': 'mobilisation-acceptance'},
        'title': {
            'it': 'L’accettazione della mobilitazione, voce per voce: le verifiche che non possono fallire',
            'en': 'Mobilisation acceptance, item by item: the checks that cannot fail',
        },
        'meta_title': {
            'it': 'L’accettazione della mobilitazione | Insights',
            'en': 'Mobilisation acceptance | Insights',
        },
        'desc': {
            'it': ('Perché una voce del foglio di accettazione può risultare superata senza aver '
                   'verificato niente, e le due domande da porre a ogni voce: il riferimento è '
                   'indipendente dall’errore cercato, ed è più preciso della tolleranza?'),
            'en': ('Why an item on the acceptance sheet can pass without having verified anything, '
                   'and the two questions to put to every item: is the reference independent of the '
                   'error being sought, and is it more precise than the tolerance?'),
        },
        'abstract': {
            'it': ('Multibeam e single-beam concordano entro 0,03 m, e sbagliano entrambi di 0,10 m: '
                   'l’immersione di tutti e due viene dalla stessa lettura del bordo libero. Su un '
                   'canale da dragare di 300.000 m² sono 30.000 m³ che esistono soltanto nel rilievo.'),
            'en': ('Multibeam and single-beam agree within 0.03 m, and both are 0.10 m wrong: the '
                   'draft of each comes from the same freeboard reading. On a 300,000 m² channel '
                   'to be dredged, that is 30,000 m³ that exist only in the survey.'),
        },
        'body': {
            'it': """
<p class="lede">Alla fine della mobilitazione il rappresentante del committente firma un foglio di accettazione: una riga per voce, una differenza, una tolleranza, un esito. Quando tutte le righe dicono OK, la nave parte. Nessuna riga dice se quella verifica avrebbe potuto dare un esito diverso.</p>

<p>Ogni voce confronta il sistema con un riferimento. Perché il confronto dica qualcosa servono due condizioni, e il foglio non registra né l'una né l'altra: il riferimento deve essere indipendente dall'errore che si cerca, e deve essere più preciso della tolleranza. Se manca la prima, la voce passa qualunque sia l'errore. Se manca la seconda, l'esito dipende più dalla lettura che dal sistema.</p>

<h2>Perché si gioca tutto in banchina</h2>

<p>Dopo la partenza, il controllo di qualità confronta il dato con sé stesso: le linee trasversali con le principali, una passata con la sua reciproca. Questi confronti trovano gli errori che cambiano da una linea all'altra. Un errore costante – uguale su ogni linea, per tutta la campagna – compare identico nei due termini di ogni differenza e si cancella. Il controllo agli incroci non lo vede, per costruzione.</p>

<p>L'accettazione della mobilitazione è il momento in cui un errore costante si trova al costo minore, e spesso l'unico, perché è il solo in cui il sistema viene confrontato con qualcosa di esterno. Se lì la verifica non è in grado di fallire, l'errore parte con la nave e arriva nel deliverable.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma le proporzioni sono quelle di una campagna vera.</p>

<p>Un rilievo multibeam prima del dragaggio di un canale di accesso portuale: 2000 m di lunghezza per 150 m di larghezza, 300.000 m² in tutto. Le profondità sono ridotte alla marea misurata da un mareografo in porto, quindi nel calcolo entra l'immersione dei trasduttori: la distanza fra la superficie dell'acqua e la faccia di ciascun trasduttore. Il foglio di accettazione, alla partenza, riporta:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Voce</th><th>Confronto</th><th class="num">Differenza</th><th class="num">Tolleranza</th><th>Esito</th></tr>
</thead>
<tbody>
<tr><td>Heading</td><td>gyro contro azimut misurato da banchina con stazione totale</td><td class="num">0,15°</td><td class="num">0,50°</td><td>OK</td></tr>
<tr><td>Velocità del suono al trasduttore</td><td>sonda di scafo contro profilo SVP alla stessa profondità</td><td class="num">0,6 m/s</td><td class="num">2,0 m/s</td><td>OK</td></tr>
<tr><td>Profondità</td><td>multibeam contro single-beam, al nadir, in banchina</td><td class="num">0,03 m</td><td class="num">0,05 m</td><td>OK</td></tr>
</tbody>
</table>
</div>

<p>Tre voci, tre esiti positivi. La terza è quella da cui dipende il volume da dragare, e va riletta chiedendosi che cosa il single-beam ha in comune con il multibeam.</p>

<h2>Il riferimento che condivide l'errore</h2>

<p>L'immersione di un trasduttore non si misura direttamente. Il rilievo dimensionale dà la quota di ogni trasduttore rispetto a un punto di riferimento sullo scafo; in banchina si misura poi il bordo libero – la distanza fra quel punto e la superficie dell'acqua – e da quella sola lettura si ricavano le immersioni di tutti i trasduttori.</p>

<p>Nell'esempio la nave è larga 11,5 m e il bordo libero viene letto con una rotella su un fianco solo. Con le attrezzature di mobilitazione caricate dall'altra parte, la nave è inclinata di 1,0° verso il lato opposto a quello della lettura. Il fianco su cui si legge sta a 5,75 m dal piano diametrale, e a quella distanza un'inclinazione di 1,0° lo alza di 5,75 × tan 1° = 0,10 m. Il bordo libero letto è più grande di 0,10 m di quello al centro della nave, dove stanno i trasduttori: le immersioni risultano più piccole di 0,10 m, e ogni profondità più bassa di 0,10 m.</p>

<p>Il single-beam riceve la propria immersione dalla stessa lettura. I due ecoscandagli sbagliano quindi della stessa quantità, nello stesso verso, e la loro differenza – 0,03 m, dentro la tolleranza – contiene i rispettivi errori di montaggio e di misura, ma non l'errore comune. La voce è stata eseguita correttamente, e non poteva fallire per l'errore che conta.</p>

<h2>Che cosa costa 0,10 m</h2>

<p>Su tutto il canale il fondale sta sopra la quota di progetto, quindi uno spostamento verticale uniforme cambia il volume da dragare esattamente di area per spostamento: 300.000 m² × 0,10 m = 30.000 m³. Il rilievo mostra il fondale in media 0,80 m sopra la quota di progetto, cioè 240.000 m³; il fondale reale sta 0,70 m sopra, cioè 210.000 m³. Il volume del rilievo supera quello reale del 14%.</p>

<div class="pull"><strong>30.000 m³</strong><span>di dragaggio che esistono soltanto nel rilievo</span></div>

<p>Se il rilievo prima del dragaggio è la base delle quantità di contratto, quei 30.000 m³ entrano nell'offerta e nel programma, e qualcuno li paga senza che esistano. Il foglio di accettazione che avrebbe dovuto fermarli dice OK.</p>

<h2>Il riferimento meno preciso della tolleranza</h2>

<p>Il rimedio ovvio è un riferimento che non passi dal bordo libero: una misura diretta della profondità sotto i trasduttori. Ce ne sono due comuni, ed è qui che entra la seconda condizione. Lo scandaglio a mano – un peso su una sagola graduata – è indipendente, ma in banchina, con un po' di corrente e la lettura fatta alla superficie dell'acqua, la sua incertezza nell'esempio è di 0,05 m: quanto la tolleranza. Una barra calata sotto i trasduttori a una profondità segnata sul cavo, con l'eco letta dagli stessi ecoscandagli, ha nell'esempio un'incertezza di 0,02 m.</p>

<p>Con un errore reale di 0,10 m e una tolleranza di 0,05 m, la probabilità che la voce risulti OK dipende tutta dal riferimento. Nella tabella le incertezze sono scarti tipo, e gli errori di lettura seguono una distribuzione normale:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Riferimento</th><th class="num">Incertezza del confronto (m)</th><th class="num">OK con l'errore di 0,10 m</th><th class="num">OK senza errore</th></tr>
</thead>
<tbody>
<tr><td>Single-beam, stessa lettura del bordo libero</td><td class="num">0,02</td><td class="num">99%</td><td class="num">99%</td></tr>
<tr><td>Scandaglio a mano</td><td class="num">0,05</td><td class="num">16%</td><td class="num">68%</td></tr>
<tr><td>Barra a profondità nota</td><td class="num">0,02</td><td class="num">meno dell'1%</td><td class="num">99%</td></tr>
</tbody>
</table>
</div>

<p>Il single-beam dà la stessa risposta con l'errore e senza: non lo vede. Lo scandaglio a mano lo vede, ma male: lascia passare il trasduttore sbagliato circa una volta su sei e boccia quello corretto quasi una volta su tre. Solo la barra separa i due casi.</p>

<p>E c'è un effetto che la tabella non mostra. Una voce che fallisce non si chiude con un rifiuto: si rimisura. Se ogni misura è indipendente dalla precedente, con lo scandaglio a mano il trasduttore sbagliato di 0,10 m passa entro il terzo tentativo quattro volte su dieci. Il foglio riporta l'ultimo tentativo, non quanti ce ne sono stati.</p>

<h2>Le obiezioni che arriveranno</h2>

<p>La prima: il confronto fra multibeam e single-beam non serve a verificare l'immersione, ma a verificare che il multibeam misuri come un ecoscandaglio più semplice. È vero, ed è proprio il punto. Quella voce verifica i trasduttori, non la loro immersione; ma nel foglio è l'unica voce verticale, si intitola «profondità», e chi la legge la prende per la verifica della profondità.</p>

<p>La seconda: si riduce con le altezze GNSS, quindi l'immersione non entra nel calcolo. In quel caso la lettura del bordo libero esce davvero dal calcolo, e con essa l'errore dell'esempio; al suo posto entra la distanza verticale fra antenna e trasduttori, presa dal rilievo dimensionale. La domanda però resta la stessa, e va posta alla voce che la sostituisce: con che cosa si confronta, e che cosa ha in comune con ciò che verifica.</p>

<p>La terza: il volume pagato è la differenza fra il rilievo prima e quello dopo il dragaggio, e un errore costante si cancella nella differenza. Si cancella se i due rilievi hanno lo stesso errore: stessa nave, stessa lettura del bordo libero, stessa inclinazione. Una nuova mobilitazione è una nuova lettura, e i due rilievi non di rado li eseguono soggetti diversi. E prima che esista un rilievo dopo il dragaggio, il volume del primo ha già fissato l'offerta.</p>

<h2>Cosa richiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Per ogni voce, che cosa ha in comune il riferimento con il sistema.</strong><span class="t"> Una colonna in più nel foglio di accettazione. Dove la risposta non è «niente», la voce non verifica l'errore comune, e il foglio deve dirlo.</span></span></li>
  <li><span class="k">02</span><span><strong>L'incertezza del riferimento accanto alla tolleranza.</strong><span class="t"> Un riferimento incerto quanto la tolleranza produce un esito che dipende più dalla lettura che dal sistema. Il rapporto fra le due si fissa prima della mobilitazione, non davanti al risultato.</span></span></li>
  <li><span class="k">03</span><span><strong>Tutti i tentativi registrati, non solo l'ultimo.</strong><span class="t"> Una voce superata al terzo tentativo è un'informazione diversa da una superata al primo.</span></span></li>
  <li><span class="k">04</span><span><strong>Una verifica verticale che non passi dal bordo libero.</strong><span class="t"> Una barra calata sotto i trasduttori, o un confronto con un livello noto; e il bordo libero letto sui due fianchi, con l'inclinazione registrata.</span></span></li>
  <li><span class="k">05</span><span><strong>Tolleranze derivate dall'uso del dato.</strong><span class="t"> Sul canale dell'esempio una tolleranza di 0,05 m sulla profondità vale 15.000 m³. Se quel volume è troppo, la tolleranza è troppo larga, qualunque cosa dica la procedura generica.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un foglio di accettazione elenca voci superate. Per ognuna andrebbe chiesto se avrebbe potuto non esserlo: se il riferimento era indipendente dall'errore cercato, e abbastanza preciso da vederlo. Una voce che non poteva fallire non è una verifica trascurata da chi era in banchina; è una verifica progettata male, e lo è dal giorno in cui la procedura è stata approvata.</p>

<p>Gli errori costanti sono proprio quelli che il controllo di qualità successivo non trova. Si trovano in banchina, con un riferimento esterno, oppure li trova qualcun altro, più tardi e a un costo diverso.</p>

<h3>Riferimenti</h3>

<ul>
  <li>JCGM 106:2012, <em>Evaluation of measurement data – The role of measurement uncertainty in conformity assessment</em>, pubblicato anche come ISO/IEC Guide 98-4 – il rischio di accettare un elemento non conforme e quello di rifiutarne uno conforme, in funzione dell'incertezza di misura.</li>
</ul>

<div class="callout">
  <p>CLEGAR rappresenta il committente in banchina e a bordo, e verifica in modo indipendente l'accettazione della mobilitazione. Se state preparando la specifica di una mobilitazione, o volete sapere che cosa dice davvero un foglio di accettazione già firmato, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">At the end of mobilisation the client representative signs an acceptance sheet: one row per item, a difference, a tolerance, an outcome. When every row says OK, the vessel sails. No row says whether that check could have produced a different outcome.</p>

<p>Each item compares the system with a reference. For the comparison to say anything, two conditions are needed, and the sheet records neither: the reference must be independent of the error being sought, and it must be more precise than the tolerance. Without the first, the item passes whatever the error. Without the second, the outcome depends more on the reading than on the system.</p>

<h2>Why it is all decided on the quayside</h2>

<p>Once the vessel has sailed, quality control compares the data with itself: cross lines with main lines, one pass with its reciprocal. These comparisons find the errors that change from one line to the next. A constant error – the same on every line, for the whole campaign – appears identically in both terms of every difference and cancels. The crossline check does not see it, by construction.</p>

<p>Mobilisation acceptance is the moment when a constant error is cheapest to find, and often the only one, because it is the only time the system is compared with something external. If the check there cannot fail, the error sails with the vessel and ends up in the deliverable.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the proportions are those of a real campaign.</p>

<p>A multibeam survey ahead of dredging a port approach channel: 2000 m long by 150 m wide, 300,000 m² in all. Depths are reduced to the tide measured by a gauge in the port, so the transducer draft enters the calculation: the distance between the water surface and the face of each transducer. At sailing, the acceptance sheet reads:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Item</th><th>Comparison</th><th class="num">Difference</th><th class="num">Tolerance</th><th>Outcome</th></tr>
</thead>
<tbody>
<tr><td>Heading</td><td>gyro against azimuth measured from the quay by total station</td><td class="num">0.15°</td><td class="num">0.50°</td><td>OK</td></tr>
<tr><td>Sound velocity at the transducer</td><td>hull probe against SVP profile at the same depth</td><td class="num">0.6 m/s</td><td class="num">2.0 m/s</td><td>OK</td></tr>
<tr><td>Depth</td><td>multibeam against single-beam, at nadir, alongside</td><td class="num">0.03 m</td><td class="num">0.05 m</td><td>OK</td></tr>
</tbody>
</table>
</div>

<p>Three items, three passes. The third is the one the dredging volume depends on, and it is worth re-reading with one question: what does the single-beam have in common with the multibeam?</p>

<h2>The reference that shares the error</h2>

<p>A transducer's draft is not measured directly. The dimensional control survey gives the height of each transducer relative to a reference point on the hull; alongside, the freeboard – the distance between that point and the water surface – is then measured, and from that single reading the drafts of all the transducers are derived.</p>

<p>In the example the vessel has a beam of 11.5 m and the freeboard is read with a tape on one side only. With the mobilisation equipment loaded on the other side, the vessel lists 1.0° away from the side where the reading is taken. The side being read is 5.75 m from the centreline, and at that distance a list of 1.0° raises it by 5.75 × tan 1° = 0.10 m. The freeboard read is 0.10 m greater than at the centre of the vessel, where the transducers are: the drafts come out 0.10 m too small, and every depth 0.10 m too shallow.</p>

<p>The single-beam takes its draft from the same reading. The two echo sounders are therefore wrong by the same amount, in the same direction, and their difference – 0.03 m, within tolerance – contains their individual mounting and measurement errors, but not the common one. The item was carried out correctly, and it could not fail for the error that matters.</p>

<h2>What 0.10 m costs</h2>

<p>Across the whole channel the seabed lies above the design level, so a uniform vertical shift changes the dredging volume by exactly area times shift: 300,000 m² × 0.10 m = 30,000 m³. The survey shows the seabed on average 0.80 m above the design level, or 240,000 m³; the real seabed is 0.70 m above it, or 210,000 m³. The survey volume exceeds the real one by 14%.</p>

<div class="pull"><strong>30,000 m³</strong><span>of dredging that exist only in the survey</span></div>

<p>If the pre-dredge survey is the basis of the contract quantities, those 30,000 m³ go into the tender and the schedule, and someone pays for them without their existing. The acceptance sheet that should have stopped them says OK.</p>

<h2>The reference less precise than the tolerance</h2>

<p>The obvious remedy is a reference that does not go through the freeboard: a direct measurement of the depth below the transducers. There are two common ones, and this is where the second condition comes in. The lead line – a weight on a graduated line – is independent, but alongside, with some current and the reading taken at the water surface, its uncertainty in the example is 0.05 m: as large as the tolerance. A bar lowered beneath the transducers to a depth marked on its cable, with the echo read by the echo sounders themselves, has an uncertainty of 0.02 m in the example.</p>

<p>With a real error of 0.10 m and a tolerance of 0.05 m, the probability that the item comes out OK depends entirely on the reference. In the table the uncertainties are standard deviations, and reading errors follow a normal distribution:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Reference</th><th class="num">Uncertainty of the comparison (m)</th><th class="num">OK with the 0.10 m error</th><th class="num">OK with no error</th></tr>
</thead>
<tbody>
<tr><td>Single-beam, same freeboard reading</td><td class="num">0.02</td><td class="num">99%</td><td class="num">99%</td></tr>
<tr><td>Lead line</td><td class="num">0.05</td><td class="num">16%</td><td class="num">68%</td></tr>
<tr><td>Bar at a known depth</td><td class="num">0.02</td><td class="num">under 1%</td><td class="num">99%</td></tr>
</tbody>
</table>
</div>

<p>The single-beam gives the same answer with the error and without it: it does not see it. The lead line sees it, but poorly: it lets the wrong transducer through about one time in six and fails the correct one nearly one time in three. Only the bar separates the two cases.</p>

<p>And there is an effect the table does not show. An item that fails is not closed with a rejection: it is measured again. If each measurement is independent of the previous one, with the lead line the transducer that is 0.10 m out passes by the third attempt four times in ten. The sheet records the last attempt, not how many there were.</p>

<h2>The objections that will come</h2>

<p>The first: the comparison between multibeam and single-beam is not meant to verify the draft, but to verify that the multibeam measures like a simpler echo sounder. True, and that is exactly the point. That item verifies the transducers, not their draft; but on the sheet it is the only vertical item, it is headed "depth", and whoever reads it takes it for the depth check.</p>

<p>The second: depths are reduced with GNSS heights, so the draft does not enter the calculation. In that case the freeboard reading really does leave the calculation, and with it the error in the example; in its place comes the vertical distance between antenna and transducers, taken from the dimensional control survey. The question stays the same, though, and must be put to the item that replaces it: what is it compared with, and what does that have in common with what it verifies.</p>

<p>The third: the volume paid for is the difference between the pre-dredge and post-dredge surveys, and a constant error cancels in the difference. It cancels if the two surveys have the same error: same vessel, same freeboard reading, same list. A new mobilisation is a new reading, and the two surveys are not infrequently carried out by different parties. And before any post-dredge survey exists, the volume of the first has already set the tender.</p>

<h2>What to require in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>For each item, what the reference has in common with the system.</strong><span class="t"> One more column on the acceptance sheet. Where the answer is not "nothing", the item does not verify the common error, and the sheet must say so.</span></span></li>
  <li><span class="k">02</span><span><strong>The uncertainty of the reference next to the tolerance.</strong><span class="t"> A reference as uncertain as the tolerance produces an outcome that depends more on the reading than on the system. The ratio between the two is set before mobilisation, not in front of the result.</span></span></li>
  <li><span class="k">03</span><span><strong>Every attempt recorded, not just the last.</strong><span class="t"> An item passed at the third attempt is different information from one passed at the first.</span></span></li>
  <li><span class="k">04</span><span><strong>A vertical check that does not go through the freeboard.</strong><span class="t"> A bar lowered beneath the transducers, or a comparison with a known level; and the freeboard read on both sides, with the list recorded.</span></span></li>
  <li><span class="k">05</span><span><strong>Tolerances derived from the use of the data.</strong><span class="t"> On the channel in the example, a depth tolerance of 0.05 m is worth 15,000 m³. If that volume is too much, the tolerance is too loose, whatever the generic procedure says.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>An acceptance sheet lists items passed. Of each one it is worth asking whether it could have failed: whether the reference was independent of the error sought, and precise enough to see it. An item that could not fail is not a check neglected by whoever was on the quay; it is a badly designed check, and has been since the day the procedure was approved.</p>

<p>Constant errors are precisely the ones that later quality control does not find. They are found on the quayside, against an external reference, or someone else finds them, later and at a different cost.</p>

<h3>References</h3>

<ul>
  <li>JCGM 106:2012, <em>Evaluation of measurement data – The role of measurement uncertainty in conformity assessment</em>, also published as ISO/IEC Guide 98-4 – the risk of accepting a non-conforming item and of rejecting a conforming one, as a function of measurement uncertainty.</li>
</ul>

<div class="callout">
  <p>CLEGAR represents the client on the quayside and on board, and independently verifies mobilisation acceptance. If you are preparing the specification for a mobilisation, or want to know what an acceptance sheet already signed actually says, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'seconda-opinione',
        'topic': 'advisory',
        'date': '2026-10-09',
        'slug': {'it': 'seconda-opinione-prima-dell-accettazione',
                 'en': 'second-opinion-before-acceptance'},
        'title': {
            'it': 'La seconda opinione prima di firmare un’accettazione: che cosa il QC del contractor non controlla',
            'en': 'A second opinion before signing an acceptance: what the contractor’s QC does not check',
        },
        'meta_title': {
            'it': 'La seconda opinione prima dell’accettazione | Insights',
            'en': 'A second opinion before acceptance | Insights',
        },
        'desc': {
            'it': ('Perché una seconda opinione che rilegge il QC del contractor arriva alle sue stesse '
                   'conclusioni, e che cosa va controllato prima di firmare un’accettazione: le '
                   'assunzioni del deliverable, confrontate con dati indipendenti.'),
            'en': ('Why a second opinion that re-reads the contractor’s QC reaches the same conclusions, '
                   'and what to check before signing an acceptance: the assumptions behind the '
                   'deliverable, set against independent data.'),
        },
        'abstract': {
            'it': ('Una mappa di spessori consegnata in metri, convertita da tempi con una velocità che '
                   'sulla mappa non compare. Cinque CPT già pagati dicevano che quella velocità era '
                   'troppo alta, e l’errore spostava 7,5 km di tracciato – un quarto di quello adatto '
                   'al jetting – nella classe sbagliata.'),
            'en': ('A thickness map delivered in metres, converted from time with a velocity that does '
                   'not appear on the map. Five CPTs already paid for showed that velocity was too '
                   'high, and the error moved 7.5 km of route – a quarter of the length suited to '
                   'jetting – into the wrong class.'),
        },
        'body': {
            'it': """
<p class="lede">Prima di firmare l'accettazione di un deliverable di interpretazione, il committente riceve il rapporto di QC del contractor: le verifiche previste dalla specifica, tutte superate. Una seconda opinione che rilegge quel rapporto arriva quasi sempre alla stessa conclusione, perché controlla le stesse cose.</p>

<p>Il QC del contractor verifica che il lavoro sia coerente con sé stesso: che gli orizzonti siano tracciati con continuità, che agli incroci delle linee lo stesso riflettore cada alla stessa profondità, che i file siano nel formato richiesto. Non verifica, perché non è il suo compito, le scelte su cui l'interpretazione si regge. Una seconda opinione utile comincia da lì: dalle assunzioni che il deliverable dà per scontate, messe a confronto con dati che il contractor non ha usato per produrlo.</p>

<h2>Il numero che non compare sulla mappa</h2>

<p>Un profilatore sub-bottom non misura profondità sotto il fondale: misura tempi. Il riflettore che segna la base dei sedimenti soffici arriva qualche millesimo di secondo dopo l'eco del fondale, e per trasformare quel ritardo in metri serve la velocità di propagazione nei sedimenti. Lo spessore è quella velocità moltiplicata per il tempo di andata e ritorno, diviso due.</p>

<p>Lungo un tracciato quella velocità raramente si misura. Si assume: un valore unico per tutta l'unità, scritto in un'appendice del rapporto. La mappa consegnata al committente riporta metri, e la velocità che li ha prodotti non vi compare. Non è la velocità del suono in acqua, che si misura con un profilo a ogni campagna: è quella nei sedimenti, che nessun profilo misura.</p>

<p>I sedimenti fini superficiali, ricchi d'acqua, propagano il suono a velocità vicine a quella dell'acqua di mare. Un valore assunto più alto produce spessori più grandi in proporzione: una velocità più alta del 10% dà spessori più grandi del 10%, su tutta la mappa.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma le proporzioni sono quelle di un tracciato vero.</p>

<p>Un tracciato di cavo lungo 42 km. Il deliverable è la mappa dello spessore dei sedimenti soffici sopra uno strato di argilla consistente, convertita da tempi a metri con una velocità di 1650 m/s. Chi progetta l'interramento ha fissato un criterio: dove i sedimenti soffici superano 1,8 m il cavo si interra con un mezzo a getti d'acqua, il jetting; dove sono meno, serve un mezzo diverso. La mappa diventa così una classificazione del tracciato, tratto per tratto.</p>

<p>Lungo il tracciato ci sono cinque CPT della campagna geotecnica, ciascuno entro 10 m dalla linea sismica più vicina. In ogni CPT il passaggio all'argilla consistente si legge come un aumento netto della resistenza di punta: è una profondità misurata, indipendente dalla velocità assunta, e il contractor geofisico non l'ha usata per la conversione.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Punto</th><th class="num">Ritardo del riflettore (ms)</th><th class="num">Spessore dalla mappa (m)</th><th class="num">Profondità al CPT (m)</th><th class="num">Differenza (m)</th><th class="num">Velocità implicita (m/s)</th></tr>
</thead>
<tbody>
<tr><td>CPT-01</td><td class="num">3,20</td><td class="num">2,64</td><td class="num">2,43</td><td class="num">0,21</td><td class="num">1519</td></tr>
<tr><td>CPT-02</td><td class="num">2,30</td><td class="num">1,90</td><td class="num">1,74</td><td class="num">0,16</td><td class="num">1513</td></tr>
<tr><td>CPT-03</td><td class="num">4,00</td><td class="num">3,30</td><td class="num">3,05</td><td class="num">0,25</td><td class="num">1525</td></tr>
<tr><td>CPT-04</td><td class="num">1,90</td><td class="num">1,57</td><td class="num">1,44</td><td class="num">0,13</td><td class="num">1516</td></tr>
<tr><td>CPT-05</td><td class="num">2,80</td><td class="num">2,31</td><td class="num">2,14</td><td class="num">0,17</td><td class="num">1529</td></tr>
</tbody>
</table>
</div>

<p>In tutti e cinque i punti la mappa dà uno spessore maggiore di quello trovato dal CPT. La velocità che riconcilia tempi e profondità – il doppio della profondità al CPT diviso il ritardo – sta fra 1513 e 1529 m/s, con una media di 1520 m/s. Con la velocità assunta, ogni spessore della mappa risulta più grande dell'8,6% di quello che si ottiene con la velocità dei CPT.</p>

<h2>Perché l'8,6% diventa un quarto del tracciato</h2>

<p>Un errore dell'8,6% sullo spessore, preso da solo, sembra tollerabile. Ma la mappa non viene letta per i suoi spessori: viene usata per classificare il tracciato rispetto a una soglia. E vicino alla soglia un errore proporzionale non sposta un numero, sposta interi tratti da una classe all'altra.</p>

<p>La soglia di 1,8 m corrisponde, a 1650 m/s, a un ritardo di 2,18 ms; a 1520 m/s, a un ritardo di 2,37 ms. Ogni tratto in cui il riflettore arriva fra 2,18 e 2,37 ms dopo il fondale è adatto al jetting secondo la mappa consegnata, e non lo è secondo i CPT.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Ritardo del riflettore</th><th class="num">Tracciato (km)</th><th>Secondo la mappa (1650 m/s)</th><th>Secondo i CPT (1520 m/s)</th></tr>
</thead>
<tbody>
<tr><td>meno di 2,18 ms</td><td class="num">11,0</td><td>meno di 1,8 m</td><td>meno di 1,8 m</td></tr>
<tr><td>da 2,18 a 2,37 ms</td><td class="num">7,5</td><td>jetting</td><td>meno di 1,8 m</td></tr>
<tr><td>2,37 ms e oltre</td><td class="num">23,5</td><td>jetting</td><td>jetting</td></tr>
<tr><td><strong>Totale</strong></td><td class="num"><strong>42,0</strong></td><td></td><td></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>7,5 km</strong><span>di tracciato adatto al jetting sulla mappa, e non nei CPT</span></div>

<p>La mappa consegnata dà 31,0 km adatti al jetting, il 74% del tracciato. Con la velocità dei CPT sono 23,5 km, il 56%. I 7,5 km che cambiano classe sono il 24% della lunghezza che il progettista considerava risolta: quasi un quarto. Il CPT-02 cade proprio in quella fascia: la mappa vi indica 1,90 m, il CPT trova l'argilla consistente a 1,74 m.</p>

<p>Finché la mappa resta una mappa, un errore di spessore resta un errore di spessore, e nessuno lo nota. Diventa un costo quando la mappa diventa la base su cui un altro contractor sceglie i mezzi e quota l'interramento.</p>

<h2>Le obiezioni che arriveranno</h2>

<p>La prima: la velocità di conversione è un'assunzione dichiarata, e il rapporto attribuisce agli spessori un'incertezza del 10%. È vero, ed è il motivo per cui la seconda opinione deve guardarci. Un'assunzione che si può confrontare con dati già in mano al committente non è un'incertezza: è una verifica non fatta. E un'incertezza scritta nel testo non cambia la mappa, perché la classificazione è disegnata sul valore centrale, ed è quella che arriva al progettista.</p>

<p>La seconda è più seria: il riflettore sismico e il passaggio di resistenza nel CPT non sono la stessa superficie. Il contrasto acustico può cadere un po' sopra o un po' sotto il punto in cui la resistenza di punta aumenta, e il CPT non sta esattamente sulla linea. Anche questo è vero, ma produce un errore di forma diversa. Uno scarto fra le due superfici sposterebbe tutte le profondità della stessa quantità in metri; un errore di velocità le sposta in proporzione allo spessore. Nell'esempio le differenze crescono con lo spessore – 0,13 m dove la mappa dà 1,57 m, 0,25 m dove ne dà 3,30 – e restano tutte fra il 7% e il 9% dello spessore della mappa. È la firma di una velocità, non di uno scarto.</p>

<p>Resta il caso. Se gli errori fossero casuali, con la stessa probabilità di cadere da una parte o dall'altra, cinque differenze dello stesso segno capiterebbero una volta su trentadue. Non basta a escluderlo, ma basta a non firmare senza una spiegazione.</p>

<h2>Che cosa non fa una seconda opinione</h2>

<p>Non rifà l'interpretazione. Nell'esempio non serve ritracciare un solo orizzonte: serve una tabella di cinque righe, costruita con dati che il committente ha già pagato. Il lavoro della seconda opinione è sapere dove guardare – le assunzioni che il deliverable non mostra, e l'uso che ne verrà fatto – e farlo prima della firma.</p>

<p>Il momento conta. Prima dell'accettazione, una nuova conversione con una velocità tarata sui CPT è una correzione dentro il contratto di survey. Dopo, il dato è passato a chi progetta e a chi installa, e la stessa correzione diventa un lavoro nuovo, oppure una contestazione.</p>

<h2>Cosa richiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La velocità di conversione scritta sulla mappa, non solo nel rapporto.</strong><span class="t"> Per ogni unità, con la sua origine: misurata, tarata su dati geotecnici, oppure assunta dalla letteratura.</span></span></li>
  <li><span class="k">02</span><span><strong>Una tabella di taratura su ogni CPT o carotaggio disponibile.</strong><span class="t"> Ritardo, spessore convertito, profondità geotecnica, differenza e velocità implicita: la tabella dell'esempio, che costa poche ore a chi ha già i dati.</span></span></li>
  <li><span class="k">03</span><span><strong>La taratura prima dell'accettazione, non dopo.</strong><span class="t"> Se i dati geotecnici arrivano più tardi, la specifica prevede che la conversione venga rivista al loro arrivo, e l'accettazione la aspetta.</span></span></li>
  <li><span class="k">04</span><span><strong>Le soglie d'uso dichiarate al contractor.</strong><span class="t"> Se la mappa servirà a classificare il tracciato rispetto a uno spessore, il contractor deve saperlo, e indicare la fascia di ritardi in cui la classe dipende dalla velocità scelta.</span></span></li>
  <li><span class="k">05</span><span><strong>I ritardi consegnati insieme agli spessori.</strong><span class="t"> Con i tempi in mano, una conversione diversa si rifà in un giorno; senza, si rifà l'interpretazione.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un rapporto di QC dice se il lavoro è stato fatto come la specifica chiedeva. Non dice se le scelte che la specifica lasciava al contractor reggono il confronto con il resto dei dati del progetto. È lì che una seconda opinione serve, ed è lì che di solito nessuno guarda, perché ogni verifica prevista risulta superata.</p>

<p>Nell'esempio la mappa era corretta per la velocità con cui era stata costruita; era la velocità a non essere controllata. Il controllo esisteva già, in cinque CPT, e mancava soltanto qualcuno che li mettesse accanto alla mappa prima della firma.</p>

<h3>Riferimenti</h3>

<ul>
  <li>ISO 19901-10:2021, <em>Petroleum and natural gas industries – Specific requirements for offshore structures – Part 10: Marine geophysical investigations</em> – requisiti per le indagini geofisiche marine, compresi la mappatura del sottofondo e il reporting.</li>
  <li>E. L. Hamilton, «Geoacoustic modeling of the sea floor», <em>Journal of the Acoustical Society of America</em>, 68(5), 1980, pp. 1313–1340 – proprietà acustiche dei sedimenti marini, velocità di propagazione comprese.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce pareri tecnici indipendenti su deliverable geofisici e ground model, prima di un'accettazione o nel corso di una due diligence. Se state per firmare un'accettazione, o volete sapere su quali assunzioni si regge un dataset che vi è stato consegnato, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">Before signing the acceptance of an interpretation deliverable, the client receives the contractor's QC report: the checks the specification called for, all passed. A second opinion that re-reads that report almost always reaches the same conclusion, because it checks the same things.</p>

<p>The contractor's QC verifies that the work is consistent with itself: that horizons are picked continuously, that at line crossings the same reflector falls at the same depth, that the files are in the required format. It does not verify, because that is not its job, the choices the interpretation rests on. A useful second opinion starts there: with the assumptions the deliverable takes for granted, set against data the contractor did not use to produce it.</p>

<h2>The number that is not on the map</h2>

<p>A sub-bottom profiler does not measure depth below the seabed: it measures time. The reflector marking the base of the soft sediments arrives a few milliseconds after the seabed echo, and turning that delay into metres takes the propagation velocity in the sediments. The thickness is that velocity multiplied by the two-way time, divided by two.</p>

<p>Along a route that velocity is rarely measured. It is assumed: a single value for the whole unit, written in an appendix of the report. The map delivered to the client shows metres, and the velocity that produced them does not appear on it. This is not the sound velocity in water, which is measured with a profile on every campaign: it is the velocity in the sediments, which no profile measures.</p>

<p>Fine-grained surface sediments, rich in water, carry sound at velocities close to that of seawater. An assumed value that is too high produces thicknesses that are too large in proportion: a velocity 10% higher gives thicknesses 10% larger, across the whole map.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the proportions are those of a real route.</p>

<p>A cable route 42 km long. The deliverable is a map of the thickness of soft sediments above a layer of stiff clay, converted from time to metres with a velocity of 1650 m/s. The burial designer has set a criterion: where the soft sediments exceed 1.8 m the cable is buried with a water-jetting tool; where they are thinner, a different tool is needed. The map thus becomes a classification of the route, section by section.</p>

<p>Along the route there are five CPTs from the geotechnical campaign, each within 10 m of the nearest seismic line. In each CPT the transition to stiff clay shows as a sharp increase in cone resistance: a measured depth, independent of the assumed velocity, and the geophysical contractor did not use it for the conversion.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Location</th><th class="num">Reflector delay (ms)</th><th class="num">Thickness from map (m)</th><th class="num">Depth at CPT (m)</th><th class="num">Difference (m)</th><th class="num">Implied velocity (m/s)</th></tr>
</thead>
<tbody>
<tr><td>CPT-01</td><td class="num">3.20</td><td class="num">2.64</td><td class="num">2.43</td><td class="num">0.21</td><td class="num">1519</td></tr>
<tr><td>CPT-02</td><td class="num">2.30</td><td class="num">1.90</td><td class="num">1.74</td><td class="num">0.16</td><td class="num">1513</td></tr>
<tr><td>CPT-03</td><td class="num">4.00</td><td class="num">3.30</td><td class="num">3.05</td><td class="num">0.25</td><td class="num">1525</td></tr>
<tr><td>CPT-04</td><td class="num">1.90</td><td class="num">1.57</td><td class="num">1.44</td><td class="num">0.13</td><td class="num">1516</td></tr>
<tr><td>CPT-05</td><td class="num">2.80</td><td class="num">2.31</td><td class="num">2.14</td><td class="num">0.17</td><td class="num">1529</td></tr>
</tbody>
</table>
</div>

<p>At all five locations the map gives a greater thickness than the CPT found. The velocity that reconciles times and depths – twice the depth at the CPT divided by the delay – lies between 1513 and 1529 m/s, with a mean of 1520 m/s. With the assumed velocity, every thickness on the map is 8.6% larger than the one obtained with the CPT velocity.</p>

<h2>Why 8.6% becomes a quarter of the route</h2>

<p>An 8.6% error in thickness, taken on its own, looks tolerable. But the map is not read for its thicknesses: it is used to classify the route against a threshold. And near the threshold a proportional error does not shift a number, it shifts whole sections from one class to the other.</p>

<p>The 1.8 m threshold corresponds, at 1650 m/s, to a delay of 2.18 ms; at 1520 m/s, to a delay of 2.37 ms. Every section where the reflector arrives between 2.18 and 2.37 ms after the seabed is suited to jetting according to the delivered map, and is not according to the CPTs.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Reflector delay</th><th class="num">Route (km)</th><th>According to the map (1650 m/s)</th><th>According to the CPTs (1520 m/s)</th></tr>
</thead>
<tbody>
<tr><td>under 2.18 ms</td><td class="num">11.0</td><td>under 1.8 m</td><td>under 1.8 m</td></tr>
<tr><td>2.18 to 2.37 ms</td><td class="num">7.5</td><td>jetting</td><td>under 1.8 m</td></tr>
<tr><td>2.37 ms and over</td><td class="num">23.5</td><td>jetting</td><td>jetting</td></tr>
<tr><td><strong>Total</strong></td><td class="num"><strong>42.0</strong></td><td></td><td></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>7.5 km</strong><span>of route suited to jetting on the map, and not in the CPTs</span></div>

<p>The delivered map gives 31.0 km suited to jetting, 74% of the route. With the CPT velocity it is 23.5 km, 56%. The 7.5 km that change class are 24% of the length the designer considered settled: nearly a quarter. CPT-02 falls right in that band: the map shows 1.90 m there, and the CPT finds the stiff clay at 1.74 m.</p>

<p>As long as the map stays a map, a thickness error stays a thickness error, and nobody notices it. It becomes a cost when the map becomes the basis on which another contractor chooses its tools and prices the burial.</p>

<h2>The objections that will come</h2>

<p>The first: the conversion velocity is a declared assumption, and the report gives the thicknesses an uncertainty of 10%. True, and that is why the second opinion has to look at it. An assumption that can be checked against data the client already holds is not an uncertainty: it is a check not made. And an uncertainty written in the text does not change the map, because the classification is drawn on the central value, and that is what reaches the designer.</p>

<p>The second is more serious: the seismic reflector and the resistance transition in the CPT are not the same surface. The acoustic contrast may fall slightly above or below the point where cone resistance rises, and the CPT is not exactly on the line. That is also true, but it produces an error of a different shape. An offset between the two surfaces would shift every depth by the same amount in metres; a velocity error shifts them in proportion to the thickness. In the example the differences grow with the thickness – 0.13 m where the map shows 1.57 m, 0.25 m where it shows 3.30 – and all stay between 7% and 9% of the map thickness. That is the signature of a velocity, not of an offset.</p>

<p>That leaves chance. If the errors were random, equally likely to fall either way, five differences of the same sign would occur once in thirty-two. That is not enough to rule it out, but it is enough not to sign without an explanation.</p>

<h2>What a second opinion does not do</h2>

<p>It does not redo the interpretation. In the example not a single horizon needs re-picking: what is needed is a five-row table, built from data the client has already paid for. The work of a second opinion is knowing where to look – the assumptions the deliverable does not show, and the use it will be put to – and doing so before the signature.</p>

<p>Timing matters. Before acceptance, a new conversion with a velocity calibrated on the CPTs is a correction within the survey contract. Afterwards, the data has passed to those who design and those who install, and the same correction becomes new work, or a claim.</p>

<h2>What to require in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The conversion velocity written on the map, not only in the report.</strong><span class="t"> For each unit, with its origin: measured, calibrated on geotechnical data, or assumed from the literature.</span></span></li>
  <li><span class="k">02</span><span><strong>A calibration table on every available CPT or core.</strong><span class="t"> Delay, converted thickness, geotechnical depth, difference and implied velocity: the table in the example, which costs a few hours to whoever already has the data.</span></span></li>
  <li><span class="k">03</span><span><strong>Calibration before acceptance, not after.</strong><span class="t"> If the geotechnical data arrives later, the specification provides for the conversion to be revised when it arrives, and acceptance waits for it.</span></span></li>
  <li><span class="k">04</span><span><strong>The thresholds of use declared to the contractor.</strong><span class="t"> If the map will be used to classify the route against a thickness, the contractor must know it, and show the band of delays in which the class depends on the chosen velocity.</span></span></li>
  <li><span class="k">05</span><span><strong>The delays delivered together with the thicknesses.</strong><span class="t"> With the times in hand, a different conversion is redone in a day; without them, the interpretation is redone.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A QC report says whether the work was done as the specification asked. It does not say whether the choices the specification left to the contractor stand up against the rest of the project's data. That is where a second opinion is useful, and that is where nobody usually looks, because every check called for has been passed.</p>

<p>In the example the map was correct for the velocity it was built with; it was the velocity that went unchecked. The check already existed, in five CPTs, and all that was missing was someone to set them beside the map before the signature.</p>

<h3>References</h3>

<ul>
  <li>ISO 19901-10:2021, <em>Petroleum and natural gas industries – Specific requirements for offshore structures – Part 10: Marine geophysical investigations</em> – requirements for marine geophysical investigations, including sub-seafloor mapping and reporting.</li>
  <li>E. L. Hamilton, "Geoacoustic modeling of the sea floor", <em>Journal of the Acoustical Society of America</em>, 68(5), 1980, pp. 1313–1340 – acoustic properties of marine sediments, including propagation velocity.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides independent technical opinions on geophysical deliverables and ground models, before an acceptance or in the course of a due diligence. If you are about to sign an acceptance, or want to know which assumptions a dataset you have been given rests on, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'witnessing-calibrazione',
        'topic': 'owners',
        'date': '2026-10-08',
        'slug': {'it': 'witnessing-di-una-calibrazione',
                 'en': 'witnessing-a-calibration'},
        'title': {
            'it': 'Il witnessing di una calibrazione: che cosa si firma e che cosa si guarda',
            'en': 'Witnessing a calibration: what you sign and what you look at',
        },
        'meta_title': {
            'it': 'Il witnessing di una calibrazione | Insights',
            'en': 'Witnessing a calibration | Insights',
        },
        'desc': {
            'it': ('Perché il valore sul certificato di un patch test non dice se la calibrazione '
                   'ha funzionato, e qual è l’unico dato che lo direbbe: il residuo di una passata '
                   'di conferma sui fasci esterni.'),
            'en': ('Why the value on a patch test certificate does not say whether the calibration '
                   'worked, and what the one figure that would is: the residual of a confirmation '
                   'pass on the outer beams.'),
        },
        'abstract': {
            'it': ('Correzione giusta o segno rovesciato, il certificato scrive la stessa riga. '
                   'In mezzo ci sono 0,02 m di residuo contro 0,40 m, cioè il 63% del TVU ammesso '
                   'dall’Ordine 1a consumato da un errore di segno – e a distinguerli serve una passata '
                   'che quasi nessuna specifica richiede.'),
            'en': ('Right correction or reversed sign, the certificate records the same line. '
                   'Between them lie 0.02 m of residual and 0.40 m, or 63% of the TVU allowed by '
                   'Order 1a spent on a sign error – and telling them apart takes a pass that '
                   'almost no specification asks for.'),
        },
        'body': {
            'it': """
<p class="lede">Al termine di una calibrazione il rappresentante del committente firma un certificato. La firma attesta che la prova è stata eseguita in sua presenza. Non attesta che la calibrazione abbia funzionato, e quasi mai il certificato contiene il dato che lo direbbe.</p>

<p>Il certificato riporta il valore determinato: un disallineamento di roll di tot gradi, applicato. Quel numero da solo non distingue una calibrazione che ha corretto l'errore da una che lo ha raddoppiato. Sono esiti opposti, e sul foglio si scrivono nello stesso modo.</p>

<h2>Che cosa determina un patch test</h2>

<p>Per il roll la prova è una linea percorsa due volte in direzioni opposte sopra un fondale piano, e si guardano i fasci esterni. Un disallineamento di roll inclina lo swath: a una distanza trasversale dal nadir produce un errore di profondità proporzionale a quella distanza, positivo da un lato e negativo dall'altro. Invertendo la rotta, lo stesso punto del fondo viene misurato dal lato opposto, e l'errore cambia segno.</p>

<p>Da qui il metodo: la differenza fra le due passate a una data distanza dal nadir vale il doppio dell'errore, e il disallineamento si ricava dividendo per due volte quella distanza. È una grandezza che non si misura, si deduce da una differenza – ed è per questo che il modo in cui la differenza viene letta conta quanto lo strumento.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma le proporzioni sono quelle di una campagna vera.</p>

<p>Fondale piano a 30 m, swath utile fino a 100 m per lato: a quella distanza il fascio esterno guarda a 73 gradi dal nadir. Le due passate reciproche differiscono di 0,20 m sui fasci esterni, che corrisponde a un disallineamento di roll di 0,057 gradi. Il valore viene determinato e applicato, e il certificato viene firmato.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Esito della correzione</th><th class="num">Differenza fra le passate</th><th class="num">Quota del TVU Ordine 1a a 30 m</th></tr>
</thead>
<tbody>
<tr><td>Nessuna correzione</td><td class="num">0,20 m</td><td class="num">32%</td></tr>
<tr><td>Correzione applicata col segno giusto</td><td class="num">0,02 m</td><td class="num">3%</td></tr>
<tr><td>Correzione applicata col segno sbagliato</td><td class="num">0,40 m</td><td class="num">63%</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>63%</strong><span>del TVU consumato da un errore di segno</span></div>

<p>Il TVU ammesso dall'Ordine 1a della IHO S-44 a 30 m di profondità è 0,634 m. Applicare la correzione col segno rovesciato non lascia l'errore dov'era: lo raddoppia, perché al disallineamento reale si somma una correzione che punta nella stessa direzione. E il certificato, in tutti e tre i casi della tabella, riporta la stessa riga: disallineamento di roll 0,057 gradi, applicato.</p>

<h2>Che cosa si guarda, allora</h2>

<p>Una sola cosa, e non è il valore: la <strong>passata di conferma</strong> eseguita dopo aver applicato la correzione, con il residuo misurato sugli stessi fasci esterni. Se il residuo è sceso, la calibrazione ha funzionato. Se è salito, il segno è rovesciato. Senza quella passata non esiste alcuna prova che la correzione abbia migliorato qualcosa, e la firma attesta soltanto che qualcuno era presente.</p>

<p>Conta anche dove si guarda. L'errore da roll è nullo al nadir e massimo ai bordi dello swath: un controllo sulla profondità media, o sui fasci centrali, non vede né il caso corretto né quello rovesciato. È il motivo per cui il patch test si legge sui fasci esterni, e per cui un residuo dichiarato senza dire a quale distanza dal nadir è stato misurato non è un residuo.</p>

<h2>L'obiezione che arriverà</h2>

<p>Il contractor risponderà che del segno si occupa il software, e che un segno rovesciato sarebbe evidente. La prima parte è vera e la seconda no: è evidente solo a chi guarda una passata di conferma sui fasci esterni, che è esattamente la cosa che manca.</p>

<p>E il punto non è il software, sono i due software. La convenzione di segno del roll – positivo con il lato sinistro in alto, oppure con il destro – non è universale, e il valore viaggia dal programma che lo determina al progetto di processing attraverso un foglio firmato, dove compare come numero senza la convenzione che lo definisce. Ogni passaggio in cui un numero cambia programma è un passaggio in cui può cambiare segno.</p>

<h2>Quello che una sola passata non distingue</h2>

<p>C'è una seconda ragione per cui le due passate devono essere reciproche e non una ripetizione nella stessa direzione, e riguarda una grandezza diversa. Anche un errore di velocità del suono inclina i bordi dello swath, incurvandoli verso l'alto o verso il basso. Su una sola passata l'effetto somiglia a quello del roll.</p>

<p>Le due si separano dal comportamento al cambio di rotta. L'errore da roll è antisimmetrico: cresce da un lato e cala dall'altro, quindi invertendo la rotta si rovescia. L'errore da velocità del suono dipende dall'inclinazione del fascio e non dal lato: è simmetrico, e invertendo la rotta resta com'era.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Grandezza</th><th>Al cambio di rotta</th><th>Si isola con</th></tr>
</thead>
<tbody>
<tr><td>Disallineamento di roll</td><td>si rovescia</td><td>la differenza fra le due passate</td></tr>
<tr><td>Errore di velocità del suono</td><td>resta com'è</td><td>la somma delle due passate</td></tr>
</tbody>
</table>
</div>

<p>Due passate reciproche danno quindi due informazioni, non una: la differenza misura il roll, la somma misura quanto profilo di velocità del suono sbagliato c'è ancora dentro il dato. Chiedere entrambe costa la stessa nave e la stessa ora.</p>

<h2>Cosa richiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>La passata di conferma come parte della prova, non come extra.</strong><span class="t"> La calibrazione non è conclusa quando il valore è determinato, ma quando una passata successiva mostra il residuo con la correzione attiva.</span></span></li>
  <li><span class="k">02</span><span><strong>Il residuo dichiarato con la distanza dal nadir a cui è misurato.</strong><span class="t"> Un residuo senza quella distanza non è confrontabile con niente, perché l'errore che deve rilevare vale zero al centro dello swath.</span></span></li>
  <li><span class="k">03</span><span><strong>La convenzione di segno scritta accanto al valore.</strong><span class="t"> Nel certificato e nel progetto di processing, non nella memoria di chi ha fatto la prova. È l'unico modo di rendere verificabile il passaggio del numero da un programma all'altro.</span></span></li>
  <li><span class="k">04</span><span><strong>Due passate reciproche, e la somma oltre alla differenza.</strong><span class="t"> La differenza dà il roll, la somma dà il residuo di velocità del suono. Una ripetizione nella stessa direzione non separa le due cause.</span></span></li>
  <li><span class="k">05</span><span><strong>Il profilo di velocità del suono della prova, allegato con ora e posizione.</strong><span class="t"> Un patch test su un profilo scaduto attribuisce al montaggio un errore che è di propagazione, e lo congela in una costante.</span></span></li>
  <li><span class="k">06</span><span><strong>I valori applicati verificati nel progetto, non nel certificato.</strong><span class="t"> Il certificato dice che cosa è stato determinato; solo il progetto di processing dice che cosa agisce davvero sul dato consegnato.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Il witnessing costa una giornata di un tecnico e produce, nella forma consueta, una firma su un numero. Nella forma utile produce un residuo: una misura di quanto l'errore sia diminuito dopo la correzione, letta dove quell'errore è grande.</p>

<p>La differenza fra le due forme non sta nella diligenza di chi assiste, ma in che cosa la specifica gli ha chiesto di guardare. Se la prova prevede una sola passata, il rappresentante più scrupoloso del mondo può firmare in buona fede una calibrazione che ha peggiorato il dato del doppio.</p>

<h3>Riferimenti</h3>

<ul>
  <li>IHO C-13, <em>Manual on Hydrography</em> (1ª edizione, 2005) – verifica e calibrazione dei sistemi di rilievo, patch test per gli angoli di assetto.</li>
  <li>IHO S-44, <em>Standards for Hydrographic Surveys</em> – Ordine 1a: TVU con a = 0,50 m e b = 0,013, da cui 0,634 m a 30 m di profondità.</li>
</ul>

<div class="callout">
  <p>CLEGAR rappresenta il committente a bordo e in banchina, e verifica in modo indipendente le prove di sistema e i dati che ne derivano. Se state scrivendo la specifica di una calibrazione, o state valutando un certificato che vi è stato consegnato, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">At the end of a calibration the client representative signs a certificate. The signature attests that the test was carried out in their presence. It does not attest that the calibration worked, and the certificate almost never carries the figure that would say so.</p>

<p>The certificate records the value determined: a roll misalignment of so many degrees, applied. That number on its own does not distinguish a calibration that removed the error from one that doubled it. Those are opposite outcomes, and on the sheet they are written the same way.</p>

<h2>What a patch test determines</h2>

<p>For roll, the test is one line run twice in opposite directions over a flat seabed, read on the outer beams. A roll misalignment tilts the swath: at a given across-track distance from nadir it produces a depth error proportional to that distance, positive on one side and negative on the other. Reverse the heading, and the same patch of seabed is measured from the opposite side, so the error changes sign.</p>

<p>Hence the method: the difference between the two passes at a given distance from nadir is twice the error, and the misalignment follows from dividing by twice that distance. It is a quantity that is not measured but inferred from a difference – which is why how the difference is read matters as much as the instrument.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the proportions are those of a real campaign.</p>

<p>A flat seabed at 30 m, with usable swath out to 100 m each side: at that distance the outer beam looks 73 degrees off nadir. The two reciprocal passes differ by 0.20 m on the outer beams, which corresponds to a roll misalignment of 0.057 degrees. The value is determined and applied, and the certificate is signed.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Outcome of the correction</th><th class="num">Difference between passes</th><th class="num">Share of Order 1a TVU at 30 m</th></tr>
</thead>
<tbody>
<tr><td>No correction</td><td class="num">0.20 m</td><td class="num">32%</td></tr>
<tr><td>Correction applied with the right sign</td><td class="num">0.02 m</td><td class="num">3%</td></tr>
<tr><td>Correction applied with the wrong sign</td><td class="num">0.40 m</td><td class="num">63%</td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>63%</strong><span>of the TVU spent on a sign error</span></div>

<p>The TVU allowed by IHO S-44 Order 1a at 30 m depth is 0.634 m. Applying the correction with the sign reversed does not leave the error where it was: it doubles it, because a correction pointing the same way as the real misalignment adds to it. And in all three rows of the table the certificate records the same line: roll misalignment 0.057 degrees, applied.</p>

<h2>What to look at instead</h2>

<p>One thing, and it is not the value: the <strong>confirmation pass</strong> run after the correction has been applied, with the residual measured on the same outer beams. If the residual has fallen, the calibration worked. If it has risen, the sign is reversed. Without that pass there is no evidence at all that the correction improved anything, and the signature attests only that somebody was present.</p>

<p>Where you look matters too. Roll error is zero at nadir and largest at the edges of the swath: a check on mean depth, or on the central beams, sees neither the corrected case nor the reversed one. That is why a patch test is read on the outer beams, and why a residual quoted without saying at what distance from nadir it was measured is not a residual.</p>

<h2>The objection that will come</h2>

<p>The contractor will reply that the software handles the sign, and that a reversed sign would be obvious. The first part is true and the second is not: it is obvious only to someone looking at a confirmation pass on the outer beams, which is exactly what is missing.</p>

<p>And the issue is not the software, it is the two pieces of software. The roll sign convention – positive with the port side up, or with the starboard side up – is not universal, and the value travels from the program that determines it to the processing project by way of a signed sheet, where it appears as a number without the convention that defines it. Every step in which a number changes program is a step in which it can change sign.</p>

<h2>What a single pass cannot separate</h2>

<p>There is a second reason the two passes must be reciprocal rather than a repeat in the same direction, and it concerns a different quantity. A sound velocity error also tilts the edges of the swath, curving them up or down. On a single pass the effect resembles roll.</p>

<p>The two separate by how they behave when the heading reverses. Roll error is antisymmetric: it grows on one side and falls on the other, so reversing the heading flips it. Sound velocity error depends on the beam angle and not on the side: it is symmetric, and reversing the heading leaves it as it was.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Quantity</th><th>On reversing the heading</th><th>Isolated by</th></tr>
</thead>
<tbody>
<tr><td>Roll misalignment</td><td>flips</td><td>the difference between the two passes</td></tr>
<tr><td>Sound velocity error</td><td>stays as it is</td><td>the sum of the two passes</td></tr>
</tbody>
</table>
</div>

<p>Two reciprocal passes therefore give two pieces of information, not one: the difference measures roll, and the sum measures how much wrong sound velocity profile is still inside the data. Asking for both costs the same vessel and the same hour.</p>

<h2>What to require in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The confirmation pass as part of the test, not as an extra.</strong><span class="t"> A calibration is not finished when the value has been determined, but when a subsequent pass shows the residual with the correction active.</span></span></li>
  <li><span class="k">02</span><span><strong>The residual quoted with the distance from nadir at which it was measured.</strong><span class="t"> A residual without that distance is comparable to nothing, because the error it has to detect is zero at the centre of the swath.</span></span></li>
  <li><span class="k">03</span><span><strong>The sign convention written next to the value.</strong><span class="t"> On the certificate and in the processing project, not in the memory of whoever ran the test. It is the only way to make the number's passage between programs verifiable.</span></span></li>
  <li><span class="k">04</span><span><strong>Two reciprocal passes, and the sum as well as the difference.</strong><span class="t"> The difference gives roll, the sum gives the residual sound velocity error. A repeat in the same direction does not separate the two causes.</span></span></li>
  <li><span class="k">05</span><span><strong>The sound velocity profile used for the test, attached with its time and position.</strong><span class="t"> A patch test run on an expired profile attributes a propagation error to the mounting, and freezes it into a constant.</span></span></li>
  <li><span class="k">06</span><span><strong>The applied values verified in the project, not on the certificate.</strong><span class="t"> The certificate says what was determined; only the processing project says what is actually acting on the delivered data.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>Witnessing costs one technician one day and produces, in its customary form, a signature on a number. In its useful form it produces a residual: a measure of how much the error fell after the correction, read where that error is large.</p>

<p>The difference between the two forms lies not in the diligence of whoever attends, but in what the specification asked them to look at. If the test calls for a single pass, the most scrupulous representative in the world can sign in good faith a calibration that made the data twice as bad.</p>

<h3>References</h3>

<ul>
  <li>IHO C-13, <em>Manual on Hydrography</em> (1st edition, 2005) – survey system verification and calibration, patch test for the attitude angles.</li>
  <li>IHO S-44, <em>Standards for Hydrographic Surveys</em> – Order 1a: TVU with a = 0.50 m and b = 0.013, giving 0.634 m at 30 m depth.</li>
</ul>

<div class="callout">
  <p>CLEGAR represents the client on board and on the quayside, and independently verifies system trials and the data that comes from them. If you are writing the specification for a calibration, or assessing a certificate you have been given, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'readiness-review',
        'topic': 'excellence',
        'date': '2026-10-05',
        'slug': {'it': 'readiness-review-prima-che-la-nave-parta',
                 'en': 'readiness-review-before-the-vessel-sails'},
        'title': {
            'it': 'Readiness review: che cosa si verifica prima che la nave parta',
            'en': 'Readiness review: what to check before the vessel sails',
        },
        'meta_title': {
            'it': 'Readiness review prima della partenza | Insights',
            'en': 'Readiness review before sailing | Insights',
        },
        'desc': {
            'it': ('Perché una checklist al 94% non dice se la nave può partire, e come si conduce '
                   'una readiness review sul margine delle voci aperte invece che sul numero di '
                   'voci chiuse.'),
            'en': ('Why a checklist at 94% does not tell you whether the vessel can sail, and how to '
                   'run a readiness review on the margin of the open items rather than on the count '
                   'of closed ones.'),
        },
        'abstract': {
            'it': ('Quarantotto voci, quarantacinque chiuse: il 94%. Fra le chiuse ce n’era una '
                   'verificata su una revisione superata del piano linee, con dieci giorni di '
                   'margine negativo. La percentuale scendeva di due punti, e la decisione di '
                   'partenza cambiava del tutto.'),
            'en': ('Forty-eight items, forty-five closed: 94%. Among the closed ones was an item '
                   'checked against a superseded revision of the line plan, ten days short of '
                   'being closable. The percentage dropped by two points, and the sailing decision '
                   'changed entirely.'),
        },
        'body': {
            'it': """
<p class="lede">Prima che una nave lasci la banchina per una campagna offshore, qualcuno presenta una tabella: quarantotto voci, quarantacinque chiuse, tre aperte e tutte in via di chiusura. Il 94%. La riunione dura un'ora e si chiude con la decisione di partire.</p>

<p>Quella tabella risponde a una domanda – quante voci sono chiuse – che non è quella per cui la riunione è stata convocata. La domanda di una readiness review è un'altra: c'è qualcosa che non si chiuderà prima del momento in cui servirà? A questa domanda la percentuale non risponde, nemmeno per approssimazione.</p>

<p>Qui si parla della readiness review in senso stretto: persone, documenti, permessi, interfacce, contingenze. La verifica della strumentazione in banchina – calibrazioni, offset, prove di sistema – è un controllo diverso, con regole proprie, e merita un articolo a sé.</p>

<h2>Perché la percentuale non misura la prontezza</h2>

<p>Una checklist tratta tutte le voci allo stesso modo: ciascuna vale una casella. Ma le voci non richiedono lo stesso tempo per essere chiuse. Un corso di aggiornamento si fa in un giorno; la modifica di un'autorizzazione dell'autorità marittima può richiedere settimane, e quel tempo non dipende da chi la chiede.</p>

<p>La prontezza di una campagna non è quindi la media delle voci. La decide la voce peggiore, e «peggiore» non vuol dire la più importante in astratto: vuol dire quella che richiede più tempo di quanto ne resti. Per ogni voce aperta conta una sola differenza, il margine: i giorni che mancano al momento in cui la voce servirà, meno i giorni che servono a chiuderla. Se il margine è positivo, la voce è un'attività da seguire. Se è negativo, è una decisione da prendere subito.</p>

<p>Una percentuale non contiene nessuno dei due numeri.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma la struttura è ricorrente.</p>

<p>Una campagna geofisica con 20 giorni di acquisizione, in un'area a poche ore dal porto. La readiness review si tiene cinque giorni prima della partenza, per consuetudine. Lo stato presentato è questo:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Area</th><th class="num">Voci</th><th class="num">Chiuse</th><th class="num">Aperte</th></tr>
</thead>
<tbody>
<tr><td>Persone</td><td class="num">10</td><td class="num">9</td><td class="num">1</td></tr>
<tr><td>Nave</td><td class="num">8</td><td class="num">8</td><td class="num">0</td></tr>
<tr><td>Documenti e procedure</td><td class="num">12</td><td class="num">11</td><td class="num">1</td></tr>
<tr><td>Permessi</td><td class="num">6</td><td class="num">6</td><td class="num">0</td></tr>
<tr><td>Interfacce</td><td class="num">7</td><td class="num">6</td><td class="num">1</td></tr>
<tr><td>Contingenze</td><td class="num">5</td><td class="num">5</td><td class="num">0</td></tr>
<tr><td><strong>Totale</strong></td><td class="num"><strong>48</strong></td><td class="num"><strong>45</strong></td><td class="num"><strong>3</strong></td></tr>
</tbody>
</table>
</div>

<p>Le tre voci aperte, con il tempo necessario a chiuderle e il margine rispetto alla partenza:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Voce aperta</th><th class="num">Giorni per chiuderla</th><th class="num">Margine</th></tr>
</thead>
<tbody>
<tr><td>Formazione di base alla sicurezza offshore (BOSIET) di un tecnico, in scadenza a campagna in corso: aggiornamento FOET da prenotare e frequentare</td><td class="num">2</td><td class="num">+3</td></tr>
<tr><td>Procedura di recupero dello strumento trainato, in approvazione presso il committente</td><td class="num">3</td><td class="num">+2</td></tr>
<tr><td>Bridging document fra i sistemi di gestione HSE di committente e contractor, da firmare</td><td class="num">2</td><td class="num">+3</td></tr>
</tbody>
</table>
</div>

<p>Tutti i margini sono positivi, e la decisione di partire è coerente con i numeri presentati.</p>

<p>Il problema sta fra le voci chiuse. La voce «autorizzazione dell'area di lavoro» è spuntata: l'autorizzazione esiste, è valida, è archiviata. È stata però rilasciata sul poligono del piano linee in revisione B. Sette giorni prima della review – dodici prima della partenza – è stata emessa la revisione D, che aggiunge sei linee lungo una variante di tracciato di un cavo. Quattro di queste escono in parte dal poligono autorizzato.</p>

<p>Nessuno ha nascosto niente: la voce era stata chiusa prima che il piano linee cambiasse, e nessuna regola la riapriva. In questo esempio la modifica dell'autorizzazione richiede quindici giorni.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Voce aperta</th><th class="num">Giorni per chiuderla</th><th class="num">Margine</th></tr>
</thead>
<tbody>
<tr><td>Formazione di base alla sicurezza offshore</td><td class="num">2</td><td class="num">+3</td></tr>
<tr><td>Procedura di recupero</td><td class="num">3</td><td class="num">+2</td></tr>
<tr><td>Bridging document</td><td class="num">2</td><td class="num">+3</td></tr>
<tr><td><strong>Autorizzazione dell'area di lavoro, riaperta</strong></td><td class="num"><strong>15</strong></td><td class="num"><strong>−10</strong></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>−10</strong><span>giorni di margine, dentro una checklist al 94%</span></div>

<p>Con la voce riaperta, le voci chiuse passano da 45 su 48 a 44: dal 94% al 92%. Due punti percentuali, che in una presentazione nessuno noterebbe. Il margine della voce peggiore passa invece da +2 a −10 giorni, ed è questo numero che cambia la decisione.</p>

<h2>Che cosa si decide con un margine negativo</h2>

<p>Un margine negativo non vuol dire automaticamente che la nave resta in porto. Vuol dire che la decisione di partenza deve stabilire che cosa succede alle linee che non si possono ancora acquisire.</p>

<p>Nell'esempio le quattro linee fuori poligono richiedono in tutto due giorni di acquisizione. Se la nave parte alla data prevista, la modifica dell'autorizzazione arriva dieci giorni dopo la partenza: quindici giorni per ottenerla, meno i cinque che mancavano alla partenza. Con 20 giorni di acquisizione e due da riservare alle quattro linee, queste devono cominciare entro 18 giorni dalla partenza per non allungare la campagna. Fra l'arrivo atteso dell'autorizzazione e l'ultimo giorno utile restano otto giorni.</p>

<p>La decisione corretta è quindi: si parte, con una condizione scritta. Le quattro linee vanno in coda al programma; la modifica dell'autorizzazione ha un responsabile e una data attesa; se a 18 giorni dalla partenza non è arrivata, si sceglie fra prolungare il noleggio e rinunciare alle linee – e quella scelta la fissa oggi chi ne ha l'autorità, non la improvvisa quel giorno chi è a bordo.</p>

<p>È una decisione diversa da «si parte», e nessuno la prende se la tabella dice 94%.</p>

<h2>Il difetto non era nella voce, ma nel modo di chiuderla</h2>

<p>La voce sull'autorizzazione non era stata chiusa male. Era stata chiusa su un documento che poi è cambiato, e una checklist che registra solo lo stato – aperta o chiusa – non ha modo di accorgersene.</p>

<p>Il rimedio è registrare, per ogni voce chiusa, su quale revisione di quale documento è stata verificata: «autorizzazione verificata sul piano linee rev. B», non «autorizzazione presente». Quando esce la rev. D, ogni voce che dipende dal piano linee si riapre. Nell'esempio la voce si sarebbe riaperta dodici giorni prima della partenza, con un margine di −3 giorni invece di −10: ancora negativo, ma scoperto sette giorni prima, quando c'era tempo per sollecitare l'autorità o riordinare il programma a terra, invece che in mare.</p>

<h2>L'obiezione che arriverà</h2>

<p>Chi organizza la campagna risponderà che anticipare la review non risolve il problema: a quindici giorni dalla partenza metà delle voci non può essere chiusa. L'equipaggio non è ancora assegnato, la nave sta finendo un altro lavoro, le procedure aspettano la versione definitiva del piano linee. Una review anticipata produrrebbe soltanto un lungo elenco di voci aperte.</p>

<p>L'obiezione è corretta sui fatti, e indica come va fatta la review, non che vada rimandata. A quindici giorni dalla partenza non si verifica che le voci siano chiuse: si verifica che ognuna abbia un responsabile, un tempo di chiusura stimato e un margine positivo. Una voce aperta con dieci giorni di margine è in ordine. Una voce aperta di cui nessuno sa dire quanto tempo richieda è il risultato più utile che la review possa produrre.</p>

<p>Le passate sono quindi due, con scopi diversi. La prima, tenuta prima che il tempo residuo scenda sotto il tempo di chiusura più lungo della lista, verifica i margini. La seconda, a ridosso della partenza, verifica le chiusure. Tenerne una sola, cinque giorni prima per consuetudine, vuol dire fare la seconda credendo di aver fatto anche la prima.</p>

<h2>Cosa richiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Il tempo di chiusura accanto a ogni voce.</strong><span class="t"> Non soltanto aperta o chiusa: quanti giorni servono a chiuderla e chi la chiude. Senza quel numero il margine non si calcola, e senza margine la review conta caselle.</span></span></li>
  <li><span class="k">02</span><span><strong>Il margine della voce peggiore in testa al rapporto.</strong><span class="t"> Prima della percentuale, o al suo posto. È il numero su cui si decide la partenza, e deve essere il primo che legge chi non era alla riunione.</span></span></li>
  <li><span class="k">03</span><span><strong>Ogni chiusura legata alla revisione del documento verificato.</strong><span class="t"> Una nuova revisione di un documento riapre tutte le voci che dipendono da esso. Il piano linee, il programma e l'elenco del personale sono i documenti che cambiano più spesso nelle ultime settimane.</span></span></li>
  <li><span class="k">04</span><span><strong>Due passate, con le date fissate dal tempo di chiusura più lungo.</strong><span class="t"> La prima sui margini, la seconda sulle chiusure. Non una sola riunione in una data scelta per consuetudine.</span></span></li>
  <li><span class="k">05</span><span><strong>Le partenze condizionate scritte come tali.</strong><span class="t"> Se si parte con una voce a margine negativo, la decisione indica che cosa resta escluso, chi chiude la voce, entro quando, e che cosa si fa se non si chiude. Una condizione che vive solo nel verbale della riunione non arriva a bordo.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Una readiness review non serve a dimostrare che si è pronti. Serve a trovare, finché c'è tempo per agire, la voce che non si chiuderà in tempo. Una checklist al 94% dice che il lavoro è quasi finito; non dice se ciò che manca si può finire prima della partenza.</p>

<p>Fra le due cose c'è un numero per voce, il margine, che quasi nessuna checklist riporta e che costa pochissimo aggiungere. Va previsto nella specifica: il giorno della review la forma della tabella è già decisa.</p>

<h3>Riferimenti</h3>

<ul>
  <li>IOGP Report 423, <em>HSE management – guidelines for working together in a contract environment</em>, e il supplemento 423-02, <em>Guide to preparing HSE plans and Bridging documents</em>: il bridging document serve quando il lavoro, in tutto o in parte, si svolge con il sistema di gestione del contractor, ritenuto conforme ai requisiti di quello del committente.</li>
  <li>OPITO, standard BOSIET e FOET: il certificato BOSIET ha validità di quattro anni; l'aggiornamento è il corso FOET di un giorno, da frequentare mentre il certificato è ancora valido.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce project management e technical assurance per campagne offshore, readiness review comprese. Se state preparando una campagna, o volete una verifica indipendente della prontezza prima della partenza, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">Before a vessel leaves the quay for an offshore campaign, somebody presents a table: forty-eight items, forty-five closed, three open and all on their way to closure. 94%. The meeting lasts an hour and ends with the decision to sail.</p>

<p>That table answers a question – how many items are closed – which is not the one the meeting was called for. The question of a readiness review is a different one: is there anything that will not be closed before the moment it is needed? The percentage does not answer it, not even approximately.</p>

<p>This article is about the readiness review in the strict sense: people, documents, permits, interfaces, contingencies. Verifying equipment on the quay – calibrations, offsets, system trials – is a different check, with rules of its own, and deserves an article of its own.</p>

<h2>Why the percentage does not measure readiness</h2>

<p>A checklist treats every item the same way: each one is worth one box. But items do not take the same time to close. A refresher course takes a day; amending a permit from the maritime authority can take weeks, and that time does not depend on whoever is asking.</p>

<p>The readiness of a campaign is therefore not the average of its items. It is set by the worst item, and "worst" does not mean the most important in the abstract: it means the one that needs more time than is left. For every open item a single difference matters, the margin: the days remaining until the item is needed, minus the days needed to close it. If the margin is positive, the item is an activity to follow up. If it is negative, it is a decision to be taken now.</p>

<p>A percentage contains neither number.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the structure recurs.</p>

<p>A geophysical campaign with 20 days of acquisition, in an area a few hours from port. The readiness review is held five days before sailing, by custom. The status presented is this:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Area</th><th class="num">Items</th><th class="num">Closed</th><th class="num">Open</th></tr>
</thead>
<tbody>
<tr><td>People</td><td class="num">10</td><td class="num">9</td><td class="num">1</td></tr>
<tr><td>Vessel</td><td class="num">8</td><td class="num">8</td><td class="num">0</td></tr>
<tr><td>Documents and procedures</td><td class="num">12</td><td class="num">11</td><td class="num">1</td></tr>
<tr><td>Permits</td><td class="num">6</td><td class="num">6</td><td class="num">0</td></tr>
<tr><td>Interfaces</td><td class="num">7</td><td class="num">6</td><td class="num">1</td></tr>
<tr><td>Contingencies</td><td class="num">5</td><td class="num">5</td><td class="num">0</td></tr>
<tr><td><strong>Total</strong></td><td class="num"><strong>48</strong></td><td class="num"><strong>45</strong></td><td class="num"><strong>3</strong></td></tr>
</tbody>
</table>
</div>

<p>The three open items, with the time needed to close them and the margin against sailing:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Open item</th><th class="num">Days to close</th><th class="num">Margin</th></tr>
</thead>
<tbody>
<tr><td>Basic offshore safety training certificate (BOSIET) for one technician, expiring mid-campaign: FOET refresher to be booked and attended</td><td class="num">2</td><td class="num">+3</td></tr>
<tr><td>Recovery procedure for the towed instrument, awaiting client approval</td><td class="num">3</td><td class="num">+2</td></tr>
<tr><td>Bridging document between the client's and the contractor's HSE management systems, to be signed</td><td class="num">2</td><td class="num">+3</td></tr>
</tbody>
</table>
</div>

<p>All margins are positive, and the decision to sail is consistent with the figures presented.</p>

<p>The problem lies among the closed items. The item "work area permit" is ticked: the permit exists, is valid, is on file. It was issued, however, on the polygon of revision B of the line plan. Seven days before the review – twelve before sailing – revision D was issued, adding six lines along a cable route variation. Four of them run partly outside the permitted polygon.</p>

<p>Nobody hid anything: the item had been closed before the line plan changed, and no rule reopened it. In this example, amending the permit takes fifteen days.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Open item</th><th class="num">Days to close</th><th class="num">Margin</th></tr>
</thead>
<tbody>
<tr><td>Basic offshore safety training</td><td class="num">2</td><td class="num">+3</td></tr>
<tr><td>Recovery procedure</td><td class="num">3</td><td class="num">+2</td></tr>
<tr><td>Bridging document</td><td class="num">2</td><td class="num">+3</td></tr>
<tr><td><strong>Work area permit, reopened</strong></td><td class="num"><strong>15</strong></td><td class="num"><strong>−10</strong></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>−10</strong><span>days of margin, inside a checklist at 94%</span></div>

<p>With the item reopened, closed items go from 45 out of 48 to 44: from 94% to 92%. Two percentage points, which nobody would notice in a presentation. The margin of the worst item, on the other hand, goes from +2 to −10 days, and that is the number that changes the decision.</p>

<h2>What a negative margin decides</h2>

<p>A negative margin does not automatically mean the vessel stays in port. It means the sailing decision has to state what happens to the lines that cannot yet be acquired.</p>

<p>In the example the four lines outside the polygon need two days of acquisition in total. If the vessel sails on the planned date, the permit amendment arrives ten days after sailing: fifteen days to obtain it, minus the five that were left before sailing. With 20 days of acquisition and two to be reserved for the four lines, these must start within 18 days of sailing so as not to lengthen the campaign. Between the expected arrival of the permit and the last useful day there are eight days.</p>

<p>The correct decision is therefore: sail, with a written condition. The four lines go to the end of the programme; the permit amendment has an owner and an expected date; if it has not arrived 18 days after sailing, the choice is between extending the charter and giving up the lines – and that choice is set today by whoever has the authority, not improvised on the day by whoever is on board.</p>

<p>It is a different decision from "sail", and nobody takes it if the table says 94%.</p>

<h2>The fault was not in the item, but in how it was closed</h2>

<p>The permit item had not been closed badly. It had been closed against a document that later changed, and a checklist that records only the status – open or closed – has no way of noticing.</p>

<p>The remedy is to record, for every closed item, against which revision of which document it was verified: "permit verified against line plan rev. B", not "permit in place". When rev. D is issued, every item that depends on the line plan reopens. In the example the item would have reopened twelve days before sailing, with a margin of −3 days instead of −10: still negative, but found seven days earlier, when there was time to chase the authority or reorder the programme on shore rather than at sea.</p>

<h2>The objection that will come</h2>

<p>Whoever organises the campaign will reply that bringing the review forward does not solve the problem: fifteen days before sailing, half the items cannot be closed. The crew is not yet assigned, the vessel is finishing another job, the procedures are waiting for the final version of the line plan. An early review would produce nothing but a long list of open items.</p>

<p>The objection is right on the facts, and it shows how the review should be run, not that it should be postponed. Fifteen days before sailing, the check is not that items are closed: it is that each one has an owner, an estimated closure time and a positive margin. An open item with ten days of margin is in order. An open item for which nobody can say how long it will take is the most useful finding a review can produce.</p>

<p>There are therefore two passes, with different purposes. The first, held before the remaining time drops below the longest closure time on the list, checks margins. The second, close to sailing, checks closures. Holding only one, five days before by custom, means running the second while believing the first has been run too.</p>

<h2>What to require in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>The closure time next to every item.</strong><span class="t"> Not just open or closed: how many days it takes to close and who closes it. Without that number the margin cannot be computed, and without the margin the review is counting boxes.</span></span></li>
  <li><span class="k">02</span><span><strong>The margin of the worst item at the top of the report.</strong><span class="t"> Before the percentage, or instead of it. It is the number the sailing decision rests on, and it must be the first one read by whoever was not at the meeting.</span></span></li>
  <li><span class="k">03</span><span><strong>Every closure tied to the revision of the document checked.</strong><span class="t"> A new revision of a document reopens every item that depends on it. The line plan, the programme and the personnel list are the documents that change most often in the final weeks.</span></span></li>
  <li><span class="k">04</span><span><strong>Two passes, with dates set by the longest closure time.</strong><span class="t"> The first on margins, the second on closures. Not a single meeting on a date chosen by custom.</span></span></li>
  <li><span class="k">05</span><span><strong>Conditional sailings written down as such.</strong><span class="t"> If the vessel sails with an item at negative margin, the decision states what is excluded, who closes the item, by when, and what happens if it is not closed. A condition that lives only in the meeting minutes does not reach the vessel.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A readiness review is not there to prove that everyone is ready. It is there to find, while there is still time to act, the item that will not close in time. A checklist at 94% says the work is almost done; it does not say whether what is missing can be finished before sailing.</p>

<p>Between the two there is one number per item, the margin, which almost no checklist reports and which costs very little to add. It has to be specified in advance: by the day of the review, the shape of the table has already been decided.</p>

<h3>References</h3>

<ul>
  <li>IOGP Report 423, <em>HSE management – guidelines for working together in a contract environment</em>, and supplement 423-02, <em>Guide to preparing HSE plans and Bridging documents</em>: a bridging document is needed when all or part of the scope of work is carried out under the contractor's management system, on the basis that it meets the requirements of the client's.</li>
  <li>OPITO, BOSIET and FOET standards: the BOSIET certificate is valid for four years; the refresher is the one-day FOET course, to be attended while the certificate is still in date.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides project management and technical assurance for offshore campaigns, readiness reviews included. If you are preparing a campaign, or want an independent check of readiness before sailing, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'tempo-nave',
        'topic': 'excellence',
        'date': '2026-10-05',
        'slug': {'it': 'la-classificazione-del-tempo-nave',
                 'en': 'classifying-vessel-time'},
        'title': {
            'it': 'La classificazione del tempo nave: chi paga la giornata in cui non si è lavorato',
            'en': 'Classifying vessel time: who pays for the day nothing was done',
        },
        'meta_title': {
            'it': 'La classificazione del tempo nave | Insights',
            'en': 'Classifying vessel time | Insights',
        },
        'desc': {
            'it': ('Perché l’etichetta scritta nel rapporto giornaliero decide chi paga una '
                   'giornata di fermo, e come si verifica incrociando ogni voce di standby con '
                   'lo stato del mare registrato.'),
            'en': ('Why the label written in the daily report decides who pays for an idle day, '
                   'and how to check it by cross-referencing every standby entry against the '
                   'recorded sea state.'),
        },
        'abstract': {
            'it': ('Weather standby o guasto: la stessa giornata di fermo cade sul committente o '
                   'sul contractor secondo una parola scritta a bordo da chi ha interesse a '
                   'scriverne una piuttosto che un’altra. Su una campagna di 28 giorni sono due '
                   'giornate, cioè l’8% del tempo nave fatturato.'),
            'en': ('Weather standby or breakdown: the same idle day falls on the client or on the '
                   'contractor according to a word written on board by the party with an interest '
                   'in writing one rather than another. On a 28-day campaign that is two days, or '
                   '8% of invoiced vessel time.'),
        },
        'body': {
            'it': """
<p class="lede">Una campagna offshore si fattura a giornate, e ogni giornata porta un'etichetta: acquisizione, transito, weather standby, guasto. L'etichetta non descrive soltanto che cosa è successo. Decide chi paga.</p>

<p>Viene assegnata a bordo, di solito la sera, da chi compila il rapporto giornaliero (il daily progress report): spesso alla fine di un turno, quasi sempre dal contractor. È una delle poche decisioni di una campagna che valgono decine di migliaia di euro e che nessuno tratta come una decisione.</p>

<h2>Perché la parola conta più del fatto</h2>

<p>Nei contratti di noleggio offshore della famiglia SUPPLYTIME, la clausola di <em>off-hire</em> elenca le cause che sospendono il nolo: carenza di equipaggio, sciopero, guasto di macchinari o strumentazione, danni allo scafo o altri incidenti alla nave. Per il tempo perso il nolo non è dovuto, e il costo resta al contractor.</p>

<p>Il meteo non è in quell'elenco. Una nave ferma perché il mare supera i limiti operativi resta <em>on hire</em>: il committente paga la giornata per intero.</p>

<p>L'elenco ha però un confine che conta: la stessa clausola esclude dal caso del guasto la strumentazione installata a bordo dal noleggiatore. Se lo strumento che si ferma è stato portato dal committente, il suo guasto non sospende il nolo. Chi fornisce lo spread decide quindi anche chi paga quando lo spread non funziona, e questa è una verifica da fare sul contratto prima che sul rapporto giornaliero.</p>

<p>Da qui l'asimmetria che governa tutto il resto. La stessa nave, lo stesso mare, le stesse ventiquattro ore in cui non si è acquisito un metro di dato: costano al contractor se la causa è un guasto, al committente se la causa è il meteo. Fra le due possibilità non c'è una misura. C'è una parola scritta in un rapporto.</p>

<h2>Un esempio pratico</h2>

<p>I valori che seguono sono sintetici – costruiti per illustrare il meccanismo, non tratti da progetti reali – ma la struttura è ricorrente.</p>

<p>Una campagna geofisica di 28 giorni. A fine lavori il riepilogo dei rapporti giornalieri si presenta così:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Categoria di tempo</th><th class="num">Giorni</th><th>A carico di</th></tr>
</thead>
<tbody>
<tr><td>Acquisizione</td><td class="num">16</td><td>committente</td></tr>
<tr><td>Transito</td><td class="num">2</td><td>committente</td></tr>
<tr><td>Weather standby</td><td class="num">7</td><td>committente</td></tr>
<tr><td>Off-hire per guasto</td><td class="num">3</td><td>contractor</td></tr>
<tr><td><strong>Totale</strong></td><td class="num"><strong>28</strong></td><td><strong>25 al committente</strong></td></tr>
</tbody>
</table>
</div>

<p>Venticinque giornate fatturabili su ventotto. Il totale torna, e nessuno contesta i tre giorni di guasto: li ha dichiarati il contractor stesso.</p>

<p>Chi rivede i rapporti giornalieri, però, incrocia ogni voce di weather standby con lo stato del mare registrato. Due delle sette giornate riportano altezze d'onda significative di 1,4 m e 1,6 m, contro un limite operativo contrattuale di Hs ≤ 2,5 m per l'acquisizione. In quelle due giornate la nave non ha lavorato perché il sensore di moto (MRU), parte dello spread fornito dal contractor, dava un'uscita degradata: con quel mare – dentro i limiti, ma non calmo – il dato risultava fuori specifica.</p>

<p>Non è weather standby. È strumentazione che non funziona, e un mare che si limita a mettere in luce il difetto.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Categoria di tempo</th><th class="num">Come riportato</th><th class="num">Dopo la revisione</th></tr>
</thead>
<tbody>
<tr><td>Weather standby</td><td class="num">7</td><td class="num">5</td></tr>
<tr><td>Off-hire per guasto</td><td class="num">3</td><td class="num">5</td></tr>
<tr><td><strong>Giornate a carico del committente</strong></td><td class="num"><strong>25</strong></td><td class="num"><strong>23</strong></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>8%</strong><span>del tempo nave fatturato</span></div>

<p>Due giornate: l'8% delle venticinque che erano state fatturate al committente. La durata della campagna non cambia di un'ora: cambia da quale parte del contratto cade.</p>

<h2>La verifica che lo rileva</h2>

<p>È un controllo che si fa con un confronto, a condizione che qualcuno lo faccia: si prende ogni voce di weather standby e si confronta lo stato del mare registrato in quell'intervallo con il limite operativo scritto nel contratto.</p>

<p>Una giornata di standby dichiarata con il mare ben dentro i limiti operativi non dimostra nulla da sola, ma è una domanda che merita una risposta scritta. Se le risposte non arrivano, o arrivano identiche per giornate diverse, la classificazione non regge.</p>

<p>Il controllo funziona solo se lo stato del mare è registrato accanto alla voce di standby, dalla fonte che il contratto ha nominato. Se il dato meteo e il rapporto giornaliero vivono in due documenti che nessuno incrocia, la verifica è impossibile – ed è esattamente così che quasi tutte le campagne sono organizzate.</p>

<h2>L'obiezione che arriverà</h2>

<p>Un contractor risponderà, correttamente, che l'altezza d'onda significativa da sola non definisce l'operabilità. Un mare di 1,4 m al traverso con periodo corto può essere peggiore, per un trasduttore multibeam montato sullo scafo, di 2,2 m con mare di prua. Direzione relativa e periodo contano quanto l'altezza, e un limite scritto come numero singolo non li contiene.</p>

<p>L'obiezione è fondata, e non smonta la verifica: la sposta. Il criterio non è «Hs sotto il limite, quindi la classificazione è sbagliata». Il criterio è che il limite operativo vada scritto come inviluppo – altezza, periodo, direzione relativa – e che ogni voce di standby dichiari <em>quale</em> condizione sia stata superata.</p>

<p>Un limite espresso con un numero solo non previene la controversia: la prepara, perché lascia a ciascuna parte la possibilità di avere ragione.</p>

<h2>Cosa richiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Categorie di tempo esaustive, senza voce residua.</strong><span class="t"> Ogni ora della campagna deve ricadere in una categoria definita nel contratto. Una voce «altro» è il posto dove finiscono le giornate che nessuno vuole discutere.</span></span></li>
  <li><span class="k">02</span><span><strong>Lo stato del mare accanto a ogni voce di standby.</strong><span class="t"> Altezza d'onda significativa, periodo e direzione relativa, dalla fonte nominata nel contratto – sensore di bordo o hindcast – e non da due documenti diversi a seconda di chi scrive.</span></span></li>
  <li><span class="k">03</span><span><strong>Il limite operativo come inviluppo, non come numero.</strong><span class="t"> Con l'indicazione dell'attività a cui si applica: acquisizione, messa a mare, recupero e transito non si fermano allo stesso mare.</span></span></li>
  <li><span class="k">04</span><span><strong>La zona grigia definita in anticipo.</strong><span class="t"> Strumentazione degradata ma non guasta: è off-hire, è standby, o è lavoro pagato a tariffa ridotta? È lì che finisce la maggior parte delle controversie, ed è il punto che quasi nessun contratto affronta.</span></span></li>
  <li><span class="k">05</span><span><strong>Il rapporto giornaliero controfirmato ogni giorno.</strong><span class="t"> Dal rappresentante del committente a bordo, entro ventiquattro ore. Un rapporto approvato a fine campagna non è una verifica: è una ricostruzione fatta quando nessuno ricorda più il mare di quel martedì.</span></span></li>
  <li><span class="k">06</span><span><strong>Le categorie del rapporto riconciliate con quelle della fattura.</strong><span class="t"> Sono quasi sempre due tassonomie diverse, compilate da uffici diversi. Finché nessuno le mette in colonna, la classificazione può cambiare fra il mare e l'amministrazione senza che si veda.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Il tempo nave è la voce di costo più grande di una campagna offshore, e si assegna con una parola scritta a bordo da chi ha interesse a scriverne una piuttosto che un'altra. Non è malafede: è un conflitto di interessi strutturale, lasciato senza un controllo.</p>

<p>Il controllo costa poco – incrociare due colonne che il contratto può obbligare a esistere – e va previsto prima che la nave parta. Dopo la consegna si può ancora fare, ma a quel punto non è più una verifica: è una contestazione, e si discute con chi ha già emesso la fattura.</p>

<h3>Riferimenti</h3>

<ul>
  <li>BIMCO SUPPLYTIME 2017, clausola 13(a) – off-hire: carenza di equipaggio o di dotazioni dell'armatore, sciopero dell'equipaggio, guasto di macchinari e/o strumentazione, danni allo scafo o altri incidenti alla nave. La stessa clausola esclude la strumentazione installata a bordo dal noleggiatore ai sensi della clausola 4.</li>
  <li>The Shipowners' Club, confronto fra WINDTIME e SUPPLYTIME – nei noleggi per l'eolico offshore il rischio meteo è spesso diviso rispetto alla capacità garantita della nave: un'allocazione diversa, utile come termine di paragone.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce project management e technical assurance per campagne offshore. Se state impostando la specifica di una campagna, o state rivedendo un consuntivo di tempo nave che vi è stato consegnato, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">An offshore campaign is invoiced by the day, and every day carries a label: acquisition, transit, weather standby, breakdown. The label does not merely describe what happened. It decides who pays.</p>

<p>It is assigned on board, usually in the evening, by whoever fills in the daily progress report – often at the end of a shift, and almost always by the contractor. It is one of the few decisions on a campaign that are worth tens of thousands of euros and that nobody treats as a decision.</p>

<h2>Why the word matters more than the fact</h2>

<p>In offshore charters of the SUPPLYTIME family, the <em>off-hire</em> clause lists the causes that suspend hire: deficiency of crew, strike, breakdown of machinery or equipment, damage to the hull or other accidents to the vessel. No hire is payable for the time lost, and the cost stays with the contractor.</p>

<p>Weather is not on that list. A vessel on standby because the sea exceeds its operating limits remains <em>on hire</em>: the client pays the day in full.</p>

<p>The list has a boundary that matters, though: the same clause excludes from breakdown any equipment installed on board by the charterers. If the instrument that stops was brought by the client, its failure does not suspend hire. Who supplies the spread therefore also decides who pays when the spread does not work, and that is a check to run against the contract before running it against the daily report.</p>

<p>Hence the asymmetry that governs everything else. The same vessel, the same sea, the same twenty-four hours in which not a metre of data was acquired: they cost the contractor if the cause was a breakdown, and the client if the cause was weather. Between those two outcomes there is no measurement. There is a word written in a report.</p>

<h2>A worked example</h2>

<p>The figures below are illustrative – built to show the mechanism, not taken from real projects – but the structure recurs.</p>

<p>A 28-day geophysical campaign. At the end of the works, the summary of the daily progress reports looks like this:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Time category</th><th class="num">Days</th><th>Borne by</th></tr>
</thead>
<tbody>
<tr><td>Acquisition</td><td class="num">16</td><td>client</td></tr>
<tr><td>Transit</td><td class="num">2</td><td>client</td></tr>
<tr><td>Weather standby</td><td class="num">7</td><td>client</td></tr>
<tr><td>Off-hire for breakdown</td><td class="num">3</td><td>contractor</td></tr>
<tr><td><strong>Total</strong></td><td class="num"><strong>28</strong></td><td><strong>25 to the client</strong></td></tr>
</tbody>
</table>
</div>

<p>Twenty-five billable days out of twenty-eight. The total adds up, and nobody disputes the three days of breakdown: the contractor declared them itself.</p>

<p>Reviewing the daily reports, however, means cross-checking every weather standby entry against the recorded sea state. Two of the seven days report significant wave heights of 1.4 m and 1.6 m, against a contractual operating limit of Hs ≤ 2.5 m for acquisition. On those two days the vessel did not work because the motion reference unit (MRU), part of the contractor-supplied spread, was producing a degraded output: in that sea – inside the limit, but not calm – the data fell out of specification.</p>

<p>That is not weather standby. It is equipment that does not work, and a sea that merely exposes the fault.</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Time category</th><th class="num">As reported</th><th class="num">After review</th></tr>
</thead>
<tbody>
<tr><td>Weather standby</td><td class="num">7</td><td class="num">5</td></tr>
<tr><td>Off-hire for breakdown</td><td class="num">3</td><td class="num">5</td></tr>
<tr><td><strong>Days borne by the client</strong></td><td class="num"><strong>25</strong></td><td class="num"><strong>23</strong></td></tr>
</tbody>
</table>
</div>

<div class="pull"><strong>8%</strong><span>of invoiced vessel time</span></div>

<p>Two days: 8% of the twenty-five that had been invoiced to the client. The duration of the campaign does not change by an hour: what changes is which side of the contract it falls on.</p>

<h2>The check that finds it</h2>

<p>The check itself is one comparison, provided somebody makes it: take every weather standby entry and compare the sea state recorded over that interval with the operating limit written into the contract.</p>

<p>A standby day declared with the sea well inside the operating limits proves nothing on its own, but it is a question that deserves an answer in writing. If the answers do not come, or come back identical for different days, the classification does not hold.</p>

<p>The check only works if the sea state is recorded alongside the standby entry, from the source the contract named. If the weather data and the daily report live in two documents that nobody cross-checks, the verification is impossible – and that is exactly how almost every campaign is organised.</p>

<h2>The objection that will come</h2>

<p>A contractor will reply, correctly, that significant wave height alone does not define workability. A 1.4 m sea on the beam with a short period can be worse, for a hull-mounted multibeam transducer, than 2.2 m in a head sea. Relative heading and period matter as much as height, and a limit written as a single number contains neither.</p>

<p>The objection is sound, and it does not dismantle the check: it relocates it. The criterion is not "Hs below the limit, therefore the classification is wrong". The criterion is that the operating limit should be written as an envelope – height, period, relative heading – and that every standby entry should state <em>which</em> condition was exceeded.</p>

<p>A limit expressed as one number does not prevent the dispute: it prepares it, because it leaves each party room to be right.</p>

<h2>What to require in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Exhaustive time categories, with no residual entry.</strong><span class="t"> Every hour of the campaign must fall into a category defined in the contract. An "other" line is where the days nobody wants to discuss end up.</span></span></li>
  <li><span class="k">02</span><span><strong>The sea state alongside every standby entry.</strong><span class="t"> Significant wave height, period and relative heading, from the source named in the contract – onboard sensor or hindcast – and not from two different documents depending on who is writing.</span></span></li>
  <li><span class="k">03</span><span><strong>The operating limit as an envelope, not as a number.</strong><span class="t"> Stating which activity it applies to: acquisition, deployment, recovery and transit do not stop in the same sea.</span></span></li>
  <li><span class="k">04</span><span><strong>The grey area defined in advance.</strong><span class="t"> Equipment degraded but not broken: is that off-hire, standby, or work paid at a reduced rate? That is where most disputes end up, and it is the point almost no contract addresses.</span></span></li>
  <li><span class="k">05</span><span><strong>The daily report countersigned every day.</strong><span class="t"> By the client representative on board, within twenty-four hours. A report approved at the end of the campaign is not a verification: it is a reconstruction made when nobody remembers the sea on that particular Tuesday.</span></span></li>
  <li><span class="k">06</span><span><strong>The report categories reconciled with the invoice categories.</strong><span class="t"> They are almost always two different taxonomies, filled in by different offices. Until somebody lines them up, the classification can change between the sea and the accounts department without anyone seeing it.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>Vessel time is the largest single cost item on an offshore campaign, and it is assigned by a word written on board by the party with an interest in writing one rather than another. This is not bad faith: it is a structural conflict of interest, left without a check.</p>

<p>The check costs little – cross-referencing two columns the contract can oblige to exist – and it has to be specified before the vessel sails. After delivery it can still be done, but by then it is no longer a verification: it is a claim, argued with a party that has already issued the invoice.</p>

<h3>References</h3>

<ul>
  <li>BIMCO SUPPLYTIME 2017, clause 13(a) – off-hire: deficiency of crew or of the owners' stores, strike of crew, breakdown of machinery and/or equipment, damage to hull or other accidents to the vessel. The same clause excludes equipment installed on board by the charterers under clause 4.</li>
  <li>The Shipowners' Club, comparative review of WINDTIME and SUPPLYTIME – in offshore wind charters the weather risk is often split against the vessel's warranted capability: a different allocation, useful as a point of comparison.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides project management and technical assurance for offshore campaigns. If you are setting up a campaign specification, or reviewing a vessel-time account that has been handed to you, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'datum-etrs89-wgs84',
        'topic': 'geoscience',
        'date': '2026-08-31',
        'slug': {'it': 'etrs89-e-wgs84-il-problema-del-datum',
                 'en': 'etrs89-and-wgs84-the-datum-problem'},
        'title': {
            'it': 'Il problema del datum: ETRS89 e WGS84 non sono la stessa coordinata',
            'en': 'The datum problem: ETRS89 and WGS84 are not the same coordinate',
        },
        'meta_title': {
            'it': 'Il problema del datum: ETRS89 e WGS84 | Insights',
            'en': 'The datum problem: ETRS89 and WGS84 | Insights',
        },
        'desc': {
            'it': ('Perché un deliverable in ETRS89 caricato in un progetto WGS84 sbaglia di quasi '
                   'un metro, perché nessun software lo segnala, e come si verifica con un punto noto.'),
            'en': ('Why a deliverable in ETRS89 loaded into a WGS84 project is nearly a metre out, '
                   'why no software flags it, and how one known point detects it.'),
        },
        'abstract': {
            'it': ('Due sistemi che sembrano dire la stessa cosa, e che dal 1989 si separano di '
                   '2,5 cm all’anno. La differenza è sistematica, prevedibile e verificabile con '
                   'una sottrazione – eppure resta uno degli errori più ricorrenti nei deliverable '
                   'di rilievo.'),
            'en': ('Two systems that look like the same answer, drifting apart by 2.5 cm a year '
                   'since 1989. The difference is systematic, predictable and detectable with a '
                   'subtraction – and still one of the most routine errors in survey deliverables.'),
        },
        'body': {
            'it': """
<p class="lede">Non lo sono. Differiscono di quasi un metro, e la differenza è sistematica – stessa entità e stessa direzione in ogni punto del blocco. È uno dei pochi errori del lavoro di rilievo offshore che sia interamente prevedibile, interamente evitabile e ciononostante ancora ricorrente.</p>

<h2>Perché i due sistemi si allontanano</h2>

<p>ETRS89 è stato adottato da EUREF nella riunione di Firenze del 1990, con la Risoluzione 1, che lo definisce coincidente con l'International Terrestrial Reference System (ITRS) all'epoca 1989.0 e ancorato alla parte stabile della placca eurasiatica. È quest'ultima clausola a contenere tutta la questione. ETRS89 si muove con l'Europa. Un punto sul fondale al largo della costa olandese mantiene indefinitamente la stessa coordinata ETRS89, che è esattamente ciò che serve per il catasto, la cartografia nazionale e qualunque dataset debba restare confrontabile nell'arco di decenni. È il sistema di riferimento richiesto per i dati territoriali europei conformi alla direttiva INSPIRE.</p>

<p>WGS84 non funziona così. È il sistema di riferimento implicito nel GPS, mantenuto da NGA e allineato alle successive realizzazioni dell'ITRF – che è ancorato al centro di massa terrestre e non tiene ferma alcuna placca. La realizzazione attuale, WGS84 (G2296), è entrata in vigore a gennaio 2024, allineata a ITRF2020 e a IGS20, con un accordo con ITRF2020 entro circa 2 cm. È il settimo aggiornamento di questo tipo in trent'anni.</p>

<p>Quindi ETRS89 tiene ferma l'Europa mentre WGS84 la lascia muovere. La placca eurasiatica deriva verso nord-est a circa 2,5 cm all'anno, e i due sistemi si separano a quella velocità dal 1989.0:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Epoca</th><th class="num">Anni dal 1989.0</th><th class="num">Separazione approssimativa</th></tr>
</thead>
<tbody>
<tr><td class="num">2000</td><td class="num">11 anni</td><td class="num">~25 cm</td></tr>
<tr><td class="num">2010</td><td class="num">21 anni</td><td class="num">~52 cm</td></tr>
<tr><td class="num">2020</td><td class="num">31 anni</td><td class="num">~78 cm</td></tr>
<tr><td class="num">2026</td><td class="num">37 anni</td><td class="num">~93 cm</td></tr>
</tbody>
</table>
</div>

<p>Il valore relativo al 2000 è documentato; i successivi discendono dal tasso di deriva. Entità e direzione esatte variano in qualche misura con la posizione in Europa, quindi la tabella va letta come ordine di grandezza, non come trasformazione.</p>

<h2>Perché nulla lo segnala</h2>

<p>Tre fattori concorrono a rendere silenzioso questo errore.</p>

<p><strong>Gli ellissoidi sono quasi identici.</strong> ETRS89 usa GRS80: semiasse maggiore 6378137 m, schiacciamento inverso 298,257222101. WGS84 usa un ellissoide con lo stesso semiasse maggiore, 6378137 m, e schiacciamento inverso 298,257223563. La differenza compare alla nona cifra significativa e si traduce in circa un decimo di millimetro sul semiasse minore. Qualunque controllo che confronti i parametri dell'ellissoide passerà. Il problema non è l'ellissoide: sono la realizzazione del datum e l'epoca.</p>

<p><strong>Non esistono parametri di trasformazione ufficiali.</strong> Le realizzazioni recenti di WGS84 sono allineate all'ITRF in modo sufficientemente stretto da essere trattate come coincidenti, quindi tra le due non è pubblicata alcuna trasformazione. Il software non ha dunque nulla da applicare, e spesso non applica nulla – in silenzio.</p>

<p><strong>"ETRS89" non è un singolo frame, è un ensemble.</strong> Nel registro EPSG, ETRS89 (EPSG:4258) è definito come un ensemble i cui membri vanno da ETRF89 a ETRF2020, con un'accuratezza dichiarata dell'ensemble pari a 0,1 m. Un deliverable etichettato semplicemente "ETRS89" è quindi specificato solo a circa 10 cm, prima ancora che si ponga qualsiasi questione riguardo a WGS84. Il Technical Working Group di EUREF raccomanda ETRF2000 come frame convenzionale; se la specifica non nomina una realizzazione, si sta accettando l'ensemble.</p>

<p>I sistemi proiettati ereditano tutto questo. EPSG:25831 è ETRS89 / UTM zona 31N. EPSG:32631 è WGS 84 / UTM zona 31N. Stessa proiezione, stesso meridiano centrale, stesso fattore di scala, stesso falso est. Datum diverso. Un'intestazione di file che riporti soltanto "UTM31N" non distingue né l'uno né l'altro.</p>

<h2>Un esempio pratico</h2>

<p>I valori riportati di seguito sono sintetici – costruiti per illustrare il meccanismo di errore, non tratti da progetti reali – ma il meccanismo è esatto.</p>

<p>Un rilievo UXO su un corridoio di cavo di esportazione di un parco eolico consegna una lista di target: 214 anomalie magnetiche, ciascuna con posizione, massa stimata e classe di confidenza. L'intestazione del deliverable riporta ETRS89 / UTM zona 31N. Il GIS di asset del cliente e lo spread ROV incaricato di rilocalizzare e identificare i target lavorano entrambi in WGS 84 / UTM zona 31N.</p>

<p>Nessuno trasforma nulla, perché entrambi sono "UTM31N".</p>

<p>Ogni posizione di target risulta ora spostata di circa 0,93 m verso sud-ovest rispetto a dove il ROV andrà a cercarla. Si consideri l'effetto sulla campagna di relocation:</p>

<ul>
  <li>Un'anomalia magnetica porta già con sé la propria incertezza posizionale – comunemente da uno a pochi metri, a seconda di quota di volo, spaziatura delle linee e inversione utilizzata. Lo scostamento di datum non si media con questa incertezza. Vi si somma, nella stessa direzione, su ogni target.</li>
  <li>Gli schemi di ricerca per la relocation sono dimensionati sull'incertezza attesa. Uno scostamento sistematico di 0,93 m consuma una quota rilevante di un raggio di ricerca previsto per il solo errore casuale.</li>
  <li>I target che non vengono rilocalizzati vengono riclassificati, riacquisiti o portati in escalation. Ognuna di queste risposte costa tempo ROV, e nessuna affronta la causa reale.</li>
</ul>

<p>La campagna non fallisce apertamente. Procede lenta, produce una percentuale di target non rilocalizzati superiore alle attese e genera una spiegazione plausibile ma sbagliata: che il rilievo magnetometrico originale fosse di scarsa qualità.</p>

<h2>La firma che lo identifica</h2>

<p>Un disallineamento di datum ha una firma che nessun altro errore del lavoro di rilievo riproduce: i residui sono <strong>costanti in entità e costanti in direzione</strong> su tutto il dataset.</p>

<p>Il rumore di posizionamento è casuale e tende a mediarsi a zero. Gli errori di marea o di riferimento verticale si manifestano in profondità, non in pianta. Gli errori di layback o di offset variano con la rotta, e cambiano quindi segno tra linee reciproche. Un disallineamento di giroscopio scala con la distanza dal punto di riferimento. Un disallineamento di datum non fa nulla di tutto ciò: sposta ogni cosa, ovunque, dello stesso vettore.</p>

<p>Questo lo rende banalmente verificabile, a condizione che qualcuno esegua la verifica. Si prenda un punto qualsiasi la cui posizione sia nota in modo indipendente – una struttura installata, un met mast, un target precedentemente verificato, un dataset sovrapposto di un altro contractor – e si calcoli il residuo. Se un pugno di punti di questo tipo mostra tutto lo stesso spostamento, nella stessa direzione, con entità prossima al metro, la risposta è un datum, non un difetto di rilievo.</p>

<h2>Cosa richiedere nella specifica</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Identificazione completa del CRS, tramite codice EPSG, per ogni deliverable.</strong><span class="t"> Non "WGS84", non "UTM31N". EPSG:25831 e EPSG:32631 sono due risposte diverse alla stessa descrizione informale.</span></span></li>
  <li><span class="k">02</span><span><strong>Realizzazione ed epoca, indicate esplicitamente.</strong><span class="t"> ETRF2000 all'epoca 2026.5 è una specifica. "ETRS89" è un ensemble con accuratezza di 0,1 m, e su un progetto che posiziona a livello centimetrico non è sufficiente.</span></span></li>
  <li><span class="k">03</span><span><strong>La trasformazione effettivamente applicata, con i suoi parametri, documentata nel report</strong><span class="t"> – incluso il caso in cui non ne sia stata applicata alcuna, con la relativa giustificazione.</span></span></li>
  <li><span class="k">04</span><span><strong>Un unico CRS di progetto, definito nel contratto prima della mobilitazione,</strong><span class="t"> con qualsiasi conversione da o verso di esso eseguita una sola volta, da un soggetto individuato, e registrata.</span></span></li>
  <li><span class="k">05</span><span><strong>Una verifica di datum in fase di mobilitazione,</strong><span class="t"> rispetto ad almeno una posizione nota in modo indipendente, con il residuo riportato come vettore e non come distanza. Uno scalare nasconde la direzione, e la direzione è ciò che identifica la causa.</span></span></li>
  <li><span class="k">06</span><span><strong>Definizioni di CRS contenute nelle intestazioni dei file,</strong><span class="t"> non in una email di accompagnamento. Le intestazioni dei formati P IOGP esistono proprio per questo; sono utili solo se vengono compilate correttamente e lette.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Quasi ogni altra fonte di errore in un deliverable di rilievo richiede un giudizio per essere valutata. Questa no. Il tasso di deriva è pubblicato, i sistemi di riferimento sono documentati, i codici EPSG non sono ambigui, e il test che lo rileva richiede un punto noto e una sottrazione.</p>

<p>Persiste perché "ETRS89" e "WGS84" sembrano entrambi la risposta alla domanda "quale datum?", e perché un metro è abbastanza piccolo da risultare invisibile in un plot d'insieme e abbastanza grande da contare ovunque il lavoro venga effettivamente svolto.</p>

<h3>Riferimenti</h3>

<ul>
  <li>EUREF, Risoluzione 1, Firenze 1990 – definizione di ETRS89.</li>
  <li>EUREF Technical Working Group – raccomandazione di adottare ETRF2000 come frame convenzionale di ETRS89.</li>
  <li>NGA, WGS 84 (G2296) – realizzazione in vigore da gennaio 2024, allineata a ITRF2020 e IGS20.</li>
  <li>Registro dei parametri geodetici IOGP/EPSG – EPSG:4258, EPSG:4326, EPSG:25831, EPSG:32631.</li>
  <li>Direttiva INSPIRE (2007/2/CE) – ETRS89 come sistema di riferimento per i dati territoriali europei.</li>
</ul>

<div class="callout">
  <p>CLEGAR fornisce QC indipendente e technical assurance su dataset geofisici per sviluppatori, contractor e asset owner dell'offshore. Se state redigendo la specifica di un rilievo, o state valutando un deliverable che avete ricevuto, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">They are not right. They differ by very nearly a metre, and the difference is systematic – the same magnitude and the same direction at every point in the block. This is one of the few errors in offshore survey work that is entirely predictable, entirely avoidable, and still routine.</p>

<h2>Why the two systems drift apart</h2>

<p>ETRS89 was adopted by EUREF at its 1990 meeting in Florence, following Resolution 1, which defined it as coincident with the International Terrestrial Reference System (ITRS) at epoch 1989.0 and fixed to the stable part of the Eurasian Plate. That last clause is the whole story. ETRS89 moves with Europe. A point on the seabed off the Dutch coast keeps the same ETRS89 coordinate indefinitely, which is exactly what you want for cadastral work, national mapping, and any dataset that has to remain comparable across decades. It is the reference frame mandated for INSPIRE-compliant European spatial data.</p>

<p>WGS84 does not work that way. It is the reference frame implicit in GPS, maintained by NGA, and aligned to successive realizations of the ITRF – which is anchored to the Earth's centre of mass and does not hold any single plate fixed. The current realization, WGS84 (G2296), became effective in January 2024, aligned to ITRF2020 and to IGS20, agreeing with ITRF2020 to within about 2 cm. It is the seventh such update in thirty years.</p>

<p>So ETRS89 holds Europe still while WGS84 lets it move. The Eurasian Plate drifts north-east at roughly 2.5 cm per year, and the two systems have been separating at that rate since 1989.0:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Epoch</th><th class="num">Elapsed since 1989.0</th><th class="num">Approximate separation</th></tr>
</thead>
<tbody>
<tr><td class="num">2000</td><td class="num">11 years</td><td class="num">~25 cm</td></tr>
<tr><td class="num">2010</td><td class="num">21 years</td><td class="num">~52 cm</td></tr>
<tr><td class="num">2020</td><td class="num">31 years</td><td class="num">~78 cm</td></tr>
<tr><td class="num">2026</td><td class="num">37 years</td><td class="num">~93 cm</td></tr>
</tbody>
</table>
</div>

<p>The 2000 figure is documented; the later ones follow from the rate. The exact magnitude and bearing vary somewhat with position in Europe, so treat the table as the order of magnitude, not as a transformation.</p>

<h2>Why nothing warns you</h2>

<p>Three things conspire to make this error silent.</p>

<p><strong>The ellipsoids are nearly identical.</strong> ETRS89 uses GRS80: semi-major axis 6378137 m, inverse flattening 298.257222101. WGS84 uses an ellipsoid with the same semi-major axis, 6378137 m, and inverse flattening 298.257223563. The difference appears in the ninth significant figure and works out to roughly a tenth of a millimetre on the semi-minor axis. Any check that compares ellipsoid parameters will pass. The ellipsoid is not the problem; the datum realization and the epoch are.</p>

<p><strong>There are no official transformation parameters.</strong> Recent WGS84 realizations are aligned to ITRF closely enough that the two are treated as coincident, so no transformation is published between them. Software therefore has nothing to apply, and often applies nothing – silently.</p>

<p><strong>"ETRS89" is not one frame, it is an ensemble.</strong> In the EPSG registry, ETRS89 (EPSG:4258) is defined as an ensemble whose members run from ETRF89 through ETRF2020, with a stated ensemble accuracy of 0.1 m. A deliverable labelled simply "ETRS89" is therefore only specified to about 10 cm, before any question of WGS84 arises. EUREF's Technical Working Group recommends ETRF2000 as the conventional frame; if your specification does not name a realization, you have accepted the ensemble.</p>

<p>The projected systems inherit all of this. EPSG:25831 is ETRS89 / UTM zone 31N. EPSG:32631 is WGS 84 / UTM zone 31N. Same projection, same central meridian, same scale factor, same false easting. Different datum. A file header that says only "UTM31N" distinguishes neither.</p>

<h2>A worked example</h2>

<p>The figures below are synthetic – built to illustrate the failure mode, not taken from real projects – but the mechanism is exact.</p>

<p>A UXO survey over a wind farm export cable corridor delivers a target list: 214 magnetic anomalies, each with a position, an estimated mass, and a confidence class. The deliverable header states ETRS89 / UTM zone 31N. The client's asset GIS, and the ROV survey spread contracted to relocate and identify the targets, both work in WGS 84 / UTM zone 31N.</p>

<p>Nobody transforms anything, because both are "UTM31N".</p>

<p>Every target position is now displaced approximately 0.93 m to the south-west of where the ROV will look for it. Consider what that does to the relocation campaign:</p>

<ul>
  <li>A magnetic anomaly already carries its own positional uncertainty – commonly one to a few metres, depending on altitude, line spacing, and the inversion used. The datum offset does not average out against this. It adds to it, in the same direction, on every target.</li>
  <li>Relocation search patterns are sized against the expected uncertainty. A systematic 0.93 m consumes a substantial share of a search radius that was budgeted for random error alone.</li>
  <li>Targets that fail to relocate get reclassified, re-surveyed, or escalated. Each of those responses costs ROV time, and none of them addresses the actual cause.</li>
</ul>

<p>The campaign does not fail outright. It runs slow, produces a higher-than-expected proportion of unrelocated targets, and generates a plausible but wrong explanation: that the original magnetometer survey was of poor quality.</p>

<h2>The signature that identifies it</h2>

<p>A datum mismatch has a signature that no other error in survey work reproduces: the residuals are <strong>constant in magnitude and constant in bearing</strong> across the entire dataset.</p>

<p>Positioning noise is random and averages toward zero. Tidal or vertical reference errors show up in depth, not in plan. Layback or offset errors vary with heading, and therefore change sign between reciprocal lines. A gyro misalignment scales with distance from the reference point. A datum mismatch does none of these things – it shifts everything, everywhere, by the same vector.</p>

<p>That makes it trivially testable, provided anyone runs the test. Take any point whose position is known independently – an installed structure, a met mast, a previously verified target, an overlapping dataset from another contractor – and compute the residual. If a handful of such points all show the same displacement, in the same direction, with a magnitude near a metre, the answer is a datum, not a survey defect.</p>

<h2>What to require in the specification</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Full CRS identification, by EPSG code, for every deliverable.</strong><span class="t"> Not "WGS84", not "UTM31N". EPSG:25831 and EPSG:32631 are different answers to the same informal description.</span></span></li>
  <li><span class="k">02</span><span><strong>The realization and the epoch, stated explicitly.</strong><span class="t"> ETRF2000 at epoch 2026.5 is a specification. "ETRS89" is an ensemble with 0.1 m accuracy, and on a project positioning to centimetre level that is not good enough.</span></span></li>
  <li><span class="k">03</span><span><strong>The transformation actually applied, with its parameters, documented in the report</strong><span class="t"> – including the case where none was applied, and the justification for that.</span></span></li>
  <li><span class="k">04</span><span><strong>A single project CRS, defined in the contract before mobilisation,</strong><span class="t"> with any conversion to or from it performed once, by a named party, and recorded.</span></span></li>
  <li><span class="k">05</span><span><strong>A datum verification check at mobilisation,</strong><span class="t"> against at least one independently known position, with the residual reported as a vector rather than a distance. A scalar hides the direction, and the direction is what identifies the cause.</span></span></li>
  <li><span class="k">06</span><span><strong>CRS definitions carried in the file headers,</strong><span class="t"> not in a covering email. The IOGP P-format headers exist for this; they are only useful if they are populated correctly and read.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>Almost every other source of error in a survey deliverable requires judgement to assess. This one does not. The rate is published, the reference frames are documented, the EPSG codes are unambiguous, and the test that detects it takes one known point and a subtraction.</p>

<p>It persists because "ETRS89" and "WGS84" both look like the answer to the question "which datum?", and because a metre is small enough to be invisible in an overview plot and large enough to matter everywhere the work actually happens.</p>

<h3>References</h3>

<ul>
  <li>EUREF, Resolution 1, Florence 1990 – definition of ETRS89.</li>
  <li>EUREF Technical Working Group – recommendation to adopt ETRF2000 as the conventional frame of ETRS89.</li>
  <li>NGA, WGS 84 (G2296) – realization effective January 2024, aligned to ITRF2020 and IGS20.</li>
  <li>IOGP/EPSG Geodetic Parameter Registry – EPSG:4258, EPSG:4326, EPSG:25831, EPSG:32631.</li>
  <li>INSPIRE Directive (2007/2/EC) – ETRS89 as the reference system for European spatial data.</li>
</ul>

<div class="callout">
  <p>CLEGAR provides independent QC and technical assurance on geophysical datasets for offshore developers, contractors and asset owners. If you are specifying a survey, or reviewing a deliverable you have received, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'critical-path',
        'topic': 'pm',
        'date': '2026-08-12',
        'slug': {'it': 'quando-il-percorso-critico-si-sposta', 'en': 'when-the-critical-path-moves'},
        'title': {
            'it': 'Quando il critical path si sposta',
            'en': 'When the critical path moves',
        },
        'meta_title': {
            'it': 'Quando il critical path si sposta | Insights',
            'en': 'When the critical path moves | Insights',
        },
        'desc': {
            'it': ('Perché un weather allowance unico per tutte le attività offshore sposta il '
                   'critical path senza che nessuno se ne accorga, e come si ricalcola sulla '
                   'finestra operativa.'),
            'en': ('Why a single weather allowance across all offshore activities moves the critical '
                   'path without anyone noticing, and how to recompute it on workability.'),
        },
        'abstract': {
            'it': ('Il critical path non è una proprietà del progetto: è una proprietà delle '
                   'assunzioni su cui il programma è stato costruito. Su una campagna offshore, '
                   'quella che lavora di più è l’assunzione sul meteo.'),
            'en': ('A critical path is not a property of the project. It is a property of the '
                   'assumptions the schedule was built on – and offshore, the assumption doing the '
                   'most work is the one about weather.'),
        },
        'body': {
            'it': """
<p class="lede">Il critical path della maggior parte delle campagne offshore viene calcolato una volta, presentato al kick-off, e poi richiamato solo quando qualcosa è già andato storto. A quel punto, di solito, è il critical path sbagliato – non perché il planner abbia commesso un errore di calcolo, ma perché il programma è stato costruito su un'assunzione meteo che tratta ogni attività offshore come ugualmente esposta.</p>

<p>Non sono ugualmente esposte. Ed è quella differenza a decidere quale path sia effettivamente vincolante.</p>

<h2>Il problema del weather allowance unico</h2>

<p>La maggior parte dei programmi di campagna applica un unico weather allowance a tutto il lavoro offshore – 15%, 20%, qualunque valore abbia usato l'ultimo progetto. È un numero che sembra ragionevole, e viene applicato in modo uniforme perché applicarlo in qualunque altro modo richiede un'analisi della finestra operativa per cui, in fase di gara, nessuno ha previsto il tempo necessario.</p>

<p>Ma il meteo non ritarda le attività in proporzione alla loro durata. Le ritarda in proporzione a quanto spesso lo stato del mare supera <em>il proprio</em> limite operativo. Una linea di acquisizione multibeam e una prova CPT non si fermano alla stessa altezza d'onda significativa, e in una stagione marginale è nello scarto fra queste due soglie che il programma finisce davvero per fallire.</p>

<h2>Un esempio pratico</h2>

<p>I valori riportati di seguito sono sintetici – costruiti per illustrare il metodo, non tratti da progetti reali – ma la struttura è ricorrente.</p>

<p>Una campagna di site investigation combinata: uno spread geofisico e uno spread geotecnico, che procedono in parallelo su navi separate, entrambi confluenti in un unico obiettivo – un ground model integrato consegnato al progettista.</p>

<p><strong>Come pianificato al kick-off</strong>, con un weather allowance fisso del 15% applicato a entrambe le attività offshore:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Path A – Geofisico</th><th class="num">Giorni</th></tr>
</thead>
<tbody>
<tr><td>Mobilitazione</td><td class="num">4</td></tr>
<tr><td>Calibrazione e patch test</td><td class="num">2</td></tr>
<tr><td>Transito</td><td class="num">1</td></tr>
<tr><td>Acquisizione (22 + 15%)</td><td class="num">25</td></tr>
<tr><td>Processing</td><td class="num">10</td></tr>
<tr><td>Interpretazione e integrazione</td><td class="num">3</td></tr>
<tr><td><strong>Totale</strong></td><td class="num"><strong>45</strong></td></tr>
</tbody>
</table>
</div>

<div class="tablewrap">
<table>
<thead>
<tr><th>Path B – Geotecnico</th><th class="num">Giorni</th></tr>
</thead>
<tbody>
<tr><td>Mobilitazione</td><td class="num">5</td></tr>
<tr><td>Transito</td><td class="num">1</td></tr>
<tr><td>Campionamento e CPT (14 + 15%)</td><td class="num">16</td></tr>
<tr><td>Prove di laboratorio</td><td class="num">14</td></tr>
<tr><td>Factual Report</td><td class="num">5</td></tr>
<tr><td><strong>Totale</strong></td><td class="num"><strong>41</strong></td></tr>
</tbody>
</table>
</div>

<p>Path A è critico a 45 giorni. Path B ha 4 giorni di float. La milestone di consegna cade quindi al giorno 45.</p>

<p>Tutto il piano di mitigazione nasce da questa lettura: una clausola di standby nel contratto della nave usata per il rilievo, che fissa in anticipo quanto si paga nei giorni di fermo, un trasduttore MBES di ricambio spedito al porto di mobilitazione, un tecnico di processing in più nel team per comprimere il blocco di 10 giorni di processing se l'acquisizione sfora. Tutto questo protegge Path A.</p>

<h2>Lo stesso programma, con la finestra operativa applicata</h2>

<p>Ora si sostituisca il weather allowance unico con il limite operativo proprio di ciascuna attività, valutato rispetto alle statistiche hindcast meteo-marine per la finestra di acquisizione su quel sito:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Attività</th><th class="num">Limite operativo</th><th class="num">Finestra operativa</th><th class="num">Giorni produttivi richiesti</th><th class="num">Giorni di calendario necessari</th></tr>
</thead>
<tbody>
<tr><td>Acquisizione geofisica</td><td class="num">Hs ≤ 2,5 m</td><td class="num">84%</td><td class="num">22</td><td class="num">26</td></tr>
<tr><td>Campionamento geotecnico e CPT</td><td class="num">Hs ≤ 1,5 m</td><td class="num">62%</td><td class="num">14</td><td class="num">23</td></tr>
</tbody>
</table>
</div>

__FIG_WORK__

<p>Per l'acquisizione geofisica il weather allowance unico prevedeva 25 giorni di calendario, e ne servono 26: l'assunzione era quasi giusta. Per il campionamento geotecnico ne prevedeva 16, e ne servono 23. Sette giorni in meno del necessario.</p>

<p>Ricalcolato:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th></th><th class="num">Pianificato</th><th class="num">Ricalcolato</th><th class="num">Variazione</th></tr>
</thead>
<tbody>
<tr><td>Path A – Geofisico</td><td class="num">45</td><td class="num">46</td><td class="num">+1</td></tr>
<tr><td>Path B – Geotecnico</td><td class="num">41</td><td class="num">48</td><td class="num">+7</td></tr>
</tbody>
</table>
</div>

<p><strong>Path B è ora critico a 48 giorni. Path A ha 2 giorni di float.</strong></p>

__FIG_SWAP__

<h2>Che cosa è cambiato davvero</h2>

<p>La milestone è slittata di tre giorni. Questa è la conseguenza visibile, ed è la minore delle due.</p>

<p>La conseguenza maggiore è che tutte le mitigazioni del piano proteggono ormai il path sbagliato. La clausola di standby, il trasduttore di ricambio, il tecnico di processing in più: difendono un path che non vincola più e che ora ha persino del float. Il path che vincola davvero, invece, non ha alcuna protezione: al kick-off aveva quattro giorni di float, quindi nessuno gliene ha assegnata.</p>

<p>È questo il failure mode che vale la pena nominare: non che il programma sia in ritardo, ma che le misure protettive del progetto siano state allocate su un critical path che ha smesso di essere critico nel momento stesso in cui è stato applicato un modello meteo realistico – e nessuno lo ha ricalcolato.</p>

<h2>Dove si può davvero recuperare tempo</h2>

<p>Quando a vincolare è Path B, l'istinto è proteggere l'operazione di campionamento: estendere il noleggio della nave, aggiungere un giorno di standby meteo, spostare più avanti la finestra. Sono tutte soluzioni costose, e nessuna è affidabile, perché il vincolo è lo stato del mare e lo stato del mare non è negoziabile.</p>

<p>Su Path B l'unico blocco su cui si può davvero intervenire è quello delle prove di laboratorio: quattordici giorni a terra, che il meteo non tocca e che si possono comprimere. Accelerare i tempi di laboratorio da 14 a 9 giorni riporta Path B a 43 giorni, a una frazione del costo di un giorno di standby nave e senza alcun rischio meteo.</p>

<p>Questo, però, non ripristina la milestone originale. Con Path B a 43 giorni, torna a vincolare Path A, a 46 giorni, e lo slittamento si riduce da tre giorni a uno. Recuperare quell'ultimo giorno significa tornare al path geofisico e comprimere il blocco di 10 giorni di processing – esattamente ciò per cui era previsto il tecnico di processing in più nel piano di mitigazione originale. Quella mitigazione non era sbagliata. Era prematura: proteggeva un path che aveva smesso di essere vincolante, ed è tornata utile solo una volta che l'altro path è stato riportato sotto controllo.</p>

<p>È la stessa lezione applicata due volte all'interno di un solo esempio. Si comprime il path vincolante, e il critical path si sposta di nuovo.</p>

<p>Quell’opzione è sempre stata disponibile. È rimasta invisibile finché il piano mostrava il path geotecnico con un float comodo.</p>

<h2>Che cosa richiedere nella pianificazione della campagna</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Un weather allowance per attività, derivato dai limiti operativi.</strong><span class="t"> Un unico numero applicato a tutto lo scope offshore non è un weather allowance, è un segnaposto. Il limite di ciascuna attività va valutato rispetto alle statistiche meteo-marine del sito per la finestra reale.</span></span></li>
  <li><span class="k">02</span><span><strong>La base della finestra operativa dichiarata esplicitamente</strong><span class="t"> – quale dataset hindcast, quali anni, quale percentile. Queste ipotesi guidano il programma più di qualsiasi stima di durata, e sono di solito la parte meno documentata del piano.</span></span></li>
  <li><span class="k">03</span><span><strong>Il critical path ricalcolato ogni settimana, sui dati reali.</strong><span class="t"> Non la baseline ripresentata – ricalcolato, con il downtime reale a oggi e una stima aggiornata della finestra operativa futura. Il path vincolante alla quarta settimana spesso non è quello che vincolava al kick-off.</span></span></li>
  <li><span class="k">04</span><span><strong>La mitigazione mappata sul critical path corrente, non su quello di baseline.</strong><span class="t"> Se il critical path si sposta e il registro delle mitigazioni non lo segue, il progetto sta pagando una protezione di cui non ha più bisogno.</span></span></li>
  <li><span class="k">05</span><span><strong>Una soglia di near-critical definita.</strong><span class="t"> Qualsiasi path che disti meno di cinque giorni dal critical path va monitorato con la stessa disciplina. Nel lavoro offshore l’ordine dei path cambia troppo facilmente per monitorare soltanto quello in testa.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un critical path non è una proprietà del progetto. È una proprietà delle assunzioni su cui è stato costruito il programma – e in una campagna offshore, l'assunzione che lavora di più è quella sul meteo.</p>

<p>Se al posto della percentuale fissa si usano i limiti operativi reali, non cambia soltanto la durata delle attività: cambia quale path vincola. Il programma che ne risulta non è più pessimistico. È puntato sul problema giusto.</p>

<div class="callout">
  <p>CLEGAR fornisce project management e technical assurance per campagne offshore. Se state pianificando un rilievo, o state rivedendo un programma che vi è stato consegnato, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">The critical path on most offshore campaigns is computed once, presented at kick-off, and then referred to only when something has already gone wrong. By that point it is usually the wrong critical path – not because the planner made an arithmetic error, but because the schedule was built on a weather assumption that treats every offshore activity as equally exposed.</p>

<p>They are not equally exposed. And the difference decides which path actually binds.</p>

<h2>The flat allowance problem</h2>

<p>Most campaign schedules apply a single weather allowance across all offshore work – 15%, 20%, whatever the last project used. It is a reasonable-looking number, and it is applied uniformly because applying it any other way requires a workability analysis that takes time nobody has budgeted at tender stage.</p>

<p>But weather does not delay activities in proportion to their duration. It delays them in proportion to how often the sea state exceeds <em>their own</em> operating limit. A multibeam acquisition line and a CPT deployment do not stop at the same significant wave height, and in a marginal season the gap between those two thresholds is where the schedule actually fails.</p>

<h2>A worked example</h2>

<p>The figures below are synthetic – built to illustrate the method, not taken from real projects – but the structure is one that recurs.</p>

<p>A combined site investigation campaign: a geophysical spread and a geotechnical spread, running in parallel on separate vessels, both feeding a single milestone – an integrated ground model handed to the foundation designer.</p>

<p><strong>As planned at kick-off</strong>, with a flat 15% weather allowance applied to both offshore activities:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Path A – Geophysical</th><th class="num">Days</th></tr>
</thead>
<tbody>
<tr><td>Mobilisation</td><td class="num">4</td></tr>
<tr><td>Calibration &amp; patch test</td><td class="num">2</td></tr>
<tr><td>Transit</td><td class="num">1</td></tr>
<tr><td>Acquisition (22 + 15%)</td><td class="num">25</td></tr>
<tr><td>Processing</td><td class="num">10</td></tr>
<tr><td>Interpretation &amp; integration</td><td class="num">3</td></tr>
<tr><td><strong>Total</strong></td><td class="num"><strong>45</strong></td></tr>
</tbody>
</table>
</div>

<div class="tablewrap">
<table>
<thead>
<tr><th>Path B – Geotechnical</th><th class="num">Days</th></tr>
</thead>
<tbody>
<tr><td>Mobilisation</td><td class="num">5</td></tr>
<tr><td>Transit</td><td class="num">1</td></tr>
<tr><td>Sampling &amp; CPT (14 + 15%)</td><td class="num">16</td></tr>
<tr><td>Laboratory testing</td><td class="num">14</td></tr>
<tr><td>Factual reporting</td><td class="num">5</td></tr>
<tr><td><strong>Total</strong></td><td class="num"><strong>41</strong></td></tr>
</tbody>
</table>
</div>

<p>Path A is critical at 45 days. Path B carries 4 days of float. The handover milestone sits at day 45.</p>

<p>Everything in the mitigation plan follows from that reading: a standby clause in the survey vessel contract, fixing in advance what an idle day costs, a spare MBES transducer head shipped to the mobilisation port, an extra processor on the team to compress the 10-day processing block if acquisition overruns. All of it protects Path A.</p>

<h2>The same schedule, with workability applied</h2>

<p>Now replace the flat allowance with each activity's own operating limit, assessed against metocean hindcast statistics for the acquisition window at that site:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Activity</th><th class="num">Operating limit</th><th class="num">Workable proportion of window</th><th class="num">Productive days required</th><th class="num">Calendar days needed</th></tr>
</thead>
<tbody>
<tr><td>Geophysical acquisition</td><td class="num">Hs ≤ 2.5 m</td><td class="num">84%</td><td class="num">22</td><td class="num">26</td></tr>
<tr><td>Geotechnical sampling &amp; CPT</td><td class="num">Hs ≤ 1.5 m</td><td class="num">62%</td><td class="num">14</td><td class="num">23</td></tr>
</tbody>
</table>
</div>

__FIG_WORK__

<p>The geophysical acquisition needed 25 calendar days under the flat allowance and needs 26 – the assumption was close to right. The geotechnical sampling needed 16 and needs 23. The flat allowance under-provisioned it by seven days.</p>

<p>Recomputed:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th></th><th class="num">Planned</th><th class="num">Recomputed</th><th class="num">Change</th></tr>
</thead>
<tbody>
<tr><td>Path A – Geophysical</td><td class="num">45</td><td class="num">46</td><td class="num">+1</td></tr>
<tr><td>Path B – Geotechnical</td><td class="num">41</td><td class="num">48</td><td class="num">+7</td></tr>
</tbody>
</table>
</div>

<p><strong>Path B is now critical at 48 days. Path A has 2 days of float.</strong></p>

__FIG_SWAP__

<h2>What actually changed</h2>

<p>The milestone slipped three days. That is the visible consequence, and it is the smaller one.</p>

<p>The larger consequence is that every mitigation in the plan is now pointed at the wrong path. The standby clause, the spare transducer, the extra processor – all of it protects a path that is no longer binding and now carries float of its own. The path that actually binds, by contrast, has no protection at all: at kick-off it carried four days of float, so nobody assigned it any.</p>

<p>This is the failure mode worth naming: not that the schedule was late, but that the project's protective measures were allocated against a critical path that stopped being critical the moment a realistic weather model was applied – and nobody recomputed.</p>

<h2>Where the recovery lever actually is</h2>

<p>Once Path B is critical, the instinct is to protect the sampling operation: extend the vessel charter, add a weather standby day, push the window later. All of these are expensive, and none of them are reliable, because the constraint is the sea state and the sea state is not negotiable.</p>

<p>The recovery lever on Path B is the 14-day laboratory testing block – onshore, weather-independent, and compressible. Expediting lab turnaround from 14 days to 9 pulls Path B back to 43 days, at a fraction of the cost of a vessel standby day and with none of the weather risk.</p>

<p>It does not, however, restore the original milestone. With Path B at 43 days, Path A binds again at 46, and the slip narrows from three days to one. Recovering that last day means going back to the geophysical path and compressing the 10-day processing block – which is precisely what the extra processor in the original mitigation plan was for. That mitigation was not wrong. It was premature: it protected a path that had stopped binding, and became useful again only once the other path had been brought back under control.</p>

<p>This is the same lesson applied twice inside a single example. Compress the binding path, and the ranking changes again.</p>

<p>That option was always available. It was invisible for as long as the plan showed the geotechnical path carrying comfortable float.</p>

<h2>What to require in campaign planning</h2>

<ul class="flist">
  <li><span class="k">01</span><span><strong>A per-activity weather allowance, derived from operating limits.</strong><span class="t"> One number applied across the whole offshore scope is not a weather allowance, it is a placeholder. Each activity's limit assessed against site metocean statistics for the actual window.</span></span></li>
  <li><span class="k">02</span><span><strong>The workability basis stated explicitly</strong><span class="t"> – which hindcast dataset, which years, which percentile. These assumptions drive the schedule more than any duration estimate, and they are usually the least documented part of the plan.</span></span></li>
  <li><span class="k">03</span><span><strong>The critical path recomputed weekly, on actuals.</strong><span class="t"> Not the baseline re-presented – recomputed, with real downtime to date and an updated forward workability estimate. The path that binds in week four is often not the one that bound at kick-off.</span></span></li>
  <li><span class="k">04</span><span><strong>Mitigation mapped to the current critical path, not the baseline one.</strong><span class="t"> If the critical path moves and the mitigation register does not follow it, the project is paying for protection it no longer needs.</span></span></li>
  <li><span class="k">05</span><span><strong>A near-critical threshold defined.</strong><span class="t"> Any path within, say, five days of critical gets tracked with the same discipline as the critical path itself. On offshore work the ranking changes too easily to monitor only the top item.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A critical path is not a property of the project. It is a property of the assumptions the schedule was built on – and on an offshore campaign, the assumption doing the most work is the one about weather.</p>

<p>Change the weather model from a flat percentage to actual operating limits, and the ranking of the paths changes with it. The schedule that results is not more pessimistic. It is pointed at the right problem.</p>

<div class="callout">
  <p>CLEGAR provides project management and technical assurance for offshore campaigns. If you are planning a survey, or reviewing a schedule you have been given, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'crossline-check',
        'topic': 'geoscience',
        'date': '2026-08-12',
        'slug': {'it': 'crossline-check-come-mappa', 'en': 'crossline-check-as-a-map'},
        'title': {
            'it': 'Leggere un crossline check come una mappa, non come una percentuale',
            'en': 'Reading a crossline check as a map, not a pass rate',
        },
        'meta_title': {
            'it': 'Leggere un crossline check come una mappa | Insights',
            'en': 'Reading a crossline check as a map | Insights',
        },
        'desc': {
            'it': ('Perché la percentuale di incroci entro tolleranza nasconde il risultato di '
                   'un’analisi crossline, e che cosa chiedere nella specifica prima dell’acquisizione.'),
            'en': ('Why the percentage of crossings within tolerance hides the finding of a '
                   'crossline analysis, and what to ask for in the specification before acquisition.'),
        },
        'abstract': {
            'it': ('L’analisi delle crossline confronta il dataset con se stesso. Ridotta a una '
                   'percentuale nel report finale, perde proprio l’informazione che serve: dove le '
                   'due misure sono in disaccordo, e perché.'),
            'en': ('A crossline analysis compares the dataset against itself. Reduced to a percentage '
                   'in the final report, it loses the very information that matters: where the two '
                   'measurements disagree, and why.'),
        },
        'body': {
            'it': """
<p class="lede">L'analisi delle crossline è uno dei pochi prodotti di QC di un rilievo batimetrico che confronta il dataset con se stesso. Due linee di acquisizione attraversano lo stesso punto del fondale, acquisite in momenti diversi, su rotte diverse, in condizioni di marea e di velocità del suono diverse. La profondità che riportano nel punto di incrocio dovrebbe coincidere. Quanto strettamente coincide è un'affermazione diretta e misurabile su quanto il dataset sia affidabile.</p>

<p>Nella pratica, questo controllo viene spesso ridotto a un singolo numero nel report finale – una percentuale di incroci entro tolleranza – e letto come si legge un voto di promozione. È in quella riduzione che l'informazione utile va perduta.</p>

<h2>L'inviluppo di tolleranza</h2>

<p>Lo standard IHO S-44 non prescrive una procedura di crossline analysis. Quello che definisce è la Total Vertical Uncertainty (TVU) ammessa a una data profondità, al livello di confidenza del 95%:</p>

<p><strong>TVU = √( a² + (b × d)² )</strong></p>

<p>dove <em>d</em> è la profondità e <em>a</em> e <em>b</em> sono le costanti fissate dall'ordine di rilievo. Per l'<strong>Order 1a</strong>, l'ordine più comunemente specificato per le site investigation nell'eolico offshore:</p>

<ul>
  <li>a = 0,50 m (componente indipendente dalla profondità)</li>
  <li>b = 0,013 (componente dipendente dalla profondità)</li>
</ul>

<p>Che dà, su un sito tipico del Mare del Nord meridionale:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Profondità</th><th class="num">TVU ammessa (Order 1a)</th><th class="num">Soglia sugli incroci (√2 × TVU)</th></tr>
</thead>
<tbody>
<tr><td class="num">20 m</td><td class="num">0,56 m</td><td class="num">0,80 m</td></tr>
<tr><td class="num">30 m</td><td class="num">0,63 m</td><td class="num">0,90 m</td></tr>
<tr><td class="num">40 m</td><td class="num">0,72 m</td><td class="num">1,02 m</td></tr>
<tr><td class="num">50 m</td><td class="num">0,82 m</td><td class="num">1,16 m</td></tr>
<tr><td class="num">60 m</td><td class="num">0,93 m</td><td class="num">1,31 m</td></tr>
</tbody>
</table>
</div>

__FIG_TVU__

<p>La seconda colonna è quella che viene saltata. La differenza in un punto di incrocio è il disaccordo tra <em>due</em> misure indipendenti, ciascuna con la propria incertezza. Confrontare quella differenza con un singolo valore di TVU è il test sbagliato: le due incertezze si compongono in quadratura, quindi l'inviluppo per la differenza è √2 × TVU. Specificare quale delle due soglie si applica è una decisione contrattuale, non un dettaglio tecnico, e va scritta nella specifica prima dell'acquisizione anziché discussa dopo la consegna.</p>

<h2>Un esempio pratico</h2>

<p>I valori riportati di seguito sono sintetici – costruiti per illustrare il metodo, non tratti da lavori per clienti – ma la struttura è ricorrente.</p>

<p>Un rilievo di site investigation su un'area di sviluppo eolico, profondità tra 22 m e 58 m, acquisito in Order 1a. L'analisi delle crossline produce 1.240 punti di incrocio. La riga di sintesi nel report recita:</p>

<div class="pull"><strong>96,4%</strong><span>degli incroci entro tolleranza</span></div>

<p>Con quasi qualsiasi criterio di accettazione di progetto, il rilievo passa. È un buon numero. Il dataset viene approvato.</p>

<p>Ora lo stesso risultato, risolto spazialmente. I 45 incroci fuori tolleranza non sono distribuiti casualmente sul blocco. Ricadono in tre gruppi:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Gruppo</th><th class="num">Incroci fuori tolleranza</th><th class="num">Intervallo di profondità</th><th>Caratteristiche del fondale</th></tr>
</thead>
<tbody>
<tr><td>A</td><td class="num">6</td><td class="num">24–31 m</td><td>piatto, sabbioso – isolati, nessuno schema</td></tr>
<tr><td>B</td><td class="num">8</td><td class="num">44–58 m</td><td>piatto – tutti dalla stessa linea, stessa giornata</td></tr>
<tr><td>C</td><td class="num">31</td><td class="num">26–34 m</td><td>campo di sand wave mobili</td></tr>
</tbody>
</table>
</div>

__FIG_MAP__

<p>Tre risultati diversi, tre conseguenze diverse.</p>

<p><strong>Il gruppo A</strong> è rumore. Sei incroci isolati su 1.240, senza schema spaziale o temporale. È l'aspetto che ha un dataset sano sulle code della distribuzione.</p>

<p><strong>Il gruppo B</strong> è un errore sistematico. Tutti e otto gli scarti provengono da una singola linea acquisita in una singola giornata. Quella firma – raggruppata nel tempo, non nello spazio – punta al riferimento verticale: una correzione di marea applicata dalla stazione sbagliata, una variazione di pescaggio non registrata dopo il bunkeraggio, un profilo di velocità del suono ormai fuori dalla propria finestra di validità. È un difetto reale, ed è anche il più semplice dei tre da risolvere, perché uno scostamento sistematico su una linea nota può essere quantificato e corretto anziché riacquisito.</p>

<p><strong>Il gruppo C</strong> è quello che conta. Trentuno scarti concentrati in un campo di sand wave mobili, su un intervallo di profondità tra 26 e 34 m. Qui le due linee sono realmente in disaccordo, ed entrambe possono essere corrette: il fondale si è spostato tra un passaggio e l'altro. Nessun riprocessing le riconcilierà, perché non c'è nulla da riconciliare – le misure descrivono due stati diversi di una superficie che cambia.</p>

<p>Prima di attribuire tutto alla mobilità, però, va sottratta una componente che si presenta esattamente negli stessi punti. Su una superficie inclinata, uno scarto orizzontale fra le due linee si traduce in una differenza verticale anche se il fondale è fermo: con una pendenza di 15°, un metro di scarto orizzontale produce da solo 27 cm di differenza in quota. Sui fianchi di una sand wave è proprio dove le pendenze sono maggiori che gli incroci cadono. È il motivo per cui diverse specifiche escludono le aree ad alto gradiente dalle statistiche crossline, o chiedono che la differenza venga normalizzata sulla pendenza locale prima di essere confrontata con la soglia.</p>

<p>Separare le due componenti è ciò che rende l'attribuzione difendibile. Se, tolto il contributo della pendenza, il disaccordo resta, allora il fondale si è mosso davvero – e a quel punto l'affermazione regge anche davanti a un contractor che abbia interesse a smontarla.</p>

<h2>Perché la percentuale nasconde il risultato</h2>

<p>Il 96,4% di sintesi tratta tutti e 45 gli scarti come equivalenti. Risolti spazialmente, sono tre risultati distinti che richiedono tre risposte distinte: accettare, correggere e – per il gruppo C – escalare.</p>

<p>Il gruppo C conta per dove si trova, non per quanto è grande. Trentuno incroci sono il 2,5% del dataset. Ma se una posizione di fondazione proposta o un tracciato cavo attraversa quel campo di sand wave, il rilievo ha appena prodotto evidenza quantitativa di mobilità del fondale esattamente nell'area in cui verranno progettate la profondità di interro e la protezione allo scalzamento. Non è una non conformità di QC da registrare e chiudere. È un dato di geohazard, e appartiene alla discussione ingegneristica, non a un allegato.</p>

<p>La percentuale non può dirti questo. È una sintesi scalare di un fenomeno spaziale, e la struttura spaziale è l'intero risultato.</p>

<h2>Cosa chiedere nella specifica</h2>

<p>Gran parte di ciò che rende utile un crossline check si decide prima che la nave salpi:</p>

<ul class="flist">
  <li><span class="k">01</span><span><strong>Indicare quale soglia si applica</strong><span class="t"> – TVU o √2 × TVU – e a quale livello di confidenza. Non lasciarlo dedurre dallo standard.</span></span></li>
  <li><span class="k">02</span><span><strong>Richiedere il risultato delle crossline come superficie rappresentata graficamente</strong><span class="t">, non solo come statistica di sintesi. Una mappa delle differenze con l'inviluppo di tolleranza applicato mostra una struttura che una percentuale non può mostrare.</span></span></li>
  <li><span class="k">03</span><span><strong>Richiedere che gli scarti siano raggruppati e attribuiti</strong><span class="t"> – rumore, sistematico o variazione reale – anziché elencati. L'attribuzione è l'analisi; l'elenco ne è soltanto il dato di ingresso.</span></span></li>
  <li><span class="k">04</span><span><strong>Definire cosa succede dopo per ciascuna attribuzione.</strong><span class="t"> Uno scostamento sistematico si corregge. Una variazione reale del fondale si porta al team di ingegneria. Senza questo definito in anticipo, entrambi gli esiti tendono a ricevere lo stesso trattamento: una nota nel report.</span></span></li>
  <li><span class="k">05</span><span><strong>Fissare la densità delle crossline</strong><span class="t"> – un riferimento diffuso è una lunghezza complessiva pari a circa il 5% delle mainline, ma il valore corretto dipende dal sito e dalle decisioni che i dati dovranno supportare.</span></span></li>
</ul>

<h2>Il punto di fondo</h2>

<p>Un crossline check risponde a una domanda più stretta di quanto sembri. Non dice se i dati sono buoni. Dice dove due misure indipendenti dello stesso fondale sono in disaccordo, e di quanto – e il valore sta nel leggerlo come una mappa di dove la confidenza è più bassa, non come un voto.</p>

<p>Un dataset che passa al 96,4% non è uniformemente affidabile al 96,4%. È altamente affidabile sulla maggior parte del blocco e meno affidabile in un'area specifica – e in questo esempio, quell'area è dove si fa l'ingegneria.</p>

<div class="callout">
  <p>CLEGAR fornisce QC indipendente e technical assurance su dataset geofisici per sviluppatori, contractor e asset owner dell'offshore. Se state redigendo la specifica di un rilievo, o state valutando un dataset che avete ricevuto, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'en': """
<p class="lede">A crossline analysis is one of the few QC products on a bathymetric survey that compares the dataset against itself. Two survey lines cross the same patch of seabed, acquired at different times, on different headings, under different tide and sound-velocity conditions. The depth they report at the crossing point should agree. How closely they agree is a direct, measurable statement about how much the dataset can be trusted.</p>

<p>In practice, this check is often reduced to a single number in the final report – a percentage of crossings within tolerance – and read the way one reads a passing grade. That reduction is where the useful information gets lost.</p>

<h2>The tolerance envelope</h2>

<p>IHO S-44 does not prescribe a crossline procedure. What it defines is the Total Vertical Uncertainty (TVU) permitted at a given depth, at the 95% confidence level:</p>

<p><strong>TVU = √( a² + (b × d)² )</strong></p>

<p>where <em>d</em> is the depth and <em>a</em> and <em>b</em> are the constants set by the survey order. For <strong>Order 1a</strong>, the order most commonly specified for offshore wind site investigation:</p>

<ul>
  <li>a = 0.50 m (depth-independent component)</li>
  <li>b = 0.013 (depth-dependent component)</li>
</ul>

<p>Which gives, across a typical Southern North Sea site:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th class="num">Depth</th><th class="num">Permitted TVU (Order 1a)</th><th class="num">Crossing threshold (√2 × TVU)</th></tr>
</thead>
<tbody>
<tr><td class="num">20 m</td><td class="num">0.56 m</td><td class="num">0.80 m</td></tr>
<tr><td class="num">30 m</td><td class="num">0.63 m</td><td class="num">0.90 m</td></tr>
<tr><td class="num">40 m</td><td class="num">0.72 m</td><td class="num">1.02 m</td></tr>
<tr><td class="num">50 m</td><td class="num">0.82 m</td><td class="num">1.16 m</td></tr>
<tr><td class="num">60 m</td><td class="num">0.93 m</td><td class="num">1.31 m</td></tr>
</tbody>
</table>
</div>

__FIG_TVU__

<p>The second column is the point that gets skipped. A crossing difference is the disagreement between <em>two</em> independent measurements, each carrying its own uncertainty. Comparing that difference against a single TVU value is the wrong test – the two uncertainties combine in quadrature, so the envelope for the difference is √2 × TVU. Specifying which of these two thresholds applies is a contractual decision, not a technical detail, and it should be written into the specification before acquisition rather than argued about after delivery.</p>

<h2>A worked example</h2>

<p>The figures below are synthetic – built to illustrate the method, not taken from client work – but the shape is one we see repeatedly.</p>

<p>A site investigation survey over a wind farm development area, water depths from 22 m to 58 m, acquired to Order 1a. The crossline analysis produces 1,240 crossing points. The summary line in the report reads:</p>

<div class="pull"><strong>96.4%</strong><span>of crossings within tolerance</span></div>

<p>By almost any project's acceptance criterion, that passes. It is a good number. The dataset gets signed off.</p>

<p>Now the same result, resolved spatially. The 45 failing crossings are not distributed randomly across the block. They fall into three groups:</p>

<div class="tablewrap">
<table>
<thead>
<tr><th>Group</th><th class="num">Crossings failing</th><th class="num">Depth range</th><th>Seabed character</th></tr>
</thead>
<tbody>
<tr><td>A</td><td class="num">6</td><td class="num">24–31 m</td><td>flat, sandy – isolated, no pattern</td></tr>
<tr><td>B</td><td class="num">8</td><td class="num">44–58 m</td><td>flat – all from one line, one day</td></tr>
<tr><td>C</td><td class="num">31</td><td class="num">26–34 m</td><td>mobile sand wave field</td></tr>
</tbody>
</table>
</div>

__FIG_MAP__

<p>Three different findings, three different consequences.</p>

<p><strong>Group A</strong> is noise. Six isolated crossings out of 1,240, no spatial or temporal pattern. This is what a healthy dataset looks like at the tails.</p>

<p><strong>Group B</strong> is a systematic error. All eight failures come from a single line acquired on a single day. That signature – clustered in time, not in space – points at the vertical reference: a tide correction applied from the wrong station, a draft change not logged after bunkering, a sound velocity profile that had aged past its useful window. It is a real defect, and it is also the easiest of the three to fix, because a systematic offset on a known line can be quantified and corrected rather than reacquired.</p>

<p><strong>Group C</strong> is the one that matters. Thirty-one failures concentrated in a mobile sand wave field, over a depth range of 26–34 m. Here the two survey lines genuinely disagree, and both may be correct: the seabed moved between the two passes. No reprocessing will reconcile them, because there is nothing to reconcile – the measurements describe two different states of a surface that changes.</p>

<p>Before attributing all of it to mobility, though, one component has to be subtracted, and it appears in exactly the same places. On a sloping surface, a horizontal offset between the two lines turns into a vertical difference even if the seabed has not moved at all: on a 15° slope, one metre of horizontal offset produces 27 cm of height difference on its own. On the flanks of a sand wave, the steepest gradients are precisely where the crossings fall. This is why several specifications exclude high-gradient areas from crossline statistics, or require the difference to be normalised against the local slope before it is compared with the threshold.</p>

<p>Separating the two components is what makes the attribution defensible. If the disagreement survives once the slope contribution has been removed, then the seabed really did move – and at that point the statement holds up even in front of a contractor with an interest in dismantling it.</p>

<h2>Why the pass rate hides the finding</h2>

<p>The 96.4% headline treats all 45 failures as equivalent. Resolved spatially, they are three separate findings requiring three separate responses: accept, correct, and – for Group C – escalate.</p>

<p>Group C matters because of where it sits, not how large it is. Thirty-one crossings is 2.5% of the dataset. But if a proposed foundation location or a cable route crosses that sand wave field, the survey has just produced quantitative evidence of seabed mobility in the exact area where burial depth and scour protection will be designed. That is not a QC failure to be dispositioned and closed. It is a geohazard finding, and it belongs in the engineering discussion, not in an appendix.</p>

<p>The pass rate cannot tell you this. It is a scalar summary of a spatial phenomenon, and the spatial structure is the entire finding.</p>

<h2>What to ask for in the specification</h2>

<p>Most of what makes a crossline check useful is decided before the vessel sails:</p>

<ul class="flist">
  <li><span class="k">01</span><span><strong>State which threshold applies</strong><span class="t"> – TVU or √2 × TVU – and at what confidence level. Do not leave it to be inferred from the standard.</span></span></li>
  <li><span class="k">02</span><span><strong>Require the crossline result as a plotted surface</strong><span class="t">, not only as a summary statistic. A difference map with the tolerance envelope applied shows structure that a percentage cannot.</span></span></li>
  <li><span class="k">03</span><span><strong>Require failures to be grouped and attributed</strong><span class="t"> – noise, systematic, or real change – rather than listed. The attribution is the analysis; the list is only the input to it.</span></span></li>
  <li><span class="k">04</span><span><strong>Define what happens next for each attribution.</strong><span class="t"> A systematic offset gets corrected. Genuine seabed change gets escalated to the engineering team. Without this defined in advance, both outcomes tend to receive the same treatment: a note in the report.</span></span></li>
  <li><span class="k">05</span><span><strong>Set the crossline density</strong><span class="t"> – a common baseline is crosslines totalling around 5% of mainline length, but the right figure depends on the site and the decisions the data will support.</span></span></li>
</ul>

<h2>The underlying point</h2>

<p>A crossline check answers a narrower question than it appears to. It does not tell you whether the data is good. It tells you where two independent measurements of the same seabed disagree, and by how much – and the value is in reading that as a map of where confidence is lowest, not as a grade.</p>

<p>A dataset that passes at 96.4% is not uniformly 96.4% reliable. It is highly reliable across most of the block and least reliable in one specific area – and in this example, that area is where the engineering happens.</p>

<div class="callout">
  <p>CLEGAR provides independent QC and technical assurance on geophysical datasets for offshore developers, contractors and asset owners. If you are specifying a survey, or reviewing one you have received, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
    {
        'id': 'introducing-clegar',
        'topic': None,
        'date': '2026-08-05',
        'slug': {'it': 'presentazione-clegar', 'en': 'introducing-clegar'},
        'title': {
            'it': 'Presentazione di CLEGAR',
            'en': 'Introducing CLEGAR',
        },
        'meta_title': {
            'it': 'Presentazione di CLEGAR | Insights',
            'en': 'Introducing CLEGAR | Insights',
        },
        'desc': {
            'it': ('CLEGAR è una società di consulenza indipendente per progetti marini e offshore. '
                   'Perché nasce, che cosa significa indipendenza in questo settore e le cinque linee di servizio.'),
            'en': ('CLEGAR is an independent consultancy for marine and offshore projects. '
                   'Why it exists, what independence means here, and the five service lines.'),
        },
        'abstract': {
            'it': ('Perché nasce CLEGAR, che cosa significa indipendenza quando si valuta un dataset '
                   'geofisico, e come si articolano le cinque linee di servizio.'),
            'en': ('Why CLEGAR exists, what independence means when assessing a geophysical dataset, '
                   'and how the five service lines fit together.'),
        },
        'body': {
            'en': """
<p class="lede">CLEGAR is an independent consultancy for marine and offshore projects. We plan geophysical surveys, verify the data they produce, and represent the client where the decisions that matter are actually made – on board, on the quayside, and across the contract table.</p>

<h2>Why CLEGAR exists</h2>

<p>Most problems on an offshore project don't start offshore. They start weeks earlier, when the requirements are written – with a tolerance nobody defined precisely, or an acceptance criterion the client and the contractor each read differently.</p>

<p>By the time the data comes back and someone has to decide whether it's good enough, the argument has no fixed reference point. It gets settled by whoever is more persuasive in the room, not by what the deliverable actually shows against what was agreed.</p>

""" + FIG_ORIGIN + """

<p>CLEGAR was set up to sit on the other side of that problem: involved early enough that the criteria are clear before acquisition starts, and independent enough that when we say a deliverable does or doesn't meet the standard it was bought against, there is no second interest behind that opinion.</p>

<h2>What independence means here</h2>

<p>We don't sell survey equipment. We don't acquire data ourselves. We hold no stake in the supply chain we're asked to assess.</p>

<p>This is a narrow, specific kind of independence – not a marketing claim, but a structural one: nothing in how CLEGAR is paid depends on which contractor, which vessel, or which technology a client ends up choosing.</p>

<h2>Five service lines</h2>

""" + FIG_LINES + """

<ul class="flist">
  <li><span class="k">01</span><span><strong>Marine Geoscience</strong><span class="t">Survey planning, technical specifications, QC against recognised standards such as IHO S-44, processing and interpretation of geophysical datasets.</span></span></li>
  <li><span class="k">02</span><span><strong>Project Management</strong><span class="t">Schedule and critical path management, interface management between contractors, cost control, and a risk register that gets updated, not filed.</span></span></li>
  <li><span class="k">03</span><span><strong>Technical Advisory &amp; Assurance</strong><span class="t">Independent technical reviews, due diligence on geophysical datasets and contractor deliverables, second-opinion verification before a client signs off.</span></span></li>
  <li><span class="k">04</span><span><strong>Owner's Engineering</strong><span class="t">Mobilisation planning and acceptance, witnessing of instrument calibrations, offshore supervision, production and downtime control on behalf of the client.</span></span></li>
  <li><span class="k">05</span><span><strong>Operational Excellence</strong><span class="t">Operational KPIs, procedures and SOPs, readiness reviews before campaigns, and turning lessons learned into something the next project actually uses.</span></span></li>
</ul>

<h2>Who we work with</h2>

<p>Offshore wind developers, marine contractors, and asset owners who need a technical partner that reduces risk and improves decision-making at each stage of a project – from the first requirements to the final acceptance.</p>

<h2>What comes next</h2>

<p>This is the first of a series of technical articles CLEGAR will publish covering real cases from marine geoscience, project management, and offshore operations – the kind of worked examples that show how a tolerance, a schedule, or a mobilisation record actually gets checked in practice, not just described in general terms.</p>

<div class="callout">
  <p>If you're planning a survey, reviewing a dataset you're not sure you should accept, or setting the requirements for an upcoming campaign, we are glad to talk it through.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
            'it': """
<p class="lede">CLEGAR è una società di consulenza indipendente per progetti marini e offshore. Pianifichiamo indagini geofisiche, verifichiamo i dati che ne escono e rappresentiamo il committente dove le decisioni che contano si prendono davvero: a bordo, in banchina e al tavolo del contratto.</p>

<h2>Perché nasce CLEGAR</h2>

<p>La maggior parte dei problemi di un progetto offshore non nasce offshore. Nasce settimane prima, quando si scrivono i requisiti: una tolleranza che nessuno ha definito con precisione, o un criterio di accettazione che il committente e il contractor leggono in due modi diversi.</p>

<p>Quando i dati tornano a terra e qualcuno deve decidere se sono sufficienti, la discussione non ha più un riferimento fisso. Si risolve in favore di chi è più persuasivo nella stanza, non in base a quello che il deliverable mostra davvero rispetto a quanto era stato pattuito.</p>

""" + FIG_ORIGIN + """

<p>CLEGAR nasce per stare dall'altra parte di quel problema: coinvolta abbastanza presto perché i criteri siano chiari prima che l'acquisizione cominci, e abbastanza indipendente perché, quando diciamo che un deliverable rispetta o non rispetta lo standard per cui è stato acquistato, dietro quel giudizio non ci sia un secondo interesse.</p>

<h2>Che cosa significa indipendenza in questo settore</h2>

<p>Non vendiamo strumentazione da survey. Non acquisiamo dati in proprio. Non abbiamo interessi nella catena di fornitura che ci viene chiesto di valutare.</p>

<p>È un tipo di indipendenza stretto e preciso: non una dichiarazione di marketing, ma una condizione strutturale. Nulla di come CLEGAR viene remunerata dipende da quale contractor, quale nave o quale tecnologia il committente sceglierà.</p>

<h2>Le cinque linee di servizio</h2>

""" + FIG_LINES + """

<ul class="flist">
  <li><span class="k">01</span><span><strong>Marine Geoscience</strong><span class="t">Pianificazione delle indagini, specifiche tecniche, QC secondo standard riconosciuti come IHO S-44, processing e interpretazione di dataset geofisici.</span></span></li>
  <li><span class="k">02</span><span><strong>Project Management</strong><span class="t">Gestione del programma e del percorso critico, gestione delle interfacce tra contractor, controllo dei costi e un registro dei rischi che viene aggiornato, non archiviato.</span></span></li>
  <li><span class="k">03</span><span><strong>Technical Advisory &amp; Assurance</strong><span class="t">Revisioni tecniche indipendenti, due diligence su dataset geofisici e deliverable del contractor, verifica in seconda opinione prima che il committente firmi l'accettazione.</span></span></li>
  <li><span class="k">04</span><span><strong>Owner's Engineering</strong><span class="t">Pianificazione e accettazione della mobilitazione, witnessing delle calibrazioni strumentali, supervisione offshore, controllo di produzione e downtime per conto del committente.</span></span></li>
  <li><span class="k">05</span><span><strong>Operational Excellence</strong><span class="t">KPI operativi, procedure e SOP, readiness review prima delle campagne, e trasformazione delle lessons learned in qualcosa che il progetto successivo usa davvero.</span></span></li>
</ul>

<h2>Con chi lavoriamo</h2>

<p>Sviluppatori eolici offshore, contractor marini e proprietari di asset che hanno bisogno di un partner tecnico capace di ridurre il rischio e migliorare le decisioni in ogni fase del progetto, dai primi requisiti all'accettazione finale.</p>

<h2>Che cosa arriva dopo</h2>

<p>Questo è il primo di una serie di articoli tecnici che CLEGAR pubblicherà su casi reali di geoscienze marine, project management e operazioni offshore: esempi lavorati che mostrano come una tolleranza, un programma o un verbale di mobilitazione vengano verificati nella pratica, e non soltanto descritti in termini generali.</p>

<div class="callout">
  <p>Se state pianificando un'indagine, valutando un dataset che non siete sicuri di dover accettare, o impostando i requisiti di una campagna in arrivo, ne parliamo volentieri.</p>
</div>

<p><a href="mailto:info@clegar.it">info@clegar.it</a></p>
""",
        },
    },
]
