# Raccolta Domande, Esercizi e Risposte — Cybersecurity (UniRoma3)

> **Fonte:** `https://cysec.inf.uniroma3.it/cysec2627/` (sezione *"Esami, esoneri e vecchi appelli"*)  
> **Appelli totali:** 32 (28 estratti con risposte basate sui PDF della cartella, 4 non accessibili dal server con HTTP 403)

## Indice degli Appelli

- [Appello del 07.09.2022](#appello-del-07092022) (`exams/sicurezza_2022-09-07.pdf`)
- [Appello del 08.07.2022](#appello-del-08072022) (`exams/sicurezza_2022-07-08.pdf`)
- [Appello del 17.02.2022](#appello-del-17022022) (`exams/sicurezza_2022-02-17.pdf`)
- [Appello del 21.09.2021](#appello-del-21092021) (`exams/sicurezza_2021-09-21.pdf`)
- [Appello del 17.07.2021](#appello-del-17072021) (`exams/sicurezza_2021-07-15.pdf`)
- [Appello del 28.01.2021](#appello-del-28012021) (`exams/sicurezza_2021-01-28.pdf`)
- [Appello del 22.09.2020](#appello-del-22092020) (`exams/sicurezza_2020-09-22.pdf`)
- [Appello del 27.01.2020](#appello-del-27012020) (`exams/sicurezza_2020-01-27.pdf`)
- [Appello del 20.09.2019](#appello-del-20092019) (`exams/sicurezza_2019-09-20.pdf`)
- [Appello del 17.07.2019](#appello-del-17072019) (`exams/sicurezza_2019-07-17.pdf`)
- [Appello del 29.01.2019](#appello-del-29012019) (`exams/sicurezza_2019-01-29.pdf`)
- [Appello del 20.09.2018](#appello-del-20092018) (`exams/sicurezza_2018-09-20.pdf`)
- [Appello del 23.07.2018](#appello-del-23072018) (`exams/sicurezza_2018-07-23.pdf`)
- [Appello del 09.02.2018](#appello-del-09022018) (`exams/sicurezza_2018-02-09.pdf`)
- [Appello del 23.06.2017](#appello-del-23062017) (`exams/sicurezza_2017-06-23_6cfu.pdf`)
- [Appello del 15.02.2017](#appello-del-15022017) (`exams/sicurezza_2017-02-15_6cfu.pdf`)
- [Appello del 18.07.2014](#appello-del-18072014) (`exams/sicurezza_2014-07-18.pdf`)
- [Appello del 18.02.2014](#appello-del-18022014) (`exams/sicurezza_2014-02-18.pdf`)
- [Appello del 27.09.2013](#appello-del-27092013) (`exams/sicurezza_2013-09-27.pdf`)
- [Appello del 20.06.2013](#appello-del-20062013) (`exams/sicurezza_2013-06-20.pdf`)
- [Appello del 19.02.2013](#appello-del-19022013) (`exams/sicurezza_2013-02-19.pdf`)
- [Appello del 18.07.2012](#appello-del-18072012) (`exams/sicurezza_2012-07-18.pdf`)
- [Appello del 07.02.2012](#appello-del-07022012) (`exams/sicurezza_2012-02-07.pdf`)
- [Appello del 07.02.2011](#appello-del-07022011) (`exams/sicurezza_2011-02-07.pdf`)
- [Appello del 15.07.2010](#appello-del-15072010) (`exams/sicurezza_2010.07.15.pdf`)
- [Appello del 08.02.2010](#appello-del-08022010) (`exams/sicurezza_2010.02.08.pdf`)
- [Appello del 05.02.2009](#appello-del-05022009) (`exams/sicurezza_2009.02.05.pdf`)
- [Appello del 02.07.2008](#appello-del-02072008) (`exams/sicurezza_2008.07.02.pdf`)
- [Appello del 31.01.2008](#appello-del-31012008) (`exams/sicurezza_2008.01.31.pdf`)
- [Appello del 20.09.2007](#appello-del-20092007) (`exams/sicurezza_2007.09.20.pdf`)
- [Appello del 19.07.2007](#appello-del-19072007) (`exams/sicurezza_2007.07.19.pdf`)
- [Appello del 20.02.2007](#appello-del-20022007) (`exams/sicurezza_2007.02.20.pdf`)

---

## Appello del 07.09.2022

*File originale: `exams/sicurezza_2022-09-07.pdf`*

### 1. Spiega brevemente in cosa consiste l’attacco cross-site scripting persistente e fai un esempio.

```text
--
|spiega
|
|esempio
--
```

> **Risposta**
>
> - Spiegazione: Il Cross-Site Scripting (XSS) persistente (detto anche Stored XSS) è una vulnerabilità di iniezione lato client che si verifica quando dati non fidati immessi da un attaccante vengono memorizzati in modo permanente dall'applicazione (ad esempio in un database relazionale, in file di log, in un forum o in una sezione commenti) e successivamente estratti e mostrati ("riflessi") nelle pagine web visualizzate dagli altri utenti senza preventiva sanificazione o codifica. A differenza della Reflected XSS, l'attaccante non ha bisogno di inviare link o messaggi alla vittima: inietta il payload JavaScript una sola volta e qualunque utente o amministratore che visiti la pagina subisce automaticamente l'esecuzione del codice nel proprio browser con i privilegi della stessa origine del sito legittimo (aggirando la Same Origin Policy dall'interno), permettendo il furto di cookie di sessione tramite `document.cookie` (se non protetti da `HttpOnly`), l'esfiltrazione di dati dal DOM o l'esecuzione di azioni per conto della vittima.
> - Esempio: In un blog che consente agli utenti di pubblicare commenti sotto un articolo senza bonificare l'input prima di salvarlo nel database o prima di stamparlo nella pagina HTML, l'attaccante pubblica un commento contenente il payload `<script>alert(1)</script>` (oppure uno script più complesso che legge `document.cookie` e lo invia a un proprio server). Il commento viene salvato permanentemente nel database; ogni utente o amministratore che aprirà successivamente la pagina dell'articolo riceverà l'HTML contenente il tag `<script>` e il suo browser eseguirà automaticamente il codice JavaScript malevolo nel contesto del blog.
>
> **Fonti:** `05_XSS_CSRF.pdf`

### 2. Discuti brevemente i principi di progettazione “isolamento” e “semplicità”. Tra loro c’è una sinergia o un antagonismo? Spiega.

```text
--
|isolamento
|
|semplicità
|
|sinergia o antagonismo? Spiega.
--
```

> **Risposta**
>
> - Isolamento (o confinamento): Consiste nel separare soggetti e oggetti in zone di sicurezza distinte (spesso in base alla criticità), limitando la comunicazione e la condivisione di risorse. Questo frena la propagazione degli incidenti (ad esempio malware), semplifica la gestione e la suddivisione delle responsabilità e riduce i single point of failure (facendo attenzione che la virtualizzazione può mascherare condivisioni fisiche reali); l'isolamento può essere applicato per proteggere un soggetto critico dagli altri, per contenere un soggetto vulnerabile a tutela degli altri, oppure in modo asimmetrico (es. amministratori vs. utenti normali).
> - Semplicità (di progetto): Consiste nel ridurre il numero di elementi, le interazioni, le linee di codice, la complessità di interfacce, protocolli e gestione («Quello che non c'è non si rompe»). Meno punti di errore comportano meno bug ed errori di configurazione e rendono la manutenzione più rapida.
> - Sinergia o antagonismo: Tra i due principi coesistono aspetti di sinergia e di potenziale tensione. Da un lato l'isolamento favorisce la semplicità gestionale perché, separando il sistema in zone con responsabilità distinte, semplifica la gestione e la comprensione delle responsabilità. Dall'altro lato, introdurre confini, meccanismi di separazione e zone multiple aumenta il numero di componenti, interfacce e configurazioni da gestire, andando in tensione con l'obiettivo della semplicità di ridurre elementi e interazioni; come tutti i principi di progetto, vanno quindi bilanciati nel compromesso imposto dai vincoli tecnologici e di budget.
>
> **Fonti:** `059_designPrinciples.pdf`

### 3. Chiavi di sessione

#### 3.1. Che significa key rollover? che vantaggi da?

> **Risposta**
>
> - Significato di key rollover: Il key rollover (rotazione delle chiavi) è la procedura periodica di sostituzione e aggiornamento della chiave simmetrica all'interno di una sessione di lunga durata o ad altissimo volume di traffico (come streaming multimediale, grandi trasferimenti dati o tunnel VPN permanenti). Tipicamente le parti negoziano all'inizio un Master Secret M (che non viene mai usato direttamente per cifrare dati) e derivano periodicamente nuove chiavi operative transitorie Ki tramite una funzione hash o KDF unidirezionale, ad esempio `Ki = h(i | M)` oppure `Ki = h(K_{i-1} | M)`.
> - Vantaggi: Contrasta il deterioramento della chiave legato all'uso prolungato (cifrare grandi quantità di messaggi con la stessa chiave facilita la crittoanalisi statistica, come attacchi known-plaintext e chosen-ciphertext) e limita il raggio d'impatto in caso di compromissione di una singola chiave Ki (compartimentazione del danno), impedendo inoltre di risalire al Master Secret M grazie alla proprietà di unidirezionalità dell'hash.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

#### 3.2. Mostra un protocollo di autenticazione e scambio di chiave di sessione dotato della proprietà di perfect forward secrecy.

```text
           A                                                 B
```

> **Risposta**
>
> Un protocollo di mutua autenticazione e scambio di chiave di sessione dotato di Perfect Forward Secrecy (PFS) è Diffie-Hellman Effimero autenticato con firma digitale (DHE), basato sui parametri pubblici concordati p (numero primo grande) e g (generatore), e sulle chiavi a lungo termine di A e B validate da certificati digitali:
> - Passo 1: A genera un segreto casuale effimero R_A, calcola X = g^{R_A} mod p e invia a B il valore X firmato con la propria chiave privata a lungo termine: A ---> B X, [X]_A.
> - Passo 2: B genera un segreto casuale effimero R_B, calcola Y = g^{R_B} mod p e invia ad A il valore Y firmato con la propria chiave privata a lungo termine: B ---> A Y, [Y]_B.
> - Passo 3: Ciascuna parte verifica la firma dell'altra usando il rispettivo certificato/chiave pubblica a lungo termine (autenticazione mutua contro attacchi Man-in-the-Middle).
> - Passo 4: A calcola la chiave di sessione K = Y^{R_A} mod p = g^{R_A R_B} mod p; B calcola K = X^{R_B} mod p = g^{R_A R_B} mod p.
> - Passo 5 (cardinale per PFS): Non appena K è calcolata (e a fine sessione K stessa), A e B cancellano e distruggono irrevocabilmente dalla memoria i segreti effimeri R_A e R_B; in tal modo, anche una futura compromissione delle chiavi private a lungo termine di A e B (usate solo per firmare X e Y) non consente di ricostruire K.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 4. Access control e autenticazione

#### 4.1. Descrivi i concetti di discretionary access control e mandatory access control.

> **Risposta**
>
> La distinzione tra Discretionary Access Control (DAC) e Mandatory Access Control (MAC) riguarda i "metadiritti", ovvero chi ha il diritto di modificare la policy di sicurezza.
> - Discretionary Access Control (DAC): Gli utenti possono modificare a propria discrezione i diritti sulle risorse (ad esempio il proprietario U1 di un file può concedere a U2 l'accesso a quel file; nella Access Matrix è caratterizzato dalla presenza del diritto `grant`). È il modello più diffuso e flessibile perché delega la gestione della sicurezza agli utenti/proprietari (es. Linux standard e Windows).
> - Mandatory Access Control (MAC): Gli utenti non possono cambiare i diritti sulle risorse: la policy è definita centralmente dall'amministratore o dallo sviluppatore, e il proprietario effettivo è l'organizzazione (può persino non esistere un'utenza admin o essa è soggetta a procedure stringenti). È considerato più sicuro ma più scomodo per gli utenti (es. per condividere un file serve l'intervento dell'amministratore), ed è molto usato in ambito militare e sui server; esempi sono SELinux, AppArmor su Linux e Mandatory Integrity Control (MIC) su Windows. I sistemi MAC spesso si combinano con DAC, autorizzando un accesso solo se entrambi i controlli danno esito positivo ("isole di discrezionalità" confinate da muri mandatori).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `070_systemSecurity.pdf`

#### 4.2. Descrivi il sistema di autenticazione PAM.

> **Risposta**
>
> PAM (Pluggable Authentication Modules) è il sistema modulare di autenticazione dei sistemi Linux/Unix che nasce per risolvere il problema di integrare molti programmi che richiedono autenticazione (es. login, passwd, su, sudo, ssh, cron, samba, apache, mysql) con molteplici meccanismi e politiche di autenticazione (file locali `/etc/passwd` e `/etc/shadow`, autenticazione centralizzata RADIUS/LDAP/Active Directory, password, token, smart card, biometria, posizione) senza che ogni software debba implementarli tutti nativamente.
> - Funzionamento e vantaggi: PAM consente di integrare una grande varietà di metodi di autenticazione (inclusa l'autenticazione multi-fattore MFA) senza modificare o ricompilare le singole applicazioni, e di abilitarli/disabilitarli dinamicamente. L'amministratore può configurare politiche personalizzate e indipendenti per ciascuna applicazione tramite semplici file di testo in `/etc/pam.d/<nome_applicazione>` senza competenze di programmazione.
> - Struttura delle regole PAM: Ogni riga di configurazione specifica il tipo di modulo (`auth` per verifica identità, `account` per validità/restrizioni dell'account, `session` per apertura/chiusura sessione, `password` per gestione cambio password), il flag di controllo (`required`, `requisite`, `sufficient`, `optional`) e la libreria condivisa `.so` del modulo con eventuali argomenti (es. `pam_unix.so`).
>
> **Fonti:** `06_Linux-Security-Base.pdf`

### 5. Considera la rete in figura. Non vi sono nat ed il routing è configurato correttamente. La policy di sicurezza, secondo cui il traffico tra le sedi è filtrato, è espressa dalla matrice di accesso mostrata. Fornisci una configurazione per i firewall di Roma e Milano per realizzare la policy preferibilmente usando la sintassi di netfilter. (VEDI IMMAGINE SUL FILE VERO)

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 6. Bitcoin.

#### 6.1. Descrivi come sono fatte le transazioni in bitcoin.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Descrivi il contenuto dei blocchi di Bitcoin.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Spiega cosa significa proof of work in Bitcoin.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 08.07.2022

*File originale: `exams/sicurezza_2022-07-08.pdf`*

### 1. Analisi dei rischi

#### 1.1. Considera la pianificazione della sicurezza, ed in particolare la fase di analisi del rischio. Che documento produce questa fase? Descrivilo. Perché l’analisi del rischio è importante? In che rapporto è questa fase con la parte di progetto di contromisure?

Output dell’analisi del rischio

Importanza

Rapporto con le contromisure
> **Risposta**
>
> - Output dell'analisi del rischio: La fase di analisi dei rischi produce una tabella dei rischi ordinata per importanza decrescente, in cui per ciascuna minaccia/evento avverso viene stimato il rischio in termini di Impatto (I, danno o perdita causata dal singolo incidente), Frequenza (f, numero di incidenti attesi nell'unità di tempo) e Trattabilità (possibilità di controllare frequenza o impatto).
> - Importanza: È fondamentale per valutare oggettivamente l'importanza delle minacce per l'organizzazione, capire quali rischi sono accettabili e quali superano la soglia di accettabilità o l'impatto massimo sostenibile (rischio di fallimento/catastrofi), e razionalizzare gli interventi e l'allocazione dei fondi ottenendo buoni risultati con spesa contenuta.
> - Rapporto con le contromisure: La tabella ordinata dei rischi costituisce l'input diretto per la progettazione delle contromisure e per la definizione del piano di rientro (roadmap), consentendo di dare precedenza ai rischi maggiori e di scegliere le contromisure valutandone efficacia (rischio residuo), costi (Total Cost of Ownership) e verificando che non introducano nuovi rischi.
>
> **Fonti:** `057_pianificazione.pdf`

#### 1.2. Considera il piano impatto-frequenza (alle volte anche detto impatto-probabilità) del singolo evento avverso legato ad un rischio. Usa tale schema per descrivere, a parole e graficamente, tutti i vari casi che si pongono circa il trattamento dei rischi.

> **Risposta**
>
> Sul piano Impatto (I) - Frequenza (f), la curva di perdita attesa costante `P = f * I` delimita la zona di accettabilità del rischio (sotto la soglia di perdita accettabile), mentre una soglia verticale indica l'impatto massimo sostenibile per singolo evento oltre il quale l'organizzazione fallisce:
> ```
> Frequenza (f)
>   ^
>   |  [MITIGARE LA FREQUENZA]     |  [EVITARE / MITIGARE]
>   |  (o evitare l'attività)      |  (rischio inaccettabile:
>   |      \                       |   alta f e alto I)
>   |       \  curva P = f * I     |
>   |        \ (soglia accettab.)  |  [CATASTROFI]
>   | [ACCETTARE] \                |  (bassa f, I > I_max:
>   | (rischio     \_______________|   mitigare l'impatto con
>   |  basso)                      |   DRP / BCP)
>   +------------------------------+-------------------------> Impatto (I)
>   I_max (impatto max sostenibile)
> ```
> I quattro casi di trattamento del rischio sono:
> - Accettare il rischio: non agire se il rischio si trova nella zona accettabile (sotto la soglia di perdita e sotto l'impatto massimo sostenibile) perché sufficientemente basso.
> - Mitigare la frequenza: applicare contromisure proattive (tecnologiche, procedurali o organizzative, es. firewall) per ridurre la probabilità/frequenza dell'evento avverso, spostando il punto verso il basso nel piano.
> - Mitigare l'impatto: applicare contromisure reattive (es. backup) oppure trasferire la perdita economica a terzi (es. polizza assicurativa) per spostare il punto verso sinistra; nel caso particolare delle catastrofi (bassissima frequenza e altissimo impatto superiore a I_max, difficili e costose da assicurare), si mitiga l'impatto tramite Disaster Recovery Plan (DRP) e Business Continuity Plan (BCP).
> - Evitare il rischio: rinunciare del tutto all'attività rischiosa (ad esempio ricorrendo all'outsourcing o cambiando business) quando il rischio non è trattabile o accettabile.
>
> **Fonti:** `057_pianificazione.pdf`

### 2. Network Intrusion Detection Systems (NIDS).

#### 2.1. Elenca i componenti architetturali principali di un NIDS descrivendo brevemente ciascuno di essi.

> **Risposta**
>
> I tre componenti architetturali principali di un NIDS sono:
> 1. Sniffer: componente incaricato di catturare i pacchetti dal canale trasmissivo (nelle reti commutate/switched richiede accorgimenti dedicati come port mirroring, multi-port mirroring o VLAN mirroring sullo switch).
> 2. Database di firme/regole o anomalie: nei sistemi Rule-Based è l'archivio di regole e pattern noti (es. firme di exploit, come in Snort); nei sistemi Anomaly-Based è il modello di comportamento "normale" della rete costruito e aggiornato tramite tecniche di Machine Learning.
> 3. Detection Engine (Motore di rilevamento): esegue il confronto efficiente dei pacchetti catturati con il database delle regole (nel caso rule-based) oppure valuta le deviazioni rispetto al profilo statistico normale (nel caso anomaly-based), generando log o alert in caso di rilevamento.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

#### 2.2. Falsi positivi e falsi negativi: descrivi brevemente cosa sono e che problemi comportano.

> **Risposta**
>
> - Falsi positivi: Sono allarmi ingiustificati sollevati dal NIDS su traffico in realtà lecito (particolarmente frequenti negli approcci anomaly-based). Comportano difficoltà di tuning e gestione degli alert e, soprattutto se il sistema opera in modalità attiva IPS (blocco automatico del traffico o riconfigurazione al volo del firewall), possono causare gravi disservizi accidentali bloccando traffico legittimo.
> - Falsi negativi: Sono attacchi reali o intrusioni che il NIDS non riesce a rilevare (ad esempio attacchi 0-day nei sistemi rule-based, oppure pacchetti persi per saturazione di banda o CPU del NIDS). Comportano il mancato rilevamento di compromissioni reali, lasciando la rete esposta senza generare alcun allarme.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

#### 2.3. Descrivi brevemente le problematiche di scalabilità di un NIDS e le tipologie di traffico più critiche.

> **Risposta**
>
> - Problematiche di scalabilità: Un NIDS ideale deve elaborare tutto il traffico di rete in transito effettuando per ogni pacchetto un lookup nel database delle firme mantenuto in RAM. Se la somma del traffico monitorato supera la capacità del link di mirroring o della CPU/RAM del NIDS, si verificano perdite di pacchetti che degradano l'accuratezza e generano pericolosi falsi negativi. Inoltre, per ispezionare attacchi a livello applicativo incapsulati in TCP, il NIDS deve operare in modalità stateful (allocando buffer di memoria per ciascuna sessione attiva); per scalare oltre una singola macchina si usano cluster di NIDS paralleli con load balancing (es. "mezza aggregazione" LAg sullo switch), rispettando il vincolo critico che entrambi i flussi di una connessione TCP bidirezionale raggiungano lo stesso nodo NIDS.
> - Tipologie di traffico più critiche: Il consumo di risorse (CPU e memoria) cresce drasticamente con elevati volumi di pacchetti, con un alto numero di flussi TCP simultanei da tracciare in memoria, con la presenza di segmenti TCP fuori sequenza (che vanno riordinati per ricostruire lo stream di byte) e con il ricorso alla frammentazione IPv4 (che richiede il riassemblaggio dei frammenti).
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

### 3. Hash crittografici.

#### 3.1. Descrivi brevemente cosa è un hash crittografico e in dettaglio la sua proprietà di non invertibilità. breve descrizione

proprietà di non invertibilità
> **Risposta**
>
> - Breve descrizione: Una funzione hash crittografica è una trasformazione unidirezionale (one-way o message digest) efficiente e lineare nella dimensione dell'input che associa a un messaggio `m` di lunghezza arbitraria una stringa `h(m)` di lunghezza fissa e apparentemente casuale. Deve soddisfare tre proprietà fondamentali di sicurezza: pre-image resistance (non invertibilità), second pre-image resistance (weak collision resistance) e strong collision resistance.
> - Proprietà di non invertibilità (Pre-image resistance / unidirezionalità): Dato un valore hash `H`, deve essere computazionalmente intrattabile (impossibile in tempi ragionevoli) trovare un messaggio `m` tale che `h(m) = H`. Questa proprietà è essenziale, ad esempio, nel password hashing nel database utenti (per impedire di risalire alla password in chiaro dall'hash) e nei CSPRNG basati su hash (per impedire di ricostruire lo stato interno dai numeri emessi).
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 3.2. Descrivi la tecnica nota come rainbow tables per attaccare la proprietà di non invertibilità.

> **Risposta**
>
> Le rainbow tables sono una tecnica di compromesso spazio-tempo (time-memory trade-off) per invertire gli hash delle password, intermedia tra il calcolo on-line/brute force (spazio O(1), tempo O(n)) e il database precalcolato completo (spazio O(n), tempo O(log n)): occupano spazio ridotto O(n/k) e richiedono tempo intermedio O(k log n).
> - Costruzione delle catene (Rainbow chains): Si introduce una funzione di riduzione deterministica `r: hashes -> passwords` che rimappa un valore hash nello spazio delle password ammissibili (non è la funzione inversa di `h`). Si costruiscono catene di lunghezza `k` alternando hash e riduzione: `p1 -> h1 = h(p1) -> p2 = r(h1) -> h2 = h(p2) ->.. -> hn = h(pk)`.
> - Memorizzazione compatta: Per ciascuna catena la tabella memorizza unicamente il punto iniziale e il punto finale, ovvero la coppia `(p1, hn)`, rappresentando implicitamente tutti i valori intermedi e risparmiando un fattore `k` di memoria.
> - Algoritmo di ricerca (Query): Dato un hash target `g1` da invertire, si cerca se `g1` compare tra gli `hn` finali; in caso positivo si rigenera la catena partendo dal corrispondente `p1` fino a trovare la password che produce `g1`. Se non è presente, si calcola `g2 = h(r(g1))` e si controlla tra gli `hn` (caso in cui la password fosse al penultimo posto), ripetendo il procedimento fino a `k` volte; con tabelle multiple si superano tassi di successo del 90% (la contromisura definitiva è il salting).
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 4. Sicurezza del codice: persistent cross site scripting (XSS). Considera una architettura a tre livelli composta dai seguenti elementi architetturali: client web, application server, database. Descrivi l’attacco presistent XSS mostrando le elaborazioni fatte da ciascun elemento architetturale e descrivendo i suoi dati di input e di output durante l’attacco. Metti in luce gli aspetti critici per la sicurezza. Cerca di spiegare alcuni dettagli tecnici che pensi siano rilevanti. Se pensi sia utile, puoi fare ulteriori ipotesi sull’architettura ma rendile esplicite nelle risposte.

> **Risposta**
>
> Ipotesi esplicita sull'architettura: applicazione web con sezione commenti (es. un blog o forum) in cui il client web (browser) comunica via HTTP con un application server (es. PHP) che legge e scrive i commenti su un database relazionale.
> - Fase 1 — Iniezione e memorizzazione del payload (Attaccante -> Application Server -> Database):
> * Client web dell'attaccante: invia una richiesta HTTP (es. POST) contenente come input un testo di commento che include codice JavaScript malevolo, ad esempio `<script>...</script>` (che accede a `document.cookie` o al DOM per esfiltrare dati).
> * Application server: riceve l'input dalla richiesta HTTP senza applicare validazione, sanificazione o HTML entity encoding e genera una query di inserimento verso il database contenente il payload grezzo.
> * Database: riceve la query e memorizza permanentemente nella tabella dei commenti la stringa contenente il codice JavaScript malevolo.
> - Fase 2 — Esecuzione del payload sulla vittima (Client Vittima -> Application Server -> Database -> Client Vittima):
> * Client web della vittima: visita normalmente la pagina del blog inviando una richiesta HTTP GET (allegando il proprio cookie di sessione se autenticato) senza alcun bisogno che l'attaccante gli abbia inviato un link malevolo.
> * Application server: interroga il database per recuperare i commenti associati alla pagina; il database restituisce in output i record, incluso il commento contenente `<script>...</script>`.
> * Application server (generazione risposta): inserisce il testo estratto dal database direttamente nella risposta HTML senza codificare i caratteri speciali (`<`, `>`, `"`, `'`, `&`) e invia la pagina HTML al client della vittima.
> * Client web della vittima (esecuzione): esegue il parsing dell'HTML ricevuto; incontrando il tag `<script>`, interpreta il dato come codice ed esegue il JavaScript malevolo nel contesto dell'origine del sito legittimo.
> - Aspetti critici per la sicurezza e dettagli tecnici: Il codice iniettato viene eseguito con tutti i privilegi della stessa origine (Protocollo, Host, Porta) del sito fidato, neutralizzando dall'interno la Same Origin Policy (SOP). Se il cookie di sessione non ha l'attributo `HttpOnly`, lo script può leggerlo via `document.cookie` (Session Hijacking); inoltre può leggere dati sensibili e token CSRF dal DOM, compiere azioni autenticate via `fetch()`/`XMLHttpRequest()` o modificare il DOM per phishing. Le difese principali sono l'HTML Entity Encoding prima dell'output (`<` -> `&lt;`, `>` -> `&gt;`, `"` -> `&quot;`, es. `htmlspecialchars()` in PHP), l'adozione di Template Engines con auto-escaping contestuale (es. Twig, Jinja2) e l'impostazione del flag `HttpOnly` sui cookie di sessione.
>
> **Fonti:** `01_HTTP_HTML_Web Security.pdf`, `05_XSS_CSRF.pdf`

### 5. Protocolli AAA.

#### 5.1. A che serve un protocollo AAA? Rispondi in astratto (gli esempi sono richiesti nel prossimo punto).

> **Risposta**
>
> Un protocollo/modello AAA (Authentication, Authorization, Accounting/Auditing) serve a regolare e controllare l'accesso degli utenti (soggetti) ai servizi e alle risorse di un sistema o di una rete, imponendo le politiche di confinamento: accerta chi è il soggetto che richiede l'accesso, decide ad ogni richiesta se l'operazione sull'oggetto è ammessa o negata in base alla policy di sicurezza, e registra/verifica le attività svolte per contabilizzazione del consumo di risorse, attribuzione delle responsabilità (accountability) e controllo di adeguatezza (auditing).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 5.2. Per ciascuna “A” fornisci una esempio di una realizzazione tecnologica o commenta un aspetto tecnologico rilevante.

- A…………….
Esempio o aspetto tecnologico.

- A…………….
Esempio o aspetto tecnologico.

- A…………….
Esempio o aspetto tecnologico.
> **Risposta**
>
> - A: Authentication (Autenticazione). Esempio / aspetto tecnologico: Accertamento dell'identità tramite username e password (verificati localmente su `/etc/passwd` e `/etc/shadow` o centralmente via RADIUS, LDAP, Active Directory, gestiti in modo modulare su Linux tramite PAM), smart card, caratteristiche biometriche o segreti crittografici; associa all'utente uno User ID (es. UID in Unix) che dovrebbe rispettare la relazione 1-a-1 con l'utente umano per evitare di invalidare le policy (più User ID per una persona) o compromettere la strict accountability (più persone su uno stesso User ID).
> - A: Authorization (Autorizzazione). Esempio / aspetto tecnologico: Controllo di accesso (access control) eseguito ad ogni richiesta rispetto alla policy per emettere una decisione allow/deny; a livello di sistema operativo è svolto dal kernel (o da un Reference Monitor) tramite permessi DAC (es. triplette rwx su inode in Unix/Linux) o MAC (es. SELinux, AppArmor), mentre a livello di rete da firewall o server AAA come RADIUS.
> - A: Accounting / Auditing (o Accountability). Esempio / aspetto tecnologico: In ambito telecomunicazioni/reti (RFC 2903, es. RADIUS) l'accounting contabilizza il consumo delle risorse; in ambito cybersecurity assume il significato di Auditing/Accountability, realizzato tramite registrazione (logging) degli eventi critici (autenticazioni riuscite/negate, richieste di accesso, esiti allow/deny, risultati) e loro analisi periodica tramite strumenti di reporting o piattaforme SIEM (es. Wazuh) per verificare la conformità e attribuire ogni riga di log a un singolo soggetto reale (strict accountability).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `06_Linux-Security-Base.pdf`, `070_systemSecurity.pdf`, `072_systemSecurityUnix.pdf`, `08_Hardening.pdf`

### 6. Blockchain e consenso.

#### 6.1. Spiega il concetto di consenso in astratto ed il suo ruolo nell’ambito di una qualsiasi blockchain.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Spiega come funziona il consenso di Bitcoin, cioè il cosiddetto proof-of-work.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Spiega l’attacco Eclipse.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 17.02.2022

*File originale: `exams/sicurezza_2022-02-17.pdf`*

### 1. Principi. Discuti brevemente i principi di progettazione “semplicità” e “defence-in-depth”. Tra loro c’è una

sinergia o un antagonismo? Spiega.
Semplicità

defence-in-depth

sinergia o antagonismo? Spiega.
> **Risposta**
>
> - Semplicità: Consiste nel ridurre il numero di elementi, le interazioni, le linee di codice, la complessità di interfacce, protocolli e gestione («Quello che non c'è non si rompe»). Meno componenti e interazioni riducono i punti di errore, i bug, gli errori di configurazione e rendono la manutenzione più rapida.
> - Defence-in-depth (Layered security): Consiste nel ripartire il budget di sicurezza su più contromisure attive contemporaneamente e con modalità operative diverse (eterogeneità di fini, non solo di vendor) invece di affidarsi a una sola difesa (es. autenticazione multi-fattore MFA, firewall in serie, distribuzione di parti di un segreto su più host, combinazione di antivirus, firewall e IDS).
> - Sinergia o antagonismo: C'è un antagonismo. Applicare la defence-in-depth implica introdurre più strati, più meccanismi eterogenei e più interazioni tra componenti di sicurezza, aumentando inevitabilmente la complessità architetturale e gestionale del sistema, in diretto contrasto con il principio di semplicità che mira invece a minimizzare il numero di elementi e interazioni.
>
> **Fonti:** `059_designPrinciples.pdf`

### 2. Perfect forward secrecy (PFS).

#### 2.1. Quando le chiavi crittografiche private (segreti a lungo termine) vengono pubblicate, un protocollo dotato di PFS cosa garantisce, che un normale protocollo senza PFS non garantisce?

> **Risposta**
>
> Un protocollo dotato di Perfect Forward Secrecy (PFS) garantisce che la compromissione o pubblicazione futura delle chiavi private (segreti a lungo termine) di uno o entrambi i partecipanti NON comprometta la riservatezza delle sessioni di comunicazione già svolte nel passato. Al contrario, in un normale protocollo senza PFS (in cui le chiavi di sessione `S` vengono trasmesse cifrate con la chiave pubblica a lungo termine, es. `{S}Server`), chi abbia registrato passivamente il traffico cifrato passato e ottenga successivamente la chiave privata a lungo termine può decifrare retroattivamente tutte le chiavi di sessione archiviate e quindi l'intero contenuto storico delle comunicazioni.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 2.2. Mostra il protocollo Diffie-Hellman e spiega perché è dotato della proprietà PFS.

```text
                A                                                                     B
```

Perche è dotato di PFS?
> **Risposta**
>
> - Protocollo Diffie-Hellman (parametri pubblici concordati: numero primo grande `p` e generatore `g`):
> * A estrae un segreto casuale effimero `R_A` e calcola `X = g^{R_A} mod p`; invia `X` a B (`A ---> B X`) (nella versione autenticata DHE invia `X, [X]_A`).
> * B estrae un segreto casuale effimero `R_B` e calcola `Y = g^{R_B} mod p`; invia `Y` ad A (`B ---> A Y`) (nella versione autenticata DHE invia `Y, [Y]_B`).
> * A calcola la chiave condivisa `K = Y^{R_A} mod p = g^{R_A R_B} mod p`; B calcola `K = X^{R_B} mod p = g^{R_A R_B} mod p`.
> * Al termine dello scambio (e della sessione) entrambi cancellano dalla memoria i segreti effimeri `R_A` e `R_B` (e `K`).
> - Perché è dotato di PFS: Perché la chiave di sessione `K` viene negoziata usando parametri casuali effimeri (`R_A` e `R_B`) generati ad hoc per la singola sessione e immediatamente distrutti dalla memoria, anziché essere cifrata con le chiavi a lungo termine (che in DHE servono unicamente a firmare `X` e `Y` per l'autenticazione). Un osservatore che abbia registrato `p`, `g`, `X` e `Y` (e ottenga in seguito i segreti a lungo termine) non può ricavare `K` senza risolvere il problema del logaritmo discreto, che è computazionalmente intrattabile.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 2.3. Supponi che un hacker C abbia ottenuto i segreti a lungo termine di A e B e C abbia accesso in sola lettura al canale di comunicazione tra A e B. A e B usano un protocollo dotato di PFS. Può C ottenere il contenuto di una comunicazione tra A e B? Perché?

Si o no?

Perché?
> **Risposta**
>
> - Sì o no: No.
> - Perché: Avendo accesso in sola lettura al canale, C può fare solo sniffing passivo e NON può condurre un attacco attivo Man-in-the-Middle in tempo reale. In un protocollo con PFS (come DHE autenticato), i segreti a lungo termine di A e B servono esclusivamente per firmare/autenticare lo scambio delle componenti effimere e non per cifrare la chiave di sessione; senza poter sostituire attivamente le chiavi effimere sul canale, C osserva solo i valori pubblici scambiati (`X` e `Y`) e si trova di fronte al problema computazionalmente intrattabile del logaritmo discreto (mentre i segreti effimeri restano privati e vengono distrutti da A e B).
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 3. Sicurezza del codice. Considera il seguente codice che legge da standard input una stringa e chiama il comando “report” passandogli come argomento sulla riga di comando la stringa letta.

```text
      int main(int argc, char** argv) {
             short len; /* intero di 2 bytes con segno */
             char buffer[1000];
             char cmd[1007];
             read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
             if ( len >= 999 ) {
                   . . . /* gestione errore */
             }
             read(stdin, buffer, len);
             buffer[len]=’\0’;    /*termina con zero*/
             strcpy(cmd, “report “);/* “report <arg>” è un comando fidato che genera output
                                         nel file <arg>*/
             strcat(cmd, buffer); /* copia buffer in coda alla stringa contenuta in cmd */
             system(cmd);
  }
```

#### 3.1. Elenca le vulnerabilità che pensi siano presenti in questo codice con una breve descrizione del problema.

> **Risposta**
>
> 1. Signedness mismatch (intero con segno) -> Stack-based Buffer Overflow: La variabile `len` è dichiarata come `short` (intero di 2 byte con segno). Se l'attaccante fornisce un valore negativo (es. `-1`), il controllo `if (len >= 999)` risulta falso e viene superato; tuttavia `read(stdin, buffer, len)` assume lunghezze senza segno (`unsigned`) e interpreta il valore negativo come un intero enorme (es. 65535 o superiore), leggendo dati ben oltre la capienza di `buffer[1000]` sullo stack e sovrascrivendo lo stack frame e il Return Pointer (stack smashing). Inoltre `buffer[len] = '\0'` con `len` negativo scrive fuori dai limiti prima di `buffer`, e un `buffer` più lungo di 999 byte farebbe sforare anche `cmd[1007]` nella `strcat`.
> 2. Command Injection: La stringa non fidata `buffer` letta da standard input viene concatenata direttamente al comando `"report "` in `cmd` e passata a `system(cmd)`, che invoca una shell del sistema operativo. Un attaccante può inserire metacaratteri e operatori di shell (come `;`, `|`, `&&`, `||`, `\n`, `$(...)` o `` `...` ``) per terminare o concatenare comandi arbitrari eseguiti con i privilegi del processo.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`

#### 3.2. Suggerisci delle modifiche al codice per risolvere ciascuna vulnerabilità.

> **Risposta**
>
> 1. Contromisura per Signedness mismatch / Buffer Overflow: Dichiarare la variabile di lunghezza come tipo senza segno, ovvero `unsigned short len;` (o `unsigned int`), mantenendo il controllo `if (len >= 999)` (e assicurandosi che il ramo di errore termini il programma) così che `len` sia sempre nell'intervallo `[0, 998]` e stia comodamente sia in `buffer[1000]` sia in `cmd[1007]` (`7 + 998 + 1 = 1006 <= 1007`).
> 2. Contromisura per Command Injection: Eliminare l'invocazione della shell tramite `system(cmd)` (ad esempio usando librerie native o invocando direttamente l'eseguibile senza shell) oppure validare rigorosamente `buffer` con una whitelist di caratteri ammessi (consentendo solo caratteri validi per il nome del file `<arg>` e rifiutando tutti i metacaratteri di shell e sequenze di attraversamento percorso `../`), affiancando se necessario l'escaping degli argomenti e l'esecuzione con privilegi minimi / sandbox.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`

### 4. Logging. Rispondi alle seguenti domande sul logging e sul protocollo syslog.

#### 4.1. In un sistema che può essere obiettivo di hacking, perché è importante la sicurezza dei log?

> **Risposta**
>
> Il logging è essenziale per sicurezza, diagnosi, auditing e accountability (ricondurre gli eventi ai soggetti responsabili). In un sistema soggetto ad attacchi, proteggere i log da manomissioni è cruciale perché un attaccante che compromette la macchina cerca spesso di modificarli o cancellarli per nascondere le proprie tracce e rimanere invisibile; inoltre una gestione accurata dei log permette di rilevare tentativi di intrusione e di attivare tempestivamente contromisure reattive.
>
> **Fonti:** `08_Hardening.pdf`, `06_Linux-Security-Base.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

#### 4.2. Elenca tre azioni, con una brevissima descrizione, per proteggere l’integrità dei log e per rendere più semplice il loro utilizzo/sfruttamento ai fini dell’auditing.

> **Risposta**
>
> 1. Consolidamento su un log server dedicato e hardening del log server: inviare e centralizzare i log su un server dedicato protetto in scrittura e opportunamente sottoposto a hardening, così che la compromissione di una macchina locale non consenta all'attaccante di alterare i log remoti.
> 2. Monitoraggio della dimensione, compressione e rotazione dei log (es. `logrotate`): archiviare e comprimere periodicamente i file di log per evitare la saturazione dello spazio su disco e mantenere i file gestibili.
> 3. Configurazione accurata degli eventi e log auditing automatizzato (strumenti di reporting o SIEM): configurare il logging per registrare tutti gli eventi "interessanti" e utilizzare strumenti automatici di reporting periodico (es. logwatch, swatch) o un SIEM (es. Wazuh) che raccolga, correli e analizzi grandi volumi di log notificando tempestivamente gli eventi critici all'amministratore.
>
> **Fonti:** `08_Hardening.pdf`, `06_Linux-Security-Base.pdf`

#### 4.3. Che ruolo ha il protocollo di rete syslog nella gestione dei log in una organizzazione?

> **Risposta**
>
> Syslog è lo strumento/protocollo storicamente impiegato nei sistemi Unix/Linux per la gestione del logging di sistema, che permette di raccogliere e consolidare i log prodotti dai vari host e servizi di un'organizzazione verso un log server dedicato (o una piattaforma SIEM), supportando così la protezione dell'integrità dei log contro manomissioni locali e facilitandone la conservazione centralizzata e il log auditing periodico.
>
> **Fonti:** `06_Linux-Security-Base.pdf`, `072_systemSecurityUnix.pdf`, `08_Hardening.pdf`

### 5. Smart contracts in Ethereum Considera il seguente smart contract scritto in solidity eseguito da una blockchain di 25 nodi.

```text
              contract Prova {
                   uint256 valore;
                   function memorizza(uint256 num) public {
                         if ( num < 10 ) { valore = num; }
                   }
              }
```

Considera la variabile di stato valore. Dove è memorizzata? Cosa puoi dire della confidenzialità del suo
contenuto? Cosa puoi dire sull’integrità del suo contenuto?
Dove è memorizzata?

Confidenzialità?

Integrità?
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 6. Networking. Considera la rete in figura con le configurazioni dei firewall date sotto. Non vi sono nat ed il routing è configurato correttamente.

```text
                                        10.11.1.0/24                                   10.11.2.0/24
                                                               firewall
                                  Milano1              eth1                  eth2              Milano2

                                                                      eth0

                                     10.22.1.0/24                                         10.22.2.0/24
                                                        firewall      eth0
                                     Roma1                                                   Roma2
                                                       eth1               eth2
```

Roma
```text
:FORWARD DROP
-A FORWARD –i eth1 –m state --state NEW –j ACCEPT
-A FORWARD –i eth2 –m state --state NEW –j ACCEPT
-A FORWARD –m state --state ESTABLISHED –j ACCEPT
```

Milano
```text
:FORWARD DROP
-A FORWARD –i eth0 –s 10.22.2.0/24 –m state --state NEW –j ACCEPT
-A FORWARD –o eth0 –m state --state NEW –j ACCEPT
-A FORWARD –m state --state ESTABLISHED –j ACCEPT
```

#### 6.1. Esprimi la policy realizzata dal sistema dei due firewall, con le configurazioni mostrate, compilando la matrice di accesso corrispondente (supponi un comportamento non malevolo degli utenti). Inserisci Q se passa il primo pacchetto (Query), R se passano solo i pacchetti successivi al primo (Response).

```text
                             A              Roma1             Roma2            Milano1 Milano2
                             Da
                             Roma1          -----

                             Roma2                            -----
                             Milano1                                           -----
                             Milano 2                                                          -----
```

> **Risposta**
>
> Analizzando le regole stateful di Netfilter (`:FORWARD DROP` di default, `NEW` per iniziare connessioni, `ESTABLISHED` per le risposte) sui due firewall:
> - Roma1 -> Roma2: Roma accetta `-i eth1 NEW` => Q. Roma2 -> Roma1: Roma accetta `-i eth2 NEW` => Q (entrambi possono iniziare connessioni tra loro).
> - Roma1 -> Milano1 / Milano2: Roma accetta `-i eth1 NEW` e inoltra su `eth0`, ma Milano accetta su `-i eth0` solo `-s 10.22.2.0/24` (Roma2), quindi scarta `10.22.1.0/24` (Roma1). Viceversa, da Milano1/Milano2 verso Roma1, Milano accetta `-o eth0 NEW`, ma Roma non ha alcuna regola `-i eth0 NEW` e scarta. Quindi nessuna comunicazione tra Roma1 e Milano1/Milano2.
> - Roma2 -> Milano1 / Milano2: Roma accetta `-i eth2 NEW` e inoltra su `eth0`; Milano riceve su `eth0` da `10.22.2.0/24` e accetta con `-i eth0 -s 10.22.2.0/24 NEW` => Q. Le risposte da Milano1 e Milano2 verso Roma2 passano entrambi i firewall grazie a `--state ESTABLISHED` => R.
> - Milano1 <-> Milano2: Milano accetta `NEW` solo da `-i eth0` o verso `-o eth0`, quindi blocca il traffico `NEW` tra `eth1` e `eth2` (nessuna comunicazione).
>
> Matrice di accesso risultante:
> ```
> Da \ A    | Roma1 | Roma2 | Milano1 | Milano2
> ----------|-------|-------|---------|--------
> Roma1     | ----- |   Q   |         |
> Roma2     |   Q   | ----- |    Q    |    Q
> Milano1   |       |   R   |  -----  |
> Milano2   |       |   R   |         |  -----
> ```
>
> **Fonti:** `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 6.2. Supponi che nella rete vi siano utenti malevoli. Date la configurazione di sopra, vedi un modo per aggirare almeno una parte della policy? Descrivi la vulnerabilità e suggerisci una possibile soluzione.

vulnerabilità

soluzione
> **Risposta**
>
> - Vulnerabilità: Sul firewall di Roma, la regola `-A FORWARD -i eth1 -m state --state NEW -j ACCEPT` non verifica l'indirizzo IP sorgente (`-s`) dei pacchetti provenienti da Roma1 (`eth1`). Un utente malevolo in Roma1 può quindi effettuare IP address spoofing impostando un indirizzo IP sorgente appartenente alla sottorete di Roma2 (`10.22.2.0/24`): il pacchetto viene accettato da Roma (poiché entra da `eth1`) e successivamente accettato anche da Milano (poiché entra da `eth0` con `-s 10.22.2.0/24`), aggirando la policy che vieta a Roma1 di iniziare comunicazioni verso Milano1 e Milano2 (anche se le risposte tornerebbero a Roma2, pacchetti unidirezionali/UDP/DoS raggiungono Milano).
> - Soluzione: Aggiungere il controllo sull'indirizzo IP sorgente (anti-spoofing) nelle regole del firewall di Roma in base all'interfaccia di ingresso, cioè `-A FORWARD -i eth1 -s 10.22.1.0/24 -m state --state NEW -j ACCEPT` (o addirittura limitarla a `-o eth2` dato che Roma1 deve raggiungere solo Roma2) e `-A FORWARD -i eth2 -s 10.22.2.0/24 -m state --state NEW -j ACCEPT` (e analogamente filtrare `-s` sulle interfacce di ingresso di Milano).
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

---

## Appello del 21.09.2021

*File originale: `exams/sicurezza_2021-09-21.pdf`*

### 1. Networking. Considera la rete in figura con le configurazioni dei firewall date sotto. Non vi sono nat ed il routing è configurato correttamente.

```text
                                                   10.11.1.0/24                                   10.11.2.0/24
                                                                          firewall
                                            Milano1               eth1                  eth2              Milano2

                                                                                 eth0

                                                10.22.1.0/24                                         10.22.2.0/24
                                                                   firewall      eth0
                                               Roma1                                                    Roma2
                                                                  eth1               eth2
```

Roma
```text
:FORWARD DROP
-A FORWARD –o eth0 –m state --state NEW –j ACCEPT
-A FORWARD –i eth0 –s 10.11.1.0/24 –m state --state NEW –j ACCEPT
-A FORWARD –m state --state ESTABLISHED –j ACCEPT
```

Milano
```text
:FORWARD DROP
-A FORWARD –o eth0 –m state --state NEW –j ACCEPT
-A FORWARD –i eth0 -o eth2 –m state --state NEW –j ACCEPT
-A FORWARD –m state --state ESTABLISHED –j ACCEPT
```

#### 1.1. Esprimi la policy realizzata dal sistema dei due firewall, con le configurazioni mostrate, compilando la matrice di accesso corrispondente (supponi un comportamento non malevolo degli utenti). Inserisci Q se passa il primo pacchetto (Query), R se passano solo i pacchetti successivi al primo (Response).

```text
                                     A                Roma1              Roma2            Milano1 Milano2
                                     Da
                                     Roma1            -----

                                     Roma2                               -----
                                     Milano1                                              -----
                                     Milano 2                                                             -----
```

> **Risposta**
>
> Analizzando le regole stateful di Netfilter (`:FORWARD DROP` di default, `NEW` per iniziare connessioni, `ESTABLISHED` per le risposte) sui due firewall:
> - Roma1 <-> Roma2 e Milano1 <-> Milano2: su entrambi i firewall nessuna regola `NEW` autorizza il traffico interno tra `eth1` ed `eth2` (sono presenti solo `-o eth0` e `-i eth0`), quindi non passa nulla.
> - Roma1 -> Milano2 e Roma2 -> Milano2: Roma accetta `-o eth0 NEW`; Milano riceve su `eth0` con uscita su `eth2` (Milano2) e accetta con `-i eth0 -o eth2 NEW` => Q. Le risposte da Milano2 verso Roma1 e Roma2 passano tramite `ESTABLISHED` => R.
> - Milano1 -> Roma1 e Milano1 -> Roma2: Milano accetta `-o eth0 NEW`; Roma riceve su `eth0` con `-s 10.11.1.0/24` (Milano1) e accetta con `-i eth0 -s 10.11.1.0/24 NEW` => Q. Le risposte da Roma1 e Roma2 verso Milano1 passano tramite `ESTABLISHED` => R.
> - Roma1/Roma2 -> Milano1: bloccate in fase `NEW` da Milano (che accetta `-i eth0` solo verso `-o eth2`), quindi passano solo le risposte R alle query avviate da Milano1.
> - Milano2 -> Roma1/Roma2: bloccate in fase `NEW` da Roma (che accetta `-i eth0` solo da `-s 10.11.1.0/24`), quindi passano solo le risposte R alle query avviate da Roma1 e Roma2.
>
> Matrice di accesso risultante:
> ```
> Da \ A    | Roma1 | Roma2 | Milano1 | Milano2
> ----------|-------|-------|---------|--------
> Roma1     | ----- |       |    R    |    Q
> Roma2     |       | ----- |    R    |    Q
> Milano1   |   Q   |   Q   |  -----  |
> Milano2   |   R   |   R   |         |  -----
> ```
>
> **Fonti:** `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 1.2. Supponi che nella rete vi siano utenti malevoli. Date la configurazione di sopra, vedi un modo per aggirare almeno una parte della policy? Descrivi la vulnerabilità e fornisci una soluzione.

vulnerabilità

soluzione
> **Risposta**
>
> - Vulnerabilità: Sul firewall di Milano, la regola `-A FORWARD -o eth0 -m state --state NEW -j ACCEPT` non verifica l'interfaccia di ingresso né l'indirizzo IP sorgente (`-s`). Un utente malevolo nella rete Milano2 (`10.11.2.0/24`, su `eth2`) può quindi eseguire IP address spoofing usando un indirizzo sorgente della rete Milano1 (`10.11.1.0/24`): il pacchetto esce dal firewall di Milano (`-o eth0`) e viene accettato dal firewall di Roma (che controlla `-i eth0 -s 10.11.1.0/24`), aggirando la policy che vieta a Milano2 di iniziare connessioni verso Roma1 e Roma2.
> - Soluzione: Sostituire su Milano la regola generica `-A FORWARD -o eth0 -m state --state NEW -j ACCEPT` con una regola anti-spoofing che verifichi interfaccia di ingresso e sorgente legittima: `-A FORWARD -i eth1 -s 10.11.1.0/24 -o eth0 -m state --state NEW -j ACCEPT` (poiché solo Milano1 è autorizzata a iniziare connessioni verso Roma), e analogamente aggiungere il controllo su `-i` e `-s` anche sul firewall di Roma.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

### 2. Gli attacchi al login possono essere classificati in on-line (in cui il prompt di login è accessibile via rete) e off- line (in cui il database utenti/password è disponibile in locale all’attaccante con gli hash delle password). Compila la seguente tabella.

```text
                            On-line                                    Off-line
```

Che contromisure
suggerisci per i due
tipi di attacchi?

Quali sono secondo
te le criticità o
difficoltà principali
per l’attaccante?

Quali sono secondo
te le criticità o
difficoltà principali
per chi deve
mitigare il rischio
di un tale tipo di
attacchi?
> **Risposta**
>
> - Contromisure suggerite:
> * On-line: logging dei tentativi di login, introduzione di ritardi dopo ogni tentativo fallito, ritardo a crescita esponenziale, blocco (lock) temporaneo o permanente dell'account dopo un numero massimo di tentativi falliti, scelta di password robuste (proactive password selection) e rimozione di account/password di default.
> * Off-line: controllo di accesso stretto sul database degli utenti (es. separazione in `/etc/shadow` leggibile solo da root e protezione dei processi privilegiati che vi accedono come `passwd`), defence in depth tramite hashing crittografico robusto con salting (per neutralizzare le rainbow tables e impedire brute force simultanei su più account) e scelta di password robuste/non prevedibili contro brute force e dizionari.
> - Criticità o difficoltà principali per l'attaccante:
> * On-line: gli attacchi sono molto lenti (poche password al secondo, al più migliaia), facilmente rilevabili dai log e facilmente bloccabili dai meccanismi di ritardo o lock dell'account.
> * Off-line: l'attaccante deve prima riuscire a ottenere una copia del database degli hash delle password (es. violando i permessi o sfruttando vulnerabilità nei processi privilegiati che vi accedono); inoltre, in presenza di salting e password robuste, non può usare rainbow tables precalcolate (dovrebbe ricalcolarle per ogni singolo salt) e la complessità del brute force cresce enormemente richiedendo risorse di calcolo/budget elevati.
> - Criticità o difficoltà principali per chi deve mitigare il rischio:
> * On-line: bilanciare sicurezza e usabilità (ad esempio politiche di password troppo rigide spingono gli utenti a scriverle su post-it, mentre il blocco permanente degli account può causare disagi o blocchi agli utenti legittimi).
> * Off-line: una volta che il database degli utenti è stato sottratto, l'attacco è velocissimo (miliardi di password/sec con GPU/cloud), completamente parallelizzabile e molto difficile da contrastare; inoltre gli utenti scelgono spesso password deboli/prevedibili ("easy-to-guess passwords") e proteggere tutti i processi privilegiati che accedono al DB (es. da buffer overflow) è complesso.
>
> **Fonti:** `070_systemSecurity.pdf`, `090_cryptographicMethods.pdf`, `06_Linux-Security-Base.pdf`, `059_designPrinciples.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 3. Birthday attack. Descrivi il birthday attack per gli hash crittografici. In particolare, descrivi obiettivo dell’attacco, principio statistico su cui è basato e impatto sulle tecniche di firma digitale. Obiettivo.

Principio statistico su cui si basa.

Impatto sulla firma digitale.
> **Risposta**
>
> - Obiettivo: Individuare una collisione in una funzione hash crittografica, ovvero trovare due messaggi distinti `m1= m2` tali che producano lo stesso valore hash `h(m1) = h(m2)`, violando la proprietà di strong collision resistance.
> - Principio statistico su cui si basa: Si basa sul paradosso del compleanno, secondo cui in un insieme di elementi scelti casualmente da uno spazio di cardinalità `N`, la probabilità che almeno due elementi coincidano cresce molto più rapidamente dell'intuizione (ad esempio, su 365 giorni bastano 23 persone per superare il 50% di probabilità di avere due compleanni uguali). Formalmente, esaminando circa `1.2 * sqrt(N)` messaggi si ottiene circa il 50% di probabilità di trovare una collisione: per un hash a `b` bit (`N = 2^b`), la complessità dell'attacco scende da `2^b` a sole `2^(b/2)` operazioni (es. `2^64` per MD5 a 128 bit).
> - Impatto sulla firma digitale: Poiché la firma digitale moderna cifra con la chiave privata solo l'hash del documento `[h(m)]`, un attaccante può preparare due famiglie di documenti con significato opposto (es. una lettera innocua `m1` e una fraudolenta `m2`) generando circa `1.2 * sqrt(N)` varianti sintattiche impercettibili (spazi, sinonimi) per ciascuna; con probabilità elevata (~0.25-0.3) esisterà una coppia `(m1, m2)` con `h(m1) = h(m2)`. L'attaccante fa firmare alla vittima il documento lecito `m1`, ma la firma digitale `[h(m1)]` ottenuta risulterà matematicamente valida anche per il documento fraudolento `m2`.
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 4. Sicurezza del codice (XSS e CSRF). Rispondi alle seguenti domande sulla sicurezza delle WEB applications.

#### 4.1. Descrivi un attacco XSS (cross-site scripting) facendo un esempio con degli stralci di codice e spiegando cosa avviene, lato client e lato server passo passo.

> **Risposta**
>
> Il Cross-Site Scripting (XSS) è una vulnerabilità di iniezione lato client che consente a un attaccante di far eseguire codice JavaScript arbitrario nel browser della vittima, nel contesto di una pagina web legittima (aggirando la Same Origin Policy).
> - Esempio (Reflected XSS) con stralcio di codice PHP vulnerabile lato server (`hello.php`): `<?php echo 'hello ' $_GET['name'];>`.
> - Svolgimento passo passo lato client e lato server:
> 1. L'attaccante costruisce un URL malevolo inserendo un payload JavaScript nel parametro GET: `http://foo.bar/hello.php?name=<script>alert(1)</script>` (o uno script che legge `document.cookie` per rubare la sessione) e induce la vittima a cliccarlo (es. via phishing).
> 2. Lato client (browser della vittima): invia la richiesta HTTP GET al server `foo.bar` con il parametro malevolo.
> 3. Lato server: lo script PHP legge `$_GET['name']` e lo concatena direttamente nell'output HTML senza sanificazione né HTML encoding, restituendo nella risposta HTTP il testo `hello <script>alert(1)</script>`.
> 4. Lato client (esecuzione): il browser della vittima riceve la risposta HTML, esegue il parsing del documento e, incontrando il tag `<script>`, esegue il codice JavaScript iniettato con tutti i privilegi dell'origine `foo.bar` (potendo leggere `document.cookie` se non `HttpOnly`, esfiltrare il DOM o eseguire azioni autenticate).
>
> **Fonti:** `05_XSS_CSRF.pdf`, `01_HTTP_HTML_Web Security.pdf`

#### 4.2. Che tecnica potrebbe usare il browser per accorgersi di un XSS durate l’esecuzione?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 4.3. Descrivi un attacco CSRF (cross-site request forgery) facendo un esempio e spiegando cosa avviene lato client e lato server, in quali condizioni l’attacco funziona e il ruolo della sessione.

> **Risposta**
>
> La Cross-Site Request Forgery (CSRF) è un attacco lato client che induce il browser di un utente autenticato a eseguire un'azione o transazione non intenzionale su un'applicazione web fidata.
> - Esempio: Un portale bancario consente bonifici tramite l'endpoint `http://bank.site/transact?to=user2&money=1000`. L'attaccante predispone una propria pagina web contenente un tag immagine nascosto `<img src="http://bank.site/transact?to=attacker&money=1000" />` (oppure un form HTML nascosto con invio automatico via JavaScript in POST) e induce la vittima a visitarla.
> - Cosa avviene lato client e lato server:
> * Lato client (browser della vittima): caricando la pagina malevola, il browser genera automaticamente la richiesta HTTP verso `bank.site` e vi allega in modo automatico tutti i cookie di sessione validi associati al dominio `bank.site`.
> * Lato server (`bank.site`): riceve la richiesta munita dei cookie di sessione validi dell'utente; a causa della natura stateless di HTTP, il server non distingue se la richiesta sia stata originata intenzionalmente dall'utente sulla propria interfaccia o da un sito terzo, quindi la considera legittima ed esegue il bonifico verso l'attaccante.
> - Condizioni di funzionamento e ruolo della sessione: L'attacco funziona a condizione che la vittima abbia una sessione attiva/autenticata sull'applicazione target gestita tramite cookie inviati automaticamente dal browser (senza protezione `SameSite=Strict`/`Lax` adeguata o token Anti-CSRF) e che l'attaccante conosca la struttura/parametri della richiesta transazionale; il ruolo della sessione è centrale perché è proprio l'invio automatico del cookie di sessione valido da parte del browser ad autenticare la richiesta falsificata presso il server.
>
> **Fonti:** `05_XSS_CSRF.pdf`

#### 4.4. Descrivi le tipiche contromisure per contrastare gli attacchi CSRF.

> **Risposta**
>
> Il principio di risoluzione è rendere stateful le richieste transazionali; le due contromisure principali sono:
> 1. Token Anti-CSRF (CSRF Tokens): Il backend genera un valore crittografico pseudocasuale, unico e imprevedibile associato alla sessione utente lato server e lo inserisce nei form o azioni protette (es. `<input type="hidden" name="csrf_token" value="..."/>`). Quando riceve la richiesta, il server confronta il token ricevuto con quello salvato in sessione e la accetta solo se coincidono. Funziona grazie alla Same Origin Policy (SOP), che impedisce agli script di siti terzi di leggere il DOM o i cookie del dominio target per estrarre il token segreto.
> 2. Attributo `SameSite` sui cookie HTTP: Disciplina l'invio dei cookie nelle richieste cross-site con tre possibili valori: `SameSite=Strict` (cookie inviato solo per richieste originate dallo stesso identico sito), `SameSite=Lax` (cookie inviato per richieste First Party e navigazioni top-level avviate dall'utente come clic su link `<a>`, ma bloccato in richieste cross-site passive o asincrone come `<img>`, `fetch()`, iframe o form POST di terze parti; è il default nei browser moderni) e `SameSite=None` (inviato sempre, ma richiede obbligatoriamente `Secure`/HTTPS).
>
> **Fonti:** `05_XSS_CSRF.pdf`

### 5. Auditing. Rispondi alle seguenti domande circa vari aspetti dell’auditing in ambito cybersecurity.

#### 5.1. Descrivi in sintesi l’idea di auditing in ambito cybersecurity.

> **Risposta**
>
> L'auditing in ambito cybersecurity è un controllo o verifica di "adeguatezza", tipicamente manuale o semi-automatizzato (poiché richiede la flessibilità umana), volto a verificare accessi, log, sicurezza di sistema e di rete, procedure o competenze del personale. Include attività periodiche e continue come il log auditing (per rilevare tentativi di intrusione e anomalie), il vulnerability assessment e il penetration test.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `08_Hardening.pdf`, `070_systemSecurity.pdf`

#### 5.2. Descrivi in sintesi che cosa è un Sistema di gestione della sicurezza (SGSI).

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.3. Descrivi in sintesi che rapporto c’è tra le attività di auditing e il SGSI.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.4. Descrivi in sintesi che cosa è un SIEM.

> **Risposta**
>
> Un SIEM (Security Information and Event Manager, ad esempio Wazuh) è un prodotto integrato moderno che incorpora e centralizza il log auditing e il monitoraggio della sicurezza, raccogliendo in modo scalabile i log da moltissime fonti eterogenee e offrendo un motore di correlazione degli eventi, regole puntuali o statistiche per sollevare allarmi, strumenti di analisi (business intelligence), programmabilità e gestione degli incidenti (in alternativa ai costi di acquisizione e gestione interna, può essere affidato in outsourcing a un MSSP).
>
> **Fonti:** `08_Hardening.pdf`

#### 5.5. Descrivi in sintesi che supporto fornisce il SIEM nell’ambito dell’auditing.

> **Risposta**
>
> Nell'ambito dell'auditing, il SIEM rende praticabile l'analisi di enormi volumi di log che sarebbe impossibile svolgere manualmente ("a occhio"): raccoglie in modo scalabile i log da molteplici sorgenti (web server, firewall, sistemi, ecc.), applica un motore di correlazione degli eventi e regole puntuali o statistiche per rilevare anomalie o intrusioni e sollevare allarmi tempestivi all'amministratore, fornendo inoltre strumenti di analisi (business intelligence), programmabilità e gestione degli incidenti.
>
> **Fonti:** `08_Hardening.pdf`

### 6. Bitcoin, transazioni, UTXO.

#### 6.1. Descrivi la struttura di una transazione, cosa sono gli UTXO e da dove vengono i fee per i miners legati a quella transazione. Un disegno può aiutare a descrivere la situazione.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Descrivi da dove vengono i fee per i miners legati ad una transazione

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Quando una transazione spende dei bitcoin cosa fornisce per provare che chi ha creato la transazione è il proprietario dei bitcoin? Spiega.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 17.07.2021

*File originale: `exams/sicurezza_2021-07-15.pdf`*

### 1. Principi. Discuti brevemente i principi di progettazione “isolamento” e “defence-in-depth”. Tra loro c’è una

sinergia o un antagonismo? Spiega.
Isolamento

defence-in-depth

sinergia o antagonismo? Spiega.
> **Risposta**
>
> - Isolamento (o confinamento): Consiste nel separare soggetti e oggetti in zone di sicurezza distinte (spesso per criticità), limitando comunicazione e condivisione di risorse; frena la propagazione degli incidenti (es. malware), semplifica gestione e responsabilità e riduce i single point of failure (attenzione alla virtualizzazione che può mascherare condivisioni fisiche), potendo essere applicato per proteggere, per contenere o in modo asimmetrico.
> - Defence-in-depth (Layered security): Consiste nel ripartire il budget su più contromisure attive contemporaneamente e con modalità operative diverse (eterogeneità di fini, non solo di vendor) anziché affidarsi a una sola difesa (es. MFA, firewall in serie, distribuzione di un segreto su più host, combinazione di antivirus/firewall/IDS).
> - Sinergia o antagonismo: C'è una sinergia. L'isolamento supporta direttamente la defence-in-depth: separare il sistema in zone di sicurezza distinte permette di frapporre più barriere e strati difensivi indipendenti, così che la compromissione di una contromisura o di una zona resti confinata e non comprometta l'intero sistema.
>
> **Fonti:** `059_designPrinciples.pdf`

### 2. Piano di sicurezza. Elenca 6 sezioni tipiche di un piano di sicurezza e descrivi ciascuna in una riga,. 1.

2.

3.

4.

5.

6.
> **Risposta**
>
> 1. Perimetro: definisce l'ambito del piano di sicurezza (un sistema, una rete, un servizio, un dipartimento o una categoria di dati).
> 2. Policy: documento ad alto livello concordato con il management che stabilisce criteri, priorità, conformità normativa (es. GDPR, NIS), responsabilità e impegno di risorse.
> 3. Stato attuale (Inventario): censimento degli asset rilevanti per la sicurezza (dati, utenti, apparati, servizi, contromisure esistenti) con relativa criticità e dipendenze.
> 4. Analisi dei rischi: stima le minacce per impatto, frequenza e trattabilità e produce una tabella dei rischi ordinata per importanza decrescente come input per le contromisure.
> 5. Contromisure: descrive le soluzioni scelte per trattare i rischi, valutate per efficacia (rischio residuo), costi (Total Cost of Ownership) e assenza di nuovi rischi introdotti.
> 6. Piano di rientro (Roadmap): pianifica cosa attuare e quando in modo incrementale, dando precedenza ai rischi maggiori e diluendo risorse umane e finanziarie nel tempo (altre sezioni tipiche del piano sono Vincoli, Responsabilità, Piano di revisione, Risposta agli incidenti e BCP/DRP).
>
> **Fonti:** `057_pianificazione.pdf`

### 3. Sicurezza del codice. Considera il seguente codice che legge da standard input una stringa che poi aggiunge degli asterischi per farne un titolo. La stringa in input è rappresentata nel formato in cui i byte del contenuto della stringa sono preceduti dalla sua lunghezza L (in bytes), espressa in binario con un intero di 2 bytes.

```text
      int main(int argc, char** argv) {
             unsigned short len; /* intero di 2 bytes senza segno */
             char buffer*;
             char title[1000];

               read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
               buffer = malloc(len+1);
               read(stdin, buffer, len);
               buffer[len]=’\0’;   /*aggiunge il terminatore zero finale*/
               sprintf(title, “*** %s ***“, buffer )
                     /*mette in title il contenuto di buffer con gli asterischi attorno,
                       sprintf() è come printf ma non stampa, scrive solo su title che
                       deve essere preallocata */
      }
```

#### 3.1. Elenca le vulnerabilità che pensi siano presenti in questo codice con una breve descrizione di ciascun problema.

> **Risposta**
>
> 1. Integer overflow (wrap-around) su `malloc(len + 1)` -> Heap-based Buffer Overflow: La variabile `len` è un `unsigned short` (2 byte, valore massimo `2^16 - 1 = 65535`). Se l'attaccante fornisce `len = 65535`, a causa dell'overflow aritmetico (wrap-around su 16 bit) `len + 1` diventa `0`: viene quindi allocato sullo heap un buffer di 0 byte (`malloc(0)`), ma la successiva `read(stdin, buffer, len)` scrive 65535 byte nello heap oltre il buffer allocato, potendo sovrascrivere puntatori a funzione o strutture dati adiacenti (heap smashing).
> 2. Stack-based Buffer Overflow su `title[1000]`: Non viene effettuato alcun controllo sul fatto che la lunghezza della stringa `len` (più i 9 byte fissi per `"*** "`, `" ***"` e `'\0'`) stia nella capienza del buffer `title[1000]` allocato sullo stack. Fornendo un valore di `len > 991` (fino a 65534), `sprintf` scrive oltre i limiti di `title[1000]` sullo stack, sovrascrivendo variabili locali, frame e Return Pointer (stack smashing) per dirottare l'esecuzione del programma.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 3.2. Per ciascuna vulnerabilità trovata, suggerisci una contromisura.

> **Risposta**
>
> 1. Contromisura per Integer overflow su `malloc(len + 1)` / Heap overflow: Verificare il limite massimo di `len` prima della `malloc` (es. rifiutando valori `len > 991`) ed eseguire il calcolo della dimensione in un tipo senza segno più ampio (es. `unsigned int` o `size_t`) così che `len + 1` non possa mai andare in wrap-around a 0, verificando inoltre che `malloc` non restituisca errore.
> 2. Contromisura per Stack-based Buffer Overflow su `title[1000]`: Controllare esplicitamente `if (len > 991)` (poiché `title` è di 1000 byte e `"*** "` + `" ***"` + `'\0'` occupano 9 byte) prima di leggere e formattare la stringa, in modo da garantire che `sprintf` non sfori mai la dimensione del buffer `title`, affiancando a livello di sistema/compilatore contromisure di difesa come canaries, bit NX/DEP, ASLR e confinamento con utenza non privilegiata.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 4. Smart contracts in Ethereum Considera il seguente smart contract scritto in solidity.

```text
               contract Test {
                   uint256 number;
                   function storeNum(uint256 num) public {
                       if ( num < 100 ) { number = num; }
                   }
               }
```

#### 4.1. Che caratteristiche di sicurezza ha la sua esecuzione in confronto ad un software standard?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 4.2. Considera la variabile di stato number. Dove è memorizzata? Cosa puoi dire della confidenzialità del suo contenuto? Cosa puoi dire sull’integrità del suo contenuto? Dove è memorizzata?

Confidenzialità?

Integrità?
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 5. Perfect forward secrecy (PFS).

#### 5.1. Un protocollo dotato di PFS cosa garantisce che un normale protocollo non garantisce?

> **Risposta**
>
> Un protocollo dotato di Perfect Forward Secrecy (PFS) garantisce che la compromissione futura delle credenziali a lungo termine (chiavi private o segreti permanenti) di uno o entrambi i partecipanti NON comprometta la riservatezza delle comunicazioni svolte nel passato. In un normale protocollo senza PFS (in cui le chiavi di sessione `S` sono trasmesse cifrate con la chiave pubblica a lungo termine `{S}Server`), chi abbia registrato passivamente il traffico cifrato e ottenga successivamente la chiave privata a lungo termine può decifrare a posteriori tutte le chiavi di sessione e l'intero archivio storico delle conversazioni.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 5.2. Supponi che la magistratura autorizzi la polizia all’intercettazione di una comunicazione tra A e B. La comunicazione usa un protocollo dotato di PFS. La magistratura fornisce alla polizia i segreti a lungo termine di A e B (cioè le loro chiavi private di autenticazione). Come procede la polizia per l’intercettazione?

> **Risposta**
>
> Poiché il protocollo è dotato di PFS, la polizia non può decifrare il traffico limitandosi a uno sniffing passivo (né può decifrare retroattivamente eventuale traffico passato già registrato, in linea con il principio giuridico di non retroattività dei mandati di intercettazione). Per intercettare le comunicazioni future, la polizia (C) deve posizionarsi attivamente sul canale ed eseguire un attacco Man-in-the-Middle in tempo reale sfruttando i segreti a lungo termine ricevuti (Key Escrow / mandato giudiziario): risponde ad A fingendosi B (generando proprie chiavi effimere e firmandole con la chiave privata a lungo termine di B), apre contemporaneamente una connessione parallela verso il vero B (firmando proprie chiavi effimere con la chiave privata a lungo termine di A) e decifra, registra in chiaro e ricifra il traffico in transito tra le due sessioni.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 5.3. Mostra un protocollo di mutua autenticazione e scambio di chiave di sessione dotato di PFS.

```text
              A                                                        B
```

> **Risposta**
>
> Protocollo Diffie-Hellman Effimero autenticato con firma digitale (DHE), dati i parametri pubblici concordati `p` (primo grande) e `g` (generatore) e le chiavi asimmetriche a lungo termine di A e B validate da certificati digitali:
> - Passo 1: A genera un segreto casuale effimero `R_A`, calcola `X = g^{R_A} mod p` e invia ad B: `A ---> B X, [X]_A` (firmato con la chiave privata a lungo termine di A).
> - Passo 2: B genera un segreto casuale effimero `R_B`, calcola `Y = g^{R_B} mod p` e invia ad A: `B ---> A Y, [Y]_B` (firmato con la chiave privata a lungo termine di B).
> - Passo 3: A verifica `[Y]_B` con la chiave pubblica a lungo termine di B e B verifica `[X]_A` con la chiave pubblica a lungo termine di A, ottenendo mutua autenticazione e protezione da Man-in-the-Middle.
> - Passo 4: A calcola `K = Y^{R_A} mod p = g^{R_A R_B} mod p`; B calcola `K = X^{R_B} mod p = g^{R_A R_B} mod p`.
> - Passo 5 (essenziale per PFS): Entrambi cancellano e distruggono immediatamente dalla memoria i segreti effimeri `R_A` e `R_B` (e `K` a fine sessione), garantendo che un'eventuale compromissione futura delle chiavi a lungo termine non permetta di ricavare `K`.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 6. Attacchi DDoS e contromisure.

#### 6.1. Syn-flood: descrivi il traffico che viene inviato sulla rete dall’attaccante, descrivi gli effetti di tale traffico sul sistema ricevente?

descrizione del traffico

effetti sul sistema ricevente
> **Risposta**
>
> - Descrizione del traffico: L'attaccante (o una rete distribuita di sorgenti in caso di DDoS) invia verso il server bersaglio grandi volumi di pacchetti TCP con flag SYN attivo utilizzando indirizzi IP sorgente spoofati (falsificati casualmente), senza alcuna necessità di ricevere i relativi pacchetti di risposta SYN+ACK né di completare il three-way handshake con l'ACK finale.
> - Effetti sul sistema ricevente: Alla ricezione di ogni pacchetto SYN, il server ricevente alloca in memoria i buffer/stato per una nuova connessione TCP "mezza aperta", risponde con SYN+ACK verso l'IP spoofato e rimane in attesa dell'ACK fino alla scadenza del timeout; l'invio massivo di SYN costringe il server ad allocare un enorme numero di connessioni mezze aperte fino a saturare la memoria/risorse disponibili, impedendo l'accettazione di nuove connessioni legittime (Denial of Service).
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 6.2. Syn-proxy. In quale posizione useresti un syn-proxy? Che azione ha un syn-proxy sul traffico? Che vantaggio porta il suo uso? dove useresti un syn-proxy?

come agisce un syn-proxy sul traffico?

Che vantaggio porta il suo uso?
> **Risposta**
>
> - Dove useresti un syn-proxy: In linea davanti ai server da proteggere, tipicamente integrato sul firewall perimetrale posto tra la rete esterna (non fidata) e i server interni/DMZ.
> - Come agisce un syn-proxy sul traffico: Intercetta i pacchetti SYN diretti al server e risponde direttamente al client con un SYN+ACK senza inoltrare nulla al server; solo se riceve dal client l'ACK valido (dimostrando che l'IP sorgente non è spoofato), il syn-proxy apre una seconda sessione TCP verso il server reale e agisce da proxy inoltrando i dati tra le due sessioni.
> - Che vantaggio porta il suo uso: Protegge il server dall'esaurimento delle risorse perché il server non riceve mai i SYN spoofati né alloca connessioni mezze aperte; il syn-proxy è infatti progettato appositamente per scalare sulle connessioni mezze aperte memorizzando solo pochissime informazioni (IP e numeri di sequenza, o persino nessuno stato se usa SYN cookies).
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 6.3. Descrivi la contromisura nota come Syn-cookies.

> **Risposta**
>
> I SYN cookies sono una contromisura anti-SYN flood (implementabile direttamente sul server, es. in Linux con `echo 1 > /proc/sys/net/ipv4/tcp_syncookies`, oppure su un SYN-proxy) che permette di rispondere ai SYN e discriminare il traffico lecito SENZA mantenere alcuno stato in memoria, scalando così arbitrariamente sulle connessioni mezze aperte.
> - Meccanismo: Lo stato della connessione viene codificato direttamente nel TCP sequence number del pacchetto SYN+ACK inviato al client, che se è legittimo lo restituisce incrementato di 1 nel successivo ACK. Per impedire a un attaccante di inviare direttamente ACK falsi, il valore è firmato tramite un segreto `s` noto solo al server (es. `n | hash(n|s)`, dove `n` deriva da IP, porte e timestamp). Se un attaccante completa l'handshake con un ACK valido, non sta facendo spoofing e può essere contrastato con whitelist/blacklist.
> - Limiti: Il TCP sequence number dispone di soli 32 bit (spazio ristretto che rende la firma debole, sebbene un brute force lasci passare solo una minima frazione dei pacchetti) e offre supporto limitato alle TCP options e al Maximum Segment Size (MSS), che vanno codificati nei pochi bit disponibili.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

---

## Appello del 28.01.2021

*File originale: `exams/sicurezza_2021-01-28.pdf`*

### 1. Sicurezza di rete. Considera la rete in figura comprendente Internet, intranet (con due pc, pc1 e pc2) e DMZ (con due server s1 e s2). Il firewall è configurato come descritto qui sotto, nel linguaggio di iptables. La intranet è dietro a NAT. NAT e routing sono configurati correttamente.

```text
                                       s1     DMZ            s2
                                                                  :FORWARD DROP
                                                                  -A FORWARD --state ESTABLISHED –j ACCEPT
                         193.204.0.1           193.204.0.2
                                                                  -A FORWARD -i eth1 -o eth0 --state NEW -j ACCEPT
```

intranet
```text
                                        eth2
                                                  firewall        -A FORWARD -i eth1 -o eth2 -s 10.0.0.1 -d 193.204.0.1
  pc1        10.0.0.1   SW
                               eth1                               --state NEW -j ACCEPT
  pc2        10.0.0.2
                                        nat     eth0
                                                                  -A FORWARD -i eth1 -o eth2 -s 10.0.0.2 -d 193.204.0.2
                        NIDS                                      --state NEW -j ACCEPT

                                       Internet                   -A FORWARD -i eth0 -o eth2 -d 193.204.0.2 --state NEW
                                                                  -j ACCEPT

```

#### 1.1. Mostra in forma di matrice di accesso la policy       a pc1         pc2     s1       s2     Internet di sicurezza realizzata dalle configurazioni dei

```text
                                                          da
```

firewall. Indica con “Q” (Query) la possibilità
```text
                                                          pc1
```

di iniziare una comunicazione e con “R”
(Reply) la possibilità di rispondere ad una
```text
                                                          pc2
```

comunicazione iniziata dalla controparte.
Metti “-” se il firwall non è coinvolto in quella
```text
                                                          s1
```

parte di policy.
> **Risposta**
>
> Analizzando le regole stateful del firewall (`:FORWARD DROP`, `ESTABLISHED -> ACCEPT` per le risposte, regole `NEW` per l'avvio delle connessioni) e la topologia (pc1 e pc2 nella stessa LAN su SW dietro `eth1`, s1 e s2 nella stessa DMZ dietro `eth2`, Internet su `eth0`):
> - pc1 <-> pc2 e s1 <-> s2: appartengono alla stessa rete locale/DMZ, quindi il traffico non attraversa il firewall (`-`).
> - pc1 (`10.0.0.1`) -> s1 (`193.204.0.1`): consentito `NEW` (`-i eth1 -o eth2 -s 10.0.0.1 -d 193.204.0.1`) => Q; risposta s1 -> pc1 => R.
> - pc2 (`10.0.0.2`) -> s2 (`193.204.0.2`): consentito `NEW` (`-i eth1 -o eth2 -s 10.0.0.2 -d 193.204.0.2`) => Q; risposta s2 -> pc2 => R.
> - pc1/pc2 -> Internet: consentito `NEW` (`-i eth1 -o eth0`) => Q; risposte Internet -> pc1/pc2 => R.
> - Internet -> s2 (`193.204.0.2`): consentito `NEW` (`-i eth0 -o eth2 -d 193.204.0.2`) => Q; risposta s2 -> Internet => R.
> - Tutte le altre coppie (pc1 <-> s2, pc2 <-> s1, Internet <-> s1) sono bloccate dalla policy di default `DROP`.
>
> Matrice di accesso risultante:
> ```
> da \ a   | pc1 | pc2 | s1 | s2 | Internet
> ---------|-----|-----|----|----|---------
> pc1      |  -  |  -  | Q  |    |    Q
> pc2      |  -  |  -  |    | Q  |    Q
> s1       |  R  |     | -  | -  |
> s2       |     |  R  | -  | -  |    R
> Internet |  R  |  R  |    | Q  |    -
> ```
>
> **Fonti:** `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 1.2. Si vuole inserire un NIDS prendendo il traffico dallo switch SW. Pc1 e pc2 generano ciascuno s2 traffico di picco per 7MB/sec, anche contemporaneamente. Si può optare per un Internet NIDS Y con throughput di 20MB/sec o un cluster di NIDS Z, ciascuno con throughput di 5 MB/sec. Le porte di SW usabili da pc e NIDS hanno una velocità di 10MB/s. SW supporta link aggregation. Indica quali e quanti NIDS acquisti, il metodo di connessione dei NIDS a SW, e ulteriori configurazione di SW necessarie.

> **Risposta**
>
> - Scelta e numero di NIDS: Il traffico di picco contemporaneo generato da pc1 e pc2 è pari a `7 + 7 = 14 MB/s`. Un singolo NIDS Y (da 20 MB/s) collegato a una singola porta di SW (da 10 MB/s) non basterebbe perché la porta di destinazione del mirroring andrebbe in saturazione di banda (`14 MB/s > 10 MB/s`), causando perdita di pacchetti e falsi negativi. Si acquista quindi un cluster di almeno 3 NIDS Z (capacità aggregata `3 * 5 = 15 MB/s >= 14 MB/s`; oppure 4 NIDS Z per maggiore margine di sicurezza rispetto al bilanciamento non perfettamente uniforme dei flussi).
> - Metodo di connessione dei NIDS a SW e configurazione di SW: Si collegano i 3 (o 4) NIDS Z a porte distinte dello switch SW configurate staticamente in Link Aggregation (LAg / IEEE 802.3ad) in modalità "mezza aggregazione" (1/2 LAg) sul solo switch SW. Sullo switch SW si configura inoltre il multi-port mirroring (duplicando il traffico delle porte di pc1 e pc2) oppure il VLAN mirroring verso il link logico del LAg. In questo modo lo switch bilancia il traffico sui link aggregati tramite una funzione hash deterministica sugli indirizzi (`link = hash(src, dst)`), garantendo che entrambi i flussi di una stessa connessione TCP bidirezionale raggiungano sempre lo stesso nodo NIDS del cluster (condizione indispensabile per la ricostruzione stateful dello stream TCP) senza saturare alcuna singola porta da 10 MB/s.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

### 2. Numeri (pseudo)casuali per uso crittografico

#### 2.1. Cita brevemente due esempi di uso di numeri pseudocasuali nell’ambito dei protocolli crittografici.

Esempio 1

Esempio 2
> **Risposta**
>
> - Esempio 1: Generazione di chiavi crittografiche simmetriche, chiavi di sessione `S` e segreti effimeri (es. `R_A` e `R_B` in Diffie-Hellman).
> - Esempio 2: Generazione di nonce / sfide casuali (`challenge`) nei protocolli di autenticazione challenge-response contro i replay attack (oppure generazione di Vettori di Inizializzazione IV per cifrari in modalità CBC o del salt per il password hashing).
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

#### 2.2. Se si usano generatori di numeri casuali non pensati per la crittografia che problemi possono sorgere?

> **Risposta**
>
> I PRNG matematico-statistici standard (come `rand()`) mirano solo a uniformità statistica ed efficienza ma NON garantiscono la proprietà di non predicibilità crittografica. Se usati in ambito crittografico, un attaccante che osserva i numeri casuali pubblici generati dal sistema (come sfide/nonce di autenticazione) può ricostruire lo stato interno (`Internal state`) dell'automa e predire con certezza i numeri casuali successivi (come chiavi segrete o di sessione), vanificando completamente la sicurezza del protocollo crittografico.
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 2.3. Disegna uno schema di un generatore di numeri pseudocasuali per uso crittografico.

> **Risposta**
>
> Schema di un CSPRNG (Cryptographically Secure PRNG) basato su funzioni hash crittografiche unidirezionali (`h0`, `h1`, `h2`):
> ```
>   +---------+
>   |  h1(.)  |<----+
>   +----+----+     |
>   |          |
>   v          |
>   seed ---> [ h0(.) ] ---> [ Internal state ] ---> [ h2(.) ] ---> pseudo-random number
> ```
> - `h0(.)`: elabora il `seed` (inizializzato con alta entropia da un TRNG software/hardware) per impostare lo stato interno iniziale (`Internal state`).
> - `h1(.)`: aggiorna lo stato interno ad ogni ciclo in retroazione.
> - `h2(.)`: funzione hash crittografica one-way che estrae il numero pseudo-casuale dallo stato interno; grazie alla proprietà di non invertibilità di `h2(.)`, anche osservando tutti i numeri emessi un attaccante non può ricostruire l'Internal state né predire i valori successivi.
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 3. Sicurezza del codice: buffer overflow

#### 3.1. Descrivi un attacco che sfrutti un buffer overflow sullo stack e mostra graficamente la disposizione dei dati all’interno degli stack frame e cosa viene sovrascritto. STACK (cresce verso il basso) Indirizzi alti

Indirizzi bassi
> **Risposta**
>
> Un attacco stack-based buffer overflow (stack smashing) consiste nello scrivere in un buffer locale allocato sullo stack più dati di quanti ne possa contenere (poiché linguaggi come C/C++ non verificano i limiti dei buffer), iniettando codice macchina arbitrario (payload/shellcode) e redirezionando l'esecuzione del processo verso tale codice.
> Poiché nello spazio virtuale Linux lo stack cresce verso il basso (da indirizzi alti verso indirizzi bassi) mentre la scrittura nel buffer procede verso l'alto (indirizzi crescenti), l'overflow sfora il buffer locale e sovrascrive le variabili locali interposte, l'EBP salvato e infine il Return Pointer (RP) con un indirizzo scelto dall'attaccante (fake RP, spesso puntato a una NOP sled con opcode `0x90` che precede il payload); quando la funzione termina ed esegue `ret`, la CPU salta al fake RP ed esegue il codice malevolo.
> ```
> STACK (cresce verso il basso)
> Indirizzi alti
> +----------------------------------+
> | Parametri / argomenti funzione   |
> +----------------------------------+
> | Return Pointer (RP)              | <--- SOVRASCRITTO con fake RP (punta al payload/NOP sled)
> +----------------------------------+
> | EBP salvato                      | <--- SOVRASCRITTO
> +----------------------------------+
> | Altre variabili locali           | <--- SOVRASCRITTE
> +----------------------------------+  ^
> | Buffer locale (es. char buf[N])  |  | direzione di scrittura e overflow
> | [NOP sled ... | payload/shellc.] |  | (verso indirizzi alti)
> +----------------------------------+
> Indirizzi bassi
> ```
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 3.2. Descrivi la Return Oriented Programming (ROP) e bada a rispondere anche alle seguenti domande: 1) la CPU esegue codice nello stack, nello heap, o dove? 2) efficacia o non efficacia delle contromisure NX, ASLR, canaries.

Efficacia contromisure:
```text
NX                                           ASLR                                  Canaries
```

> **Risposta**
>
> - Descrizione della ROP: La Return Oriented Programming (ROP) è una tecnica avanzata di sfruttamento del buffer overflow concepita per aggirare le protezioni moderne senza iniettare nuovo codice né lunghe sequenze di NOP. L'attaccante sovrascrive lo stack con una catena di fake Return Pointer consecutivi (`fakeRP(1)`, `fakeRP(2)`, `fakeRP(3)`,..), ciascuno dei quali punta a frammenti di codice legittimo già presenti in memoria che terminano con un'istruzione macchina `RETURN`; quando ogni frammento esegue `RETURN`, viene prelevato dallo stack il `fakeRP` successivo, consentendo di concatenare le chiamate fino a realizzare un linguaggio Turing-completo.
> - 1) Dove esegue codice la CPU: La CPU NON esegue codice né nello stack né nello heap, bensì riutilizza ed esegue codice legittimo già caricato nelle librerie condivise (`.DLL` su Windows, `.so` su Linux mappate in memoria) o nella sezione `.text` dell'eseguibile.
> - 2) Efficacia delle contromisure:
> * NX: NON efficace — la ROP non esegue alcun codice sullo stack, quindi aggira completamente la contromisura NX/DEP.
> * ASLR: NON efficace se le librerie condivise sono caricate ad indirizzi noti (in tal caso ASLR non rende l'attacco più difficile; inoltre ASLR non è efficace nei server con process pooling basato su `fork()`, come Apache, dove i figli ereditano gli stessi indirizzi del padre).
> * Canaries: EFFICACE — la ROP richiede comunque di sovrascrivere lo stack frame per inserire i `fakeRP`, rendendo lo stack inconsistente; i canaries (es. quelli di GCC) rilevano la sovrascrittura prima che venga eseguita l'istruzione `ret` che farebbe partire la catena ROP.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 4. Analisi dei rischi

#### 4.1. Nella pianificazione della sicurezza, l’analisi del rischio che cosa produce? Perché è importante? In che

rapporto è con la parte di progetto di contromisure?
Output dell’analisi del rischio

Importanza

Rapporto con le contromisure
> **Risposta**
>
> - Output dell'analisi del rischio: Produce una tabella dei rischi ordinata per importanza decrescente, che caratterizza ogni minaccia/evento avverso secondo Impatto (I), Frequenza (f) e Trattabilità.
> - Importanza: Consente di stimare l'importanza reale delle minacce per l'organizzazione, distinguere i rischi accettabili da quelli inaccettabili o catastrofici (oltre l'impatto massimo sostenibile), e razionalizzare gli interventi e l'allocazione dei fondi per ottenere buoni risultati con spesa contenuta.
> - Rapporto con le contromisure: La tabella ordinata dei rischi funge da input diretto per progettare le contromisure e il piano di rientro (roadmap), permettendo di intervenire prioritariamente sui rischi maggiori e di selezionare le contromisure in base all'efficacia (rischio residuo), al Total Cost of Ownership e verificando che non introducano nuovi rischi.
>
> **Fonti:** `057_pianificazione.pdf`

#### 4.2. Che significa valutazione qualitativa e quantitativa del rischio? Vantaggi e svantaggi di ciascuna. Quantitativa: vantaggi e svantaggi

Qualitativa: vantaggi e svantaggi
> **Risposta**
>
> - Valutazione quantitativa: Stima in termini economici/monetari la perdita attesa nell'unità di tempo (es. annua) mediante la formula `P = f * I` (frequenza moltiplicata per impatto economico).
> * Vantaggi: Fornisce una stima monetaria diretta immediatamente confrontabile con i costi delle contromisure (TCO) e con i piani finanziari dell'organizzazione.
> * Svantaggi: È difficile monetizzare beni intangibili (come il danno d'immagine) ed è difficile stimare in modo attendibile la frequenza di eventi molto rari.
> - Valutazione qualitativa: Utilizza scale non monetarie (es. alto/medio/basso oppure scale numeriche astratte) per ordinare e confrontare i rischi tra loro.
> * Vantaggi: Evita la difficoltà di dover tradurre in denaro beni intangibili o stimare frequenze esatte per eventi rari, consentendo comunque di stabilire una classifica dei rischi.
> * Svantaggi: Rischia di essere soggettiva e non confrontabile tra analisi svolte da persone o organizzazioni diverse, rendendo necessario garantire omogeneità e oggettività tramite standard interni o esterni.
>
> **Fonti:** `057_pianificazione.pdf`

### 5. Confronto tra Authenticated Data Structure (ADS) e Blockchain

#### 5.1. Qual è il caso d’uso tipico di una ADS?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.2. Qual è il caso d’uso tipico di una blockchain?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.3. Descrivi come le ADS si inseriscono nell’architettura di una blockchain (ad esempio in Bitcoin).

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 6. Access control in UNIX

#### 6.1. Descrivi le informazioni di sicurezza associate ad un processo.

> **Risposta**
>
> In Unix il soggetto del controllo di accesso è il processo, identificato dalle seguenti credenziali:
> - UID (User ID "reale"): identifica chi ha lanciato il processo ed è usato per tracciamento (es. visibile con `ps`).
> - EUID (Effective UID): usato dal kernel per eseguire l'access control (se `EUID = 0` il processo è privilegiato, ovvero gira "come root" senza limitazioni del kernel).
> - GID (Group ID principale "reale"): usato per tracciamento.
> - EGID (Effective GID principale "effettivo"): usato per l'access control e assegnato come gruppo alla creazione di nuovi file.
> - Supplementary groups: lista di gruppi aggiuntivi utilizzati dal kernel durante l'access control (di norma `UID = EUID` e `GID = EGID`, salvo casi particolari come eseguibili con bit `suid`/`sgid`).
>
> **Fonti:** `072_systemSecurityUnix.pdf`

#### 6.2. Descrivi le informazioni di sicurezza associate ad un inode e l’algoritmo di controllo di accesso.

> **Risposta**
>
> - Informazioni di sicurezza associate a un inode: Ogni inode (che rappresenta un file o una directory) memorizza l'UID proprietario, il GID proprietario, tre triplette di permessi `rwx` — per `user` (u), `group` (g) e `others` (o) (dove per i file sono read, write, execute e per le directory sono read, write, search/attraversamento) — più i tre bit speciali `suid`, `sgid` e `sticky`.
> - Algoritmo di controllo di accesso (per processi non privilegiati con `EUID= 0`; per `EUID = 0` non vi sono limitazioni):
> 1. Attraversamento dei pathname: tutte le operazioni richiedono il permesso search (`x`) su tutte le directory attraversate nel pathname (inclusa la directory corrente per pathname relativi).
> 2. Selezione esclusiva di UNA sola tripletta `rwx`: se `UID risorsa == EUID processo` si controlla SOLO la tripletta `user`; altrimenti, se `GID risorsa == EGID` oppure appartiene ai supplementary groups del processo, si controlla SOLO la tripletta `group`; altrimenti si controlla SOLO la tripletta `others`.
> 3. Verifica del permesso specifico dell'operazione: su file `open read` richiede `r` sul file, `open write/append/truncate` richiede `w` sul file, `execute` richiede `x` sul file, `open create/link/unlink` richiedono `w` sulla directory, `chmod/chown` richiedono `UID processo == UID inode`, `stat` non richiede permessi sul file (basta `x` sul path); su directory `mkdir/rmdir` richiedono `w` sulla directory contenitore e `readdir` richiede `r` sulla directory (su file già aperti il controllo riguarda solo la modalità di apertura e non più i permessi correnti dell'inode).
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `070_systemSecurity.pdf`

#### 6.3. Descrivi in cosa consiste lo strumento detto “set user ID” in ambito unix, quando è utile usarlo, e possibili alternative. SUID

utilità

alternative
> **Risposta**
>
> - SUID (Set-User-ID bit): È uno dei bit speciali associati a un inode di file eseguibile (es. `-rwsr-xr-x` su `ping`, `sudo`, `passwd`): quando il bit `suid` è attivo, l'eseguibile viene avviato con `EUID` pari all'UID del proprietario del file anziché dell'utente che lo ha lanciato.
> - Utilità: Serve a superare l'espressività limitata dei permessi standard Unix e risolvere il problema dell'"impossible access" realizzando la delega a un controllore (es. consentire a un utente normale di cambiare la propria password con `passwd` o usare raw socket con `ping` senza dargli accesso diretto al database delle password o privilegi di root). Inoltre non obbliga a concedere i pieni poteri di root: si può associare l'eseguibile a un utente dedicato proprietario delle sole risorse necessarie.
> - Alternative: Strumenti di Mandatory Access Control (MAC) come SELinux o AppArmor; l'uso del comando `sudo` opportunamente configurato in `/etc/sudoers`; il bit `sgid` (Set-Group-ID) per concedere i diritti di un gruppo specifico; oppure la delega a un server/demone privilegiato con protocollo dedicato (tipico di Windows o via IPC).
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`, `06_Linux-Security-Base.pdf`

---

## Appello del 22.09.2020

*File originale: `exams/sicurezza_2020-09-22.pdf`*

### 1. Discuti brevemente i principi di progettazione “eterogeneità” e “usabilità”. Tra loro c’è una sinergia o un antagonismo? Spiega.

eterogeneità

usabilità

sinergia o antagonismo? Spiega.
> **Risposta**
>
> - Eterogeneità (di vendor): Consiste nell'utilizzare sistemi e prodotti di vendor diversi (ad esempio Windows e Linux) per ridurre il rischio che un singolo exploit comprometta l'intera infrastruttura (principio affine a defence-in-depth e isolamento); presenta però limiti legati alla difficoltà di trovare competenze multiple e al maggiore onere gestionale per gli amministratori.
> - Usabilità (Accettabilità psicologica): Stabilisce che i meccanismi di sicurezza non devono ostacolare eccessivamente l'utente, altrimenti questi abbandonerà il sistema o cercherà modi per aggirare i controlli di sicurezza.
> - Sinergia o antagonismo: C'è un antagonismo. Usare tecnologie e vendor eterogenei comporta interfacce diverse, procedure di configurazione multiple, necessità di competenze diversificate e maggiore complessità operativa sia per gli amministratori sia per gli utenti, andando direttamente in conflitto con il principio di usabilità.
>
> **Fonti:** `059_designPrinciples.pdf`

### 2. Chiavi simmetriche

#### 2.1. Qual è il motivo per cui è consigliabile cambiare una chiave simmetrica anche se non è stata divulgata?

> **Risposta**
>
> Perché le chiavi si "deteriorano" con l'uso e con il tempo: cifrare grandi quantità di messaggi con la stessa chiave simmetrica facilita gli attacchi di crittoanalisi statistica (come known-plaintext e chosen-ciphertext), e al crescere del tempo aumenta la probabilità che la chiave venga compromessa. Inoltre cambiare periodicamente la chiave limita il raggio d'impatto (compartimentazione del danno) nel caso in cui una singola chiave venga successivamente forzata.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`, `095_1_cryptographicApplications_PKI.pdf`

#### 2.2. In cosa consiste il problema della distribuzione delle chiavi simmetriche? Come si risolve, in genere?

> **Risposta**
>
> - Il problema: Nella crittografia simmetrica mittente e destinatario devono condividere la stessa chiave segreta `K` per cifrare e decifrare, ma non possono trasmetterla in chiaro sul canale insicuro di rete senza che un intercettatore la catturi.
> - Come si risolve in genere: Si risolve ricorrendo alla crittografia asimmetrica (crittografia ibrida) oppure a protocolli di scambio chiavi come Diffie-Hellman (preferibilmente autenticato, DHE/ECDHE): ad esempio si genera una chiave simmetrica di sessione casuale `K` e la si invia cifrata con la chiave pubblica del destinatario `{K}Destinatario` (autenticando lo scambio tramite firma digitale e certificati PKI), oppure la si negozia con Diffie-Hellman, usando poi la veloce crittografia simmetrica per il flusso dati.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

#### 2.3. Se volessimo generare una nuova chiave simmetrica casualmente, che precauzioni dovremmo prendere nella scelta del generatore di numeri pseudo-casuali e nel suo utilizzo?

> **Risposta**
>
> - Scelta del generatore: Non si deve usare un PRNG matematico-statistico standard (es. `rand()`), ma è indispensabile scegliere un CSPRNG (Cryptographically Secure PRNG, es. basato su funzioni hash one-way) che garantisca la proprietà di non predicibilità crittografica (impossibilità computazionale di predire i bit successivi conoscendo quelli precedenti).
> - Precauzioni nell'utilizzo (scelta del seed): Anche un buon CSPRNG fallisce se usato male; occorre inizializzarne il `seed` usando un True Random Number Generator (TRNG) con alta entropia (fonti software del SO come keystrokes timing, mouse, scheduler, o fonti hardware come TPM) e spazio sufficientemente ampio, evitando rigorosamente seed resi pubblici altrove, seed troppo piccoli (es. 16 bit) o derivati da sorgenti predicibili/a bassa entropia come il Real-Time Clock o l'uptime del sistema.
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 2.4. Che cosa significa key-rollover? fornisci un esempio di come si possa fare key rollover. key-rollover.

esempio
> **Risposta**
>
> - Key-rollover: È la procedura periodica di sostituzione e aggiornamento della chiave simmetrica operativa all'interno di una sessione di lunga durata o ad altissimo volume di traffico (es. streaming multimediale, grandi trasferimenti dati, tunnel VPN permanenti) per contrastare il deterioramento della chiave e limitare l'impatto di un'eventuale compromissione.
> - Esempio: All'avvio della sessione le parti negoziano un Master Secret `M`, che non viene mai utilizzato direttamente per cifrare dati ma rimane protetto in memoria come radice. A intervalli regolari (o raggiunta una soglia di byte/pacchetti), entrambe le parti derivano la nuova chiave operativa transitoria `Ki` applicando una funzione hash o KDF unidirezionale: `Ki = h(i | M)` oppure `Ki = h(K_{i-1} | M)` (se una `Ki` venisse compromessa, la non invertibilità dell'hash impedisce di risalire a `M`).
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

### 3. Strutture dati autenticate.

#### 3.1. Descrivi la struttura dati autenticata chiamata Merkle Hash Tree (MHT), aiutati con un disegno della struttura. Contestualmente descrivi come è fatta la prova di integrità del risultato di una query su un MHT rispetto ad un root-hash fidato e l’algoritmo di veririca.

```text
disegno MHT                                          prova di integrità e algoritmo di verifica
```

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.2. Supponi che un client voglia aggiornare una ADS tenuta da un server non fidato. Il client ha il root- hash. Descrivi le operazioni lato client e le interazioni col server che portano all’aggiornamento dell’ADS e del root-hash tenuto dal client.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 4. Sicurezza del codice. Considera il seguente codice C eseguito con input non fidato in ambiente Unix.

```text
        int main(int argc, char** argv) {
         char cmd[1000];
```

char* outfile = getenv(“OUTFILE“);/*ottiene il contenuto della variabile di ambiente $OUTFILE*/
```text
         strcpy(cmd, “report “);/* “report <arg>” è un comando fidato che genera output nel file <arg>*/
         strcat(cmd, outfile);
         system(cmd);
      }
```

#### 4.1. Elenca le vulnerabilità che pensi siano presenti in questo codice con una breve descrizione del problema.

> **Risposta**
>
> 1. Stack-based Buffer Overflow: La variabile d'ambiente `OUTFILE` è controllata dall'utente non fidato e può avere lunghezza arbitraria; `strcat(cmd, outfile)` copia `outfile` in coda a `"report "` nel buffer `cmd[1000]` allocato sullo stack senza verificarne la lunghezza. Se `outfile` supera i 992 byte, si verifica un buffer overrun sullo stack che sovrascrive lo stack frame e il Return Pointer, consentendo l'esecuzione di codice arbitrario (stack smashing).
> 2. Command Injection: Il contenuto non fidato di `outfile` viene concatenato direttamente alla stringa del comando `"report "` e passato a `system(cmd)`, che invoca una shell Unix. Un attaccante può impostare `$OUTFILE` inserendo metacaratteri e operatori di shell (come `;`, `|`, `&&`, `||`, `\n`, `$(...)`, `` `...` ``) per eseguire comandi arbitrari con i privilegi del processo.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`

#### 4.2. Suggerisci delle modifiche al codice per risolvere le vulnerabilità.

> **Risposta**
>
> 1. Contromisura per Buffer Overflow: Verificare che `outfile= NULL` e controllare la lunghezza di `outfile` prima della concatenazione (assicurandosi che `strlen(outfile) < sizeof(cmd) - 8`), evitando qualsiasi scrittura oltre i limiti di `cmd[1000]` (e abilitando contromisure come canaries, NX, ASLR).
> 2. Contromisura per Command Injection: Eliminare la chiamata alla shell `system(cmd)` (eseguendo direttamente l'eseguibile senza passare per la shell oppure usando librerie native) e validare rigorosamente `outfile` con una whitelist di caratteri ammessi (es. solo caratteri validi per un nome di file, vietando metacaratteri di shell e sequenze `../` di Path Traversal), eseguendo il processo con privilegi minimi / in sandbox.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`

### 5. Networking. Considera la rete in figura. Non vi sono nat ed il routing è configurato correttamente.

```text
                                   10.11.1.0/24                               10.11.2.0/24
                                                          firewall
                             Milano1              eth1                 eth2           Milano2

                                                                eth0

                                10.22.1.0/24                                     10.22.2.0/24
                                                   firewall     eth0
                                Roma1                                               Roma2
                                                   eth1               eth2
```

#### 5.1. Considera la policy in tabella in cui Q rappresenta la possibilità di iniziare connessioni (query) e R la possibilità di rispondere (Reply).

```text
                                       A Roma1                       Roma2     Milano1 Milano2
                            Da
                            Roma1                 -----                Q            R
                            Roma2                   R                 -----                      Q
                            Milano1                Q                              -----
                            Milano 2                                   R                        -----
```

Scrivi le configurazioni dei due firewall per realizzare la policy in tabella usando preferibilmente la
sintassi di netfilter.
Roma

Milano
> **Risposta**
>
> Dalla matrice di accesso risultano tre direzioni di avvio connessione (Query = `NEW`), ciascuna con la corrispondente risposta simmetrica (`ESTABLISHED`): Roma1 -> Roma2, Milano1 -> Roma1, Roma2 -> Milano2.
> - Configurazione firewall Roma (con default `DROP` e controlli su interfacce e indirizzi IP per prevenire spoofing):
> ```
> :FORWARD DROP
> -A FORWARD -m state --state ESTABLISHED -j ACCEPT
> -A FORWARD -i eth1 -o eth2 -s 10.22.1.0/24 -d 10.22.2.0/24 -m state --state NEW -j ACCEPT
> -A FORWARD -i eth0 -o eth1 -s 10.11.1.0/24 -d 10.22.1.0/24 -m state --state NEW -j ACCEPT
> -A FORWARD -i eth2 -o eth0 -s 10.22.2.0/24 -d 10.11.2.0/24 -m state --state NEW -j ACCEPT
> ```
> - Configurazione firewall Milano (con default `DROP` e controlli su interfacce e indirizzi IP):
> ```
> :FORWARD DROP
> -A FORWARD -m state --state ESTABLISHED -j ACCEPT
> -A FORWARD -i eth1 -o eth0 -s 10.11.1.0/24 -d 10.22.1.0/24 -m state --state NEW -j ACCEPT
> -A FORWARD -i eth0 -o eth2 -s 10.22.2.0/24 -d 10.11.2.0/24 -m state --state NEW -j ACCEPT
> ```
>
> **Fonti:** `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

### 6. Gli attacchi al login possono essere classificati in on-line (in cui il prompt di login è accessibile via rete) e off-line (in cui il database utenti/password è disponibile in locale all’attaccante con gli hash delle password). Compila la seguente tabella.

```text
                            On-line                                 Off-line
```

Che contromisure
suggerisci per i due
tipi di attacchi?

Quali sono secondo
te le criticità o
difficoltà principali
per l’attaccante?

Quali sono secondo
te le criticità o
difficoltà principali
per chi deve
mitigare il rischio
di un tale tipo di
attacchi?
> **Risposta**
>
> - Contromisure suggerite:
> * On-line: logging dei tentativi di login, ritardo dopo ogni tentativo fallito, ritardo a crescita esponenziale, blocco (lock) temporaneo o permanente dell'account dopo un numero massimo di tentativi falliti, scelta di password robuste (proactive password selection) e rimozione delle password di default.
> * Off-line: controllo di accesso restrittivo sul database degli utenti (es. `/etc/shadow` leggibile solo da root e protezione dei processi privilegiati come `passwd`), defence in depth tramite hashing crittografico robusto con salting (contro rainbow tables e brute force simultanei) e uso di password robuste contro brute force e dizionari.
> - Criticità o difficoltà principali per l'attaccante:
> * On-line: velocità molto bassa (poche password/sec, al più migliaia), elevata visibilità nei log e facilità di blocco tramite ritardi crescenti o lock dell'account.
> * Off-line: necessità di sottrarre preventivamente il database degli hash; inoltre, in presenza di salting e password robuste, le rainbow tables precalcolate diventano inutilizzabili (andrebbero ricalcolate per ogni singolo salt) e il brute force richiede ingenti risorse di calcolo/budget.
> - Criticità o difficoltà principali per chi deve mitigare il rischio:
> * On-line: compromesso con l'usabilità (regole sulle password troppo rigide portano gli utenti a scriverle su post-it; blocchi troppo aggressivi possono causare disagi agli utenti legittimi).
> * Off-line: una volta esposto il database, l'attacco è velocissimo (miliardi di password/sec con GPU/cloud), parallelizzabile e difficile da arginare; gli utenti scelgono spesso password deboli ("easy-to-guess") e proteggere ogni processo privilegiato che accede al DB (es. da buffer overflow) è oneroso.
>
> **Fonti:** `070_systemSecurity.pdf`, `090_cryptographicMethods.pdf`, `06_Linux-Security-Base.pdf`, `059_designPrinciples.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

---

## Appello del 27.01.2020

*File originale: `exams/sicurezza_2020-01-27.pdf`*

### 1. SQL injection.

#### 1.1. Mostra un esempio di attacco SQL injection.

> **Risposta**
>
> Esempio di Login Bypass tramite SQL Injection su codice PHP vulnerabile:
> - Codice PHP vulnerabile: `mysqli_query($db, "SELECT * FROM users WHERE email = '" $_POST['email'] "' AND password = '" $_POST['password'] "'");`.
> - Payload iniettato nel campo `email`: `' or 1=1 -- `.
> - Query risultante eseguita dal DBMS: `SELECT * FROM users WHERE email = '' or 1=1 -- ' AND password = ''`.
> - Effetto: Il primo apice `'` chiude prematuramente la stringa di `email`; `or 1=1` rende la clausola `WHERE` sempre vera per ogni riga della tabella; `-- ` (con spazio successivo in MySQL) commenta il resto della query ignorando il controllo della password. Il DBMS restituisce tutti gli utenti e l'applicazione autentica l'attaccante tipicamente con il primo record (l'amministratore) senza conoscere la password.
>
> **Fonti:** `04_SQL_Injection.pdf`

#### 1.2. Supponi di voler capire se un servizio web è vulnerabile ad SQL injection (nella sua forma più

```text
          semplice), come fai a verificarlo?
```

> **Risposta**
>
> Per verificare in modalità black-box (vulnerability assessment) se un servizio web è vulnerabile a SQL injection nella sua forma più semplice, si inviano nei campi di input (es. parametri GET/POST o form) caratteri di probing con valore sintattico in SQL — in particolare l'apice singolo (`'`), la barra inversa (`\`), i doppi apici (`"`) o il backtick (`` ` ``) — oppure espressioni booleane come `' or 1=1 -- `. Se il servizio genera un errore di sintassi SQL (`SQL syntax error`) o altera in modo anomalo il comportamento/contenuto della risposta, significa che l'input viene concatenato direttamente nella query senza separazione tra codice e dati e il servizio è vulnerabile.
>
> **Fonti:** `04_SQL_Injection.pdf`, `08_Hardening.pdf`

#### 1.3. Cose suggerisci di fare per evitare che un servizio web abbia una tale vulnerabilità?

> **Risposta**
>
> - Prepared Statements (istruzioni parametrizzate, soluzione definitiva): Separano a livello di protocollo lo scheletro della query SQL (con segnaposto `:` o `?`) dai dati di input; il DBMS compila prima l'Abstract Syntax Tree (AST) della query e riceve i parametri su un canale separato trattandoli rigorosamente come valori letterali, rendendo impossibile alterare la struttura SQL (es. in PHP tramite PDO: `$stmt = $dbh->prepare(...); $stmt->bindParam(...); $stmt->execute();`).
> - Object-Relational Mapping (ORM): Adottare framework ORM (es. Doctrine, Hibernate, SQLAlchemy, Django ORM, Entity Framework) che generano automaticamente tutte le query sottostanti mediante istruzioni parametrizzate.
> - Nota sull'escaping manuale: Evitare di affidarsi all'escaping manuale (come `addslashes()`), perché è soggetto a dimenticanze degli sviluppatori e storicamente aggirabile con attacchi Multibyte SQL Injection (es. sequenza `%bf%27` su set di caratteri GBK/BIG5/SJIS).
>
> **Fonti:** `04_SQL_Injection.pdf`

### 2. Auditing. Rispondi alle seguenti domande circa vari aspetti dell’auditing in ambito cybersecurity.

#### 2.1. Elenca tre azioni classificabili come auditing di sicurezza e descrivile brevemente. 1.

2.

3.
> **Risposta**
>
> 1. Log auditing periodico: Verifica periodica e continua dei log di sistema, firewall, web server e applicazioni (tramite strumenti automatici di reporting come logwatch/swatch, IDS o piattaforme SIEM) per rilevare tentativi di intrusione e notificare tempestivamente gli eventi critici.
> 2. Vulnerability Assessment (automatico e manuale): Analisi sistematica volta a individuare vulnerabilità note o errori di configurazione (controllando servizi e processi attivi, permessi di filesystem e utenti, porte aperte, configurazione del firewall e log).
> 3. Penetration test (e verifica di procedure/competenze): Test controllati per valutare l'effettiva sicurezza di sistemi e reti e verificare l'adeguatezza delle contromisure adottate (oltre alla verifica di procedure e competenze del personale).
>
> **Fonti:** `08_Hardening.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`, `070_systemSecurity.pdf`

#### 2.2. Che cosa è un SIEM? Che tipo di supporto può fornire nell’ambito dell’auditing?

> **Risposta**
>
> Un SIEM (Security Information and Event Manager, es. Wazuh) è un prodotto integrato moderno che incorpora e centralizza il log auditing (in alternativa ai costi di acquisizione e gestione interna, queste funzionalità possono essere affidate in outsourcing a un MSSP). Nell'ambito dell'auditing supporta l'analisi di enormi volumi di log (impraticabile manualmente) offrendo raccolta scalabile di log da moltissime fonti eterogenee, un motore di correlazione degli eventi, regole puntuali o statistiche per sollevare allarmi tempestivi, strumenti di analisi (business intelligence), programmabilità e gestione degli incidenti.
>
> **Fonti:** `08_Hardening.pdf`

#### 2.3. Considera il framework ISO 27001. Qual è la sua relazione con il concetto di auditing?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 3. Blockchain e Bitcoin.

#### 3.1. Spiega che significa “consenso” nel contesto generale delle blockchain.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.2. Spiega brevemente il consenso con proof of work e che significa che un nodo “accetta” un blocco.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.3. Supponi di avere un client leggero per Bitcoin che non memorizza tutte le transazioni ma solo gli header dei blocchi. Il client leggero può richiedere una qualsiasi transazione ad un nodo che invece memorizza tutto. Come può essere certificata l’integrità della risposta?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 4. Chiavi crittografiche. Rispondi brevemente a ciascuna domanda.

#### 4.1. In cosa consiste il problema della distribuzione delle chiavi simmetriche? Come si risolve?

> **Risposta**
>
> Consiste nella necessità che mittente e destinatario condividano la stessa chiave segreta `K` senza poterla trasmettere in chiaro su un canale di rete insicuro. Si risolve in genere usando la crittografia asimmetrica (crittografia ibrida: si cifra la chiave simmetrica di sessione `K` con la chiave pubblica del destinatario `{K}Destinatario`, autenticandola con firma digitale) oppure protocolli di negoziazione chiavi come Diffie-Hellman autenticato (DHE/ECDHE).
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

#### 4.2. In cosa consiste il problema della identità associata alla chiave pubblica? Come si risolve?

> **Risposta**
>
> Consiste nel fatto che una chiave pubblica di per sé non garantisce a chi appartenga: senza un legame certo e verificabile tra la chiave pubblica e l'identità del titolare, un attaccante può sostituire la propria chiave pubblica a quella della vittima ed eseguire attacchi di impersonation o Man-in-the-Middle. Si risolve tramite i Certificati Digitali (es. standard X.509) emessi e firmati da Certification Authority (CA) fidate all'interno di una Public Key Infrastructure (PKI), che attestano l'associazione tra il nome del subject e la sua chiave pubblica (validabile lungo una catena di certificati fino a una trust anchor, controllando validità temporale e stato di revoca via CRL/OCSP).
>
> **Fonti:** `090_cryptographicMethods.pdf`, `095_1_cryptographicApplications_PKI.pdf`

#### 4.3. Le chiavi “si deteriorano con l’uso e col tempo”: spiega il perché e spiega il rimedio.

> **Risposta**
>
> - Perché: Con l'uso prolungato (cifrando grandi quantità di dati con la stessa chiave) aumenta il materiale cifrato a disposizione per la crittoanalisi statistica (known-plaintext / chosen-ciphertext), mentre con il passare del tempo cresce inevitabilmente la probabilità che una chiave venga compromessa per errore umano, attacco ai sistemi o attacco crittoanalitico.
> - Rimedio: Per le chiavi simmetriche di sessione si applica periodicamente il key rollover (rotazione delle chiavi derivate da un Master Secret o generate casualmente); per le chiavi asimmetriche si impone una scadenza temporale ai certificati digitali (periodo di validità `Not Before` / `Not After`) affiancata dai meccanismi di revoca (CRL/OCSP) in caso di compromissione anticipata.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`, `095_1_cryptographicApplications_PKI.pdf`

#### 4.4. Definisci i concetti di chiave di sessione e di autenticazione. Che precauzioni si prendono nei due casi?

> **Risposta**
>
> - Chiave di sessione: Chiave simmetrica a breve termine generata o negoziata per cifrare il flusso dati di una singola sessione di comunicazione (sfruttando l'efficienza della crittografia simmetrica). Precauzioni: generarla con un CSPRNG (o negoziarla con chiavi effimere per PFS), ruotarla periodicamente nelle sessioni lunghe tramite key rollover e distruggerla al termine della sessione per limitare il raggio d'impatto (compartimentazione).
> - Chiave di autenticazione: Chiave (segreto condiviso o coppia asimmetrica a lungo termine) utilizzata dai soggetti per dimostrare la propria identità (es. tramite challenge-response o firma digitale) senza mai trasmettere il segreto sul canale. Precauzioni: non usarla mai per cifrare direttamente il flusso dati della sessione, applicare rigorosamente il Key Separation Principle (una chiave dedicata a un singolo protocollo/ruolo per evitare cross-protocol attack e reflection attack), custodire con cura la chiave privata e prevedere scadenza/revoca tramite PKI.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`, `095_1_cryptographicApplications_PKI.pdf`

#### 4.5. Che significa “chiave effimera” e a cosa serve?

> **Risposta**
>
> Una chiave effimera è una chiave generata istantaneamente per una singola sessione di comunicazione e irrevocabilmente distrutta (cancellata dalla memoria RAM e da ogni supporto) non appena la chiave di sessione è stata derivata o la sessione si conclude. Serve a realizzare la proprietà di Perfect Forward Secrecy (PFS) (ad esempio in Ephemeral RSA o in Diffie-Hellman Effimero DHE/ECDHE), garantendo che un'eventuale compromissione futura delle chiavi a lungo termine non permetta di decifrare il traffico delle sessioni passate.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 4.6. Generazione di chiavi simmetriche: perché non si può usare un generatore di numeri casuali standard?

> **Risposta**
>
> Perché i generatori di numeri pseudo-casuali standard/scientifici (come `rand()`) garantiscono solo uniformità statistica ed efficienza, ma sono deterministici e predicibili: non soddisfano il requisito crittografico di non predicibilità. Un attaccante che osservi numeri pubblici emessi dal generatore (come nonce/challenge) può ricostruirne lo stato interno e predire le chiavi simmetriche generate successivamente; occorre invece un CSPRNG (es. basato su funzioni hash one-way) inizializzato con un seed ad alta entropia.
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 5. Autenticazione con password

#### 5.1. Quali sono le principali problematiche di sicurezza relative alle password?

> **Risposta**
>
> - Scelta di password deboli e prevedibili: account/password di default (critiche soprattutto su apparati di rete e IoT, es. botnet Mirai) e "easy-to-guess passwords" (nomi di account/utente/computer, parole di dizionario anche invertite o con sostituzioni banali tipo `e->3`, `o->0`, pattern da tastiera, lunghezza < 6 caratteri, sole cifre, password riutilizzate o troppo simili alle precedenti).
> - Attacchi on-line e off-line: tentativi diretti via rete sul prompt di login (attacchi on-line) e attacchi off-line velocissimi (miliardi di password/sec con brute force, dizionari, rainbow tables, GPU/cloud) qualora il database degli utenti venga sottratto.
> - Protezione del database utenti e dei processi privilegiati: il Password DB è un bersaglio critico; se le password fossero in chiaro o se un processo privilegiato che accede al DB (es. `passwd`) avesse vulnerabilità (es. buffer overflow), l'intero DB verrebbe esposto.
> - Conflitto con l'usabilità e condivisione: regole troppo rigide (lunghezza, complessità, cambio frequente) inducono gli utenti a scrivere le password su post-it; condividere la stessa password/utenza (es. root) compromette la strict accountability.
>
> **Fonti:** `070_systemSecurity.pdf`, `059_designPrinciples.pdf`, `06_Linux-Security-Base.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

#### 5.2. Che contromisure e tecniche conosci per ovviare ai problemi delle password? Per ciascuna contromisura o tecnica fornisci anche delle possibili criticità.

> **Risposta**
>
> 1. Difese contro attacchi on-line (logging, ritardi dopo ogni tentativo, ritardo esponenziale, lock dell'account): bloccano efficacemente i tentativi via rete, ma possono avere criticità di usabilità o causare blocchi/disagi agli utenti legittimi se troppo restrittive.
> 2. Controllo di accesso sul Password DB (es. `/etc/shadow` leggibile solo da root) + Hashing crittografico con salting: impedisce la lettura diretta e neutralizza le rainbow tables e il brute force simultaneo su più account; criticità: una volta sottratto il DB (es. tramite bug in processi privilegiati), password deboli restano comunque vulnerabili a brute force/dizionario off-line accelerato su GPU/cloud.
> 3. Proactive password selection (rifiuto di password deboli al cambio password / feedback sulla robustezza): migliora la qualità delle password scelte; criticità: regole troppo rigide (lunghezza, complessità, scadenze frequenti) peggiorano l'usabilità e spingono gli utenti a scrivere le password su post-it.
> 4. Password manager (es. KeePass, Gorilla, con DB cifrato da una master password, cifratura iterata, autofill, generazione casuale): evita il riutilizzo di password deboli; criticità: DB esposto (es. sul cloud) con master password debole (mitigabile con key file locale), DB lasciato sbloccato su desktop incustodito, altro software che si aggancia come debugger per leggere memoria/DB/master password, o uso di password manager non fidati.
> 5. Alternative mnemoniche (PasswordCard e mnemotecniche): aiutano a generare o ricordare password robuste (es. master password); criticità: la PasswordCard richiede di custodire la griglia/chiave e ricordare percorso e coordinate, mentre le mnemotecniche restano comunque basate su un solo fattore ("qualcosa da sapere"), superabile abbinando altri fattori di autenticazione (smart card/e-token, biometria, posizione fisica / MFA).
>
> **Fonti:** `070_systemSecurity.pdf`, `059_designPrinciples.pdf`, `06_Linux-Security-Base.pdf`, `090_cryptographicMethods.pdf`

### 6. Firewalling nei data center. Considera la rete in figura in cui sono indicati: un data center con due classi di server A e B con i loro indirizzi, i firewall per proteggere il datacenter e due ISP. I firewall mostrati non sono dotati di meccanismi autonomi di propagazione del loro stato delle connessioni.

```text
                  data center                             firewall                            Internet
```

classe A
```text
                                                                                                         ISP1
```

33.3.0.0/16
```text
            switch

                                                             …...
            switch
                                                                                                         ISP2
```

22.2.0.0/16

classe B

#### 6.1. Completa la figura aggiungendo collegamenti, switch e bilanciatori di carico in modo da soddisfare i seguenti requisiti.

```text
            I firewall devono essere usati in modo che il carico sia bilanciato tra di essi.
            Non deve esistere alcun single-point-of-failure.
```

Scrivi in questo riquadro annotazioni che ritieni opportune circa le caratteristiche e le configurazioni
degli apparati della rete ed eventuali protocolli di routing attivi.
> **Risposta**
>
> Per ottenere sia il bilanciamento del carico tra i firewall in cluster (tutti attivi) sia l'assenza di qualsiasi Single Point of Failure (architettura Full HA), occorre ridondare TUTTI gli elementi dell'architettura (switch, load balancer, firewall e collegamenti verso entrambi gli ISP) con connessioni incrociate (maglia ridondata):
> ```
>   data center             LB interni          Cluster FW         LB esterni          Internet
>   Classe A (33.3.0.0/16)                        +----+
>   |     |               +------+             |FW 1|            +------+
>   [SW_A1] [SW_A2] -------->| LB_I1|---> [SW] -->|FW 2|--> [SW] -->| LB_E1|---------> [ISP1]
>   \  X  /     \   /     +------+      |  X   +----+    |  X    +------+   \   /
>   \/ \/       \ /         |          |      | ...|    |          |        \ /
>   /\ /\       / \         |          |      +----+    |          |        / \
>   /  X  \     /   \     +------+      |  X   |FW N|    |  X    +------+   /   \
>   [SW_B1] [SW_B2] -------->| LB_I2|---> [SW] -->|    |--> [SW] -->| LB_E2|---------> [ISP2]
>   |     |               +------+             +----+            +------+
>   Classe B (22.2.0.0/16)
> ```
> Annotazioni su caratteristiche, configurazioni e protocolli di routing:
> - Ridondanza Full HA: Gli switch di classe A e B, gli switch di interconnessione, i Load Balancer interni (LB_I1, LB_I2) e i Load Balancer esterni (LB_E1, LB_E2) sono tutti ridondati e collegati a maglia verso i firewall e verso entrambi gli ISP (ISP1 e ISP2), eliminando ogni SPOF.
> - Gestione dello stato senza propagazione tra firewall: Poiché i firewall non condividono autonomamente lo stato delle connessioni, tutti i pacchetti di una stessa connessione (in andata e ritorno) devono attraversare lo stesso firewall. I Load Balancer devono quindi operare in modo coordinato con un algoritmo deterministico speculare senza memoria (eseguibile in hardware/ASIC): i LB esterni scelgono il firewall calcolando `hash(src_ip, dest_ip)`, mentre i LB interni calcolano `hash(dest_ip, src_ip)` (poiché i pacchetti di ritorno invertono sorgente e destinazione).
> - Protocolli di routing e convergenza: Si esegue il protocollo di routing dinamico OSPF sui Load Balancer e sui firewall per gestire il fail-over automatico in caso di guasto di un nodo o di un link, poiché OSPF garantisce tempi di convergenza molto rapidi (~200 ms), nettamente migliori rispetto a soluzioni di livello 2 come 802.1w Rapid Spanning Tree (RSTP, ~1 s).
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 6.2. Scrivi la configurazione di ciascuno dei firewall (dovrebbero essere tutte uguali) in modo da realizzare la seguente policy (dove tutto ciò che non è ammesso è negato).  Classe A: ammesse richieste sulla porta 80 (http) da Internet.  Classe B: ammesse richieste sulla porta 22 (ssh) da Internet e richieste arbitrarie verso Internet. Usa preferibilmente la sintassi di iptables. Eventualmente aggiungi nel disegno dettagli come i nomi delle interfacce, se servono per la comprensibilità della configurazione.

> **Risposta**
>
> Indicando su ciascun firewall `eth0` come interfaccia lato Internet (verso i LB esterni) ed `eth1` come interfaccia lato data center (verso i LB interni), la configurazione identica per tutti i firewall in sintassi iptables/Netfilter è:
> ```
> :FORWARD DROP
> -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
> -A FORWARD -i eth0 -o eth1 -p tcp -d 33.3.0.0/16 --dport 80 -m state --state NEW -j ACCEPT
> -A FORWARD -i eth0 -o eth1 -p tcp -d 22.2.0.0/16 --dport 22 -m state --state NEW -j ACCEPT
> -A FORWARD -i eth1 -o eth0 -s 22.2.0.0/16 -m state --state NEW -j ACCEPT
> ```
> - Policy di default `:FORWARD DROP` (default sicuri: tutto ciò che non è esplicitamente ammesso viene scartato).
> - La regola `RELATED,ESTABLISHED` consente i pacchetti di risposta relativi alle connessioni già autorizzate; le tre regole `NEW` autorizzano rispettivamente HTTP (TCP porta 80) da Internet verso Classe A (`33.3.0.0/16`), SSH (TCP porta 22) da Internet verso Classe B (`22.2.0.0/16`) e richieste arbitrarie in uscita da Classe B (`22.2.0.0/16`) verso Internet.
>
> **Fonti:** `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`, `059_designPrinciples.pdf`

---

## Appello del 20.09.2019

*File originale: `exams/sicurezza_2019-09-20.pdf`*

### 1. Considera le vulnerabilità di tipo cross-site scripting (XSS). Descrivi il XSS non persistente. Descrivi brevemente il XSS persistente. Descrivi brevemente come l’uso della tecnologia Ajax possa veicolare un

XSS persistente.
XSS non persistente.
> **Risposta**
>
> L'XSS non persistente (Reflected XSS) si verifica quando i dati forniti dall'utente in una richiesta HTTP (tramite parametri GET o POST) vengono immediatamente riprodotti ("riflessi") nella risposta HTML del server senza un'adeguata sanificazione o codifica delle entità HTML. Il browser della vittima interpreta il codice JavaScript iniettato eseguendolo nel contesto della stessa origine della pagina legittima; per completare l'attacco l'attaccante deve indurre la vittima ad aprire un collegamento appositamente predisposto.
>
> **Fonti:** `05_XSS_CSRF.pdf`

XSS persistente.
> **Risposta**
>
> L'XSS persistente (Stored XSS) si verifica quando l'input malevolo fornito dall'attaccante viene memorizzato stabilmente lato server (ad esempio in un database, nei commenti di un forum o nei file di log) e successivamente restituito senza sanificazione a tutti gli utenti che visitano la pagina. A differenza del caso non persistente, non richiede l'invio di un link alla vittima: chiunque acceda alla risorsa contenente i dati memorizzati subisce automaticamente l'esecuzione dello script nel proprio browser.
>
> **Fonti:** `05_XSS_CSRF.pdf`

Ajax come veicolo di XSS.
> **Risposta**
>
> Nelle applicazioni web moderne le chiamate asincrone Ajax (Fetch / XHR) scambiano dati con le API di backend e aggiornano dinamicamente la pagina lato client. Se dati memorizzati lato server e non sanificati vengono recuperati tramite chiamate asincrone e inseriti nel DOM mediante funzioni non sicure (come innerHTML o document.write), il codice JavaScript memorizzato viene eseguito nel contesto della pagina legittima, veicolando un XSS persistente; inoltre, una volta eseguito, lo script può sfruttare le stesse chiamate asincrone (fetch / XMLHttpRequest) per compiere azioni per conto dell'utente nella sua sessione autenticata.
>
> **Fonti:** `01_HTTP_HTML_Web Security.pdf`, `05_XSS_CSRF.pdf`

### 2. Attacchi DDoS e contromisure.

#### 2.1. Syn-flood. Che tipo di traffico viene inviato sulla rete? Perché tale traffico è un problema per il ricevente?

descrizione del traffico
> **Risposta**
>
> L'attaccante invia verso il server bersaglio un elevato volume di pacchetti TCP SYN con indirizzi IP sorgente falsificati (spoofed) scelti casualmente, senza avere necessità di ricevere i pacchetti di risposta SYN+ACK.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

effetti sul ricevente
> **Risposta**
>
> Per ogni pacchetto SYN ricevuto il server alloca memoria e buffer per la connessione "mezza aperta", risponde con SYN+ACK all'IP spoofato e attende un ACK che non arriverà mai, mantenendo le risorse bloccate fino allo scadere del timeout. L'accumulo di connessioni mezze aperte satura le risorse di memoria e la tabella delle connessioni del ricevente, impedendo di servire i client legittimi.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

#### 2.2. Syn-proxy. Come agiscono? che vantaggio abbiamo ad adottarli? come agiscono

> **Risposta**
>
> Il SYN-proxy è un firewall interposto davanti al server che intercetta i pacchetti SYN in ingresso e risponde direttamente al client con SYN+ACK senza inoltrare il SYN al server. Solo se il client risponde con un ACK valido (dimostrando che l'indirizzo IP non è spoofato), il SYN-proxy apre una connessione TCP verso il server e funge da proxy tra le due sessioni.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

vantaggi
> **Risposta**
>
> Il SYN-proxy protegge il server impedendo che i SYN spoofati saturino le sue risorse ed è progettato specificamente per scalare su un gran numero di connessioni mezze aperte, memorizzando uno stato minimo (solo indirizzi IP e numeri di sequenza).
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 2.3. Descrivi la contromisura nota come Syn-cookies.

> **Risposta**
>
> I SYN-cookies sono una contromisura anti-SYN flood (implementabile sul server o su un SYN-proxy) che consente di rispondere ai pacchetti SYN e discriminare il traffico legittimo senza mantenere stato per le connessioni mezze aperte, scalando così arbitrariamente. Le informazioni di stato vengono codificate nel numero di sequenza TCP del pacchetto SYN+ACK, firmato con un segreto locale del server (es. valore derivato da IP, porte, timestamp e hash con segreto s); il client legittimo restituisce tale numero incrementato di 1 nell'ACK, permettendo al server di verificare la firma e istanziare la connessione. Tra i limiti vi sono la dimensione ridotta del sequence number (32 bit, che limita la robustezza della firma) e il supporto limitato a opzioni TCP e MSS.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

### 3. Piano di sicurezza. Elenca, e descrivi in una riga, 5 sezioni tipiche di un piano di sicurezza. 1. 2. 3. 4. 5.

> **Risposta**
>
> 1. Perimetro: definisce l'ambito del piano di sicurezza (sistemi, reti, servizi, dipartimenti o categorie di dati coinvolti).
> 2. Policy: documento ad alto livello concordato con il management che stabilisce criteri, priorità, conformità normativa, responsabilità e risorse dedicate.
> 3. Stato attuale (Inventario): censimento degli asset rilevanti per la sicurezza (dati, utenti, apparati, servizi, contromisure esistenti) con relativa criticità e dipendenze.
> 4. Analisi dei rischi: stima e ordinamento delle minacce per importanza (in base a impatto, frequenza e trattabilità) per guidare la scelta delle contromisure.
> 5. Contromisure (o Piano di rientro / Risposta agli incidenti / BCP-DRP): definizione delle soluzioni scelte valutate per efficacia (rischio residuo) e costi (TCO), unitamente alla pianificazione temporale (roadmap) e alle responsabilità di attuazione.
>
> **Fonti:** `057_pianificazione.pdf`

### 4. Birthday attack. Descrivi il birthday attack per gli hash crittografici. In particolare, descrivi obiettivo dell’attacco, principio statistico su cui è basato e impatto sulle tecniche di firma digitale. Obiettivo.

> **Risposta**
>
> L'obiettivo del birthday attack è violare la proprietà di strong collision resistance di una funzione hash crittografica, ovvero trovare due messaggi distinti m1= m2 che producano lo stesso valore hash h(m1) = h(m2).
>
> **Fonti:** `090_cryptographicMethods.pdf`

Principio statistico su cui si basa.
> **Risposta**
>
> Si basa sul paradosso del compleanno: la probabilità che in un insieme di elementi estratti casualmente da un codominio di cardinalità N vi sia almeno una collisione cresce molto più rapidamente dell'intuizione, raggiungendo circa il 50% già con circa 1.2 * sqrt(N) elementi (nel caso dei 365 giorni dell'anno bastano 23 persone). Per una funzione hash con output a b bit (N = 2^b), la complessità per trovare una collisione si riduce quindi da 2^b a circa 2^(b/2) operazioni.
>
> **Fonti:** `090_cryptographicMethods.pdf`

Impatto sulla firma digitale.
> **Risposta**
>
> Poiché la firma digitale moderna cifra con la chiave privata l'hash del documento [h(m)] anziché l'intero documento, un attaccante può generare due famiglie di circa 1.2 * sqrt(N) varianti sintatticamente minime di due documenti dal significato opposto (uno lecito m1 e uno fraudolento m2) fino a trovarne una coppia con lo stesso hash h(m1) = h(m2). Facendo firmare alla vittima il documento lecito m1, la firma digitale risulterà matematicamente valida anche per il documento fraudolento m2, rendendo necessario l'uso di funzioni hash con output sufficientemente lungo (es. SHA-2/SHA-3).
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 5. Gli attacchi al login possono essere classificati in on-line (in cui il prompt di login è accessibile via rete) e off-line (in cui il database utenti/password è disponibile in locale all’attaccante con gli hash delle password). Compila la seguente tabella.

```text
                            On-line                                 Off-line
```

Che contromisure
suggerisci per i due
tipi di attacchi?

Quali sono secondo
te le criticità o
difficoltà principali
per l’attaccante?

Quali sono secondo
te le criticità o
difficoltà principali
per chi deve
mitigare il rischio
di un tale tipo di
attacchi?
> **Risposta**
>
> - Contromisure — On-line: logging dei tentativi di login, introduzione di ritardi (fissi o a crescita esponenziale) dopo ogni tentativo fallito, blocco (lock) temporaneo o permanente dell'account dopo un numero massimo di errori, e scelta di password non prevedibili.
> - Contromisure — Off-line: controllo di accesso stretto sul database utenti per impedirne la lettura, difesa in profondità mediante hashing crittografico con salting univoco per utente (contro le rainbow tables) e adozione di password robuste (proactive password selection) contro il brute force.
> - Criticità/difficoltà per l'attaccante — On-line: velocità molto limitata dei tentativi (da poche a qualche migliaio di password al secondo), elevata visibilità nei log e blocco rapido dell'account o rallentamento imposto dal sistema.
> - Criticità/difficoltà per l'attaccante — Off-line: deve prima ottenere l'accesso al database degli utenti/hash; in presenza di salting e password robuste, le rainbow tables risultano inutilizzabili e il brute force richiede enormi risorse computazionali.
> - Criticità/difficoltà per chi mitiga — On-line: il prompt è esposto via rete senza richiedere il furto del DB; configurazioni troppo rigide (es. lock permanente o regole password eccessive) possono impattare l'usabilità o facilitare il blocco involontario/malevolo di account legittimi.
> - Criticità/difficoltà per chi mitiga — Off-line: una volta sottratto il DB non è più possibile fermare o rallentare i tentativi, che l'attaccante può eseguire in parallelo ad altissima velocità (miliardi di password/sec con GPU/cloud); occorre proteggere sia il file del DB sia tutti i processi privilegiati che vi accedono (es. passwd).
>
> **Fonti:** `070_systemSecurity.pdf`, `090_cryptographicMethods.pdf`

### 6. Considera la tecnologia blockchain che è alla base di bitcoin. Rispondi alle seguenti domande sull’algoritmo di consenso noto come “proof of work”.

#### 6.1. Cosa deve riuscire a fare un nodo per aggiungere un blocco alla blockchain

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Da che cosa si capisce che un certo nodo della rete è d’accordo circa un certo stato della blockchain?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Se un attaccante ha più del 50% della potenza di calcolo della rete, che attacco (o attacchi) può instaurare?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 17.07.2019

*File originale: `exams/sicurezza_2019-07-17.pdf`*

### 1. SQL injection.

#### 1.1. Spiega brevemente in cosa consiste una vulnerabilità di tipo SQL injection e fai un esempio mostrando anche una architettura di un sistema che può essere vulnerabile a SQL injection.

spiegazione SQL injection
> **Risposta**
>
> Una SQL Injection (SQLi) è una vulnerabilità lato server che insorge quando dati non fidati forniti dall'utente vengono concatenati direttamente all'interno di una query SQL inviata a un DBMS relazionale. Poiché il database non distingue tra sintassi originale della query e dati in ingresso, l'input può alterare la logica della query (es. bypass del login, estrazione di dati tramite UNION o tecniche blind/time-based) compromettendo riservatezza, integrità e disponibilità.
>
> **Fonti:** `02_Command_and_Code_Injections.pdf`, `04_SQL_Injection.pdf`

esempio con architettura
> **Risposta**
>
> Architettura tipica: un client (browser) invia richieste HTTP con parametri (es. form di login via POST o ricerca via GET) a un web server con backend applicativo (es. PHP), il quale costruisce una stringa SQL concatenando direttamente il parametro ricevuto e la invia a un server DBMS relazionale (es. MySQL). Esempio: in una query costruita come `SELECT * FROM users WHERE email = '<input_email>' AND password = '<input_pass>'`, inserendo nel campo email un apice singolo seguito da una condizione logica sempre vera (tautologia) e da un commento SQL che annulla il controllo sulla password, la clausola WHERE risulta vera per tutti i record consentendo il bypass dell'autenticazione.
>
> **Fonti:** `01_HTTP_HTML_Web Security.pdf`, `04_SQL_Injection.pdf`

#### 1.2. Supponi di voler fare un vulnerability assessment su una form di un sito web. Come procedi per verificare l’esistenza di vulnerabilità SQL injection?

> **Risposta**
>
> Nell'ambito di un vulnerability assessment manuale (necessario soprattutto su applicazioni web custom, dove gli scanner automatici basati su firme note sono inefficaci), si inviano nei campi della form caratteri con significato sintattico in SQL (probing con apice singolo, doppi apici, barra inversa, backtick) osservando se il server restituisce errori di sintassi SQL. Se gli errori non sono visibili, si verificano differenze comportamentali/contenutistiche della pagina con condizioni booleane vere/false (Blind SQLi) oppure si misura l'eventuale ritardo nella risposta usando funzioni temporali come sleep() (Time-Based SQLi).
>
> **Fonti:** `04_SQL_Injection.pdf`, `08_Hardening.pdf`

#### 1.3. Cosa bisogna inserire nel codice per evitare che un sito sia vulnerabile a SQL injection?

> **Risposta**
>
> La soluzione definitiva consiste nell'usare Prepared Statements (istruzioni parametrizzate, ad esempio tramite PDO in PHP con `prepare()`, `bindParam()` ed `execute()`), che separano a livello di protocollo lo scheletro della query SQL (con segnaposto) dai dati utente, impedendo che questi ultimi modifichino l'albero sintattico della query. In alternativa o in combinazione si possono adottare framework ORM (es. Doctrine, Hibernate, SQLAlchemy), che generano automaticamente query parametrizzate; l'escaping manuale è invece sconsigliato per il rischio di omissioni e bypass con codifiche multibyte.
>
> **Fonti:** `04_SQL_Injection.pdf`

### 2. Controllo di accesso in UNIX.

#### 2.1. EUID vs. UID.

> **Risposta**
>
> In UNIX ogni processo possiede credenziali tra cui UID (User ID reale), che serve a tracciare quale utente ha lanciato il processo, ed EUID (Effective User ID), che è l'identificatore effettivamente utilizzato dal kernel per eseguire il controllo di accesso alle risorse. Di norma UID ed EUID coincidono, salvo casi particolari come l'esecuzione di programmi con il bit set-user-id (suid) attivo.
>
> **Fonti:** `072_systemSecurityUnix.pdf`

#### 2.2. Cosa distingue i processi privilegiati in UNIX? ad esempio quelli di root (ma non solo).

> **Risposta**
>
> In UNIX un processo è privilegiato quando ha EUID = 0 (ovvero gira "come root"); su tali processi il kernel non impone alcuna limitazione di controllo di accesso. Un processo può inoltre acquisire privilegi specifici (anche diversi da root, associati a un utente o gruppo dedicato) tramite i bit speciali suid/sgid o mediante delega con sudo.
>
> **Fonti:** `072_systemSecurityUnix.pdf`

#### 2.3. Set-user-id bit, cosa è e quando si usa?

> **Risposta**
>
> Il bit Set-User-ID (suid) è un bit speciale dei permessi associati all'inode di un file eseguibile che fa sì che il processo lanciato venga eseguito con EUID pari al proprietario dell'eseguibile stesso, indipendentemente dall'utente che lo ha avviato. Si usa come meccanismo di delega a controllore (per risolvere il problema dell'"impossible access") quando un utente normale deve poter compiere un'operazione controllata che richiede privilegi maggiori (es. `passwd`, `ping`, `sudo`), senza dover concedere accesso diretto alle risorse o pieni poteri di root.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `072_systemSecurityUnix.pdf`

#### 2.4. Elenca tre cose che un processo privilegiato può fare che un normale processo non può fare.

> **Risposta**
>
> Un processo privilegiato (EUID = 0) può compiere azioni precluse ai processi non privilegiati, tra cui:
> 1. Operare senza limiti sul filesystem, inclusa la modifica dei permessi e del proprietario di qualunque file (mentre un processo normale può farlo solo sui propri file).
> 2. Utilizzare raw socket (es. per ping) e fare binding su porte di rete well-known inferiori a 1024, oltre ad amministrare interfacce di rete/routing e abilitare la modalità promiscua.
> 3. Cambiare le proprie credenziali verso un'utenza arbitraria (necessario per il processo di login), oppure inviare segnali/ptrace a processi di qualunque utente, montare filesystem, caricare moduli del kernel o eseguire reboot/chroot.
>
> **Fonti:** `072_systemSecurityUnix.pdf`

### 3. Discuti brevemente i principi di progettazione “isolamento” e “semplicità”. Tra loro c’è una sinergia o un antagonismo? Spiega.

isolamento
> **Risposta**
>
> L'isolamento (o confinamento) consiste nel separare soggetti e oggetti in zone di sicurezza distinte limitando comunicazione e condivisione di risorse, per frenare la propagazione degli incidenti (es. malware), contenere soggetti vulnerabili o proteggere soggetti critici e ridurre i single point of failure.
>
> **Fonti:** `059_designPrinciples.pdf`

semplicità
> **Risposta**
>
> La semplicità di progetto consiste nel ridurre il numero di elementi, interazioni, linee di codice e complessità di interfacce, protocolli e gestione, poiché meno punti di errore comportano meno bug, meno errori di configurazione e una manutenzione più rapida.
>
> **Fonti:** `059_designPrinciples.pdf`

sinergia o antagonismo? Spiega.
> **Risposta**
>
> Tra i due principi vi è principalmente un antagonismo: come evidenziato nei principi di progettazione, la semplicità (insieme all'usabilità) è tipicamente in conflitto con gli altri principi di sicurezza, poiché introdurre zone di isolamento, confinamento e meccanismi di separazione aggiunge componenti, regole e complessità architetturale. Solo sul piano gestionale/organizzativo l'isolamento può avere un effetto positivo locale nel semplificare la separazione delle responsabilità, ma rispetto alla semplicità di progetto rimane un compromesso da bilanciare.
>
> **Fonti:** `059_designPrinciples.pdf`

### 4. Considera la rete in figura. Non vi sono nat ed il routing è configurato correttamente. La policy di sicurezza, secondo cui il traffico tra le sedi è filtrato, è espressa dalla matrice di accesso mostrata. Fornisci una configurazione per i firewall di Roma e Milano per realizzare la policy preferibilmente usando la sintassi di netfilter.

```text
                                               14.2.0.0/16
                           firewall     eth1
                   eth2                                           Milano
```

Internet
```text
                                 eth0
                                                                                  A   Roma1    Roma2    Milano   Internet
                                                              …

                                                                           Da
                                                                           Roma1       -----     Q                  Q
                    firewall     eth0
                                               14.1.0.0/16
                                                                           Roma2         R      -----     Q
                                      eth1
                                                                  Roma1    Milano                 R      -----
                                        eth2                               Internet     R                         -----
                                                14.3.0.0/16
                                                             Roma2
```

Roma

Milano
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 5. Perfect forward secrecy (PFS).

#### 5.1. Cosa garantisce un protocollo dotato di PFS che un normale protocollo non garantisce?

> **Risposta**
>
> Un protocollo dotato di Perfect Forward Secrecy (PFS) garantisce che la compromissione futura delle chiavi a lungo termine (segreti di autenticazione) di una o entrambe le parti non permetta di decifrare il traffico di sessioni passate precedentemente registrato. In un protocollo privo di PFS (dove la chiave di sessione è cifrata con la chiave pubblica a lungo termine), chi registra il traffico cifrato e ottiene in seguito la chiave privata a lungo termine può decifrare retroattivamente tutte le comunicazioni archiviate.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 5.2. Supponi che la polizia debba intercettare una comunicazione tra A e B effettuata con un protocollo dotato di PFS e che la magistratura abbia fornito alla polizia i segreti a lungo termine (cioè le chiavi private) di A e B. Come procede?

> **Risposta**
>
> Con un protocollo PFS la polizia non può decifrare retroattivamente traffico già registrato tramite semplice sniffing passivo, poiché le chiavi effimere delle sessioni passate sono state distrutte. Per intercettare le comunicazioni future a partire dal rilascio del mandato, l'autorità (C) deve eseguire un attacco attivo Man-in-the-Middle in tempo reale: sfruttando le chiavi private a lungo termine di A e B (ottenute ad es. tramite key escrow), C si interpone tra A e B negoziando due sessioni PFS distinte (una con A spacciandosi per B, e una con B spacciandosi per A, firmando i propri parametri effimeri con le rispettive chiavi private) e agisce da intermediario ("passacarte") decifrando e ricifrando il traffico in transito.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 5.3. Mostra un protocollo di mutua autenticazione e scambio di chiave di sessione dotato di PFS.

```text
              A                                                      B
```

> **Risposta**
>
> Protocollo Diffie-Hellman Effimero autenticato con firma digitale (DHE), con parametri pubblici condivisi p (numero primo grande) e g (generatore), e chiavi a lungo termine asimmetriche certificate di A e B:
> 1. A sceglie un segreto casuale effimero R_A, calcola X = g^{R_A} mod p e invia a B: X, [X]_A (firmato con la chiave privata a lungo termine di A).
> 2. B verifica la firma [X]_A con la chiave pubblica certificata di A, sceglie un segreto casuale effimero R_B, calcola Y = g^{R_B} mod p e invia ad A: Y, [Y]_B (firmato con la chiave privata a lungo termine di B).
> 3. A verifica la firma [Y]_B con la chiave pubblica certificata di B; entrambi calcolano la medesima chiave di sessione S = g^{R_A R_B} mod p (A come Y^{R_A} mod p, B come X^{R_B} mod p).
> 4. Passo essenziale per la PFS: sia A sia B cancellano immediatamente dalla memoria i segreti effimeri R_A e R_B.
> (In alternativa, è possibile usare Ephemeral RSA scambiando chiavi pubbliche effimere firmate con le chiavi a lungo termine e distruggendo le chiavi private effimere dopo il calcolo della chiave di sessione, sebbene sia più oneroso computazionalmente).
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 6. Smart contracts.

#### 6.1. Nel contesto di Bitcoin, descrivi i concetti di locking e unlocking script, le loro possibilità e i loro limiti.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Nel contesto di Ethereum, descrivi il concetto di account, i tipi account, il loro ruolo in rapporto agli smart contract.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Descrivi il ciclo di vita di uno smart contract in Ethereum.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 29.01.2019

*File originale: `exams/sicurezza_2019-01-29.pdf`*

### 1. Sicurezza del codice. Considera il seguente codice C che devi considerare essere eseguito con input non fidato in ambiente Unix.

```text
       int main(int argc, char** argv) {
          char cmd[1000];
          strcpy(cmd, “cp sorgente/“);
          strcat(cmd, argv[1]);
          strcat(cmd, “ destinazione/“);
          strcat(cmd, argv[1]);
          system(cmd);
     }
```

#### 1.1. Elenca le vulnerabilità che pensi siano presenti in questo codice con una breve descrizione del problema.

> **Risposta**
>
> 1. Stack-based Buffer Overflow: `cmd` è un buffer sullo stack di dimensione fissa (1000 byte) e il codice concatena due volte `argv[1]` tramite `strcpy`/`strcat` senza verificare la lunghezza dell'input; un argomento sufficientemente lungo sfora il buffer sovrascrivendo lo stack frame e il Return Pointer, permettendo l'esecuzione di codice arbitrario o il crash del processo.
> 2. Command Injection: la stringa `cmd` costruita concatenando input non fidato (`argv[1]`) viene passata direttamente a `system()`, che invoca una shell del sistema operativo; inserendo metacaratteri di shell (es. `;`, `|`, `&&`, `||`, `$(...)`, backtick), l'attaccante può iniettare ed eseguire comandi arbitrari con i privilegi del processo.
> 3. Path Traversal (File Disclosure / sovrascrittura arbitraria): concatenando `argv[1]` ai prefissi `sorgente/` e `destinazione/` senza sanificare le sequenze di risalita `../`, un attaccante può uscire dalle directory previste e leggere o copiare file arbitrari del filesystem.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`

#### 1.2. Suggerisci delle modifiche al codice per risolvere le vulnerabilità.

> **Risposta**
>
> 1. Eliminare l'invocazione della shell (`system()`): per prevenire la Command Injection alla radice, sostituire `system("cp..")` effettuando la copia del file direttamente tramite funzioni/chiamate native di libreria/filesystem (o eseguendo il programma senza shell).
> 2. Validare rigorosamente `argv[1]` tramite whitelist: verificare che `argv[1]` sia fornito, imporre un limite massimo di lunghezza (per prevenire buffer overflow) e consentire solo caratteri sicuri (es. alfanumerici) escludendo separatori di percorso (`/`, `..`) e metacaratteri di shell, oppure normalizzare il percorso verificando che resti confinato nelle directory `sorgente/` e `destinazione/`.
> 3. Controllare i limiti dei buffer e confinare il processo: evitare copie non controllate su buffer a dimensione fissa controllando esplicitamente la lunghezza prima di scrivere in memoria ed eseguire il programma con privilegi minimi.
>
> **Fonti:** `02_Command_and_Code_Injections.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 2. AAA.

#### 2.1. Per ciascuna A: scrivi il nome per esteso, descrivi brevemente il significato e descrivi una realizzazione tecnologica o un aspetto tecnologico rilevante. - A…..

Descrizione:
Aspetto tecnologico:
- A……
Descrizione:
Aspetto tecnologico:
- A….
Descrizione:
Aspetto tecnologico:
> **Risposta**
>
> - Authentication (Autenticazione):
> Descrizione: fase in cui il sistema accerta l'identità dell'utente associandogli uno User ID (idealmente in relazione 1 a 1 tra persona fisica e User ID per garantire la strict accountability e non invalidare le policy).
> Aspetto tecnologico: verifica di credenziali come username e password, smartcard, impronta digitale o segreto crittografico (es. tramite protocolli come RADIUS o moduli PAM su Linux).
> - Authorization (Autorizzazione):
> Descrizione: eseguita ad ogni richiesta di operazione (accesso) per stabilire se ammettere (allow) o negare (deny) l'operazione richiesta su un oggetto in base alla policy di sicurezza.
> Aspetto tecnologico: realizzata dal meccanismo di access control (es. Reference Monitor nel kernel, ACL sul filesystem o firewall di rete).
> - Accounting / Auditing (Accountability):
> Descrizione: originariamente (RFC 2903) contabilizzazione del consumo di risorse; in sicurezza informatica assume il significato di Auditing/Accountability, ovvero verifica di adeguatezza e riconducibilità delle azioni registrate ai soggetti responsabili.
> Aspetto tecnologico: registrazione (logging) degli eventi di autenticazione, richieste di accesso ed esiti allow/deny, sottoposti a revisione periodica manuale o semi-automatizzata (es. tramite syslog, strumenti di reporting o SIEM).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `06_Linux-Security-Base.pdf`, `070_systemSecurity.pdf`, `08_Hardening.pdf`

#### 2.2. Mostra un diagramma di flusso che esprima come i vari elementi del modello AAA entrano in gioco nel tempo.

> **Risposta**
>
> Ciclo operativo temporale del modello AAA:
> 1. Login (Authentication): l'utente si autentica (evento registrato nei log -> Auditing); se fallisce si ritorna al login, se riesce si ottiene uno User ID e si avvia la sessione.
> 2. Richiesta di accesso: il soggetto richiede un'operazione su un oggetto (evento registrato nei log -> Auditing).
> 3. Controllo di accesso (Authorization): verifica rispetto alla policy di sicurezza (esito allow/deny registrato nei log -> Auditing); se negato (deny) l'operazione viene bloccata e si torna in attesa di nuove richieste, se concesso (allow) si esegue l'accesso alla risorsa (con risultato registrato nei log -> Auditing).
> 4. Ripetizione o Logout: l'utente può effettuare ulteriori richieste di accesso (tornando al punto 2) oppure terminare la sessione con il Logout.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

### 3. Networking. Considera la rete in figura con le configurazioni dei firewall date sotto. Non vi sono nat ed il routing è configurato correttamente.

```text
                                      10.11.1.0/24                               10.11.2.0/24
                                                             firewall
                                Milano1              eth1                 eth2           Milano2

                                                                   eth0

                                  10.22.1.0/24                                      10.22.2.0/24
                                                      firewall     eth0
                                  Roma1                                                  Roma2
                                   eth1   eth2
```

Roma
```text
:FORWARD DROP
-A FORWARD –i eth1 –o eth2 –m state --state NEW –j ACCEPT
-A FORWARD –o eth0 –m state --state NEW –j ACCEPT
-A FORWARD –m state --state ESTABLISHED –j ACCEPT
```

Milano
```text
:FORWARD DROP
-A FORWARD –i eth0 –s 10.22.2.0/24 –m state --state NEW –j ACCEPT
-A FORWARD –m state --state ESTABLISHED –j ACCEPT
```

#### 3.1. Esprimi la policy realizzata dal sistema dei due firewall, con le configurazioni mostrate, compilando la matrice di accesso corrispondente (supponi un comportamento non malevolo degli utenti). Inserisci Q se passa il primo pacchetto (Query), R se passano solo i pacchetti successivi al primo (Response).

```text
                           A               Roma1                 Roma2           Milano1 Milano2
                           Da
                           Roma1           -----
                           Roma2                                 -----
                           Milano1                                               -----
                           Milano 2                                                                -----
```

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 3.2. Supponi che nella rete vi siano utenti malevoli. Date le configurazione di sopra, vedi un modo per aggirare almeno una parte della policy? Descrivi la vulnerabilità e fornisci una soluzione.

vulnerabilità

soluzione
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 4. Hash crittografici.

#### 4.1. Descrivi cosa è un hash crittografico e le sue proprietà tipiche. breve descrizione

> **Risposta**
>
> Una funzione hash crittografica è una trasformazione unidirezionale (message digest) computazionalmente efficiente che associa a un messaggio m di lunghezza arbitraria una stringa h(m) di lunghezza fissa e apparentemente casuale.
>
> **Fonti:** `090_cryptographicMethods.pdf`

lista delle proprietà con una breve descrizione
> **Risposta**
>
> 1. Pre-image resistance (unidirezionalità / non invertibilità): dato un valore hash H, è computazionalmente intrattabile trovare un messaggio m tale che h(m) = H.
> 2. Second pre-image resistance (weak collision resistance): dato un messaggio m e la funzione h, è computazionalmente intrattabile trovare un messaggio diverso m'= m tale che h(m) = h(m').
> 3. Strong collision resistance: data la funzione h, è computazionalmente intrattabile trovare una qualunque coppia di messaggi distinti m= m' tali che h(m) = h(m').
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 4.2. Descrivi la tecnica nota come rainbow tables.

> **Risposta**
>
> Le rainbow tables sono una tecnica per invertire gli hash delle password che realizza un compromesso spazio-tempo intermedio tra il calcolo on-line (tempo O(n), spazio O(1)) e un database precalcolato completo (tempo O(log n), spazio O(n)), riducendo lo spazio a O(n/k) con tempo di ricerca O(k log n). Utilizzano una funzione di riduzione deterministica r (che mappa gli hash nello spazio delle password) per costruire catene di lunghezza k alternando hash e riduzione (`p1 -> h(p1) -> p2=r(h1) ->.. -> hn`), memorizzando in tabella solo la coppia iniziale e finale `(p1, hn)`. Per invertire un hash target g1, si verifica se coincide con un `hn` finale (nel qual caso si rigenera la catena da `p1` fino a trovare la password); altrimenti si applicano iterativamente riduzione e hash fino a k volte per verificare se l'hash compare in posizioni intermedie della catena. Questa tecnica è neutralizzata dal salting.
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 5. Strutture dati autenticate.

#### 5.1. Descrivi la struttura di un Merkle Hash Tree.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.2. La struttura Markle Hash Tree è progettata per contenere dati il cui ordine è dato dal dato stesso, essendo una variante di un albero di ricerca. Supponi di voler autenticare il contenuto dei settori di una partizione di un disco mantenendo l’ordine che questi hanno sul disco. Suggerisci una modo di usare i MHT per questo scopo.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 6. Metodologie.

#### 6.1. Descrivi brevemente i modi in cui si può trattare un rischio illustrando come ciascuno di essi si “muove” (o “non si muove”) in uno schema sul piano impatto-probabilità.

```text
descrizione                                                                            schema

                                                           probabilità

                                                                                                  impatto
```

> **Risposta**
>
> Sul piano impatto-frequenza (o impatto-probabilità) esistono quattro modalità di trattamento di un rischio:
> 1. Accettare: non si intraprende alcuna azione se il rischio è sufficientemente basso (sotto la soglia di accettabilità); il punto sul piano rimane fermo ("non si muove").
> 2. Mitigare la frequenza (probabilità): si adottano contromisure proattive (tecnologiche, procedurali o organizzative, es. firewall) per ridurre la frequenza attesa dell'evento; sul piano il punto si sposta verso il basso (minore probabilità/frequenza a parità di impatto).
> 3. Mitigare l'impatto: si adottano contromisure reattive (es. backup, disaster recovery) o si trasferisce la perdita economica a terzi (es. assicurazione); sul piano il punto si sposta verso sinistra (minore impatto a parità di probabilità/frequenza).
> 4. Evitare: si rinuncia all'attività rischiosa (es. outsourcing o cambio di business); sul piano il rischio viene eliminato del tutto (scompare dal piano / si azzera).
>
> **Fonti:** `057_pianificazione.pdf`

#### 6.2. Descrivi cosa è un Sistema di Gestione della Sicurezza delle Informazioni (SGSI) e di cosa tratta lo standard ISO 27001. Definizione SGSI

ISO27001
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 20.09.2018

*File originale: `exams/sicurezza_2018-09-20.pdf`*

### 1. Spiega brevemente in cosa consiste una vulnerabilità di tipo SQL injection e fai un esempio mostrando anche una architettura di un sistema che può essere vulnerabile a SQL injection.

spiegazione SQL injection
> **Risposta**
>
> La SQL Injection (SQLi) è una vulnerabilità lato server che si verifica quando l'input non fidato fornito dall'utente viene concatenato direttamente nella stringa di una query SQL inviata a un DBMS relazionale. Il DBMS interpreta l'intera stringa come un unico comando SQL, consentendo all'attaccante di alterarne la logica per bypassare controlli di accesso, leggere dati riservati o manipolare il database.
>
> **Fonti:** `04_SQL_Injection.pdf`

esempio con architettura
> **Risposta**
>
> Architettura vulnerabile: un browser invia dati tramite form HTTP (GET o POST) a un web server con applicazione backend (es. PHP), la quale assembla una query SQL concatenando direttamente i parametri utente e la trasmette a un server database relazionale (es. MySQL). Esempio: se il backend costruisce `SELECT * FROM users WHERE email = '<email>' AND password = '<password>'`, fornendo nel campo email un apice per chiudere la stringa, una condizione sempre vera e un commento SQL per ignorare la verifica della password, la query restituisce gli utenti della tabella permettendo l'autenticazione senza password.
>
> **Fonti:** `01_HTTP_HTML_Web Security.pdf`, `04_SQL_Injection.pdf`

### 2. Discuti brevemente i principi di progettazione “minimalità dei diritti” e “usabilità”. Tra loro c’è una sinergia o un antagonismo? Spiega. minimalità dei diritti

> **Risposta**
>
> La minimalità dei diritti (Least Privilege) prevede di concedere a ogni soggetto esclusivamente i diritti strettamente necessari allo svolgimento dei propri compiti e per il solo tempo necessario, preferendo whitelist a blacklist e assegnando i permessi per ruolo (RBAC).
>
> **Fonti:** `059_designPrinciples.pdf`

usabilità
> **Risposta**
>
> L'usabilità (accettabilità psicologica) stabilisce che i meccanismi di sicurezza non devono risultare eccessivamente invasivi o scomodi per gli utenti, altrimenti questi abbandoneranno il sistema o cercheranno modi per aggirare i controlli.
>
> **Fonti:** `059_designPrinciples.pdf`

sinergia o antagonismo? Spiega.
> **Risposta**
>
> Tra minimalità dei diritti e usabilità vi è un antagonismo: limitare in modo stretto i permessi di ciascun utente introduce vincoli, richieste di autorizzazione e ostacoli operativi che riducono la comodità d'uso, motivo per cui l'usabilità entra in conflitto con la minimalità dei diritti (e con la maggior parte degli altri principi di sicurezza) e richiede un bilanciamento.
>
> **Fonti:** `059_designPrinciples.pdf`

### 3. Chiavi simmetriche

#### 3.1. Quali sono i motivi per cui è consigliabile cambiare una chiave simmetrica anche se non è stata rivelata ad alcuno.

> **Risposta**
>
> È consigliabile cambiare periodicamente una chiave simmetrica per contrastare il deterioramento della chiave: cifrare grandi quantità di messaggi con la stessa chiave facilita la crittoanalisi statistica (es. known-plaintext o chosen-plaintext) e aumenta la probabilità di compromissione nel tempo. Inoltre, la rotazione limita il raggio d'impatto (compartimentazione del danno) nel caso in cui una singola chiave venga compromessa.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

#### 3.2. Se volessimo generare una nuova chiave simmetrica casualmente, che precauzioni dovremmo prendere nella scelta del generatore di numeri pseudo-casuali e nel suo utilizzo?

> **Risposta**
>
> Nella scelta del generatore occorre utilizzare un CSPRNG (Cryptographically Secure PRNG) che garantisca la non predicibilità (impossibilità computazionale di predire il bit successivo conoscendo i precedenti, ad esempio basato su funzioni hash one-way), evitando generatori statistico-scientifici standard come `rand()`. Nell'utilizzo occorre inizializzare il CSPRNG con un seed segreto ad alta entropia e spazio ampio generato da un True Random Number Generator (TRNG software o hardware come TPM), evitando seed pubblici, predicibili (es. Real-Time Clock o uptime del sistema) o di dimensione ridotta.
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 3.3. Che cosa significa key-rollover? fornisci un esempio di come si possa fare key rollover. key-rollover.

> **Risposta**
>
> Il key-rollover è la procedura di sostituzione e rotazione periodica della chiave simmetrica operativa (ad esempio all'interno di sessioni di lunga durata o ad alto volume di traffico) per evitare il deterioramento crittografico della chiave.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

esempio
> **Risposta**
>
> Le parti negoziano inizialmente un Master Secret M che non viene mai usato direttamente per cifrare i dati. A intervalli regolari (o superata una soglia di dati), derivano nuove chiavi operative transitorie K_1, K_2,.., K_i mediante una funzione hash/KDF unidirezionale, ad esempio `K_i = h(i | M)` oppure `K_i = h(K_{i-1} | M)`: anche se una chiave K_i viene compromessa, l'unidirezionalità dell'hash impedisce di risalire a M.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 4. Attacchi DDoS e contromisure.

#### 4.1. Syn-flood. Che tipo di traffico viene inviato sulla rete? Perché tale traffico è un problema per il ricevente?

descrizione del traffico
> **Risposta**
>
> Viene inviato un flusso massiccio di pacchetti TCP SYN con indirizzi IP sorgente spoofati casuali; l'attaccante non ha bisogno di ricevere i SYN+ACK di risposta.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

effetti sul ricevente
> **Risposta**
>
> Alla ricezione di ogni SYN il server alloca i buffer di memoria per la connessione, invia SYN+ACK e attende l'ACK fino al timeout; l'accumulo di connessioni mezze aperte esaurisce le risorse del server rendendo il servizio indisponibile.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

#### 4.2. Syn-proxy. Come agiscono? che vantaggio abbiamo ad adottarli? come agiscono

> **Risposta**
>
> Il SYN-proxy intercetta i pacchetti SYN diretti al server e risponde direttamente con SYN+ACK senza inoltrarli al server; solo alla ricezione di un ACK valido (che conferma che l'IP sorgente non è spoofato) stabilisce una sessione TCP con il server facendo da proxy tra le due connessioni.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

vantaggi
> **Risposta**
>
> Impedisce che il traffico SYN spoofato raggiunga e saturi il server, scalando efficacemente sulle connessioni mezze aperte poiché mantiene uno stato ridotto (solo IP e numeri di sequenza).
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 4.3. Descrivi la contromisura nota come Syn-cookies.

> **Risposta**
>
> I SYN-cookies permettono al server (o al SYN-proxy) di rispondere ai pacchetti SYN senza allocare stato per le connessioni mezze aperte, codificando lo stato nel TCP sequence number del SYN+ACK firmato tramite un segreto locale s. Quando il client legittimo restituisce il sequence number incrementato di 1 nell'ACK, il server verifica la firma e apre la connessione; ciò consente di scalare arbitrariamente, pur con i limiti dello spazio a 32 bit del sequence number e del supporto ridotto a opzioni TCP e MSS.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

### 5. Bitcoin, transazioni, UTXO.

#### 5.1. Descrivi la struttura di una transazione, cosa sono gli UTXO e da dove vengono i fee per i miners legati a quella transazione. struttura e UTXO

fee
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.2. Quando una transazione spende dei bitcoin cosa fornisce per provare che chi ha creato la transazione è il proprietario dei bitcoin? Spiega.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 6. Gli attacchi al login possono essere classificati in on-line (in cui il prompt di login è accessibile via rete) e off-line (in cui il database utenti/password è disponibile in locale all’attaccante con gli hash delle password). Compila la seguente tabella.

```text
                            On-line                                 Off-line
```

Che contromisure
suggerisci per i due
tipi di attacchi?

Quali sono secondo
te le criticità o
difficoltà principali
per l’attaccante?

Quali sono secondo
te le criticità o
difficoltà principali
per chi deve
mitigare il rischio
di un tale tipo di
attacchi?
> **Risposta**
>
> - Contromisure — On-line: logging dei tentativi, ritardo dopo ogni tentativo (o a crescita esponenziale), blocco (lock) dell'account dopo un numero massimo di tentativi falliti e password non prevedibili.
> - Contromisure — Off-line: controllo di accesso stretto sul database utenti, hashing crittografico con salting univoco (contro rainbow tables) e password robuste (proactive password selection) contro il brute force.
> - Criticità/difficoltà per l'attaccante — On-line: velocità di tentativo bassa (poche password/sec, al più migliaia), tracciabilità nei log e blocco facile tramite configurazione del sistema.
> - Criticità/difficoltà per l'attaccante — Off-line: necessità di sottrarre preventivamente il database degli utenti; salting e password robuste vanificano le rainbow tables e rendono computazionalmente costoso il brute force.
> - Criticità/difficoltà per chi mitiga — On-line: non richiede furto del DB ed è esposto via rete; occorre bilanciare contromisure restrittive (es. lock account o policy password) con l'usabilità.
> - Criticità/difficoltà per chi mitiga — Off-line: dopo la sottrazione del DB non è possibile frenare i tentativi paralleli ad altissima velocità (miliardi di password/sec con GPU/cloud); occorre proteggere sia il DB sia i processi privilegiati che vi accedono (es. passwd).
>
> **Fonti:** `070_systemSecurity.pdf`, `090_cryptographicMethods.pdf`

---

## Appello del 23.07.2018

*File originale: `exams/sicurezza_2018-07-23.pdf`*

### 1. Spiega brevemente in cosa consiste una vulnerabilità di tipo buffer overflow sullo stack. Spiega inoltre due tra le varie difficoltà che si incontrano nello sfruttamento di tale tipo di vulnerabilità. Eventualmente aiutati con degli schemi se ritieni opportuno.

spiegazione vulnerabilità
> **Risposta**
>
> Una vulnerabilità di buffer overflow sullo stack (stack smashing) si verifica quando in un buffer allocato sullo stack vengono scritti più dati di quanti ne possa contenere (ad esempio in C/C++, che non controllano di default i limiti dei buffer). Poiché lo stack cresce verso indirizzi bassi mentre la scrittura nel buffer procede verso indirizzi crescenti, l'overflow sovrascrive le variabili locali adiacenti, l'EBP e infine il Return Pointer (RP) dello stack frame con un indirizzo scelto dall'attaccante (fake RP), così che al termine della funzione (`ret`) l'esecuzione venga rediretta verso codice arbitrario iniettato (payload) o causi il crash del processo.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

spiegazione difficoltà 1
> **Risposta**
>
> Conoscenza della posizione e del valore esatto del Return Pointer (RP): l'attaccante non conosce esattamente l'offset del RP rispetto all'inizio del buffer né l'indirizzo assoluto del buffer in memoria (che varia con configurazione, ambiente e ASLR); concettualmente si affrontano sfruttando l'allineamento delle parole (replicazione del fake RP) e l'uso di sequenze NOP (NOP sled) per ampliare l'intervallo di entry point validi.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

spiegazione difficoltà 2
> **Risposta**
>
> Caratteri proibiti nell'input e terminazione regolare della funzione: funzioni di lettura/copia standard come `scanf()` o `strcpy()` si interrompono in presenza di spazi, tabulazioni, newline o byte nulli (`0x00`), impedendo l'inserimento diretto di tali byte nell'input; inoltre, se tra il buffer e il RP vi sono variabili locali sovrascritte in modo errato, la funzione può andare in crash prima di raggiungere l'istruzione `ret` (altre difficoltà includono l'assenza di indirizzamento relativo ai dati su x86, il rilevamento/indisponibilità del server e le protezioni come Canaries, NX e ASLR).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 2. Discuti brevemente i principi di progettazione “defence in depth” e “semplicità”. Tra loro c’è una sinergia o un antagonismo? Spiega. defence in depth

> **Risposta**
>
> Il principio di Defence in Depth (layered security) consiste nel ripartire il budget su più contromisure attive contemporaneamente e con modalità operative diverse (eterogeneità di fini, es. MFA, firewall, antivirus, IDS in serie) anziché affidarsi a una singola difesa.
>
> **Fonti:** `059_designPrinciples.pdf`

semplicità
> **Risposta**
>
> Il principio di semplicità di progetto consiste nel ridurre il numero di elementi, interazioni, linee di codice e complessità di interfacce, protocolli e gestione, poiché meno componenti implicano meno bug, meno errori di configurazione e manutenzione più rapida.
>
> **Fonti:** `059_designPrinciples.pdf`

sinergia o antagonismo? Spiega.
> **Risposta**
>
> Tra defence in depth e semplicità vi è un netto antagonismo: introdurre più strati di difesa e meccanismi eterogenei contemporanei aumenta inevitabilmente il numero di componenti, interazioni e configurazioni da gestire, entrando direttamente in conflitto con la semplicità di progetto.
>
> **Fonti:** `059_designPrinciples.pdf`

### 3. Certificati

#### 3.1. Che cosa è un certificato, quali sono i suoi campi più importanti, e come viene usato nell’ambito della firma elettronica. desrizione

> **Risposta**
>
> Un certificato digitale è un documento firmato digitalmente da un'autorità fidata (issuer / Certification Authority) che attesta in modo verificabile l'associazione tra una chiave pubblica e un determinato "nome" riconducibile in modo univoco a un soggetto reale (subject).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

campi
> **Risposta**
>
> In un certificato standard X.509v3 i campi più importanti sono: Version, Serial Number (ID univoco usato per le revoche), Signature Algorithm, Issuer (nome X.500 della CA emittente), Validity (date Not Before e Not After), Subject (nome X.500 del titolare, incluso il Common Name CN), Subject Public Key Info (algoritmo e valore della chiave pubblica del subject), firma digitale della CA ed eventuali X509v3 Extensions (es. Usage / Basic Constraints CA:TRUE e Name Constraints).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

uso nella firma elettronica
> **Risposta**
>
> Nella firma elettronica (digitale), il firmatario firma l'hash del documento con la propria chiave privata (`[h(m)]`); il verificatore usa il certificato digitale (validandone la catena di fiducia fino a una trust anchor, la validità temporale e l'assenza di revoca) per ottenere con certezza la chiave pubblica autentica del firmatario ed evitare attacchi di impersonamento o MitM, verificando così autenticità, integrità e non ripudio del documento.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `095_1_cryptographicApplications_PKI.pdf`

#### 3.2. Descrivi il concetto di certification authority e i suoi compiti.

> **Risposta**
>
> Una Certification Authority (CA) è un'organizzazione/entità fidata (dotata di procedure rigorose e strumenti tecnologici) che emette certificati digitali firmandoli con la propria chiave privata su richiesta dei subject. I suoi compiti principali sono: verificare rigorosamente l'identità del subject (accertando la corrispondenza col nome dichiarato ed evitando nomi simili ingannevoli), verificare che il richiedente possieda effettivamente la chiave privata corrispondente alla chiave pubblica (tramite la firma sulla CSR), emettere e firmare i certificati, eventualmente delegare altre CA o Registration Authority controllandone il rigore, e gestire le revoche pubblicando periodicamente le CRL o operando server OCSP.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 3.3. Descrivi i concetti di validità e revoca di un certificato.

> **Risposta**
>
> - Validità temporale: poiché la probabilità che una chiave privata venga compromessa cresce nel tempo ("deterioramento" della chiave), ogni certificato contiene un intervallo di validità (`Not Before` - `Not After`) che il verifier ha l'onere di controllare su tutta la catena di certificati.
> - Revoca: se una chiave privata viene compromessa prima della scadenza naturale del certificato, il subject deve chiederne immediatamente la revoca alla CA e il verifier deve controllare che nessun certificato della catena sia stato revocato; la revoca è gestita tramite CRL (Certificate Revocation List, liste firmate emesse periodicamente dalla CA con timestamp e Serial Number dei certificati revocati) oppure interrogando un server di revoca on-line in tempo reale tramite protocollo OCSP.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

### 4. Access control nei sistemi operativi.

#### 4.1. Che cosa significa access control.

> **Risposta**
>
> L'access control (controllo di accesso) è il meccanismo eseguito dal kernel del sistema operativo (fase di Authorization del modello AAA) ogni volta che un processo (soggetto) richiede tramite system call di eseguire un'operazione su una risorsa (oggetto), confrontando credenziali del processo, permessi della risorsa e operazione richiesta rispetto alla policy di sicurezza per decidere se consentire (allow) o negare (deny) l'accesso.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `070_systemSecurity.pdf`

#### 4.2. Cosa è e che caratteristiche ha un reference monitor (o security kernel)? Perché è utile averlo? Cosa è.

> **Risposta**
>
> Il Reference Monitor (o Security Kernel) è il componente del sistema operativo deputato a eseguire il controllo di accesso (fase di Authorization) su tutte le richieste dei processi.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

Caratteristiche
> **Risposta**
>
> Deve possedere tre caratteristiche essenziali: 1) Mediazione completa (invocato ad ogni richiesta di accesso); 2) A prova di intrusione / tamperproof (idealmente privo di vulnerabilità e non aggirabile/alterabile); 3) Abbastanza piccolo da essere verificabile (assurance).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

Perché è utile averlo
> **Risposta**
>
> Centralizzare e isolare il controllo di accesso in un componente piccolo, verificabile e non aggirabile permette di garantire formalmente (assurance) il rispetto delle politiche di confinamento (come richiesto da certificazioni quali TCSEC >= B2), impedendo che bug o accessi non mediati nel resto del sistema operativo violino la policy.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 4.3. Descrivi struttura e semantica dei permessi dei file in unix e il loro ruolo nell’access control.

> **Risposta**
>
> In Unix ogni file o directory è rappresentato da un inode che memorizza tre triplette di permessi `rwx` — relative a `user` (proprietario), `group` (gruppo) e `others` (altri) — più tre bit speciali (`suid`, `sgid`, `sticky`). Semantica: sui file `r` = lettura, `w` = scrittura/modifica, `x` = esecuzione; sulle directory `r` = lettura elenco file (readdir), `w` = creazione/cancellazione di hardlink/file o sottodirectory nella directory, `x` = search (attraversamento della directory nei pathname). Ruolo nell'access control: per i processi non privilegiati (EUID= 0), il kernel richiede `x` su tutte le directory attraversate nel pathname e poi controlla in modo esclusivo UNA sola tripletta in base alle credenziali del processo (`user` se UID risorsa == EUID, altrimenti `group` se GID risorsa == EGID o nei supplementary groups, altrimenti `others`), verificando il permesso richiesto all'apertura del file o all'esecuzione della system call.
>
> **Fonti:** `072_systemSecurityUnix.pdf`

### 5. Firewall statefull.

#### 5.1. Descrivi le caratteristiche di un firewall statefull.

> **Risposta**
>
> Un firewall stateful (a livello L3+L4) tiene traccia dello stato delle connessioni (identificate tipicamente dalla quadrupla `<saddr, sport, daddr, dport>` o dalla coppia `<saddr, daddr>`), distinguendo il primo pacchetto (`NEW`, che crea la connessione anche per protocolli come UDP/ICMP) dai pacchetti successivi (`ESTABLISHED`). Consente di scrivere regole dipendenti dallo stato (semplificando le policy domanda-risposta), verifica la correttezza del protocollo (es. SYN ammesso solo su connessioni nuove) e può modificare il traffico per applicare contromisure (es. anti-SYN flood).
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 5.2. Che problemi nascono quando si intende replicare un firewall statefull per suddividere il carico e aumentare la disponibilità? Eventualmente aiutati con uno schema.

> **Risposta**
>
> In un cluster di firewall stateful, poiché ciascun firewall mantiene in memoria lo stato delle connessioni attive, se i load balancer distribuiscono i pacchetti in modo indipendente o casuale, i pacchetti di andata e di ritorno della medesima connessione possono finire su firewall diversi, che non riconoscendone lo stato li scarterebbero. Per risolvere il problema esistono due approcci, entrambi con criticità: 1) Condivisione dello stato tra tutti i firewall tramite un collegamento dedicato e protocolli proprietari ad-hoc; 2) Nessuna condivisione dello stato, coordinando i load balancer affinché entrambi i versi di una connessione raggiungano sempre lo stesso firewall — o tramite load balancer con memoria (che richiede RAM/cache costosa at wire speed) oppure tramite algoritmo deterministico speculare senza memoria (`hash(src_ip, dest_ip)` sul LB esterno e `hash(dest_ip, src_ip)` su quello interno), che però incontra difficoltà con protocolli multi-sessione come FTP le cui connessioni correlate possono essere instradate su firewall diversi.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 5.3. Una configurazione full high-availability di un cluster di firewall con suddivisione di carico in cui non ci sia un single point of failure, neanche per gli elementi di rete accessori (switch, router, etc.).

> **Risposta**
>
> Per ottenere una configurazione Full High Availability priva di qualsiasi Single Point of Failure (SPOF) occorre ridondare TUTTI gli elementi dell'architettura: molteplici firewall in cluster attivo (con load balancing), load balancer/router ridondati su entrambi i lati, switch ridondati con collegamenti incrociati e collegamenti ridondati verso più ISP. Per la riconfigurazione automatica (fail-over) in caso di guasto si utilizzano protocolli di routing a convergenza rapida come OSPF (~200 ms) eseguiti su load balancer e firewall (preferibili a soluzioni L2 come 802.1w RSTP, più lente, ~1 s); l'architettura comporta maggiori costi CapEx e OpEx (apparati, complessità, alert, manutenzione), giustificati quando il costo atteso delle penali SLA per downtime supera il costo della soluzione HA.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

### 6. Merkle Hash Trees (MHT).

#### 6.1. Descrivi la struttura di un MHT.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Descrivi come è fatta la prova di esistenza di un elemento in un MHT.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Descrivi una applicazione dei MHT definendo chiaramente: le varie entità in gioco, chi si fida di chi e gli obiettivi in termini di sicurezza.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 09.02.2018

*File originale: `exams/sicurezza_2018-02-09.pdf`*

### 1. Spiega brevemente in cosa consiste l’attacco cross-site scripting persistente e fai un esempio.

spiega
> **Risposta**
>
> Il Cross-Site Scripting persistente (Stored XSS) è una vulnerabilità lato client in cui dati malevoli contenenti codice JavaScript forniti dall'attaccante vengono salvati stabilmente lato server (es. in un database, nei commenti di un forum o in un log) e poi restituiti senza sanificazione o codifica HTML a tutti gli utenti che visitano la pagina. Il browser di ogni vittima esegue lo script nel contesto della stessa origine del sito legittimo (aggirando la Same Origin Policy dall'interno), permettendo ad esempio il furto di cookie di sessione non `HttpOnly`, l'esfiltrazione di dati dal DOM o l'esecuzione di azioni per conto dell'utente, senza dover inviare alcun link alle vittime.
>
> **Fonti:** `05_XSS_CSRF.pdf`

esempio
> **Risposta**
>
> Un attaccante pubblica un commento su un blog o forum che non applica HTML Entity Encoding (es. `htmlspecialchars()` o template engine con auto-escaping), inserendo un tag `<script>` nel testo del commento. Il server salva il commento nel database e, ogni volta che un utente o un amministratore apre la pagina dell'articolo, il browser riceve il tag `<script>` come parte dell'HTML e lo esegue automaticamente nella sessione autenticata della vittima.
>
> **Fonti:** `05_XSS_CSRF.pdf`

### 2. Discuti brevemente i principi di progettazione “isolamento” e “mediazione completa”. Tra loro c’è una

sinergia o un antagonismo? Spiega.
isolamento
> **Risposta**
>
> L'isolamento (o confinamento) consiste nel separare soggetti e oggetti in zone di sicurezza distinte limitando comunicazione e condivisione di risorse, al fine di frenare la propagazione di incidenti, proteggere componenti critici o contenere soggetti vulnerabili.
>
> **Fonti:** `059_designPrinciples.pdf`

mediazione completa
> **Risposta**
>
> La mediazione completa stabilisce che i permessi di accesso devono essere verificati ad ogni singola richiesta di accesso alle risorse e non soltanto all'inizio della sessione o della transazione.
>
> **Fonti:** `059_designPrinciples.pdf`

sinergia o antagonismo? Spiega.
> **Risposta**
>
> Tra isolamento e mediazione completa vi è una sinergia: i due principi si rafforzano a vicenda (insieme a minimalità dei diritti e default sicuri), perché l'isolamento definisce i confini tra le zone di sicurezza e la mediazione completa garantisce che ogni singolo attraversamento o accesso attraverso tali confini venga sempre controllato senza eccezioni.
>
> **Fonti:** `059_designPrinciples.pdf`

### 3. Perfect forward secrecy (PFS).

#### 3.1. Cosa garantisce un protocollo dotato di PFS che un normale protocollo non garantisce?

> **Risposta**
>
> Un protocollo dotato di Perfect Forward Secrecy (PFS) garantisce che, anche se le chiavi a lungo termine (segreti di autenticazione) di una o entrambe le parti vengono compromesse in futuro, non sia possibile decifrare il traffico delle sessioni passate precedentemente registrato. Un normale protocollo privo di PFS (che cifra la chiave di sessione con la chiave a lungo termine) non offre questa protezione, poiché la compromissione futura della chiave a lungo termine espone tutto il traffico archiviato in passato.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 3.2. Mostra un protocollo di mutua autenticazione e scambio di chiave di sessione dotato di PFS.

```text
             A                                                    B
```

> **Risposta**
>
> Protocollo Diffie-Hellman Effimero autenticato con firma digitale (DHE), con parametri pubblici p (primo grande) e g (generatore) e chiavi asimmetriche a lungo termine certificate:
> 1. A genera un segreto casuale effimero R_A, calcola X = g^{R_A} mod p e invia a B: X, [X]_A.
> 2. B verifica [X]_A con la chiave pubblica certificata di A, genera un segreto casuale effimero R_B, calcola Y = g^{R_B} mod p e invia ad A: Y, [Y]_B.
> 3. A verifica [Y]_B con la chiave pubblica certificata di B; entrambi calcolano la chiave di sessione S = g^{R_A R_B} mod p.
> 4. Sia A sia B distruggono immediatamente R_A e R_B dalla memoria, garantendo la PFS.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 4. Network Intrusion Detection Systems (NIDS).

#### 4.1. Elenca i componenti principali di un NIDS descrivendo brevemente ciascuno di essi.

> **Risposta**
>
> I tre componenti principali di un NIDS sono:
> 1. Sniffer: cattura i pacchetti dal canale di rete (nelle reti switched richiede meccanismi come port mirroring, multi-port mirroring o VLAN mirroring sullo switch).
> 2. Database di firme/regole o anomalie: archivio di pattern di attacchi noti (nei NIDS rule-based, es. Snort) oppure modello statistico del comportamento normale della rete costruito con Machine Learning (nei NIDS anomaly-based).
> 3. Detection Engine (Motore di rilevamento): confronta in modo efficiente i pacchetti/flussi catturati con il database delle firme o valuta le deviazioni dal profilo normale, generando log/alert (o azioni di blocco in modalità IPS).
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

#### 4.2. Descrivi brevemente le problematiche di scalabilità di un NIDS e le tipologie di traffico più critiche.

> **Risposta**
>
> Un NIDS deve elaborare tutto il traffico in transito effettuando per ogni pacchetto un lookup nel database delle firme in RAM; se la banda della porta di mirroring o la CPU del NIDS si saturano, la perdita di pacchetti causa falsi negativi (attacchi non rilevati). Le tipologie di traffico più critiche per il consumo di risorse (CPU e memoria buffer) sono: alti volumi di pacchetti, elevato numero di flussi TCP simultanei (poiché un NIDS stateful deve allocare buffer per ricostruire lo stream TCP), presenza di segmenti TCP fuori sequenza e pacchetti IPv4 frammentati da riassemblare. Per scalare si impiegano cluster di NIDS paralleli con bilanciamento tramite Link Aggregation ("mezza aggregazione") che indirizzi entrambi i flussi di una connessione TCP sullo stesso nodo NIDS.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

#### 4.3. Falsi positivi e falsi negativi: descrivi brevemente cosa sono e che problemi comportano.

> **Risposta**
>
> - Falsi positivi: allarmi generati erroneamente su traffico lecito (particolarmente frequenti nei sistemi anomaly-based). Comportano spreco di risorse di analisi per gli amministratori/SOC e, in modalità IPS (blocco automatico attivo), possono provocare gravi disservizi bloccando traffico legittimo.
> - Falsi negativi: attacchi o intrusioni reali che non vengono rilevati dal NIDS (es. attacchi 0-day nei sistemi rule-based o pacchetti persi per saturazione del NIDS). Comportano il mancato rilevamento di compromissioni reali, lasciando la rete esposta senza allarme.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

### 5. Considera la tecnologia blockchain che è alla base di bitcoin. Rispondi alle seguenti domande sull’algoritmo di consenso noto come “proof of work”.

#### 5.1. Cosa deve riuscire a fare un nodo per aggiungere un blocco alla blockchain

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.2. Da che cosa si capisce che un certo nodo della rete è d’accordo circa un certo stato della blockchain?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.3. Se un attaccante ha più del 50% della potenza di calcolo della rete, che attacco (o attacchi) può instaurare?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 6. Considera la rete in figura. Non vi sono nat ed il routing è configurato correttamente. La policy di sicurezza, secondo cui il traffico tra le sedi è filtrato, è espressa dalla matrice di accesso mostrata. Fornisci una configurazione per i firewall di Roma e Milano per realizzare la policy preferibilmente usando la sintassi di netfilter.

```text
                                               14.2.0.0/16
                           firewall     eth1
                   eth2                                           Milano
```

Internet
```text
                                 eth0
                                                                                  A   Roma1    Roma2    Milano   Internet
                                                              …

                                                                           Da
                                                                           Roma1       -----              Q
                    firewall     eth0
                                               14.1.0.0/16
                                                                           Roma2                -----               Q
                                      eth1
                                                                  Roma1    Milano       R                -----
                                        eth2                               Internet              R                -----
                                                14.3.0.0/16
                                                             Roma2
```

Roma

Milano
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

---

## Appello del 23.06.2017

*File originale: `exams/sicurezza_2017-06-23_6cfu.pdf`*

### 1. PKI e crittografia.

#### 1.1. Descrivi il concetto di certificato in una PKI e i principali campi dei certificati X509.

> **Risposta**
>
> In una PKI, un certificato digitale è un documento firmato digitalmente da una Certification Authority (issuer) che associa in modo verificabile una chiave pubblica a un nome univoco riferito a un soggetto reale (subject). I principali campi di un certificato X.509v3 sono: Version, Serial Number (ID univoco per le revoche), Signature Algorithm, Issuer (nome X.500 della CA), Validity (date Not Before e Not After), Subject (nome X.500 con Common Name CN, che per i server web coincide col nome DNS), Subject Public Key Info (algoritmo e chiave pubblica del subject), firma digitale della CA ed X509v3 Extensions (es. Usage / Basic Constraints CA:TRUE e Name Constraints).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 1.2. Elenca brevemente almeno tre aspetti deboli dell’uso delle PKI nel web. 1. 2. 3.

> **Risposta**
>
> 1. Criticità lato Verifier (browser): i browser spesso ignorano o bypassano il controllo di revoca (CRL/OCSP) con impostazioni permissive per non degradare le prestazioni, talvolta gestiscono in modo non ortodosso scadenze o verifiche, e non è sempre trasparente come vengono selezionate le Trust Anchor preinstallate.
> 2. Conflitto di interesse e opacità delle CA: le verifiche rigorose tutelano il verifier ma hanno costi elevati, mentre la CA vende il certificato al subject che preferisce certificati rapidi ed economici; inoltre il verifier ignora quali controlli effettivi siano stati condotti (e protocolli come ACME verificano solo il possesso del dominio, non l'identità legale).
> 3. Fattore umano e interazione utente-browser: l'utente comune non comprende concetti come CA, CN o certificati, tende a ignorare gli avvisi di sicurezza cliccando "OK" (click-through) e si affida all'icona del lucchetto chiuso senza verificare a chi sia realmente intestato il certificato.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 1.3. Descrivi il concetto di firma elettronica e spiega l’attacco alla firma elettronica che sfrutta il paradosso del compleanno.

> **Risposta**
>
> La firma elettronica (digitale) usa la crittografia asimmetrica e una funzione hash: il firmatario calcola l'hash del documento `H = h(m)` e cifra tale hash con la propria chiave privata producendo `[H]`, che allega al documento `m`; il verificatore ricalcola `H' = h(m)`, decifra `[H]` con la chiave pubblica del firmatario e controlla che `H == H'`, garantendo autenticità, integrità e non ripudio. L'attacco basato sul paradosso del compleanno (birthday attack) sfrutta il fatto che in un codominio hash di dimensione N bastano circa `1.2 * sqrt(N)` varianti (complessità `2^(b/2)` per hash a b bit) per trovare una collisione con alta probabilità: l'attaccante crea due famiglie di ~`1.2 * sqrt(N)` varianti sintattiche minime di un documento lecito m1 e di uno fraudolento m2 finché trova una coppia con `h(m1) = h(m2)`, fa firmare alla vittima il documento lecito m1 e riutilizza la firma `[h(m1)]` come firma matematicamente valida sul documento fraudolento m2.
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 2. Principi di progettazione. Discuti brevemente la sinergia o l’antagonismo tra le seguenti coppie di principi di progettazione visti a lezione.

#### 2.1. Eterogeneità vs. semplicità di progetto

> **Risposta**
>
> Antagonismo: l'eterogeneità di vendor (usare sistemi diversi, es. Windows e Linux, per evitare che un singolo exploit comprometta l'intera infrastruttura) contrasta direttamente con la semplicità di progetto, perché moltiplica gli elementi da configurare e mantenere, aumenta l'onere gestionale e richiede competenze multiple.
>
> **Fonti:** `059_designPrinciples.pdf`

#### 2.2. Usabilità vs. default sicuri

> **Risposta**
>
> Antagonismo: i default sicuri (fail-safe defaults) impongono configurazioni predefinite massimamente restrittive che negano accessi e diritti per default, il che può risultare scomodo e ostacolare gli utenti (es. password di default diverse per ogni istanza), entrando in conflitto con il principio di usabilità.
>
> **Fonti:** `059_designPrinciples.pdf`

#### 2.3. Isolamento vs. mediazioni completa

> **Risposta**
>
> Sinergia: isolamento e mediazione completa si rafforzano reciprocamente, poiché l'isolamento separa soggetti e oggetti in zone di sicurezza limitando le interazioni e la mediazione completa assicura che ogni singolo accesso alle risorse attraverso i confini sia sempre verificato.
>
> **Fonti:** `059_designPrinciples.pdf`

### 3. Autenticazione con password.

#### 3.1. Che significa avere una password “easy-to-guess” (o in altri termini debole)? Fornisci degli esempi di metodi per creare password che pur apparendo non banali risultano comunque “easy-to-guess”.

> **Risposta**
>
> Una password "easy-to-guess" (debole) è una password facilmente prevedibile o individuabile da un attaccante (anche tramite dizionari o regole automatiche di cracking). Secondo la classificazione di Klein, risultano comunque easy-to-guess anche password che appaiono non banali, come: parole di dizionario invertite o modificate con sostituzioni banali di caratteri (es. `e->3`, `o->0`, `s->5/$`), pattern da tastiera, nomi di account/utente/computer, acronimi, targhe, sequenze di sole cifre, password più corte di 6 caratteri, oppure password già usate o troppo simili alle precedenti.
>
> **Fonti:** `070_systemSecurity.pdf`

#### 3.2. Supponi che un account accessibile da Internet abbia una password debole, descrivi l’attacco on-line e le contromisure a livello di configurazione di sistema per ridurre la probabilità di riuscita dell’attacco anche in caso di password debole.

> **Risposta**
>
> Nell'attacco on-line l'attaccante esegue tentativi diretti di login tramite script verso il servizio esposto su Internet senza possedere il database utenti, provando dizionari o brute force a velocità limitata (da poche a qualche migliaio di password al secondo). Le contromisure a livello di configurazione di sistema per bloccare o ridurre drasticamente l'efficacia dell'attacco anche con password debole sono: attivare il logging dei tentativi di login, introdurre un ritardo dopo ogni tentativo fallito, applicare un ritardo a crescita esponenziale e configurare il blocco (lock) temporaneo o permanente dell'account dopo un numero massimo di tentativi falliti.
>
> **Fonti:** `070_systemSecurity.pdf`

#### 3.3. Considera ora l’attacco off-line ad un database di utenti in cui è memorizzato l’hash crittografico di ciascuna password (es. SHA256) senza altra accortezza. Che tecnica può usare un hacker per avere una alta probabilità di invertire l’hash per password anche non-deboli? Descrivila brevemente.

> **Risposta**
>
> In assenza di salting, l'attaccante può utilizzare la tecnica delle rainbow tables, che realizza un compromesso spazio-tempo (spazio O(n/k), tempo O(k log n)) tra ricerca on-line e database precalcolato completo. La tecnica impiega una funzione di riduzione deterministica `r` (che mappa hash in password) per costruire catene di lunghezza k alternando hash e riduzione (`p1 -> h(p1) -> p2=r(h1) ->.. -> hn`), memorizzando solo le coppie `(p1, hn)`: dato un hash target, si controlla se compare tra gli `hn` (rigenerando la catena da `p1` per trovare la password) e, in caso contrario, si applicano iterativamente riduzione e hash fino a k volte; usando tabelle multiple si raggiungono tassi di successo superiori al 90%.
>
> **Fonti:** `070_systemSecurity.pdf`, `090_cryptographicMethods.pdf`

### 4. Vulnerabilità di TCP. Descrivi brevemente i seguenti attacchi a TCP spiegando le rispettive vulnerabilità

#### 4.1. Attacco alla confidenzialità della sessione.

Vulnerabilità
> **Risposta**
>
> Il protocollo TCP (e molti protocolli applicativi su di esso) trasmette i dati in chiaro e senza autenticazione; inoltre, le reti locali (anche se switched) sono vulnerabili ad attacchi di livello 2 come ARP poisoning (poiché ARP è stateless) o MAC flooding.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

Attacco
> **Risposta**
>
> Un attaccante presente su una LAN attraversata dal traffico (o tramite ARP poisoning / MAC flood per deviare o rendere visibile il traffico sullo switch) usa uno sniffer (es. Wireshark, ettercap, dsniff) per intercettare passivamente i pacchetti e ricostruire in chiaro l'intera sessione TCP, leggendo dati e password.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

#### 4.2. DoS tramite TCP Reset

Vulnerabilità
> **Risposta**
>
> Gli header dei pacchetti TCP non sono autenticati (salvo estensioni specifiche come BGP MD5), per cui un host accetta un pacchetto con flag RST purché presenti la quadrupla corretta e un numero di sequenza valido.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

Attacco
> **Risposta**
>
> L'attaccante invia (anche da remoto su Internet, senza dover ricevere risposte) un pacchetto TCP spoofato contenente la quadrupla `<IP sorgente, Porta sorgente, IP destinazione, Porta destinazione>`, il flag `RST` attivo e un numero di sequenza opportunamente scelto, provocando l'abbattimento immediato della sessione TCP (particolarmente critico per le sessioni BGP).
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

Session hijacking (cioè furto di sessione già aperta).
Vulnerabilità
> **Risposta**
>
> Assenza di autenticazione e cifratura a livello TCP e vulnerabilità delle LAN ad ARP poisoning, che permettono di osservare i numeri di sequenza e impersonare una delle parti.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

Attacco
> **Risposta**
>
> L'attaccante C trasforma una sessione TCP tra A e B in una sessione tra C e B senza che B se ne accorga: nella Fase 1 effettua un MitM passivo tramite ARP poisoning per conoscere i numeri di sequenza; nella Fase 2 invia un pacchetto di TCP Reset ad A (TCP DoS su A) e mantiene l'ARP poisoning verso B, proseguendo la sessione al posto di A con i numeri di sequenza corretti.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

#### 4.3. Man-in-the-middle attivo (cioè modifica dei dati nel flusso).

Vulnerabilità
> **Risposta**
>
> Assenza di protezione dell'integrità e dell'autenticità del flusso TCP (e possibilità di interporsi nel percorso di rete, es. tramite ARP poisoning in LAN o BGP hijacking interdominio).
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

Attacco
> **Risposta**
>
> L'attaccante si interpone tra le parti e modifica i dati in transito: se sostituisce singoli byte senza variare la lunghezza, i numeri di sequenza TCP restano invariati; se invece inserisce nuovi byte, deve gestire lo sfasamento degli ACK di risposta del destinatario (droppandoli e facendo "slittare" i numeri di sequenza nei pacchetti successivi, analogamente a quanto fa un NAT per FTP).
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`

### 5. Sicurezza in ambiente Windows. Considera la funzionalità di controllo di accesso nei sistemi Windows.

#### 5.1. Qual è il suo input? (cita le strutture dati coinvolte)

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.2. Qual è il suo output?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.3. Descrivi l’algoritmo di discretionary access control disponibile nei sistemi Windows.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 6. Sicurezza del codice. Considera un server S su cui sono installati una web application scritta in PHP. Rispondi alle seguenti domande.

#### 6.1. La web application è accessibile da Internet via HTTP, gli accessi arrivano attraverso un firewall che non fa deep packet inspection, l’interprete PHP del web server è configurato per non applicare nessuna elaborazione sui parametri forniti dall’utente. La form di login contiene il seguente codice html/php:

```text
    <title> Autenticazione per <?php echo $_GET["t"] ?> </title>
```

dove t è un parametro che è passato nell’URL come nel seguente esempio
http://esempio.it/index.php?t=Servizi%20di%20base
Noti una o più vulnerabilità? Spiega.
> **Risposta**
>
> Sì, il codice è vulnerabile a Reflected Cross-Site Scripting (XSS non persistente): il parametro `$_GET["t"]` fornito dall'utente nell'URL viene stampato direttamente nell'HTML della risposta (`echo`) senza alcuna codifica delle entità HTML (es. `htmlspecialchars()`) né auto-escaping. Un attaccante può inserire nel parametro `t` una chiusura del tag `</title>` seguita da codice JavaScript malevolo, che verrà interpretato ed eseguito dal browser della vittima nel contesto dell'origine del sito; inoltre il firewall di rete non effettua deep packet inspection (L7) e non blocca il payload applicativo.
>
> **Fonti:** `05_XSS_CSRF.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

Se vulnerabile, pensi che ciò rappresenti una problema di sicurezza? Discuti brevemente.
> **Risposta**
>
> Sì, rappresenta un serio problema di sicurezza: anche se la vulnerabilità è nella pagina di login, l'esecuzione di JavaScript arbitrario nel contesto dell'origine legittima aggira la Same Origin Policy e permette all'attaccante di riscrivere il DOM della form di login (phishing in-page per rubare le credenziali inserite dall'utente), sottrarre eventuali cookie di sessione non protetti da `HttpOnly`, esfiltrare dati dal DOM o eseguire richieste asincrone per conto della vittima. Inoltre l'accesso avviene in chiaro via HTTP (senza HTTPS/TLS), esponendo le credenziali anche a sniffing e MitM.
>
> **Fonti:** `01_HTTP_HTML_Web Security.pdf`, `05_XSS_CSRF.pdf`, `055_vulnerabiliyNetwork.pdf`

#### 6.2. Una volta loggati gli utenti possono eseguire una ricerca in un database. Il db è realizzato con mysql e accessibile in php tramite l’oggetto mysqli il cui utilizzo dovrebbe essere chiaro dal codice stesso. Ricorda che in php l’operatore che concatena le stringhe è il punto. Il codice che processa la ricerca è il seguente

```text
   <h3> Risultati </h3>
   <table> <?php
   $query = "SELECT descr FROM art WHERE descr LIKE '%". $_GET["q"] ."%' ";
   $result = $mysqli->multi_query($query);
   while ($row = $result->fetch_array()) {
        echo "<tr><td>". $row["descr"] ."</td></tr>";
   }
   ?> </table>
```

Noti una o più vulnerabilità? Spiega.
> **Risposta**
>
> 1. SQL Injection: il parametro non fidato `$_GET["q"]` viene concatenato direttamente nella stringa `$query` senza Prepared Statements. L'attaccante può chiudere la stringa con un apice singolo e alterare la query (es. usando `UNION SELECT` per estrarre dati da `INFORMATION_SCHEMA` e da altre tabelle come quelle degli utenti/password); l'uso di `multi_query()` aggrava ulteriormente il rischio perché consente l'esecuzione di istruzioni SQL multiple in cascata.
> 2. Cross-Site Scripting (XSS): il valore `$row["descr"]` estratto dal database viene stampato direttamente nella tabella HTML tramite `echo` senza codifica delle entità HTML (`htmlspecialchars()`), esponendo a Stored XSS (o Reflected XSS tramite dati iniettati via `UNION SELECT`).
>
> **Fonti:** `04_SQL_Injection.pdf`, `05_XSS_CSRF.pdf`

Se vulnerabile, pensi che ciò rappresenti una problema di sicurezza? Discuti brevemente.
> **Risposta**
>
> Sì, è un problema di sicurezza critico che compromette l'intera triade CIA: tramite SQL Injection un utente autenticato (o chiunque raggiunga l'endpoint) può esfiltrare l'intero contenuto del database (Riservatezza), e grazie a `multi_query()` può potenzialmente modificare o eliminare dati/tabelle (Integrità e Disponibilità). A ciò si aggiunge la vulnerabilità XSS sull'output, che consente di eseguire codice JavaScript nei browser degli utenti autenticati. Per risolvere occorre usare Prepared Statements (es. PDO) e HTML Entity Encoding / Template Engine sull'output.
>
> **Fonti:** `02_Command_and_Code_Injections.pdf`, `04_SQL_Injection.pdf`, `05_XSS_CSRF.pdf`

---

## Appello del 15.02.2017

*File originale: `exams/sicurezza_2017-02-15_6cfu.pdf`*

### 1. Sicurezza del codice. Commenta la sicurezza nei seguenti stralci di codice C relativi alla lettura di una stringa da standard input in cui la lunghezza della stringa è codificata in binario con due bytes all’inizio della stessa.

#### 1.1. int main(int argc, char** argv) {

```text
             unsigned short len; /* intero di 2 bytes senza segno */
             char buffer*;
             read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
             buffer = malloc(len+1);
             read(stdin, buffer, len);
             buffer[len]=’\0’;   /*termina con zero*/
             . . .
      }
```

> **Risposta**
>
> Il codice è vulnerabile a Integer Overflow (wrap-around) con conseguente Heap-based Buffer Overflow: poiché `len` è un `unsigned short` su 2 byte (valore massimo 65535 = 2^16 - 1), se l'input fornisce `len = 65535`, l'espressione `len + 1` (su 16 bit) va in overflow diventando `0`. Di conseguenza `malloc(0)` alloca un buffer di 0 byte sullo heap, ma la successiva chiamata `read(stdin, buffer, len)` legge e scrive fino a 65535 byte oltre il buffer allocato nello heap, consentendo di sovrascrivere strutture dati contigue e potenziali puntatori a funzione.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.2. int main(int argc, char** argv) {

```text
             unsigned short len; /* intero di 2 bytes senza segno */
             char buffer*;
             read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
             if ( len >= 65535 ) {
                   . . . /* gestione errore */
             }
             buffer = malloc(len+1);
             read(stdin, buffer, len);
             buffer[len]=’\0’;   /*termina con zero*/
             . . .
      }
```

> **Risposta**
>
> Questo stralcio corregge la vulnerabilità di integer overflow del caso 1.1 (assumendo che il blocco di gestione errore interrompa l'esecuzione o impedisca di proseguire): il controllo `if (len >= 65535)` esclude il valore critico 65535, garantendo che `len` sia al massimo 65534 e che `len + 1` non vada in wrap-around a 0, evitando quindi `malloc(0)` e il conseguente heap buffer overflow.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.3. int main(int argc, char** argv) {

```text
             short len; /* intero di 2 bytes con segno */
             char buffer[1000];
             read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
             if ( len >= 1000 ) {
                   . . . /* gestione errore */
             }
             read(stdin, buffer, len);
             buffer[len]=’\0’;    /*termina con zero*/
             . . .
      }
```

> **Risposta**
>
> Il codice è vulnerabile a Signedness Mismatch con conseguente Stack-based Buffer Overflow: `len` è dichiarato come `short` CON SEGNO, quindi se l'attaccante fornisce un valore binario corrispondente a un intero negativo (es. `-1`), il controllo `if (len >= 1000)` risulta falso e viene superato. Tuttavia `read()` interpreta il parametro di lunghezza come un intero SENZA SEGNO (`unsigned`), convertendo il numero negativo in un valore positivo enorme (fino a 65535 byte su 16 bit o oltre per estensione di segno) e scrivendo ben oltre i 1000 byte di `buffer` sullo stack (inoltre `buffer[len] = '\0'` scrive in memoria prima dell'inizio del buffer con indice negativo). Per evitare il problema occorre dichiarare la lunghezza con un tipo senza segno (`unsigned`).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 2. Sicurezza delle reti. I firewall delle sedi di Torino, Milano e Roma sono collegate tra loro tramite uno switch come in figura e le loro configurazioni riportate a destra con la notazione usata da iptables.

```text
                                                            Torino
  Torino                                                        :FORWARD DROP
                                      Milano
    firewall                          firewall                  -A FORWARD --state RELATED,ESTABLISHED -j ACCEPT
                                                                -A FORWARD –i eth0 --state NEW -j ACCEPT
                  eth1                                      Milano
        eth0                     eth1          eth0
                                                                :FORWARD DROP
  10.1.1.0/24                                    10.2.2.0/24    -A FORWARD --state RELATED,ESTABLISHED -j ACCEPT
                                                                -A FORWARD -i eth1 –s 10.3.3.0/24 --state NEW -j ACCEPT
                Bologna                                         -A FORWARD -i eth0 --state NEW -j ACCEPT
                      switch
                                                            Roma
                                                                :FORWARD DROP
                                eth1
                       eth2                                     -A FORWARD --state RELATED,ESTABLISHED -j ACCEPT
```

DMZ
```text
                                          Roma                  -A FORWARD –i eth0 –o eth2 --state NEW -j DROP
                                           firewall
```

10.4.4.0/24
```text
                                eth0                            -A FORWARD –o eth2 --state NEW -j ACCEPT
                    10.3.3.0/24                                 -A FORWARD –i eth1 –s 10.2.2.0/24 --state NEW -j ACCEPT
                                                                -A FORWARD –i eth0 --state NEW -j ACCEPT
```

#### 2.1. Mostra in forma di matrice di accesso la policy di sicurezza realizzata dalle configurazioni dei firewall. Indica con Q (Query) la possibilità di iniziare una comunicazione e con R (Reply) che è solo possibile rispondere ad una comunicazione iniziata dalla controparte.

```text
                       a        Pc                  Pc               Pc                DMZ
             da               Torino              Milano            Roma
             Pc Torino

             Pc Milano

             Pc Roma

             DMZ
```

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.2. Descrivi i problemi di spoofing che trovi nelle configurazioni date, specificando da quali sorgenti possono venire gli attacchi e verso quali destinazioni possono essere eseguiti con successo.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.3. Dai una soluzione che prevenga i problemi di spoofing trovati al punto precedente cercando di minimizzare il numero di modifiche alla configurazione. Scrivi esplicitamente le configurazioni da aggiungere ai router di Roma Milano e Torino.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 3. Integrità. Rispondi alle seguenti domande.

#### 3.1. Descrivi i principi su cui si basa il modello Biba.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.2. Descrivi la strutura di un Merkle Hash Tree e la struttura della prova di autenticità del risultato di una query. Struttura MHT

Prova di autenticità di una query.
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 4. Privacy.

#### 4.1. Analogie e differenze tra i concetti di confidenzialità e privacy.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 4.2. Elenca 5 prescrizioni della legge 196/2003. 1.

2.

3.

4.

5.
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 5. Protocolli crittografici.

#### 5.1. Descrivi il concetto di perfect forward secrecy.

> **Risposta**
>
> La Perfect Forward Secrecy (PFS) è la proprietà di un protocollo crittografico per cui la compromissione futura delle chiavi a lungo termine (segreti di autenticazione) di una o entrambe le parti non consente di decifrare le comunicazioni di sessioni passate precedentemente registrate. Si ottiene negoziando la chiave di sessione tramite chiavi effimere (es. Diffie-Hellman effimero) che vengono distrutte dalla memoria subito dopo l'istituzione della sessione.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 5.2. Come fa una autorità in possesso dei segreti a lungo termine di A e B a intercettare il contenuto di una comunicazione tra loro? Mostra uno schema.

> **Risposta**
>
> Poiché un protocollo con PFS impedisce la decifrazione retroattiva tramite sniffing passivo, l'autorità (C) in possesso delle chiavi a lungo termine di A e B (ottenute tramite key escrow su mandato della magistratura) può intercettare solo le comunicazioni future svolgendo un attacco attivo Man-in-the-Middle in tempo reale. Schema concettuale: `A <---(sessione PFS 1 con C che si finge B usando la chiave a lungo termine di B)---> C <---(sessione PFS 2 con C che si finge A usando la chiave a lungo termine di A)---> B`; durante la sessione C agisce da "passacarte" decifrando e ricifrando il traffico tra le due sessioni.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 5.3. Supponi che A e B abbiano come segreto a lungo termine una chiave simmetrica K. Mostra un protocollo di mutua autenticazione e scambio di chiave di sessione che sia dotato di perfect forward secrecy.

```text
             A (client)                                     B (server)
          K                                                               K
```

> **Risposta**
>
> Si combina lo scambio di chiavi Diffie-Hellman effimero (con parametri pubblici p e g) con l'autenticazione mutua basata su MAC/HMAC con la chiave simmetrica condivisa K, includendo un vincolo di identità/ruolo per prevenire il Reflection Attack:
> 1. A -> B: `"A"`, `X = g^{R_A} mod p` (con `R_A` casuale effimero generato da CSPRNG, che funge anche da nonce fresco).
> 2. B -> A: `Y = g^{R_B} mod p`, `HMAC(K, "B" | X | Y)` (con `R_B` casuale effimero; il vincolo `"B"` impedisce il Reflection Attack e `X` prova la freschezza).
> 3. A -> B: `HMAC(K, "A" | Y | X)` (A verifica prima il MAC di B autenticandolo, poi invia il proprio MAC con vincolo `"A"` e `Y` per autenticarsi presso B).
> 4. Entrambi calcolano la chiave di sessione `S = g^{R_A R_B} mod p` (A come `Y^{R_A} mod p`, B come `X^{R_B} mod p`) e cancellano immediatamente `R_A` e `R_B` dalla memoria, garantendo la PFS anche in caso di futura compromissione di `K`.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

### 6. Sicurezza di sistema in Unix. “sudo”.

#### 6.1. Dipendentemente dalla configurazione sudo chiede una passowrd. Di quale utente?

> **Risposta**
>
> Di default, `sudo` chiede la password dell'utente che sta invocando il comando (non la password di root), evitando così di dover condividere la password di root tra più amministratori. In base alla configurazione in `/etc/sudoers`, è inoltre possibile consentire l'esecuzione senza password (`NOPASSWD`) oppure configurare comportamenti diversi (es. richiesta della password dell'utente target o di root).
>
> **Fonti:** `06_Linux-Security-Base.pdf`

#### 6.2. Perché è preferibile usare il comando sudo rispetto ad usare direttamente un utenza amministrativa (ad

esempio acceduta con il comando “su”)?
> **Risposta**
>
> Usare `sudo` è preferibile rispetto al login diretto come root o a `su` per i seguenti motivi:
> 1. Strict Accountability e Auditing (Logging): `sudo` registra nei log tutti i comandi eseguiti con privilegi amministrativi associandoli esattamente allo specifico utente reale che li ha invocati, mentre l'uso condiviso dell'account root impedisce di risalire al singolo responsabile.
> 2. Principio del minimo privilegio: tramite `/etc/sudoers` si possono limitare le capacità di ciascun utente consentendogli di eseguire solo determinati comandi specifici come amministratore anziché dargli accesso completo come root.
> 3. Riduzione dei rischi operativi: non è necessario impostare o distribuire la password di root e i privilegi elevati durano solo per il singolo comando eseguito.
>
> **Fonti:** `06_Linux-Security-Base.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

#### 6.3. In quali casi una adeguata configurazione di sudo può sostituire efficacemente l’uso di un wrapper?

> **Risposta**
>
> Un wrapper è un software (tipicamente scritto in C) interposto per filtrare input non fidati prima di avviare un eseguibile privilegiato; `sudo` agisce come una sorta di wrapper generico. Una configurazione adeguata in `/etc/sudoers` può sostituire efficacemente un wrapper quando è sufficiente autorizzare l'esecuzione di uno specifico eseguibile con un insieme fisso o semplice di argomenti consentiti (o senza argomenti), senza necessità di una validazione/sanitizzazione complessa o dinamica di input su stdin/variabili/file, e purché il comando autorizzato non consenta di avviare shell o comandi arbitrari.
>
> **Fonti:** `06_Linux-Security-Base.pdf`, `08_Hardening.pdf`

---

## Appello del 18.07.2014

*File originale: `exams/sicurezza_2014-07-18.pdf`*

### 1. Sicurezza del codice. Analizza la sicurezza nei seguenti stralci di codice C relativi alla esecuzione di un comando di copia i cui parametri sono passati come argomenti dell’eseguibile.

#### 1.1. int main(int argc, char** argv) {

```text
                    char buffer[2000];
                    int j;
                    strcpy(buffer, ”/bin/cp”);
                    for( j=1; j<argc; j++) {
                         strcat(buffer, ” ”);
                         strcat(buffer, argv[i]);
                    }
                    system(buffer); /*esegue il contenuto di buffer nella shell */
               }
```

> **Risposta**
>
> - Stack-based buffer overflow: `buffer` ha dimensione fissa di 2000 byte e le chiamate `strcat(buffer,..)` concatenano tutti gli argomenti `argv` senza alcun controllo di lunghezza, consentendo di sforare il buffer sullo stack e sovrascrivere il Return Pointer. (Nota: nel ciclo è inoltre presente l'indice `argv[i]` invece di `argv[j]`.)
> - Command injection: la stringa assemblata con input non fidato (`argv`) viene passata a `system(buffer)`, che la fa interpretare da una shell di sistema; un attaccante può inserire metacaratteri shell (`;`, `|`, `&&`, `||`, `$(...)`, backtick, `\n`) per eseguire comandi arbitrari con i privilegi del processo.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`

1.2. int main(int argc, char** argv) {
```text
                    char buffer[2000];
                    if (strlen(argv[1])>1999)
                         {/*errore: argomento troppo lungo*/}
                    strcpy(buffer, ”/bin/cp”);
                    strcat(buffer, argv[1]);
                    system(buffer); /*esegue il contenuto di buffer nella shell */
               }
```

> **Risposta**
>
> - Stack-based buffer overflow: `buffer` contiene 2000 byte e viene prima riempito con `"/bin/cp"` (7 caratteri), ma il controllo `strlen(argv[1]) > 1999` non tiene conto dei 7 caratteri già copiati né del terminatore nullo `\0` (basta un `argv[1]` più lungo di 1992 caratteri per sforare); inoltre nel blocco di errore manca un'istruzione di terminazione (`return`/`exit`), quindi il programma prosegue comunque.
> - Command injection: `system(buffer)` esegue il comando tramite shell su input `argv[1]` non sanificato, permettendo l'iniezione di comandi arbitrari tramite metacaratteri shell.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`

1.3. int main(int argc, char** argv) {
```text
                    /* esegue cp con gli stessi argomenti e lo stesso ambiente del padre */
                    execve(“/bin/cp”, argv, environ);
                                          /*environ punta all’ambiente corrente*/
               }
```

> **Risposta**
>
> - Miglioramenti: elimina il buffer overflow (nessun buffer locale copiato) e la command injection via shell, poiché `execve("/bin/cp", argv, environ)` invoca direttamente `/bin/cp` senza passare per una shell.
> - Problemi residui: passa l'intero ambiente `environ` del processo padre (controllabile da utenti non fidati) e non valida gli argomenti `argv` (es. numero di argomenti, opzioni `-...` per `cp` o percorsi arbitrari del filesystem).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`, `08_Hardening.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`

#### 1.4. int main(int argc, char** argv) {

```text
                int j;
                if (argc>3)
                      {/*errore: troppi argomenti*/}
                for( j=1; j<argc; j++)
                   if(argv[j][0]==’-’)
                      {/*errore: opzione per cp!*/}
                execve(“/bin/cp”, argv, NULL); /*stessi argomenti ma ambiente nullo*/
            }
```

> **Risposta**
>
> - Miglioramenti: evita buffer overflow e shell/command injection usando `execve`, azzera l'ambiente passando `NULL`, limita il numero massimo di argomenti (`argc > 3`) e blocca le opzioni per `cp` (`argv[j][0] == '-'`).
> - Problemi residui: nei blocchi `{/*errore*/}` non compare un `return`/`exit` per interrompere l'esecuzione in caso di errore; inoltre non valida i percorsi passati in `argv` (possibile accesso o sovrascrittura di file arbitrari tramite path traversal se il programma gira con privilegi elevati).
>
> **Fonti:** `02_Command_and_Code_Injections.pdf`, `08_Hardening.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`, `072_systemSecurityUnix.pdf`

### 2. Sicurezza delle reti. 2.1. Descrivi il DDOS noto come syn-flood. Che caratteristiche ha il traffico che arriva all’obiettivo dell’attacco?

Quali sono le risorse saturate?
> **Risposta**
>
> - Descrizione e caratteristiche del traffico: il SYN-flood è un attacco DDoS in cui l'attaccante invia grandi volumi di pacchetti TCP SYN verso il bersaglio utilizzando indirizzi IP sorgente falsificati (spoofati) casuali, senza completare il three-way handshake (non ha bisogno di ricevere il SYN+ACK).
> - Risorse saturate: alla ricezione di ciascun SYN il server alloca i buffer e le strutture dati per la connessione TCP "mezza aperta", risponde con SYN+ACK e mantiene occupata la memoria fino al timeout, esaurendo così la memoria/tabella delle connessioni del server bersaglio.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

2.2. Che ruolo può avere un firewall nella protezione dai syn-flood?
> **Risposta**
>
> - Un firewall stateful può operare come SYN-proxy: intercetta i pacchetti SYN e risponde direttamente con SYN+ACK senza inoltrarli al server; solo se riceve un ACK valido (confermando che l'IP sorgente non è spoofato) apre una sessione TCP con il server e fa da proxy tra le due sessioni, scalando sulle connessioni mezze aperte.
> - Inoltre può applicare i SYN cookies per rispondere ai SYN senza mantenere stato (codificando lo stato firmato nel TCP sequence number del SYN+ACK), passando a whitelist/blacklist se un attaccante completa l'handshake senza spoofing.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

2.3. Descrivi una tecnica per effettuare load balancing su più firewall in modo che traffico relativo alla
```text
            stessa connessione passi per lo stesso firewall.
```

> **Risposta**
>
> - Algoritmo deterministico speculare (senza condivisione di stato tra i firewall): i load balancer posti all'esterno e all'interno instradano i pacchetti calcolando una funzione hash sugli indirizzi IP senza mantenere memoria di stato; il load balancer esterno usa `hash(src_ip, dest_ip)`, mentre quello interno usa `hash(dest_ip, src_ip)` perché i pacchetti di ritorno invertono sorgente e destinazione, garantendo così che tutti i pacchetti della stessa connessione attraversino il medesimo firewall.
> - In alternativa esistono load balancer con memoria (che memorizzano il firewall assegnato a ciascuna connessione, ma richiedono cache RAM costosa at wire speed).
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

### 3. Protocolli crittografici.

#### 3.1. Supponi che un server B sia dotato di una chiave privata. Un client A, in possesso della relativa

```text
           chiave pubblica, deve autenticare B. Mostra il più semplice protocollo di autenticazione basato
           sull’approccio challenge-response in cui il server decifra il challenge.

                A                                       B
```

> **Risposta**
>
> - Protocollo p2 (challenge cifrato con chiave pubblica del server): 1) A genera un nonce casuale `R`, lo cifra con la chiave pubblica di B ottenendo `{R}B` e invia `A -> B: {R}B`; 2) B decifra `{R}B` con la propria chiave privata e risponde `B -> A: R`; 3) A verifica che il valore ricevuto coincida con il nonce `R` generato.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

3.2. Considera il protocollo al punto 1. Che tipo di attacco crittoanalitico (tra ciphertext only, known
```text
            plaintext, chosen plaintext) si puo instaurare facendo solo richieste lecite a B?
```

> **Risposta**
>
> - Tra le tre tipologie indicate, l'attaccante può instaurare un attacco di tipo known-plaintext (e, poiché la chiave pubblica di B è nota a tutti, può già cifrare autonomamente qualsiasi testo in chiaro effettuando anche chosen-plaintext): inviando richieste lecite `{R}B` a B, B funge da oracolo di decifratura restituendo in chiaro il testo corrispondente a qualunque testo cifrato inviato.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

3.3. Considera il protocollo al punto 1. Se un attaccante possiede un messaggio cifrato con la chiave
```text
            pubblica di B e ne vuole conoscere il contenuto come può sfruttare B?
```

> **Risposta**
>
> - Poiché B agisce come oracolo di decifratura nel protocollo p2, l'attaccante invia a B il messaggio cifrato intercettato `{m}B` spacciandolo per un normale challenge `{R}B`; B lo decifra con la propria chiave privata e restituisce direttamente all'attaccante il messaggio `m` in chiaro.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

3.4. Fornisci una variante del protocollo al punto 1 che non abbia i problemi elencati.

```text
            A                                       B
```

> **Risposta**
>
> - Variante raccomandata (protocollo p1 con firma digitale della sfida): 1) A genera un nonce casuale `R` e invia `A -> B: R`; 2) B firma il nonce con la propria chiave privata e risponde `B -> A: [R]B`; 3) A verifica la firma usando la chiave pubblica di B (validata tramite certificato digitale) e controlla che corrisponda a `R`.
> - Per evitare cross-protocol attack, la chiave privata usata per l'autenticazione deve essere dedicata esclusivamente a questo scopo (Key Separation Principle).
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 4. Principi di progettazione

#### 4.1. Progetto aperto. Perché è considerato un principio importante?

> **Risposta**
>
> - Il principio del progetto aperto (Open Design) stabilisce che la sicurezza di un sistema non deve dipendere dalla segretezza di progetto, codice o politiche (rifiuto della "security through obscurity"), ma esclusivamente dalla segretezza delle password e delle chiavi crittografiche.
> - È importante perché sui prodotti diffusi l'apertura del codice consente la code review da parte della community migliorando la sicurezza e favorendo feedback e usabilità.
>
> **Fonti:** `059_designPrinciples.pdf`

#### 4.2. Default sicuri. Perché è considerato un principio importante?

> **Risposta**
>
> - Il principio dei default sicuri (Fail-safe defaults) prevede che la configurazione predefinita sia massimamente restrittiva, negando accessi e diritti per default.
> - È importante perché un diritto negato mantiene il sistema sicuro e spinge l'utente a segnalare eventuali mancanze operative, mentre un diritto concesso per default può rimanere aperto inosservato (analogo problema riguarda le password di default su apparati di rete e IoT, es. botnet Mirai).
>
> **Fonti:** `059_designPrinciples.pdf`

4.3. Mediazione completa. Perché è considerato un principio importante?
> **Risposta**
>
> - Il principio della mediazione completa richiede che i permessi vengano verificati ad ogni singolo accesso a una risorsa, e non soltanto all'inizio di una transazione o sessione.
> - È importante perché garantisce che eventuali revoche dei diritti abbiano effetto immediato e che nessuna richiesta possa aggirare i controlli di sicurezza.
>
> **Fonti:** `059_designPrinciples.pdf`

4.4. Nell’ambito dei sistemi operativi come si realizza il principio di mediazione completa?
> **Risposta**
>
> - Nei sistemi operativi la mediazione completa si realizza attraverso il Reference Monitor (Security Kernel), il componente del kernel invocato ad ogni system call di accesso a una risorsa che verifica credenziali del processo, permessi della risorsa e operazione richiesta.
> - Tuttavia, in pratica, su sistemi come UNIX l'accesso ai file viene controllato tipicamente solo al momento della `open` e non ad ogni successiva `read`/`write`, quindi una revoca dei permessi non blocca file già aperti.
>
> **Fonti:** `059_designPrinciples.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`, `070_systemSecurity.pdf`, `072_systemSecurityUnix.pdf`

### 5. Pianificazione

#### 5.1. Perché è importante avere un piano di sicurezza?

> **Risposta**
>
> - Pianificare è importante per definire chi fa cosa e quando, allocare i fondi tramite piani finanziari e razionalizzare gli interventi ottenendo buoni risultati con spesa contenuta.
> - Documentare il piano consente inoltre di condividere obiettivi e processi (in sintesi con la direzione, in dettaglio con il team sicurezza), capitalizzare il lavoro svolto come asset, tracciare le decisioni e verificarne l'efficacia nel tempo.
>
> **Fonti:** `057_pianificazione.pdf`

5.2. Quali sono gli obiettivi dell’ “analisi del rischio”
> **Risposta**
>
> - L'analisi del rischio ha l'obiettivo di stimare l'importanza delle minacce (eventi avversi/incidenti) per l'organizzazione in termini di impatto, frequenza e trattabilità (con approccio quantitativo o qualitativo), producendo una tabella dei rischi ordinata per importanza decrescente rispetto all'accettabilità e all'impatto massimo sostenibile.
>
> **Fonti:** `057_pianificazione.pdf`

#### 5.3. In che rapporto è, in un piano di sicurezza, la parte relativa all’analisi del rischio con “l’analisi dello

```text
            stato attuale” e con le “contromisure”?
```

Con l’analisi dello stato attuale:

Con le contromisure:
> **Risposta**
>
> - Con l'analisi dello stato attuale: l'analisi dello stato attuale (inventario degli asset rilevanti: dati, utenti, apparati, servizi, contromisure esistenti, criticità e dipendenze) fornisce gli elementi di ingresso su cui condurre l'analisi dei rischi.
> - Con le contromisure: la tabella dei rischi ordinata per importanza decrescente prodotta dall'analisi del rischio costituisce l'input diretto per progettare, selezionare e dare priorità alle contromisure, valutandone efficacia (rischio residuo) e costi (TCO).
>
> **Fonti:** `057_pianificazione.pdf`

### 6. Sicurezza in ambiente Windows. Supponi di voler idealmente creare una matrice di accesso che rappresenti lo stato di sicurezza di un sistema Windows.

#### 6.1. Cosa identificheresti come soggetti?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

6.2. Cosa identificheresti come oggetti?
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

6.3. Che cosa identificheresti come diritti?
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 18.02.2014

*File originale: `exams/sicurezza_2014-02-18.pdf`*

### 1. Protocolli crittografici.

#### 1.1. Fornisci un esempio di protocollo di autenticazione one-way vulnerabile a “replay attack”.

```text
              A (client)                                      B (server)
```

Descrivi l’attacco:
> **Risposta**
>
> - Esempio di protocollo one-way vulnerabile a replay attack (privo di nonce): `A -> B: "Alice", f(K, "Alice")` (oppure l'invio diretto di credenziali statiche o di un messaggio autenticato senza sfida fresca).
> - Descrizione dell'attacco: un attaccante intercetta (registra) il messaggio valido trasmesso in passato da Alice a Bob e lo ritrasmette identico a Bob in un momento successivo; non essendoci un nonce a garantire la freschezza dello scambio, Bob verifica la correttezza del messaggio e autentica fraudolentemente l'attaccante come Alice.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 1.2. Fornisci un esempio di protocollo di mutua autenticazione vulnerabile a “reflection attack”.

```text
              A (client)                                      B (server)
```

Descrivi l’attacco:
> **Risposta**
>
> - Esempio di protocollo vulnerabile a reflection attack (protocollo `ms1`): 1) `A -> B: "Alice"`; 2) `B -> A: R1`; 3) `A -> B: f(K, R1), R2`; 4) `B -> A: f(K, R2)`.
> - Descrizione dell'attacco: l'attaccante Cindy (senza conoscere `K`) apre una Sessione 1 con Bob dichiarandosi "Alice" e riceve la sfida `R1`. Congela la Sessione 1 e apre una Sessione 2 parallela verso Bob come "Alice", ricevendo `R2`; risponde nella Sessione 2 riflettendo `R1` come propria sfida verso Bob. Bob, agendo da oracolo nella Sessione 2, calcola e restituisce `f(K, R1)`. Cindy chiude la Sessione 2 e invia `f(K, R1)` nella Sessione 1, autenticandosi come Alice.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 2. Confronta il normale Piano di Sicurezza con il Documento Programmatico di Sicurezza.

```text
                       Piano di sicurezza                      Documento Programmatico di Sicurezza
```

Obiettivi

Obbligatorietà

Contenuti

Altro
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 3. Sicurezza del codice. Analizza la sicurezza nei seguenti stralci di codice C relativi alla lettura di una stringa da standard input in cui la lunghezza della stringa è codificata in binario con due bytes all’inizio della stessa.

#### 3.1. int main(int argc, char** argv) {

```text
               short len; /* intero di 2 bytes con segno */
               char buffer[100];
               read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
               read(stdin, buffer, len);
               buffer[len]=’\0’;    /*termina con zero*/
               . . .
      }
```

> **Risposta**
>
> - Stack-based buffer overflow e vulnerabilità da interi: non vi è alcun controllo sul valore di `len` letto in binario; se `len >= 100` (o se `len` è negativo, poiché `short` è con segno e `read()` interpreta la lunghezza come valore senza segno enorme fino a 65535 byte), `read(stdin, buffer, len)` e `buffer[len] = '\0'` scrivono oltre i 100 byte di `buffer`, corrompendo lo stack.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 3.2. int main(int argc, char** argv) {

```text
               short len; /* intero di 2 bytes con segno */
               char buffer[100];
               read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
               if ( len+1 > 100 ) {
                     . . . /*gestione errore*/
               }
               read(stdin, buffer, len);
               buffer[len]=’\0’;    /*termina con zero*/
               . . .
      }
```

> **Risposta**
>
> - Signedness mismatch (vulnerabilità da interi): `len` è dichiarato come `short` con segno; un attaccante può fornire un valore negativo (es. `-1`), per il quale la condizione `len+1 > 100` risulta falsa e il controllo viene aggirato.
> - Successivamente `read(stdin, buffer, len)` assume una lunghezza senza segno (`unsigned`), interpretando il numero negativo come un intero molto grande (es. 65535 byte) e causando uno stack-based buffer overflow.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 3.3. int main(int argc, char** argv) {

```text
               short len; /* intero di 2 bytes con segno */
               char buffer[100];
               read(stdin, &len, 2); /*legge l’intero direttamente in binario*/
               buffer=malloc(len+1);
               read(stdin, buffer, len);
               buffer[len]=’\0’;    /*termina con zero*/
               . . .
      }
```

> **Risposta**
>
> - Vulnerabilità da interi e heap-based buffer overflow (oltre all'errore di assegnamento ad array statico `char buffer[100]`): se l'attaccante passa `len = -1` (con `short` con segno), `len + 1` vale `0`, per cui `malloc(0)` alloca un buffer di 0 byte nello heap, mentre `read(stdin, buffer, len)` interpreta `len` come intero senza segno enorme scrivendo oltre il buffer allocato nello heap; analogamente, anche con `unsigned short`, `len = 65535` provoca wrap-around aritmetico di `len + 1` a `0` con lo stesso effetto.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 4. Sicurezza delle reti. Considera la rete in figura.

```text
                                                                         14.2.0.0/16
                                                     firewall     eth1
                                              eth2                                          Milano
                                  Internet
                                                          eth0

                                                                                        …

                                              firewall     eth0
                                                                eth1     14.1.0.0/16
                                                                                            Roma1
                                                                 eth2

                                                                          14.3.0.0/16
                                                                                       Roma2
```

Supponi che le tabelle di routing dei firewall siano correttamente configurate per assicurare la raggiungibilità
completa, non ci sia alcun tipo di NAT e la configurazione del firewall di Roma sia la seguente.
Roma
```text
      :FORWARD DROP
      -A FORWARD –i eth1 -m state --state NEW -j ACCEPT
      -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
```

#### 4.1. Supponi di voler realizzare la seguente matrice di accesso per il sistema dei due firewall (“-” indica che non può passare traffico).

```text
                              A Roma1           Roma2          Milano          Internet

                   Da
                   Roma1          -----------    Query            -                -
                   Roma2          Reply          -----------      Reply            Reply
                   Milano         -              Query            ------------     Query
                   Internet       -              Query            Reply            ------------
```

Dai la configurazione del firewall di Milano per realizzare tale matrice di access, se possibile, o spiega
perché è impossibile. (Usa preferibilmente la sintassi di iptables/netfilter).
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 4.2. Discuti l’impatto dell’eventuale presenza di costrutti tipo “–s 14.3.0.0/16” (match indirizzo ip sorgente) nella configurazione del firewall di Milano sulla sicurezza.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 5. Sicurezza dei sistemi. Controllo di accesso per il filesystem in Unix.

#### 5.1. Il controllo di accesso per il filesystem in Unix è discrezionario o mandatorio? perché?

> **Risposta**
>
> - Il controllo di accesso per il filesystem in Unix è discrezionario (DAC - Discretionary Access Control), perché ciascun proprietario di un file o di una directory può modificare a propria discrezione i permessi sulle proprie risorse (metadiritti di ownership/grant tramite `chmod`).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `070_systemSecurity.pdf`, `072_systemSecurityUnix.pdf`

#### 5.2. Considera la seguente configurazione di permessi e compila la matrice di accesso sottostante.

```text
                  drwxr-xr-x           root root             /etc/
                  -rw-r--r--           root root             /etc/passwd
                  -rw-r-----           root shadow           /etc/shadow
                  drwxr-xr-x           root root             /etc/ssl/
                  drwx--x---           root ssl-cert         /etc/ssl/private/
                  -rw-r--r--           root ssl-cert         /etc/ssl/private/certificate
                  drwxr-xr-x           root root             /bin/
                  -rwxr-sr-x           root shadow           /bin/expiry
```

Nella matrice di accesso considera sempre che gli utenti accedono a file e directory tramite i propri processi che
assumiamo essere lanciati dalla propria home. I diritti da indicare nella matrice di accesso sono i seguenti.
```text
    File:        R (apertura file in lettura), W (apertura file in scrittura), X (esecuzione)
```

Directory: L lettura lista dei file, A aggiunta di un file, D cancellazione di un file, S usare la directory in
```text
                 un pathname specificato per una qualsiasi system call.

                 oggetto (file) →
                                                                     directory:      file:         file:
                                     file:     file:    directory:
                                                                      /etc/ssl/   certificate     expiry
           soggetto (utente) ↓      passwd   shadow      /etc/ssl/
                                                                      private/
         utente       gruppo
         pippo           pippo

         shadow          shadow

         apache          ssl-cert

         root            root
```

> **Risposta**
>
> - `pippo` (gruppo `pippo`): `passwd` = R; `shadow` = -; `/etc/ssl/` = L, S; `/etc/ssl/private/` = -; `certificate` = -; `expiry` = R, X.
> - `shadow` (gruppo `shadow`): `passwd` = R; `shadow` = R; `/etc/ssl/` = L, S; `/etc/ssl/private/` = -; `certificate` = -; `expiry` = R, X.
> - `apache` (gruppo `ssl-cert`): `passwd` = R; `shadow` = -; `/etc/ssl/` = L, S; `/etc/ssl/private/` = S; `certificate` = R; `expiry` = R, X.
> - `root` (gruppo `root`): `passwd` = R, W; `shadow` = R, W; `/etc/ssl/` = L, A, D, S; `/etc/ssl/private/` = L, A, D, S; `certificate` = R, W; `expiry` = R, W, X.
>
> **Fonti:** `072_systemSecurityUnix.pdf`

#### 5.3. Commenta brevemente qui le tue risposte per le colonne relative a “private”, “certificate”, “expiry” e alla riga relativa a “root”. private

certificate

expiry

root
> **Risposta**
>
> - `private`: ha permessi `drwx--x--- root ssl-cert`; gli utenti del gruppo `ssl-cert` (come `apache`) hanno solo il bit `x` (search, diritto S), che permette di attraversare la directory in un pathname ma non di elencarne il contenuto (L) né di creare/cancellare file (A, D); gli `others` (`pippo`, `shadow`) non hanno alcun permesso.
> - `certificate`: sebbene il file abbia `r--` anche per `others`, l'algoritmo di access control Unix richiede il permesso search (`x`) su tutte le directory attraversate nel pathname; quindi solo `apache` (che ha `x` su `/etc/ssl/private/`) e `root` possono leggerlo, mentre `pippo` e `shadow` sono bloccati dalla directory padre.
> - `expiry`: ha permessi `-rwxr-sr-x root shadow`, quindi tutti gli utenti possono leggerlo ed eseguirlo (R, X), ma il bit `sgid` (`s` sul gruppo) fa sì che al momento dell'esecuzione il processo assuma EGID pari al gruppo proprietario (`shadow`), delegando temporaneamente i privilegi del gruppo `shadow` (es. lettura di `/etc/shadow`).
> - `root`: è un processo privilegiato (`EUID = 0`) per il quale il kernel non impone alcuna limitazione sul filesystem, potendo leggere, scrivere, attraversare, creare e cancellare indipendentemente dai bit di permesso.
>
> **Fonti:** `072_systemSecurityUnix.pdf`

### 6. Sicurezza in ambiente Windows. Security reference monitor.

#### 6.1. Quali è l’output del security reference monitor?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Quali sono gli input del security reference monitor?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Riporta l’algoritmo applicato dal security reference monitor?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 27.09.2013

*File originale: `exams/sicurezza_2013-09-27.pdf`*

### 1. Sicurezza del codice. Considera il seguente codice C e rispondi alle seguenti domande.

```text
       int main(int argc, char** argv) {
                char command[1000];
                int i;
                strcpy(command,’/bin/cp’);
                for( i=1; i<argc; i++) {
                       strcat(command, “ “);
                       strcat(command, argv[i]);
                }
                system(command); /*esegue command come comando nella shell del sistema */
       }
```

#### 1.1. Mostra lo stack nel momento in cui avviene una delle chiamate strcat(command, argv[i]). Assumi che lo stack cresca verso il basso.

> **Risposta**
>
> - Con lo stack che cresce verso il basso (da indirizzi alti a indirizzi bassi), durante `strcat(command, argv[i])` sono presenti in sequenza dall'alto verso il basso: 1) Stack frame di `main`: parametri (`argv`, `argc`), Return Pointer di `main`, EBP salvato, variabili locali (`command[1000]` e `i`); 2) Stack frame di `strcat`: parametri (`argv[i]`, `command`), Return Pointer di `strcat`, EBP salvato ed eventuali variabili locali di `strcat`.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.2. Elenca i problemi di sicurezza che riscontri nel codice sopra riportato e sottolinea le parti di codice coinvolte. Nel caso di buffer overflow indica il momento in cui l’attacco ha effetto.

> **Risposta**
>
> - Stack-based buffer overflow sulle righe `strcat(command, " ");` e `strcat(command, argv[i]);`: la copia in `command[1000]` avviene senza controllo di lunghezza, consentendo di sovrascrivere le variabili locali e il Return Pointer di `main`; l'attacco ha effetto nel momento in cui `main` termina ed esegue l'istruzione di ritorno (`ret`), saltando al fake Return Pointer.
> - Command injection sulla riga `system(command);`: l'input non fidato `argv[i]` viene concatenato e passato a una shell, consentendo l'esecuzione di comandi arbitrari tramite metacaratteri shell (`;`, `|`, `&&`, `||`, `$(...)`, backtick).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`

#### 1.3. Supponi di non poter cambiare il codice e di voler eseguire tale codice con input non fidato, che precauzioni prenderesti?

> **Risposta**
>
> - Wrapping: interporre un programma wrapper (tipicamente in C) che riceve gli input non fidati, li valida imponendo limiti rigidi di lunghezza e una whitelist di caratteri ammessi (bloccando metacaratteri shell e overflow), e invoca l'eseguibile originale solo dopo il filtraggio, impedendo tramite permessi l'accesso diretto al binario vulnerabile.
> - Confinamento e difese di sistema: eseguire il processo con un'utenza non privilegiata (minimo privilegio/isolamento DAC o MAC/container) e abilitare protezioni del sistema come bit NX, ASLR e monitoraggio tramite IDS.
>
> **Fonti:** `08_Hardening.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 2. Sicurezza delle reti. Considera la rete in figura.

```text
                                                                          14.2.0.0/16
                                                      firewall     eth1
                                              eth2                                           Milano
                                  Internet
                                                            eth0

                                                                                         …

                                               firewall     eth0
                                                                 eth1     14.1.0.0/16
                                                                                             Roma1
                                                                   eth2

                                                                           14.3.0.0/16
                                                                                        Roma2
```

Supponi che le tabelle di routing dei firewall siano correttamente configurate per assicurare la raggiungibilità
completa, non ci sia alcun tipo di NAT e le configurazioni dei due firewall siano:
Milano
```text
      :FORWARD DROP
      -A FORWARD -i eth1 -m state --state NEW -j ACCEPT
      -A FORWARD -o eth2 –s 14.1.0.0/16 -m state --state NEW -j ACCEPT
      -A FORWARD –i eth2 –d 14.3.0.0/16 -m state --state NEW -j ACCEPT
      -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
```

Roma
```text
      :FORWARD DROP
      -A FORWARD –o eth2 -m state --state NEW -j ACCEPT
      -A FORWARD –i eth1 -m state --state NEW -j ACCEPT
      -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
```

#### 2.1. Mostra la matrice di accesso del sistema dei due firewall per traffico tcp/udp. Inserisci nelle caselle “Q” per richiesta, “R” per risposta o “-” per filtrato.

```text
                                A Roma1              Roma2     Milano           Internet

                   Da
                   Roma1           -----------
                   Roma2                         -----------
                   Milano                                       ------------
                   Internet                                                      ------------
```

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.2. Secondo te è possibile violare la policy mediante spoofing degli indirizzi sorgente? Spiega.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.3. Secondo te è possibile sostituire “–d 14.3.0.0/16” con altra direttiva che non coinvolge l’esplicita menzione della subnet mantenendo inalterato il comportamento del firewall?

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 3. Perfect forward secrecy.

#### 3.1. Che significa che un protocollo di mutua autenticazione e scambio di chiave di sessione è dotato di perfect forward secrecy?

> **Risposta**
>
> - Un protocollo è dotato di Perfect Forward Secrecy (PFS) se la compromissione futura delle credenziali/chiavi private a lungo termine di uno o entrambi i partecipanti non compromette la confidenzialità delle sessioni di comunicazione avvenute nel passato.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 3.2. Mostra un protocollo di mutua autenticazione e scambio di chiave di sessione dotato di perfect forward secrecy. Supponi che A e B siano dotati rispettivamente di chiavi private Ka,pr e Kb,pr e le corrispondenti chiavi pubbliche Ka,pub Kb,pub siano note a tutti.

```text
           Ka,pr      A                                        B Kb,pr
```

> **Risposta**
>
> - Protocollo Diffie-Hellman effimero autenticato con firma digitale (DHE), dati parametri pubblici `p` (primo grande) e `g` (generatore): 1) A genera un segreto casuale effimero `R_A`, calcola `X = g^{R_A} mod p` e invia `A -> B: X, [X]_{Ka,pr}`; 2) B genera un segreto casuale effimero `R_B`, calcola `Y = g^{R_B} mod p` e invia `B -> A: Y, [Y]_{Kb,pr}`; 3) ciascuna parte verifica la firma dell'altra con la chiave pubblica a lungo termine (`Ka,pub`, `Kb,pub`), calcola la chiave di sessione `S = g^{R_A R_B} mod p` e distrugge immediatamente `R_A` e `R_B` dalla memoria.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

#### 3.3. Che accortezza bisogna prendere nella generazione delle chiavi effimere?

> **Risposta**
>
> - Le chiavi effimere devono essere generate tramite un generatore pseudo-casuale crittograficamente sicuro (CSPRNG) inizializzato con un seed ad alta entropia (TRNG) affinché siano imprevedibili, utilizzate per una sola sessione e cancellate/distrutte irrevocabilmente dalla memoria non appena la chiave di sessione è calcolata o la sessione termina.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

### 4. Sicurezza dei sistemi.

#### 4.1. Descrivi brevemente 3 azioni di protezione tipiche di una attività di hardening.

> **Risposta**
>
> - 1) Eliminare utenze, gruppi, servizi ed eseguibili inutili, riducendo la superficie d'attacco e chiudendo le porte di rete non necessarie.
> - 2) Minimizzare i diritti e isolare servizi, utenze e risorse tramite permessi DAC, permessi MAC, containerizzazione e virtualizzazione.
> - 3) Proteggere eseguibili e servizi critici tramite wrapping, firewall e proxy applicativi, adottando adeguate politiche di patching tempestivo, logging e auditing.
>
> **Fonti:** `08_Hardening.pdf`, `06_Linux-Security-Base.pdf`

#### 4.2. Descrivi una tecnica per la replica dei log di sistema su un server apposito.

> **Risposta**
>
> - Consolidamento remoto su un log server dedicato mediante il demone/protocollo di rete `syslog`: gli host vengono configurati per inoltrare una copia degli eventi di log verso un server centralizzato isolato e sottoposto a hardening (con protezione in scrittura dei log, rotazione/compressione e preferibilmente trasporto cifrato/autenticato su TCP+TLS anziché UDP in chiaro).
>
> **Fonti:** `08_Hardening.pdf`, `06_Linux-Security-Base.pdf`

#### 4.3. Il database degli utenti di una macchina deve contenere “in qualche forma” anche le password degli utenti. Che probelmi di sicurezza vedi? Che contromisure suggerisci.

> **Risposta**
>
> - Problemi di sicurezza: il database degli utenti è un bersaglio critico; se un attaccante riesce a leggerlo (es. per permessi errati o vulnerabilità in processi privilegiati che vi accedono come `passwd`), può eseguire attacchi off-line velocissimi (brute force, dizionario, rainbow tables) per recuperare le password.
> - Contromisure: separare gli hash in `/etc/shadow` accessibile solo a `root` (mantenendo `/etc/passwd` world-readable con segnaposto `x`), memorizzare solo hash crittografici robusti combinati con un `salt` casuale univoco per ogni utente (contro rainbow tables), imporre password robuste (proactive password selection) con politiche di aging, e proteggere i processi privilegiati che accedono al DB.
>
> **Fonti:** `070_systemSecurity.pdf`, `06_Linux-Security-Base.pdf`, `090_cryptographicMethods.pdf`

### 5. Sicurezza in azienda. Ti viene chiesto di fare una consulenza per un laboratorio di calcolo universitario a cui gli studenti possono accedere per utilizzare dei pc. Il cablaggio prevede che le macchine, compresa una per l’amministrazione, siano attestate tutte sullo stesso switch (switch con supporto 802.1D, 802.1Q, ecc.). Devi progettare gli aspetti tecnici e di processo relativi al soddisfacimento della seguente policy. a) Conformità alla normativa vigente per quanto riguarda la sicurezza dei dati personali. b) Isolamento tra le macchine nel senso che un virus o worm su una macchina non deve avere alcun impatto sulle altre attraverso la lan. c) In caso di segnalazioni da parte della polizia postale, deve essere possibile rintracciare l’utente che aveva in uso una macchina in un certo istante.

#### 5.1. Cosa suggerisci per soddisfare il punto (a) della policy?

> **Risposta**
>
> - Includere esplicitamente la conformità normativa (es. GDPR) nella policy del piano di sicurezza concordata con il management, censire i dati personali nell'inventario dello stato attuale, condurre l'analisi dei rischi progettando contromisure adeguate, definire procedure di incident response con notifiche obbligatorie e pianificare revisioni periodiche del piano.
>
> **Fonti:** `057_pianificazione.pdf`

#### 5.2. Cosa suggerisci per soddisfare il punto (b) della policy?

> **Risposta**
>
> - Applicare il principio di isolamento/confinamento a livello 2 e 3: configurare VLAN (IEEE 802.1Q) sullo switch per separare i domini di broadcast, isolando in particolare la macchina di amministrazione e i PC degli studenti, affiancando il filtraggio tramite firewall tra i segmenti e il broadcast limit (storm control) sullo switch.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`, `059_designPrinciples.pdf`

#### 5.3. Cosa suggerisci per soddisfare il punto (c) della policy?

> **Risposta**
>
> - Adottare il modello AAA con strict accountability: assegnare uno User ID individuale a ogni studente (relazione 1 a 1 tra utente fisico e account), imporre autenticazione nominale (es. login centralizzato o autenticazione su porta IEEE 802.1X / captive portal sullo switch) e registrare gli accessi con logging centralizzato su log server protetto e auditing periodico.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `085_networkSecurity_proxy_nids_livelli_1e2.pdf`, `08_Hardening.pdf`

### 6. Merkel Hash Tree (MHT).

#### 6.1. Descrivi la struttura di un MHT.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Come è fatta la “prova di non esistenza” di un elemento? Come si fa a verificarla?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Supponi che un attaccante voglia sostituire un valore di una sola foglia con un altro. Cosa dovrebbe essere in grado di fare rispetto alla funziona di hash su cui si basa il MHT?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 20.06.2013

*File originale: `exams/sicurezza_2013-06-20.pdf`*

### 1. Attacchi ai sistemi di autenticazione. Confronta gli attacchi on-line (in cui il prompt di login è accessibile via rete) e off-line (in cui il database utenti/password è disponibile in locale), compilando la seguente tabella con le tue considerazioni.

```text
                       On-line                                      Off-line
```

Quali sono gli
strumenti tipici
necessari ad un
hacker per
portare
l’attacco?

Fai delle
considerazioni
sul tempo
necessario
all’attacco.

Elenca delle
contromisure
adottabili.
> **Risposta**
>
> - Strumenti tipici: On-line: script per effettuare tentativi diretti di login via rete (non richiedono l'accesso al DB utenti); Off-line: accesso al database degli utenti/password unito a software password cracker (brute force, dizionari, rainbow tables) e potenza di calcolo locale/GPU/cloud.
> - Considerazioni sul tempo: On-line: molto lenti (da poche password/sec fino a migliaia al più); Off-line: velocissimi e parallelizzabili (fino a miliardi di password/sec in base al budget dell'attaccante).
> - Contromisure: On-line: facili da bloccare tramite logging dei tentativi, ritardo dopo ogni tentativo, ritardo a crescita esponenziale e blocco (lock) temporaneo o permanente dell'account dopo un numero massimo di tentativi falliti; Off-line: controllo di accesso stretto sul DB utenti (es. `/etc/shadow`), defence in depth con hashing robusto e salting (contro rainbow tables) e scelta di password robuste contro il brute force.
>
> **Fonti:** `070_systemSecurity.pdf`, `06_Linux-Security-Base.pdf`, `090_cryptographicMethods.pdf`

### 2. Sicurezza in azienda. Durante il tuo normale lavoro in azienda ti accorgi che un certo software X va in crash nel momento in cui si apre un file “fuori formato”. Il software X viene usato da gran parte dei dipendenti tutti i giorni ed è un prodotto commerciale non customizzato (per esempio è un famoso lettore di PDF).

#### 2.1. Fai delle considerazioni tecniche circa la pericolosità di tale situazione.

> **Risposta**
>
> - Un crash all'apertura di un file fuori formato è un tipico sintomo di corruzione della memoria (buffer overflow / buffer overrun), che può consentire a un attaccante di iniettare ed eseguire codice macchina arbitrario (shellcode o ROP) con i privilegi dell'utente che apre il file.
> - Essendo un prodotto commerciale non customizzato usato quotidianamente da gran parte dei dipendenti, l'esposizione è molto ampia e un eventuale exploit noto o 0-day avrebbe un impatto aziendale elevato.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `08_Hardening.pdf`, `057_pianificazione.pdf`

#### 2.2. Supponi che il tuo ruolo nell’azienda non sia in alcuna relazione con la sicurezza e supponi che esista un responsabile della sicurezza. Che cosa ti aspetti che faccia tale responsabile nel momento in cui viene a conoscenza del problema?

> **Risposta**
>
> - Valutare il rischio (impatto e frequenza) nell'ambito del piano di sicurezza e verificare tempestivamente la disponibilità di security patch o upgrade presso il vendor (essendo software proprietario si dipende dal vendor per la patch binaria).
> - Se la patch tarda ad arrivare, applicare misure temporanee quali spegnimento/rimozione del software vulnerabile, riduzione dei privilegi/confinamento (es. esecuzione con utenze non privilegiate o sandbox) o wrapping, monitorando eventuali anomalie tramite logging, IDS e auditing.
>
> **Fonti:** `057_pianificazione.pdf`, `08_Hardening.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 2.3. Supponi che non esista un responsabile della sicurezza. Che opzioni hai per dare un vantaggio

1. all’azienda
2. alla comunità
3. a te stesso (puoi elencare azioni “non-etiche” interessanti se ne conosci)
1. all’azienda

2.   alla comunità

### 3. a te stesso

> **Risposta**
>
> - 1. All'azienda: segnalare il problema al management/IT proponendo di applicare tempestivamente eventuali patch del vendor, adottare misure temporanee (rimozione/sostituzione del software, riduzione dei privilegi, confinamento) e strutturare un piano di sicurezza.
> - 2. Alla comunità: segnalare la vulnerabilità al vendor affinché possa sviluppare e distribuire una security patch binaria a beneficio di tutti gli utilizzatori.
> - 3. A te stesso: i PDF caricati nella cartella non trattano pratiche non-etiche o mercati di vulnerabilità; dal punto di vista tecnico documentato nei PDF, la falla evidenzia una potenziale vulnerabilità di corruzione della memoria analizzabile per studio difensivo/hardening.
>
> **Fonti:** `08_Hardening.pdf`, `057_pianificazione.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

3. Web security. Descrivi brevemente i seguenti problemi di mostrandone un semplice esempio.
#### 3.1. SQL injection

Descrizione:

Esempio:
> **Risposta**
>
> - Descrizione: vulnerabilità server-side che si verifica quando input non fidati forniti dall'utente vengono concatenati direttamente in una query SQL inviata al DBMS, che non distingue tra istruzioni SQL e dati e può quindi vedere alterata la logica della query (es. login bypass o estrazione dati via UNION/Blind/Time-based).
> - Esempio: in una query di autenticazione costruita concatenando l'input utente (`WHERE email = '<input>' AND password = '...'`), l'inserimento di caratteri sintattici SQL (come un apice seguito da una condizione booleana sempre vera e un commento) altera la clausola `WHERE` consentendo il bypass del controllo password.
>
> **Fonti:** `04_SQL_Injection.pdf`

#### 3.2. Non-persistent XSS

Descrizione:

Esempio:
> **Risposta**
>
> - Descrizione (Reflected XSS): vulnerabilità client-side in cui dati forniti in una richiesta HTTP (GET/POST) vengono immediatamente riprodotti ("riflessi") senza sanificazione nella risposta HTML del server ed eseguiti come JavaScript nel browser della vittima nel contesto dell'origine legittima; richiede che l'attaccante induca la vittima a cliccare su un link apposito.
> - Esempio: un endpoint PHP che stampa direttamente `echo 'hello ' $_GET['name'];` richiamato tramite un URL il cui parametro `name` contiene un tag `<script>` provoca l'esecuzione dello script nel browser della vittima.
>
> **Fonti:** `05_XSS_CSRF.pdf`

#### 3.3. Persistent XSS

Descrizione:

Esempio:
> **Risposta**
>
> - Descrizione (Stored XSS): forma più grave di XSS in cui i dati malevoli inseriti dall'attaccante vengono memorizzati permanentemente lato server (es. in un database, forum o commenti) e successivamente mostrati senza sanificazione a ogni utente che visita la pagina, senza bisogno di inviare link alle vittime.
> - Esempio: un attaccante inserisce un tag `<script>` nel corpo di un commento di un blog; ogni visitatore o amministratore che apre l'articolo esegue automaticamente il codice JavaScript nel proprio browser.
>
> **Fonti:** `05_XSS_CSRF.pdf`

#### 3.4. Cross site request forgery.

Descrizione:

Esempio:
> **Risposta**
>
> - Descrizione: vulnerabilità client-side che induce il browser di un utente autenticato su un'applicazione fidata ad eseguire una transazione non intenzionale, sfruttando il fatto che il browser allega automaticamente i cookie di sessione validi alle richieste dirette verso quel dominio.
> - Esempio: una pagina controllata dall'attaccante include un elemento (come un tag `<img>` o un form auto-inviante) che punta a un endpoint transazionale di una banca su cui la vittima è autenticata; il browser invia la richiesta con i cookie della vittima e il server esegue l'operazione.
>
> **Fonti:** `05_XSS_CSRF.pdf`

### 4. IDS

#### 4.1. Che significano “falso positivo” e “falso negativo”?

> **Risposta**
>
> - Falso positivo: allarme ingiustificato generato dall'IDS su traffico lecito; Falso negativo: attacco o intrusione reale che non viene rilevata dall'IDS.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

#### 4.2. Secondo te sono più pericolosi i falsi negativi o i falsi positivi? Perché?

> **Risposta**
>
> - Entrambi comportano rischi critici in contesti diversi: i falsi negativi sono molto pericolosi perché lasciano passare attacchi reali senza generare alcun allarme (es. a causa di firme mancanti su 0-day o perdita di pacchetti per saturazione), mentre i falsi positivi sono particolarmente pericolosi quando l'IDS opera in modalità attiva (IPS), poiché le azioni automatiche di blocco possono causare gravi disservizi accidentali su traffico legittimo.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

#### 4.3. Considera un IDS di rete, discuti i problemi tecnici e le soluzioni relative all’installazione in una rete switchata.

> **Risposta**
>
> - Problema tecnico: in una rete switchata i pacchetti unicast non vengono inoltrati su tutte le porte, quindi uno sniffer NIDS non vede il traffico altrui; inoltre la porta di destinazione che riceve il traffico replicato può saturarsi e perdere pacchetti, causando falsi negativi.
> - Soluzioni: configurare sullo switch il port mirroring, multi-port mirroring o VLAN mirroring verso la destination port del NIDS; per scalare oltre i limiti di una singola macchina si impiegano cluster di NIDS bilanciati tramite "mezza aggregazione" Link Aggregation (1/2 LAg), così che tutti i pacchetti e entrambi i flussi di una stessa connessione TCP siano inviati deterministicamente al medesimo nodo NIDS.
>
> **Fonti:** `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

### 5. Rainbow tables

#### 5.1. Qual’è la principale applicazione delle rainbow tables per un hacker?

> **Risposta**
>
> - L'applicazione principale è l'inversione degli hash delle password (attacchi off-line sui database utenti/password), realizzando un trade-off spazio-tempo ottimale tra il calcolo brute force al volo (lento) e la memorizzazione completa di tutte le coppie password-hash (eccessiva occupazione di memoria).
>
> **Fonti:** `090_cryptographicMethods.pdf`, `070_systemSecurity.pdf`

#### 5.2. Descrivi la struttura di una rainbow table e l’algoritmo di ricerca al suo interno. Struttura:

Algoritmo di ricerca:
> **Risposta**
>
> - Struttura: si usa una funzione di riduzione deterministica `r: hashes -> passwords` per costruire catene (rainbow chain) di lunghezza `k` alternando hash e riduzione (`p1 -> h1=h(p1) -> p2=r(h1) ->.. -> hn`); nella tabella vengono memorizzati soltanto il punto iniziale e finale di ogni catena `(p1, hn)`, risparmiando un fattore `k` di spazio (spazio `O(n/k)`).
> - Algoritmo di ricerca: dato l'hash target `g1`, si cerca se compare tra gli `hn` finali; in caso positivo si rigenera la catena da `p1` fino a trovare la password precedente a `g1`; in caso negativo si calcola `g2 = h(r(g1))` e si ripete la ricerca tra gli `hn`, iterando fino a `k` volte (tempo `O(k log n)`).
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 5.3. Qual’è la contromisura tipica per gli attacchi basati su raibow tables?

> **Risposta**
>
> - Il salting: associare a ciascun utente una stringa casuale univoca `s` (salt) memorizzando la coppia `<s, h(p, s)>`; concatenando password e salt si proietta l'input in uno spazio talmente vasto da rendere inefficaci le rainbow tables precalcolate (servirebbe una tabella dedicata per ogni singolo salt).
>
> **Fonti:** `090_cryptographicMethods.pdf`, `070_systemSecurity.pdf`, `06_Linux-Security-Base.pdf`

### 6. Windows security

#### 6.1. Descrivi ciò che va in input al security reference monitor.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Esprimi brevemente il vantaggio e lo svantaggio di tale approccio rispetto a ciò che viene fatto in unix. Vantaggio:

Svantaggio:
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 19.02.2013

*File originale: `exams/sicurezza_2013-02-19.pdf`*

### 1. Sicurezza delle reti.

```text
Considera la rete in figura                                                                                                                         Internet
                                                                                 DMZ
                                                                                    10.4.4.0/24

I firewall delle sedi di Roma, Torino e Milano                                         eth2                                              eth2
                                                                                              firewall
sono collegati tra loro tramite uno switch a                        Torino                                                    firewall                    Milano
                                                                                                  eth1                    eth1
Bologna.                                                                            eth0                                                    eth0
                                                                               10.1.1.0/24                                                      10.2.2.0/24
Il firewall di Milano fa anche NAT rispetto a                                                                        Bologna
Internet.                                                                                                            switch

                                                                                                                 eth1
La configurazione per tutti i firewall è la                                                                        firewall
seguente.                                                                              Roma
                                                                                                                 eth0
                                                                                                   10.3.3.0/24
```

Roma, Torino, Milano
```text
:FORWARD DROP
-A FORWARD -m state –state
```

RELATED,ESTABLISHED -j ACCEPT
```text
-A FORWARD –i eth0 -m state --state NEW -j ACCEPT
```

#### 1.1. Quali utenti tra quelli di Roma Milano e Torino possono accedere ad Internet? Perchè gli altri non ci riescono? Cosa puoi dire della DMZ?

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 1.2. Sugerisci delle modifiche alle configurazioni per far sì che (1) gli utenti di Roma e Milano possano accedere ad Internet ma quelli di Torino no, (2) gli utenti di Torino e Roma possano accedere alla DMZ ma quelli di Milano no.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 1.3. La configurazione che hai suggerito è vulnerabile a spoofing? In caso affermativo, suggerisci delle contromisure sottofoma di modifiche di configurazione.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 2. Sicurezza del codice. Considera il seguente codice C in cui la funzione quotedCopy() fa la copia di una stringa aggiungendo delle backslash prima di dei caratteri backquote « ` ». void quotedCopy(char* from, char* to) { ... }

```text
      int main(int argc, char** argv) {
               char inpt[1001], quotedInpt[1003];
               char *command;
               scanf(“%1000s”,inpt);
               quotedCopy(inpt, quotedInpt);
               command=malloc(sizeof(quotedInpt)+20);
               sprintf(command, “ls –l %s”, quotedInpt);
               system(command);
      }
```

#### 2.1. Sottolinea le righe di codice che secondo te introducono una vulnerabilità e descrivi i relativi problemi di sicurezza.

> **Risposta**
>
> - Righe vulnerabili: `char inpt[1001], quotedInpt[1003];` e `quotedCopy(inpt, quotedInpt);` -> Stack-based buffer overflow: `inpt` può contenere fino a 1000 caratteri, ma se include più di 2 backquote (`` ` ``), `quotedCopy` raddoppia ciascun backquote aggiungendo una backslash superando i 1003 byte di `quotedInpt` (fino a 2001 byte nel caso peggiore).
> - Righe vulnerabili: `sprintf(command, "ls -l %s", quotedInpt);` e `system(command);` -> Command injection: fare l'escape solo del backquote è insufficiente perché la shell interpreta molti altri metacaratteri e operatori (`;`, `|`, `&&`, `||`, `$(...)`, `\n`) che consentono di eseguire comandi arbitrari.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`

#### 2.2. Se tu potessi cambiare il codice come risolveresti i problemi riscontrati?

> **Risposta**
>
> - Eliminare `system()` e la shell, eseguendo direttamente `/bin/ls` tramite `execve` (passando gli argomenti separati in un vettore `argv` e un ambiente nullo/controllato) oppure utilizzando direttamente le chiamate di sistema/libreria per leggere la directory.
> - Validare l'input con una whitelist rigorosa (impedendo opzioni `-...` e sequenze `../` di path traversal) ed eliminare le copie potenzialmente eccedenti la dimensione del buffer.
>
> **Fonti:** `02_Command_and_Code_Injections.pdf`, `072_systemSecurityUnix.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 3. Sicurezza delle Public Key Infrustructure (PKI).

#### 3.1. I certificati delle CA sono diversi dagli altri. Spiega le motivazioni di tale approccio e che verifiche deve fare un browser in quest’ambito.

> **Risposta**
>
> - Motivazioni: senza una distinzione esplicita tra certificati di CA e certificati di utenti finali, qualsiasi subject potrebbe usare la propria chiave privata per firmare certificati per altri; per questo i certificati includono il campo `usage` (`signCert` per CA delegate vs `signData` per utenti finali, espresso in X.509v3 con l'estensione `Basic Constraints: CA:TRUE`) ed eventuali `Name Constraints` che limitano lo spazio dei nomi delegato.
> - Verifiche del browser (verifier): deve validare l'intera catena di certificati risalendo fino a una Trust Anchor preconfigurata e controllare che ogni certificato di CA nella catena sia esplicitamente autorizzato a firmare certificati (e rispetti eventuali vincoli sul nome).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 3.2. Validità del certificato. Perché è necessario avere tale vincolo in un certificato? Come si deve comportare un browser in quest’ambito?

> **Risposta**
>
> - Motivazione: la probabilità che una chiave privata venga compromessa aumenta con il passare del tempo ("deterioramento" della chiave), pertanto è necessario limitare la validità del certificato a un arco temporale definito (`Not Before` / `Not After`).
> - Comportamento del browser: il verifier ha l'onere di controllare che tutti i certificati della catena rientrino nel proprio intervallo di validità rispetto all'orologio di sistema (anche se nella pratica alcuni verifier possono trascurare tale verifica).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 3.3. Cosa succede se una chiave privata viene erroneamente pubblicata? Descrivi rischi e contromisure previste.

> **Risposta**
>
> - Rischi: poiché un certificato asserisce che qualunque cosa firmata con la corrispondente chiave privata proviene dal subject, chiunque ottenga la chiave privata pubblicata può impersonare il subject senza alcuno sforzo.
> - Contromisure: revoca immediata del certificato richiesta dal subject all'issuer (CA); la CA pubblica il Serial Number del certificato nella Certificate Revocation List (CRL, firmata, periodica e con timestamp) e/o rende disponibile lo stato in tempo reale tramite un server OCSP (RFC 2560), che il verifier deve consultare per verificare che nessun certificato della catena sia revocato.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

### 4. Principi di progettazione

#### 4.1. Descrivi brevemente il principio del confinamento

> **Risposta**
>
> - Il principio del confinamento (isolamento) consiste nel separare soggetti e oggetti in zone di sicurezza limitando comunicazione e condivisione di risorse, così da frenare la propagazione degli incidenti (es. malware), proteggere soggetti critici, contenere soggetti vulnerabili, semplificare la gestione e ridurre i single point of failure.
>
> **Fonti:** `059_designPrinciples.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

#### 4.2. Descrivi brevemente il principio del minimo privilegio

> **Risposta**
>
> - Il principio del minimo privilegio (minimalità dei diritti / Least Privilege) prevede di concedere a ciascun soggetto esclusivamente i diritti strettamente necessari allo svolgimento dei propri compiti e per il tempo necessario, preferendo whitelist a blacklist e assegnando i permessi per ruolo (RBAC).
>
> **Fonti:** `059_designPrinciples.pdf`

#### 4.3. Elenca tre meccanismi a te noti nell’ambito dei sistemi operativi (ad esempio nell’ambito dei sistemi unix o windows), che sono preposti ad attuare politiche di confinamento e/o restrizione di privilegio.

> **Risposta**
>
> - 1) Permessi DAC del filesystem e utenze/gruppi non privilegiati (con eventuale delega controllata tramite `sudo` o bit `suid`/`sgid` su utenti/gruppi dedicati).
> - 2) Sistemi di Mandatory Access Control (MAC) come SELinux e AppArmor su Linux (o MIC su Windows).
> - 3) Containerizzazione, virtualizzazione e meccanismi di isolamento come `chroot`.
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `06_Linux-Security-Base.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`, `08_Hardening.pdf`

#### 4.4. Il principio del minimo privilegio in unix è molto complesso da attuare a livello di processo, cioè come vincoli imposti alle system call che il processo può invocare. Mostra due esempi di politiche difficili da supportare in unix.

> **Risposta**
>
> - 1) Privilegi binari root vs. non-root sulle system call di rete/sistema: in Unix un processo con `EUID = 0` ha pieni poteri senza limitazioni, mentre un processo non privilegiato non può fare bind su porte `< 1024` né aprire raw socket (es. `ping`), rendendo difficile concedere solo una singola capacità senza ricorrere a `root`/delega o a strumenti MAC.
> - 2) Granularità limitata sul filesystem ("impossible access" e assenza di mediazione completa continua): ad esempio non è possibile consentire a un utente di modificare solo la propria password in `/etc/shadow` senza dargli accesso all'intero file (serve delega tramite `passwd` suid), né revocare dinamicamente i diritti di lettura/scrittura su un file già aperto poiché il controllo avviene solo alla `open`.
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`, `070_systemSecurity.pdf`, `059_designPrinciples.pdf`

### 5. Perfect forward secrecy. Descrivi.

> **Risposta**
>
> - La Perfect Forward Secrecy (PFS) è la proprietà di un protocollo crittografico per cui la compromissione futura delle chiavi private o dei segreti a lungo termine di una o entrambe le parti non compromette la riservatezza delle comunicazioni svolte nel passato.
> - Si realizza negoziando chiavi di sessione mediante chiavi effimere (tipicamente con Diffie-Hellman effimero autenticato, DHE/ECDHE, o Ephemeral RSA) che vengono distrutte irrevocabilmente dalla memoria subito dopo il calcolo della chiave di sessione o la chiusura della sessione; in tal modo nemmeno la registrazione passiva di tutto il traffico storico seguita dal furto delle chiavi a lungo termine consente di decifrare il passato.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 6. Considera i rischi legati all’adozione di un database in cloud pubblica rispetto alle seguenti coordinate di sicurezza: confidenzialità, integrità, disponibilità. Per ciascuna di esse descrivi brevemente, rischio, una contromisura ed eventuali limiti di applicabilità della contromisura indicata.

#### 6.1. Confidenzialità. Rischio

Contromisura

Limiti
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Integrità. Rischio

Contromisura

Limiti
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Disponibilità. Rischio

Contromisura

Limiti
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 18.07.2012

*File originale: `exams/sicurezza_2012-07-18.pdf`*

### 1. Rispondi alle seguenti domande sulle vulnerabilità dei siti web

#### 1.1. Descrivi l'attacco XSS persistente facendo un esempio.

Descrizione

esempio
> **Risposta**
>
> - Descrizione: nell'XSS persistente (Stored XSS) i dati malevoli inseriti dall'attaccante vengono salvati permanentemente dall'applicazione (es. in un database, nei log o nei commenti di un forum) e successivamente serviti senza sanificazione agli altri utenti, eseguendo JavaScript arbitrario nei loro browser nel contesto dell'origine fidata senza bisogno di inviare link alle vittime.
> - Esempio: un attaccante inserisce un tag `<script>` in un commento di un blog; ogni utente o amministratore che visualizza quella pagina subisce automaticamente l'esecuzione dello script nel proprio browser.
>
> **Fonti:** `05_XSS_CSRF.pdf`

#### 1.2. Un sito web con url http://... che ha una form la cui action punta ad un url https://.... può essere considerato sicuro secondo te? Discuti il problema rispetto alla percezione dell'utente e a un possibile

attacco a tua scelta.
Percezione dell’utente

Attacco
> **Risposta**
>
> - Non può essere considerato sicuro, perché la pagina contenente la form viaggia in chiaro su HTTP (protocollo non cifrato e non autenticato).
> - Percezione dell'utente: l'utente non ha garanzia visiva sulla pagina della form (nessun lucchetto HTTPS) oppure, data la scarsa consapevolezza comune sul significato di certificati e HTTPS, si fida comunque senza accorgersi della mancata protezione iniziale.
> - Attacco: un attaccante Man-in-the-Middle attivo (es. tramite ARP poisoning in LAN o hijacking di rete) può intercettare e modificare al volo la risposta HTTP in chiaro prima che raggiunga il browser, cambiando l'attributo `action` della form da `https://...` a `http://...` o verso un server controllato dall'attaccante (oppure iniettando JavaScript per catturare i dati).
>
> **Fonti:** `01_HTTP_HTML_Web Security.pdf`, `055_vulnerabiliyNetwork.pdf`, `095_1_cryptographicApplications_PKI.pdf`

#### 1.3. Descrivi l'attacco di tipo cross site request forgery facendo un esempio

Descrizione

esempio
> **Risposta**
>
> - Descrizione: il Cross-Site Request Forgery (CSRF) induce il browser di un utente autenticato ad eseguire una richiesta transazionale non intenzionale verso un'applicazione web fidata, sfruttando l'invio automatico dei cookie di sessione da parte del browser verso il dominio target.
> - Esempio: un attaccante ospita una pagina con un tag `<img>` o un form auto-inviante diretto a un endpoint bancario (es. `http://bank.site/transact?to=attacker&money=1000`); se la vittima autenticata visita la pagina, il browser allega automaticamente i cookie di sessione e il server esegue il bonifico.
>
> **Fonti:** `05_XSS_CSRF.pdf`

### 2. Considera la rete in figura

```text
                                                                      Internet
                                                                                                        DMZ
                                                                                                                10.4.4.0/24

                                                                                          eth3
                                                firewall
                                 Torino                                        firewall          eth2
                                                eth1                                                          Milano
                                       eth0                                       eth1       eth0
                                  10.1.1.0/24                                                     10.2.2.0/24

                                                                      Bologna
                                                                      switch

                                                                  eth1
                                                                    firewall
                                                Roma
                                                                  eth0
                                                    10.3.3.0/24
```

I firewall delle sedi di Roma, Torino e Milano sono collegate tra loro tramite uno switch a Bologna. Le
configurazioni dei firewall sono le seguenti. Il firewall di Milano fa anche NAT rispetto a Internet.
Roma
```text
        :FORWARD DROP
        -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
        -A FORWARD –i eth0 -m state --state NEW -j ACCEPT
        -A FORWARD –i eth1 –s 10.4.4.0/24 -m state --state NEW -j ACCEPT
```

Torino
```text
        :FORWARD DROP
        -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
        -A FORWARD –i eth0 -m state --state NEW -j ACCEPT
        -A FORWARD –i eth1 –s 10.4.4.0/24 -m state --state NEW -j ACCEPT
```

Milano
```text
        :FORWARD DROP
        -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
        -A FORWARD -o eth2 -m state --state NEW -j ACCEPT
        -A FORWARD -o eth1 –s 10.4.4.0/24 -m state --state NEW -j ACCEPT
        -A FORWARD -i eth0 –o eth4 -m state --state NEW -j ACCEPT
```

#### 2.1. Compila la seguente matrice di accesso per la rete inserendo Q: Richiesta, R: Risposta. Ignora eventuali problemi relativi allo spoofing.

```text
                a Pc Roma               Pc Torino            Pc Milano        DMZ                 Internet
```

da
Pc Roma

Pc Torino

Pc Milano

DMZ

Internet
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.2. Descrivi i problemi di spoofing che trovi nelle configurazioni date, specificando anche da quali sorgenti possono venire gli attacchi e verso quali destinazioni possono essere inviati con successo.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.3. Dai una soluzione che prevenga i problemi di spoofing trovati al punto 2.2 e scrivi esplicitamente le configurazioni da aggiungere ai router di Roma Milano e Torino.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 3. Rispondi alle seguenti domande sulla sicurezza dei sistemi unix.

#### 3.1. Set UID bit: a cosa server, come funziona e che rischi di sicurezza comporta? A che cosa serve

come funziona

che rischi di sicurezza comporta
> **Risposta**
>
> - A che cosa serve: consente di superare i limiti di espressività del DAC Unix e il problema dell'"impossible access" tramite delega a un eseguibile controllore (es. `passwd`, `sudo`, `ping`), permettendo a utenti non privilegiati di compiere operazioni specifiche su risorse protette senza concedere loro accesso diretto.
> - Come funziona: quando un eseguibile ha il bit `suid` attivo (es. `-rwsr-xr-x`), il processo avviato assume `EUID` pari all'UID del proprietario del file (anziché dell'utente che lo ha lanciato) per il controllo di accesso del kernel.
> - Che rischi di sicurezza comporta: il programma `suid` gira con privilegi elevati (spesso `root`); qualsiasi bug o vulnerabilità nel codice (es. buffer overflow o command injection) consente all'attaccante di ottenere i privilegi del proprietario del file (es. accesso al DB utenti o pieno controllo del sistema).
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`, `070_systemSecurity.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 3.2. Permesso “serarch” per le directory: come viene rappresentato dai filesystem e che ruolo ha nell’algoritmo di controllo di accesso di un sistema unix? rappresentazione

ruolo nell’algoritmo di controllo di accesso.
> **Risposta**
>
> - Rappresentazione: nei filesystem Unix il permesso search sulle directory è rappresentato dal bit `x` all'interno delle triplette `rwx` (user, group, others) memorizzate nell'inode della directory.
> - Ruolo nell'algoritmo di controllo di accesso: è il primo controllo effettuato dal kernel per tutte le operazioni che ricevono un pathname; il processo deve possedere il permesso `x` (search) su tutte le directory attraversate nel percorso (compresa la directory corrente per pathname relativi) per poter raggiungere l'oggetto finale (anche per operazioni come `stat` o apertura di file interni).
>
> **Fonti:** `072_systemSecurityUnix.pdf`

### 4. Public Key Infrastructure

#### 4.1. Descrivi il motivo per avere certificati che siano validi per un limitato arco temporale. Chi ha l'onere di verificare la validita del certificato?

Motivazione

Chi verifica
> **Risposta**
>
> - Motivazione: la probabilità di compromissione della chiave privata cresce con il passare del tempo ("deterioramento" della chiave), quindi limitare la durata del certificato (`Not Before` / `Not After`) riduce l'esposizione.
> - Chi verifica: il verifier (es. il web browser), che ha l'onere di verificare che tutti i certificati della catena rientrino nel rispettivo periodo di validità.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 4.2. Descrivi il motivo per avere certificati che siano revocabili. Come avviene la revoca? Chi verifica se un certificato è stato revocato?

Motivazione

Procedura di revoca

Chi verifica
> **Risposta**
>
> - Motivazione: se una chiave privata viene compromessa prima della scadenza naturale del certificato, è necessario invalidare il certificato per impedire a chi possiede la chiave di impersonare il subject.
> - Procedura di revoca: il subject, appena scoperta la compromissione, richiede immediatamente la revoca all'issuer (CA); la CA inserisce il Serial Number del certificato nella Certificate Revocation List (CRL, lista firmata emessa periodicamente con timestamp e distribuita via HTTP/FTP) e/o aggiorna lo stato sul server di revoca on-line OCSP (RFC 2560).
> - Chi verifica: il verifier (es. browser), che ha l'onere di controllare tramite CRL aggiornata o query OCSP che nessun certificato della catena sia stato revocato.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 4.3. Descrivi il motivo per avere certificati che non siano usabili per firmare altri certificati. Chi attua tale verifica?

Motivazione

Chi verifica
> **Risposta**
>
> - Motivazione: se non si limitasse l'uso della chiave certificata (campo `usage=signData` per utenti finali vs `usage=signCert` / X.509v3 `Basic Constraints: CA:TRUE` per CA), qualunque subject potrebbe emettere e firmare certificati validi per altri soggetti.
> - Chi verifica: il verifier (es. browser) durante la validazione della catena di certificati.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 4.4. Certificati self-signed. Qual è la valenza di sicurezza di tali certificati? Motiva la risposta.

> **Risposta**
>
> - I certificati self-signed (autofirmati) non hanno alcuna valenza o semantica di fiducia intrinseca: servono unicamente come formato uniforme e comodo per memorizzare una chiave pubblica associata a un nome.
> - Nel caso delle Root CA (Trust Anchor) preinstallate nei browser, la fiducia non deriva dal fatto che il certificato sia autofirmato, bensì dalla scelta a priori del produttore del browser (o dell'utente) di fidarsi di quella Trust Anchor.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

### 5. Pianificazione della sicurezza

#### 5.1. Supponi di dover far capire al tuo capo (che non si occupa di sicurezza) il valore di un certo piano di sicurezza già redatto. Elenca brevemente gli aspetti che metteresti in risalto per metterlo in grado di decidere se eseguire il piano o no.

> **Risposta**
>
> - Presentare una sintesi chiara degli obiettivi, del perimetro e della policy concordata (inclusa la conformità normativa e le responsabilità).
> - Evidenziare la tabella dei rischi ordinata per importanza rispetto all'impatto massimo sostenibile dall'organizzazione, la razionalizzazione degli interventi (buoni risultati con spesa contenuta), la pianificazione finanziaria con i costi complessivi (TCO) e la roadmap incrementale (piano di rientro) che diluisce le risorse nel tempo.
>
> **Fonti:** `057_pianificazione.pdf`

#### 5.2. Quali sono secondo te delle buone pratiche per progettare le contromisure e per pianificare il loro acquisto/deployment?

> **Risposta**
>
> - Progettazione delle contromisure: valutarle in base all'efficacia (rischio residuo) verificando che non introducano nuovi rischi, considerare l'intero Total Cost of Ownership (acquisto, competenze, consulenze, gestione, manutenzione, impatto su usabilità/produttività) e rispettare i vincoli trasversali definiti nel piano.
> - Acquisto e deployment: adottare il ciclo iterativo Plan-Do-Check-Act realizzando progetti pilota su piccola scala e un contingency plan per interventi complessi, attuare il piano di rientro in modo incrementale dando precedenza ai rischi maggiori e coordinandosi con gli altri piani aziendali, e prevenire conflitti di interesse separando chi redige, chi attua e chi revisiona.
>
> **Fonti:** `057_pianificazione.pdf`

### 6. Considera un database A in locale, di una sola tabella con molti record, aggiornato di frequente (ad sempio con insert e delete di interi record), e un backup remoto B collocato su un server non fidato presso un cloud provider. B è aggiornato in sincronia con A ma non viene mai letto se non in caso di disaster recovery.

#### 6.1. Poiché B è non fidato potrebbe essere manomesso. Vorremmo mantenere un hash H in locale dell'intero database A in modo da rilevare eventuali manomissioni di B. Descrivi un modo per fare questo badando all'efficienza dell'operazione di aggiornamento.

Descrizione della soluzione proposta per mantenere H

Complessità computazionale dell'aggiornamento del db (es. insert di un record) comprendente il ricalcolo di H
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Supponi che in caso di disaster recovery si rilevi che l'hash di B non sia pari ad H. Secondo la tua soluzione è possibile distinguere parti manomesse da parti integre? Spiega.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 07.02.2012

*File originale: `exams/sicurezza_2012-02-07.pdf`*

### 1. Considera il seguente codice C e rispondi alle seguenti domande.

```text
       int main(int argc, char** argv) {
                char from[1001];
                char to[2001];
                char *args[2];
                scanf(“%2000s %1000s”, from, to);
                args[0]=”/bin/cp”;
                args[1]=from;
                args[2]=to;
                args[3]=NULL;
                execve(args[0], args, NULL);
                printf(“copia eseguita con successo”)
       }
```

#### 1.1. Sottolinea le righe di codice che introducono una vulnerabilità.

> **Risposta**
>
> - Righe che introducono vulnerabilità: `char *args[2];`, `scanf("%2000s %1000s", from, to);`, `args[2]=to;` e `args[3]=NULL;` (oltre all'assenza di validazione degli argomenti prima di `execve(args[0], args, NULL);`).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `08_Hardening.pdf`

#### 1.2. Elenca i problemi di sicurezza che riscontri nel codice sopra riportato.

> **Risposta**
>
> - Stack-based buffer overflow su `from`: `from` è grande 1001 byte, ma `scanf("%2000s %1000s", from, to)` legge fino a 2000 caratteri (+ `\0`) dentro `from` (i limiti sono invertiti rispetto a `from` e `to`).
> - Stack-based buffer overflow sull'array `args`: `args` è dichiarato con soli 2 elementi (`char *args[2]`), quindi gli assegnamenti `args[2]=to` e `args[3]=NULL` scrivono fuori dai limiti dell'array nello stack.
> - Mancata validazione degli input `from` e `to`: un utente potrebbe passare opzioni per `cp` (che iniziano con `-`) o percorsi arbitrari (path traversal).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `08_Hardening.pdf`, `03_File_Disclosure_and_Server-Side_Request_Forgery.pdf`

#### 1.3. Nel fare i test si riscontra che “copia eseguita con successo” non viene mai stampato? Che significa?

> **Risposta**
>
> - Significa che `execve()` ha avuto successo: la system call `execve()` sostituisce completamente il processo corrente con il nuovo eseguibile (`/bin/cp`) e non ritorna mai al chiamante se va a buon fine; l'istruzione `printf` successiva viene raggiunta solo se `execve()` fallisce.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `06_Linux-Security-Base.pdf`

#### 1.4. Supponi di sostituire execve(args[0], args, NULL) con il seguente codice

```text
      char cmd[3020];
```

sprintf(cmd, “/bin/cp %s %s”, from, to); /* come printf ma output nella stringa cmd*/
```text
      system(cmd); /* esegue cmd in una shell */
```

Che problemi di sicurezza riconosci?
> **Risposta**
>
> - Command injection: `system(cmd)` passa la stringa assemblata con gli input non sanificati `from` e `to` a una shell, permettendo a un attaccante di iniettare metacaratteri shell (`;`, `|`, `&&`, `||`, `$(...)`, backtick) ed eseguire comandi arbitrari.
> - Rimane inoltre lo stack-based buffer overflow nella precedente `scanf` sul buffer `from[1001]` (mentre `cmd[3020]` è sufficiente per contenere `/bin/cp `, `from` e `to` nei limiti letti).
>
> **Fonti:** `02_Command_and_Code_Injections.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 2. Rispondi alle seguenti domande su Distributed DoS

#### 2.1. Descrivi il concetto di botnet e il ruolo svolto nei DDoS?

> **Risposta**
>
> - Una botnet (come la botnet Mirai, alimentata ad esempio dallo sfruttamento di password di default su apparati di rete e IoT) è un insieme di nodi compromessi usati per generare in modo coordinato grandi volumi di flussi distribuiti (spesso con IP spoofati) negli attacchi Distributed DoS (DDoS) volti a saturare la banda o le risorse del bersaglio.
>
> **Fonti:** `059_designPrinciples.pdf`, `055_vulnerabiliyNetwork.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 2.2. Descrivi il DDoS noto come syn-flood e i meccanismi su cui fa leva per interrompere il servizio.

> **Risposta**
>
> - Il SYN-flood invia grandi volumi di pacchetti TCP SYN con indirizzi IP sorgente spoofati casuali verso il server bersaglio senza mai completare il three-way handshake.
> - Fa leva sul fatto che il server, alla ricezione di ogni SYN, alloca i buffer/risorse per la connessione TCP mezza aperta, invia SYN+ACK e mantiene allocata la memoria in attesa dell'ACK fino alla scadenza del timeout, saturando così le risorse del server e interrompendo il servizio.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

#### 2.3. Descrivi la contromisura nota come syn-cookies?

> **Risposta**
>
> - I SYN cookies (attivabili sul server o su un SYN-proxy, es. su Linux con `echo 1 > /proc/sys/net/ipv4/tcp_syncookies`) consentono di rispondere ai pacchetti SYN senza mantenere stato, codificando lo stato firmato con un segreto `s` nel TCP sequence number del SYN+ACK (es. `n | hash(n|s)` con `n` derivato da IP, porte e timestamp).
> - Il client legittimo restituisce tale numero incrementato di 1 nell'ACK, permettendo al server di verificare la firma e allocare la connessione solo a handshake completato; i limiti sono lo spazio ristretto di 32 bit del sequence number e il supporto limitato a TCP options e MSS.
>
> **Fonti:** `080_networkSecurity_firewalls_antiDDoS_HA.pdf`

### 3. Il client Alice contatta il server Bob, sulla stessa lan, usando il protocollo ssl con la seguente cypher suite: TLS_RSA_WITH_RC4_128_SHA. Cindy, sulla stessa lan, vorrebbe visionare il contenuto della comunicazione. Rispondi alle seguenti domande.

#### 3.1. Supponi che Cindy voglia sniffare il traffico tra A e B, se la lan è switchata che tecnica deve adottare?

> **Risposta**
>
> - In una LAN switchata Cindy può adottare l'ARP poisoning/spoofing (inviando gratuitous ARP reply ad Alice e Bob per interporsi nel traffico come MitM passivo) oppure il MAC flooding (saturando la tabella CAM/source address table dello switch per farlo comportare come un hub e ricevere tutto il traffico).
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

#### 3.2. Supponi che Cindy sniffi il traffico fra A e B, riesce a vedere il contenuto in chiaro o cifrato?

```text
                           Chiaro        cifrato      (metti una x sulla risposta corretta)
```

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.3. Il server è autenticato?   SI        NO        (metti una x sulla risposta corretta)

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.4. Il client è autenticato?   SI        NO        (metti una x sulla risposta corretta)

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.5. Supponi che Cindy sia a conoscenza di tutti i segreti a lungo termine in gioco. Cindy riesce a decodificare il traffico? Descrivi il perché.

```text
DECODIFICA              NON DECODIFICA (metti una x sulla risposta corretta)
```

Perché?
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.6. Conosci un modo per evitare che la conoscenza dei segreti a lungo termine possa permettere a Cindy di decodificare il traffico semplicemente sniffandolo?

> **Risposta**
>
> - Utilizzare un protocollo dotato di Perfect Forward Secrecy (PFS), basato su chiavi effimere come Diffie-Hellman effimero autenticato (DHE / ECDHE) o Ephemeral RSA, distruggendo irrevocabilmente le chiavi effimere dalla memoria al termine della negoziazione/sessione: in questo modo le chiavi a lungo termine servono solo per l'autenticazione (firma) e lo sniffing passivo non consente mai di decifrare retroattivamente il traffico.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 4. Rispondi alle seguenti domande sul confinamento e sul controllo di accesso nei sistemi unix

#### 4.1. E’ possibile per un utente X far sì che i propri file siano accessibili solo da X? Eventualmente descrivi come.

> **Risposta**
>
> - Sì (fatta eccezione per `root`, che con `EUID = 0` non ha limitazioni): poiché il controllo di accesso del filesystem Unix è discrezionario (DAC), il proprietario X può usare `chmod` per rimuovere tutti i permessi a group e others sui propri file e directory (es. `chmod 600` sui file, `chmod 700` sulle directory o `chmod go-rwx`).
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

#### 4.2. E’ possibile per un amministratore far sì che i file dell’utente X siano accessibili solo da X indipendentemente dalla sbadataggine di X? Eventualmente descrivi come.

> **Risposta**
>
> - Sì, in due modi: 1) tramite DAC, collocando i file di X all'interno di una directory padre (es. `/home/X` o directory superiore) di cui X non è proprietario (quindi X non può eseguirvi `chmod`) con permessi che negano il bit `x` (search) a tutti gli altri utenti, bloccando l'attraversamento del pathname; 2) tramite un sistema di Mandatory Access Control (MAC) come SELinux o AppArmor, la cui policy è definita centralmente dall'amministratore e non è modificabile dall'utente.
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

#### 4.3. E’ possibile per un amministratore far sì che un utente X possa a suo piacimento installare processi server (es. TCP) ma un utente Y, diverso da X, no? Eventualmente descrivi come.

> **Risposta**
>
> - Con il solo controllo di accesso DAC standard di Unix no, perché qualunque processo non privilegiato (`EUID= 0`) può aprire socket regolari TCP/UDP e fare binding su porte `>= 1024`; per attuare questa politica occorre impiegare strumenti MAC (come SELinux o AppArmor) che vincolino le operazioni di rete/system call per utente o processo (oppure meccanismi di confinamento/firewalling dedicato).
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

### 5. Analisi dei rischi

#### 5.1. Nella pianificazione della sicurezza informatica, i risultati dell’analisi dei rischi che ruolo hanno?

> **Risposta**
>
> - I risultati dell'analisi dei rischi producono una tabella dei rischi ordinata per importanza decrescente che funge da input diretto per progettare e selezionare le contromisure e per definire le priorità del piano di rientro (roadmap), confrontando i rischi con la soglia di accettabilità e l'impatto massimo sostenibile.
>
> **Fonti:** `057_pianificazione.pdf`

#### 5.2. Elenca tutti i modi che conosci per trattare i rischi e descrivili brevemente.

> **Risposta**
>
> - 1) Accettare: non intervenire se il rischio è sufficientemente basso; 2) Mitigare la frequenza: applicare contromisure proattive (tecnologiche, procedurali, organizzative, es. firewall) per ridurre la probabilità dell'incidente; 3) Mitigare l'impatto: applicare contromisure reattive (es. backup) oppure trasferire la perdita a terzi (es. polizza assicurativa); 4) Evitare: rinunciare all'attività rischiosa (es. outsourcing o cambio di business).
>
> **Fonti:** `057_pianificazione.pdf`

#### 5.3. Discuti il trattamento dei rischi ad altissimo impatto e bassissima probabilità (disastri) in ambito informatico.

> **Risposta**
>
> - I rischi ad altissimo impatto (superiore all'impatto massimo sostenibile dall'organizzazione) e bassissima frequenza sono le catastrofi/disastri: sono difficili da stimare quantitativamente e difficili o costosi da assicurare, quindi si affrontano mitigando l'impatto attraverso un Business Continuity Plan (BCP) e un Disaster Recovery Plan (DRP) che definiscono servizi minimi, finestra di ripristino, struttura di comando crisi, backup/ripristino, replica dei dati e un sito secondario (caldo o freddo).
>
> **Fonti:** `057_pianificazione.pdf`

### 6. Sicurezza in ambiente Windows.

#### 6.1. Descrivi la struttura e la semantica delle ACL contenute nel security descriptor per gli executive objects di Windows.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Descrivi tutti gli input e l’output del security refernce monitor di Windows.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Descrivi il controllo di accesso mandatorio in Windows e i suoi scopi.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 07.02.2011

*File originale: `exams/sicurezza_2011-02-07.pdf`*

### 1. Considera il seguente codice C e rispondi alle seguenti domande.

```text
       int main(int argc, char** argv) {
                char b1[100];
                char b2[1000];
                b2[0]=’\0’; /* init b2 with an empty string */
                scanf(“%s”, b1);
                for (int i=1; i<=20; i++)
                      strcat(b2, b1); /* copy b1 at the end of b2 */
                ...
       }
```

#### 1.1. Elenca i problemi di sicurezza che riscontri nel codice sopra riportato.

> **Risposta**
>
> - Stack-based buffer overflow in `scanf("%s", b1);`: manca qualsiasi limite di lunghezza sulla lettura dell'input in `b1[100]`.
> - Stack-based buffer overflow nel ciclo `for (int i=1; i<=20; i++) strcat(b2, b1);`: concatenando `b1` (fino a 99 caratteri anche se non sforasse `b1`) 20 volte in `b2[1000]`, si possono scrivere fino a 1980 caratteri (+ `\0`), superando la capacità di 1000 byte di `b2`.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.2. Supponi che strcat(b2, b1) sia sostuito con strncat(b2, b1, 100) la sicurezza del codice è migliorata, peggiorata o è invariata? Spiega.

> **Risposta**
>
> - La sicurezza è sostanzialmente invariata (entrambe le vulnerabilità permangono): `scanf("%s", b1)` resta senza limiti su `b1[100]`, e `strncat(b2, b1, 100)` limita a 100 i caratteri aggiunti per singola chiamata e non la lunghezza totale di `b2`, quindi in 20 iterazioni può scrivere fino a 2000 byte in `b2[1000]` provocando comunque stack-based buffer overflow.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.3. Supponi che strcat(b2, b1) sia sostuito con strncat(b2, b1, 1000) la sicurezza del codice è migliorata, peggiorata o è invariata? Spiega.

> **Risposta**
>
> - La sicurezza è invariata: `scanf("%s", b1)` resta vulnerabile e `strncat(b2, b1, 1000)` può copiare fino a 1000 caratteri ad ogni iterazione (fino a 20.000 caratteri complessivi in 20 iterazioni) senza considerare i caratteri già presenti in `b2` né il terminatore nullo `\0`, causando comunque buffer overflow su `b2[1000]`.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.4. Suggerisci delle modifiche per eliminare le vulnerabilità riscontrate

> **Risposta**
>
> - Limitare la lettura in `scanf` (es. `scanf("%49s", b1)` affinché 20 concatenazioni stiano nei 1000 byte di `b2` incluso `\0`, oppure `scanf("%99s", b1)` ampliando `b2` ad almeno 1981 byte) e, nel ciclo, verificare lo spazio residuo di `b2` passando `sizeof(b2) - strlen(b2) - 1` a `strncat` per evitare qualsiasi buffer overflow.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 2. Sicurezza dei sistemi UNIX

#### 2.1. Descrivi sinteticamente la procedura di login (o grafica, o testuale, o via rete a tua scelta), la sua interazione con PAM e l’effetto sull’UID e sull’EUID.

> **Risposta**
>
> - Il processo di login (es. `login` testuale o `sshd`) gira inizialmente come processo privilegiato (`UID = 0`, `EUID = 0`) e segue 4 fasi: 1) richiesta delle credenziali; 2) verifica tramite PAM (che legge `/etc/pam.d/<servizio>` ed esegue in sequenza i moduli `auth`, `account`, `session`, es. `pam_unix.so` su `/etc/passwd` e `/etc/shadow`); 3) cambio delle credenziali con `setreuid()` e `setregid()` in modo che sia `UID` sia `EUID` passino da `0` (root) a quelli dell'utente autenticato; 4) avvio della shell dell'utente tramite `execve()`.
>
> **Fonti:** `06_Linux-Security-Base.pdf`, `070_systemSecurity.pdf`, `072_systemSecurityUnix.pdf`

#### 2.2. Descrivi sinteticamente il ruolo del EUID nel controllo di accesso di una system call generica o puoi fare un sempio a tua scelta se vuoi.

> **Risposta**
>
> - Ad ogni system call di accesso a una risorsa il kernel esegue l'access control utilizzando l'`EUID` (Effective UID) del processo (insieme a `EGID` e supplementary groups): se `EUID = 0` (processo privilegiato/root) il kernel non impone alcuna limitazione; altrimenti verifica i permessi della risorsa (ad esempio su un file controlla la tripletta `user` se `EUID == UID_risorsa`, altrimenti `group`, altrimenti `others`, oltre al permesso `x` su tutte le directory del pathname) e concede o nega la system call.
>
> **Fonti:** `072_systemSecurityUnix.pdf`, `070_systemSecurity.pdf`

#### 2.3. Descrivi sinteticamente le vulnerability di syslog quando utilizzato via rete.

> **Risposta**
>
> - Quando utilizzato via rete nella forma tradizionale su UDP (porta 514), `syslog` trasmette i messaggi in chiaro e senza autenticazione: è pertanto vulnerabile a sniffing (perdita di confidenzialità), spoofing/iniezione di log falsi, perdita di pacchetti (UDP non è affidabile) e attacchi DoS/flooding verso il log server.
>
> **Fonti:** `06_Linux-Security-Base.pdf`, `08_Hardening.pdf`, `055_vulnerabiliyNetwork.pdf`

### 3. Considera un ambiente ospedaliero altamente informatizzato, in cui molti dei “servizi critici” (cartelle cliniche, controllo apparati medicali, tele-surgery, ecc.) sono basati su tecnologie informatiche e i vari sistemi sono in comunicazione tra di loro mediante reti IP. Si deve predisporre un piano di sicurezza, verrà dato un appalto ad una ditta esterna ma il tuo manager vuole capire le criticità al più presto.

#### 3.1. Suggerisci una policy di 3-4 righe per il tuo manager che non è esperto di tecnologie.

> **Risposta**
>
> - Esempio di policy ad alto livello (3-4 righe): "La sicurezza dei sistemi informativi ospedalieri deve garantire in via prioritaria la continuità operativa e l'integrità dei servizi clinici critici e degli apparati medicali, nonché la riservatezza dei dati sanitari in piena conformità normativa. Le contromisure sono selezionate bilanciando efficacia, costi sostenibili e usabilità per il personale medico, con responsabilità chiaramente assegnate e revisioni periodiche.".
>
> **Fonti:** `057_pianificazione.pdf`

#### 3.2. Quali sono i rischi più importanti che vedi, anche rispetto alla policy che hai dato e che suggerimenti dai per mitigarli.

> **Risposta**
>
> - Indisponibilità dei servizi critici (guasti, disastri, DoS/DDoS): mitigare con architetture High Availability (eliminazione SPOF), Business Continuity/Disaster Recovery Plan (backup, replica, siti secondari) ed evitando connessioni wireless (vulnerabili a jamming) per servizi critici di disponibilità.
> - Propagazione di malware o attacchi laterali nella rete IP: mitigare con isolamento/confinamento (VLAN, firewall/DMZ tra reti cliniche, amministrative ed esterne), hardening, patching tempestivo, minimo privilegio e NIDS/SIEM.
> - Accesso non autorizzato o intercettazione delle cartelle cliniche: mitigare con autenticazione robusta (AAA/strict accountability), controllo di accesso rigoroso e cifratura delle comunicazioni (SSL/TLS).
>
> **Fonti:** `057_pianificazione.pdf`, `059_designPrinciples.pdf`, `08_Hardening.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`, `055_vulnerabiliyNetwork.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`, `085_networkSecurity_proxy_nids_livelli_1e2.pdf`, `090_cryptographicMethods.pdf`

#### 3.3. Supponi che una ditta suggerisca per certi sistemi una certificazione Common Criteria EAL 4+ senza specificare null’altro, hai commenti da fare?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 4. Considera la rete in figura.

```text
                                                                         10.2.0.0/16
                                                     firewall     eth1
                                                                                             Milano
                                         193.2.2.22        eth0

                                                                                         …
                                                Internet

                                         193.1.1.11
                                                           eth0
                                          firewall                       10.1.0.0/16
                                                              eth1
                                                                                             Roma1
                                               eth3               eth2
                                         10.3.0.0/16
                                                     .3
                                                                          10.2.0.0/16
                                                                                        Roma2
                                                      www
```

Le due sedi di Roma e Milano appartengono alla stessa organizzazione ma ciascuna intranet è indipendente.
Le interfaccie esterne dei due firewall (eth0) hanno indirizzo ip pubblico e staticamente assegnato dal
provider. I due firewall fanno anche da nat. Milano deve poter accedere a www. Per fare questo, il firewall/nat
di Roma è staticamente configurato per mostrare il server www con ip 10.3.0.3 su porta 80 come 193.1.1.11
su porta 80. Www non deve poter essere visibile dal resto di Internet ma solo dalle macchine di Milano e
Roma). Per il resto, le tre macchine di Roma e Milano devono poter accedere a Internet come iniziatori di
comunicazione (di qualsiasi tipo) ma devono essere protette da attacchi provenienti da Internet, e non devono
poter comunicare tra di loro. Www non deve poter inziare connessioni.
#### 4.1. Mostra la configurazione dei firewall di Roma e Milano. Ignora il fatto che il firewall fa anche da nat e mostra solo le regole per il filtering. Milano

Roma
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 4.2. Discuti i rischi di avere www visibile sulla interfaccia esterna, anche se filtrato per accesso solo da Milano

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 4.3. Supponi che l’organizzazione voglia aumentare la sicurezza del collegamento tra le sedi. Proponi una tecnologia per realizzare una VPN cifrata tra i due firewall.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 4.4. Supponi di voler mantenere la stessa policy all’interno dell’azienda, cioè i pc di Roma e di Milano non devono poter comunicare tra loro. Ci saranno delle regole di filtraggio apposite. Secondo te, la VPN come viene specificata in tali regole?

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 5. Alice e Bob hanno un segreto condiviso K. Mostra un protocollo di mutua autenticazione e scambio di chiave di sessione (S) che faccia uso di chiavi simmetriche (K, K1, K2, ecc.) e nonce (R1, R2, ecc.) ma non di chiavi asimmetriche, non sia vulnerabile ad attacco del tipo known plaintext usi il segreto condiviso K per cifrare solo il primo messaggio Usa la notazione suggerita tra parentesi nel testo per chiavi e nonce.

```text
K         A                                           B    K              Scrivi qui eventuali note

S=                                                    S=
```

> **Risposta**
>
> - Protocollo (solo chiavi simmetriche e nonce; `K` usata per cifrare solo il primo messaggio; nessuna cifratura di testi noti con `K` per prevenire known-plaintext; asimmetria con ruoli/chiavi distinte per prevenire reflection attack): 1) `A -> B: "A", R1, K{K1}` (A genera il nonce casuale `R1` e la chiave casuale fresca `K1`, cifrando con `K` solo `K1` che è casuale e ignoto all'attaccante); 2) `B -> A: R2, K1{R1 | K2 | "B"}` (B decifra `K1` con `K` dimostrando di conoscere `K`, include `R1` contro replay, l'identità `"B"` contro reflection attack, genera una chiave casuale `K2` e il nonce `R2`); 3) `A -> B: K2{R2 | "A"}` (A verifica `R1` e `"B"` autenticando B, estrae `K2` e risponde cifrando `R2 | "A"` con `K2`; B verifica `R2` e `"A"` autenticando A).
> - Chiave di sessione: `S = h(K1 | K2)` su entrambi i lati (derivata con funzione hash crittografica unidirezionale dai segreti freschi `K1` e `K2`, mai usando `K` per cifrare i dati di sessione).
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

### 6. Strutture dati autenticate e sicurezza del cloud computing.

#### 6.1. Per quanto riguarda la sicurezza, quali sono le principali differenze da tenere in considerazione tra servizi informatici in public cloud rispetto a medesimi servizi gestiti in proprio? Dai una lista coincisa.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Supponi di usare uno storage remoto e non fidato per un database. Supponi di avere una struttura di Merkle Hash Tree per la verifica dell’integrità. Supponi di memorizzare il basis direttamente nel servizio di storage, e solo li. Se un client vuole verificare l’integrità delle sue query che rischi corre ad usare tale basis? Spiega.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 15.07.2010

*File originale: `exams/sicurezza_2010.07.15.pdf`*

### 1. Considera il seguente codice C e rispondi alle seguenti domande.

```text
       int main(int argc, char** argv){
       char a[101];
```

char* d;
```text
       getwd(a);           /* ottieni la directory corrente */
```

d= (char*)malloc(1000);
```text
       scanf(“%9999”, d);
```

…
```text
       }
```

#### 1.1. Sottolinea il codice che secondo te dà luogo a vulnerabilità.

> **Risposta**
>
> Le istruzioni che danno luogo a vulnerabilità di memoria sono due:
> - `getwd(a);` in combinazione con `char a[101];`: il buffer locale `a` sullo stack ha dimensione fissa di 101 byte, ma `getwd()` non verifica i limiti del buffer, esponendo a uno stack-based buffer overflow se il percorso della directory corrente supera la capienza di `a`.
> - `scanf(“%9999”, d);` (inteso come `%9999s`) in combinazione con `d= (char*)malloc(1000);`: il buffer `d` è allocato dinamicamente nello heap per soli 1000 byte, mentre la `scanf` consente di scrivere fino a 9999 caratteri, esponendo a un heap-based buffer overflow.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.2. Per ciascuna vulnerabilità mostra i problemi descrivendo brevemente come si può effettuare un attacco.

> **Risposta**
>
> - Vulnerabilità su `getwd(a)` — Stack-based buffer overflow (stack smashing): `a` è una variabile locale di 101 byte nello stack frame di `main()`. Se l'attaccante (es. un utente locale che crea una gerarchia di directory con un pathname più lungo di 100 caratteri e lancia il programma da tale directory) fa scrivere a `getwd(a)` più dati della capienza di `a`, la scrittura nel buffer procede verso indirizzi crescenti e sfora il buffer locale sovrascrivendo la memoria contigua nello stack fino al Return Pointer (RP) con un indirizzo scelto dall'attaccante (fake RP) che punta a un payload/shellcode iniettato (usando tecniche come NOP sled, replicazione del fake RP sfruttando l'allineamento, codice PIC e chiamate dirette a syscall come `execve()` senza caratteri proibiti). Al ritorno della funzione (istruzione `ret`), la CPU salta al fake RP eseguendo codice macchina arbitrario.
> - Vulnerabilità su `scanf(“%9999”, d)` con `d = (char*)malloc(1000)` — Heap-based buffer overflow (heap smashing): `d` è allocato dinamicamente nello heap per 1000 byte, ma `scanf` permette di scrivere fino a 9999 byte nello heap. Sebbene nello heap non vi siano stack frame né Return Pointer tipici delle funzioni, l'attaccante può sfruttare lo sforamento del buffer per sovrascrivere strutture dati contigue nello heap contenenti puntatori a funzione o puntatori a codice (come vtable e puntatori a metodi virtuali in C++), che svolgono un ruolo analogo al return pointer: quando l'applicazione invoca il puntatore sovrascritto, salta al codice scelto dall'attaccante (o in alternativa provoca il crash del processo).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.3. Supponi di essere responsabile della sicurezza dell’esecuzione di tale codice e di non poter cambiare l’eseguibile. Considera le vulnerabilità identificate ai punti 1.1 e 1.2, cosa dovrebbe fare un wrapper minimale per rendere impossibile un uso malevolo del software?

> **Risposta**
>
> Un wrapper è un programma interposto (tipicamente scritto in C) che filtra e valida gli input destinati al processo vulnerabile prima di avviarlo; contestualmente occorre modificare i permessi dell'eseguibile originale in modo che gli utenti non fidati non possano lanciarlo direttamente ma solo attraverso il wrapper, eseguendo inoltre il processo con i minimi privilegi possibili (confinamento).
> Nello specifico, un wrapper minimale per neutralizzare le due vulnerabilità del codice deve:
> - Contro lo stack-based buffer overflow su `getwd(a)`: verificare che la lunghezza del pathname della directory corrente non superi i 100 caratteri (101 byte incluso il terminatore nullo) prima di invocare l'eseguibile, rifiutando l'esecuzione o cambiando la directory corrente in una directory sicura a percorso breve se il limite è superato.
> - Contro lo heap-based buffer overflow su `scanf(..., d)`: intercettare e filtrare lo standard input (stdin) destinato al processo, verificando che la stringa in ingresso abbia lunghezza al massimo di 999 caratteri (1000 byte incluso il terminatore nullo) e bloccando o troncando input più lunghi prima di passarli all'eseguibile.
>
> **Fonti:** `08_Hardening.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`, `059_designPrinciples.pdf`

#### 1.4. Considera le vulnerabilità di tipo buffer overflow riscontrate in 1.1. e 1.2 e i relativi attacchi. Considera i retrun pointer che vengono sovrascritti. Tali return pointer sono relativi a stack frame di certe chiamate a funzione. Quali? Mostra il layout dello stack supponendo che questo cresca verso indirizzi alti. Nomi funzioni

Stack layout
> **Risposta**
>
> - Nomi funzioni: solo la vulnerabilità su `getwd(a)` coinvolge lo stack, poiché `d` è allocato dinamicamente nello heap dove non esistono stack frame né Return Pointer. Supponendo che lo stack cresca verso indirizzi alti (al contrario del caso standard Linux x86 in cui cresce verso indirizzi bassi), lo stack frame di `getwd()` viene allocato ad indirizzi più alti rispetto allo stack frame di `main()`. Poiché la scrittura nel buffer `a` procede verso indirizzi crescenti, l'overflow di `a` (variabile locale di `main()`) invade lo stack frame successivo di `getwd()`, andando quindi a sovrascrivere il Return Pointer della funzione `getwd()`.
> - Stack layout (da indirizzi bassi in basso a indirizzi alti in alto; la crescita dello stack e la direzione di scrittura/overflow del buffer `a` procedono entrambe verso indirizzi alti): [Indirizzi bassi] -> Frame di main(): argomenti di main() | Return Pointer di main() | variabili locali di main() (char a[101], char* d) -> [overflow di a procede verso indirizzi alti] -> Frame di getwd(): argomenti di getwd() | Return Pointer di getwd() [SOVRASCRITTO] | variabili locali di getwd() -> [Indirizzi alti].
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

### 2. AAA nei sistemi DAC e MAC.

#### 2.1. Quali sono le operazioni comprese sotto il nome di AAA? Dai un diagramma che ne mostri l’ordine di esecuzione di tali operazioni nei sistemi DAC.

> **Risposta**
>
> Le operazioni comprese sotto il modello AAA sono tre:
> - Authentication (Autenticazione): fase iniziale in cui si accerta l'identità dell'utente (tramite password, impronta digitale, smart card o segreto crittografico) e gli si associa uno User ID nel sistema.
> - Authorization (Autorizzazione): eseguita ad ogni richiesta di accesso per ammettere (`allow`) le richieste conformi alla policy e negare (`deny`) quelle non conformi; comprende la richiesta di accesso (oggetto e operazione), il controllo di accesso rispetto alla policy e la concessione o il blocco dell'operazione.
> - Accounting / Auditing: in ambito telecomunicazioni/reti l'accounting indica la contabilizzazione del consumo delle risorse, mentre nel contesto della sicurezza informatica assume il significato di Auditing (controllo/verifica di adeguatezza, tipicamente manuale o semi-automatizzato, su eventi registrati nei log: autenticazione, richiesta di accesso, esito dell'access control e risultato dell'operazione) e Accountability (associare ogni azione a un soggetto responsabile).
> Diagramma dell'ordine di esecuzione (ciclo operativo AAA nei sistemi DAC): `Login (Authentication) [log] -> Richiesta di accesso (oggetto, operazione) [log] -> Controllo di accesso DAC (Authorization secondo policy) -> [se deny: log e ritorno/blocco] / [se allow: log -> Esecuzione dell'Accesso -> log oggetto di Auditing] -> nuove richieste/calcoli o Logout`.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 2.2. Come si modifica il diagramma nei sistemi MAC? Qual’è l’impatto sul controllo di accesso?

> **Risposta**
>
> I sistemi MAC supportano tipicamente anche DAC (combinazione MAC + DAC): nel diagramma, la fase di Authorization (controllo di accesso) si modifica introducendo due controlli in serie — sia il controllo MAC sia il controllo DAC (l'ordine tra i due controlli è invertibile).
> Impatto sul controllo di accesso: una richiesta di accesso viene autorizzata (`allow`) soltanto se entrambi i controlli (sia MAC sia DAC) danno esito positivo; se anche uno solo dei due nega l'operazione, l'accesso viene bloccato (`deny`). Inoltre, in MAC gli utenti non possono modificare a propria discrezione i diritti definiti dalla policy mandatoria (imposta centralmente dall'amministratore o dallo sviluppatore), realizzando "isole di discrezionalità" confinate da muri "mandatori" (ad esempio MAC isola il web server dagli utenti, mentre DAC isola gli utenti tra loro).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 2.3. Per ciascuno degli elementi/operazioni di cui hai discusso nei due punti precedenti dai un esempio di tecnologia realizzativa.

> **Risposta**
>
> - Authentication: PAM (Pluggable Authentication Modules) con file locali `/etc/passwd` e `/etc/shadow`, protocollo RADIUS, Active Directory, LDAP, oppure smart card, e-token e sistemi biometrici.
> - Authorization (DAC): meccanismi standard di permessi del filesystem/sistema operativo in Linux (triplette `rwx` per user/group/others, ACL) e Windows NT/.../10.
> - Authorization (MAC): SELinux, AppArmor e Smack su Linux; Mandatory Integrity Control (MIC) su Windows.
> - Auditing / Logging: `syslog`, `journald` (`journalctl`), strumenti automatici di log auditing periodico (`logwatch`, `swatch`, `lire`, `logsurf`) e piattaforme SIEM (es. Wazuh).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `06_Linux-Security-Base.pdf`, `070_systemSecurity.pdf`, `072_systemSecurityUnix.pdf`, `08_Hardening.pdf`

### 3. Considera un utente che accede ad un sito “sicuro” e invia dati tramite una form. Rispondi alle seguenti domande sulla sicurezza dell’operazione.

#### 3.1. Se l’utente vede solo un lucchetto chiuso nel browser ciò è sufficiente per assicurargli la sicurezza del sito? Che attività suggeriresti all’utente per essere maggiormente sicuro?

> **Risposta**
>
> No, vedere solo il lucchetto chiuso nel browser non è sufficiente ad assicurare la sicurezza del sito: l'utente comune spesso non verifica a chi è realmente intestato il certificato, ma anche un sito di phishing dotato di un certificato gratuito Domain Validation (es. emesso tramite protocollo ACME come Let's Encrypt, che verifica solo il possesso del dominio e non l'identità legale) mostra comunque il lucchetto chiuso; inoltre i browser spesso ignorano il controllo di revoca di default e non è trasparente quali verifiche abbia condotto la CA.
> Attività suggerite all'utente: cliccare sull'icona del lucchetto chiuso per ispezionare il certificato, verificando attentamente il nome del subject (in particolare il Common Name `CN`, accertandosi che corrisponda esattamente al sito atteso e non a nomi simili ingannevoli come `www.mircosoft.com`), controllare quale Certification Authority (issuer) ha emesso il certificato, e non ignorare gli avvisi di sicurezza del browser evitando l'effetto assuefazione ("click-through") di fronte a CA sconosciute o discrepanze tra CN e nome DNS.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 3.2. Se il sito è basato su frame e l’utente non vede il lucchetto secondo te è possibile che i dati sottomessi con la form siano comunque inviati in sicurezza? Perché? E’ possibile?

Perché?
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 3.3. Che verifiche deve fare il browser sul certificato?

> **Risposta**
>
> Il browser, agendo come *verifier* (o *relying party*), deve eseguire le seguenti verifiche sul certificato:
> - Costruire e validare la catena di certificati dal target fino a una Trust Anchor (Root CA fidata preconfigurata nel browser), controllando tutte le firme digitali lungo la catena.
> - Verificare che il Common Name (`CN`) del certificato coincida esattamente con il nome DNS (o indirizzo IP) del sito web visitato.
> - Controllare che tutti i certificati della catena siano all'interno del proprio intervallo di validità temporale (`Not Before` / `Not After`), disponendo di un orologio di sistema (Real-Time Clock) sincronizzato.
> - Verificare che nessun certificato nella catena sia stato revocato prima della scadenza, controllando l'ultima Certificate Revocation List (CRL, verificandone firma e timestamp) oppure interrogando un server di revoca on-line tramite OCSP (Online Certificate Status Protocol).
> - Verificare le autorizzazioni di delega e i vincoli, cioè che ogni CA intermedia sia effettivamente autorizzata a firmare altri certificati (`usage=signCert` / `Basic Constraints: CA:TRUE`) e rispetti eventuali vincoli sul nome (Name Constraints).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 3.4. Cosa sono le trust anchor? Se il computer su cui sta navigando l’utente non è fidato, che problemi ci possono essere con le trust anchor?

> **Risposta**
>
> - Cosa sono le Trust Anchor: una trust anchor è un *issuer* (tipicamente una Root CA con certificato self-signed) di cui il *verifier* (es. il browser) si fida a priori, senza bisogno di un certificato emesso da terzi che lo garantisca. I browser dispongono di un elenco preconfigurato di CA fidate selezionate dal produttore del browser.
> - Problemi su un computer non fidato: la sicurezza del modello presuppone che nessuno abbia iniettato trust anchor spurie nella configurazione del browser/sistema. Se il computer non è fidato, chi lo controlla (o un attaccante) può installare il certificato radice di una propria CA spuria tra le trust anchor del browser; disponendo della relativa chiave privata, può generare al volo certificati ritenuti validi dal browser per qualsiasi dominio e condurre un attacco Man-in-the-Middle decifrando, ispezionando e ricifrando il traffico HTTPS senza che l'utente riceva alcun avviso di sicurezza.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`, `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

### 4. Protocolli di autenticazione.

#### 4.1. Mostra un protocollo di autenticazione a chiave simmetrica vulnerabile al replay attack.

> **Risposta**
>
> Un protocollo di autenticazione a chiave simmetrica condivisa `K` privo di *nonce* (sfida monouso) è vulnerabile al replay attack. Ad esempio:
> 1. Alice (che condivide il segreto `K` con Bob) invia direttamente a Bob la propria identità e una prova statica calcolata con `K`, senza ricevere alcuna sfida fresca da Bob: `Alice -> Bob: "Alice", K{"Alice"}` (oppure `"Alice", MAC(K, "Alice")`).
> 2. Bob verifica la trasformazione con la chiave `K` e autentica Alice.
> Attacco: un intruso che registra il messaggio valido inviato da Alice può ritrasmetterlo identico a Bob in un secondo momento (replay attack); Bob lo verifica nuovamente come valido e autentica l'attaccante come Alice senza che questi conosca `K`.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`, `090_cryptographicMethods.pdf`

#### 4.2. Descrivi il concetto di nonce e le sue proprietà fondamentali per l’uso nell’autenticazione .

> **Risposta**
>
> Un *nonce* (*Number used Once*) è un valore utilizzato una sola volta in una singola interazione di autenticazione (es. la sfida `R` in un protocollo challenge-response) per garantire la freschezza dello scambio e rendere vani i Replay Attack.
> Le proprietà fondamentali per l'uso nell'autenticazione sono la non ripetibilità (unicità in ogni sessione per garantire la freschezza) e, nel caso di nonce casuali, la non predicibilità con alta entropia (generato tramite un CSPRNG su uno spazio di valori sufficientemente ampio da evitare collisioni casuali).
> Esistono tre tipologie principali di nonce:
> - Contatore sequenziale (Counter): richiede uno stato persistente tra le parti ed è vulnerabile a disallineamenti, perdita di stato, overflow e reset forzati.
> - Marcatore temporale (Timestamp): non richiede stato, ma impone una precisa sincronizzazione degli orologi (es. NTP protetto) e lascia una finestra temporale residua (*clock skew*) vulnerabile a replay ravvicinati.
> - Numero casuale ad alta entropia (Random number): è la soluzione più solida e raccomandata, poiché non richiede stato né sincronizzazione degli orologi, ma impone l'uso di un CSPRNG crittograficamente sicuro.
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`, `090_cryptographicMethods.pdf`

### 5. Ti viene chiesto di occuparti della pianificazione della sicurezza di una realtà produttiva. Per una efficiacia dell’azione dovresti attenerti a delle buone pratiche. Rispondi alle seguenti domande.

#### 5.1. Accetteresti l’incarico pur sapendo che il management non è al corrente della tua attività? Motiva.

> **Risposta**
>
> No, non accetterei l'incarico senza il coinvolgimento del management. La *Policy* di un piano di sicurezza è infatti un documento ad alto livello che deve essere concordato con il management, il quale stabilisce criteri, priorità, conformità normativa, responsabilità e soprattutto l'impegno in termini di risorse operative e finanziarie, bilanciando efficacia, costi e disagio agli utenti. Inoltre i manager sono i responsabili indiretti (con ruolo di supervisione) dell'attuazione del piano, e il piano stesso va condiviso in sintesi con la direzione e coordinato con gli altri piani aziendali.
>
> **Fonti:** `057_pianificazione.pdf`

#### 5.2. Quali principi di analisi e mitigazione del rischio adotteresti?

> **Risposta**
>
> - Principi di analisi del rischio: produrre una tabella dei rischi ordinata per importanza decrescente (input per la scelta delle contromisure), caratterizzando ogni minaccia mediante impatto (`I`, danno del singolo incidente), frequenza (`f`, numero di incidenti attesi nell'unità di tempo) e trattabilità. È possibile usare una valutazione quantitativa (`P = f * I`, considerando i limiti nel monetizzare beni intangibili e stimare eventi rari) oppure qualitativa (scale non monetarie omogenee/oggettive per confrontare analisi diverse). Occorre definire la soglia di accettabilità e il limite di impatto massimo sostenibile per singolo evento (oltre il quale l'organizzazione fallisce), distinguendo le catastrofi (bassissima frequenza e impatto insostenibile) da affrontare con disaster recovery e business continuity.
> - Principi di mitigazione/trattamento del rischio: scegliere tra quattro strategie — accettare (rischio sufficientemente basso), mitigare la frequenza (contromisure proattive tecnologiche, procedurali o organizzative, es. firewall), mitigare l'impatto (contromisure reattive come backup, oppure trasferimento della perdita a terzi come assicurazioni), evitare (rinunciare all'attività rischiosa, es. outsourcing). Nella progettazione delle contromisure occorre valutarne l'efficacia (rischio residuo), verificare che non introducano nuovi rischi, considerare il Total Cost of Ownership (TCO) e applicare i principi di progetto (minimalità dei diritti, mediazione completa, default sicuri, isolamento, defence in depth, semplicità, progetto aperto, usabilità ed eterogeneità).
>
> **Fonti:** `057_pianificazione.pdf`, `059_designPrinciples.pdf`

#### 5.3. A valle dell’analisi del rischio e del progetto delle contromisure devi pianificare le azioni (tempi, budget, altre risorse) per mettere in sicurezza l’azienda. Che principi adotteresti?

> **Risposta**
>
> La pianificazione delle azioni si concretizza nel Piano di rientro (Roadmap), adottando i seguenti principi:
> - Dare precedenza ai rischi maggiori emersi dalla tabella ordinata dell'analisi dei rischi.
> - Diluire le risorse finanziarie (piani finanziari) e umane nel tempo tramite un'attuazione incrementale, razionalizzando gli interventi per ottenere buoni risultati con spesa contenuta e considerando il Total Cost of Ownership (TCO: acquisto, competenze, consulenze, gestione, manutenzione e impatto su produttività/usabilità).
> - Coordinarsi con gli altri piani aziendali e rispettare i vincoli trasversali definiti.
> - Applicare il ciclo (Observe)-Plan-Do-Check/Study-Act: per interventi complessi, realizzare prima un progetto pilota su piccola scala, verificarne i risultati e solo dopo estendere su larga scala, predisponendo un contingency plan (analisi dei rischi dedicata all'intervento).
>
> **Fonti:** `057_pianificazione.pdf`

#### 5.4. Il piano è molto complesso. Come gestisci la responsabilità della sua corretta applicazione? Che strategia di auditing suggerisci? Responsabilità

Auditing
> **Risposta**
>
> - Responsabilità: l'attuazione del piano va distribuita secondo l'organigramma aziendale (es. amministratori di database, amministratori di rete, capi progetto), mentre i manager assumono il ruolo di responsabili indiretti con compiti di supervisione.
> - Auditing: predisporre un Piano di revisione che definisca quando effettuare le verifiche (es. annualmente, all'introduzione di un nuovo servizio, a un cambio normativo o dopo un incidente) e chi le esegue (interno o outsourcing), evitando tassativamente conflitti di interesse tramite la separazione dei ruoli tra chi redige il piano, chi lo attua e chi lo revisiona (per impedire che chi redige e revisiona approvi piani scadenti, o che chi redige e attua gonfi i rischi per vendere più contromisure). Operativamente, integrare l'auditing procedurale con il log auditing periodico (tramite strumenti automatici o SIEM/MSSP) e attività di vulnerability assessment.
>
> **Fonti:** `057_pianificazione.pdf`, `08_Hardening.pdf`, `060_models_AAA_DAC_MAC_AM.pdf`

### 6. Considera il modello in cui il DB sia su un server S1 e la struttura dati autenticata sia su un server S2. S1 e S2 sono entrambi non fidati. Supponi che un client fidato faccia interrogazioni usando S1 e S2. Rispondi alle seguenti domande.

#### 6.1. Dai il sequence diagram relativo ad una query autenticata (autenticated GET).

```text
        S1                         Client                             S2
```

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.2. Supponi che S1 e S2 cooperino nell’alterare i dati. La sicurezza del DB outsourced è ancora garantita?

Perché?
La sicurezza è garantita?

Perché?
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 6.3. Dai il sequence diagram relativo all’operazione di update (autenticated PUT).

```text
        S1                         Client                             S2
```

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 08.02.2010

*File originale: `exams/sicurezza_2010.02.08.pdf`*

### 1. Considera il seguente codice C e rispondi alle seguenti domande.

```text
       int main(int argc, char** argv) {
       char dir[99999];
       char *command;
       scanf(“%999999s”,dir);
```

command=malloc(sizeof(dir)+20);
sprintf(command, “ls –l %s”, dir);
```text
       system(command);
```

...
```text
       }
```

#### 1.1. Descrivi i problemi di sicurezza che riscontri ne l codice sopra riportato.

> **Risposta**
>
> Nel codice sono presenti gravi vulnerabilità di sicurezza:
> - Stack-based buffer overflow (stack smashing): `dir` è un buffer locale sullo stack di 99999 byte, ma `scanf("%999999s", dir)` consente di leggere fino a 999999 caratteri da standard input; un input superiore a 99998 caratteri (+ terminatore nullo) sfora `dir` sovrascrivendo la memoria contigua nello stack e il Return Pointer di `main()`, consentendo l'esecuzione di codice arbitrario o il crash del processo.
> - Command Injection: l'input utente `dir` viene concatenato direttamente mediante `sprintf(command, "ls -l %s", dir)` in una stringa di comando passata alla shell del sistema operativo tramite `system(command)`. Un attaccante può inserire metacaratteri e operatori di concatenazione della shell (es. `;`, `|`, `&&`, `||`, `$(...)`, backtick `` `...` ``) per iniettare ed eseguire comandi arbitrari con i privilegi del processo (es. `.;ls` o `.;cat</etc/passwd` evitando spazi, dato che `scanf("%s")` si ferma agli spazi).
> - Possibile heap-based buffer overflow su `command`: se `dir` viene riempito oltre i 99999 byte tramite lo stack overflow, `malloc(sizeof(dir)+20)` alloca solo 100019 byte nello heap, e la successiva `sprintf` copia l'intera stringa `dir` in `command` sforando il buffer allocato nello heap.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`

#### 1.2. Se tu fossi responsabile della sicurezza dell’esecuzione di quel codice ma non puoi cambiarlo, come ti comporteresti. Rispondi nei due casi in cui l’input è fidato e in cui l’input è non fidato Input fidato

Input no n fidato
> **Risposta**
>
> - Input fidato: se l'input proviene da una sorgente fidata (non controllabile da attaccanti o utenti ostili), non sussiste un vettore diretto di attacco tramite l'input stesso; tuttavia, secondo i principi di minimalità dei diritti, isolamento e defence in depth, conviene comunque eseguire il processo con un'utenza non privilegiata (confinamento) e assicurarsi che l'input rimanga protetto da alterazioni non autorizzate.
> - Input non fidato: non potendo modificare l'eseguibile (e in assenza di patch), si applicano le misure di hardening per vulnerabilità note: (1) Wrapping — interporre un programma wrapper (es. in C) che riceva l'input dall'utente, controlli la lunghezza massima (inferiore a 99999 byte per prevenire il buffer overflow) e filtri rigorosamente i caratteri con una whitelist di caratteri ammessi (eliminando tutti i metacaratteri di shell come `;`, `|`, `&`, `$`, `` ` ``, `\n` per impedire la command injection) prima di invocare l'eseguibile originale, modificando i permessi del binario originale affinché gli utenti non fidati possano eseguirlo solo tramite il wrapper; (2) Confinamento e riduzione dei privilegi — far girare il processo con utenze non privilegiate (permessi DAC/MAC o containerizzazione) oppure spegnere il servizio se non essenziale.
>
> **Fonti:** `08_Hardening.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`, `059_designPrinciples.pdf`

#### 1.3. Supponi di poter cambiare il codice, che cosa suggeriresti ai programmatori per migliorarne la sicurezza?

> **Risposta**
>
> - Per eliminare il buffer overflow: adeguare il limite di lettura alla reale dimensione del buffer `dir` (es. `scanf("%99998s", dir)` lasciando spazio per il terminatore nullo `0x00`), effettuare controlli rigorosi sui limiti di tutti i buffer (inclusa la dimensione allocata per `command`) e compilare con i Canaries (GCC) attivi.
> - Per eliminare la Command Injection: non concatenare mai input non fidati in stringhe passate a una shell ed evitare il sink `system()` (usando invece funzioni/API di sistema dirette per leggere il contenuto della directory senza invocare una shell), applicando inoltre una validazione rigorosa dell'input basata su whitelist dei caratteri consentiti.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `02_Command_and_Code_Injections.pdf`, `059_designPrinciples.pdf`

### 2. Considera il concetto di hash crittografico

#### 2.1. Descrivi l’attaco di tipo birthday, mostrando un esempio

> **Risposta**
>
> - Descrizione: il Birthday Attack (attacco del compleanno) mira a trovare una collisione in una funzione hash crittografica, cioè due messaggi distinti `m1= m2` tali che `h(m1) = h(m2)` (violando la *strong collision resistance*). Sfrutta il paradosso del compleanno (in un gruppo di 23 persone c'è già il 50% di probabilità che almeno due abbiano lo stesso compleanno): dato un codominio hash di cardinalità `N`, esaminando circa `1.2 * sqrt(N)` messaggi si ha circa il 50% di probabilità di trovare una collisione. Per un hash a `b` bit (`N = 2^b`), la complessità scende quindi da `2^b` a circa `2^(b/2)` operazioni (es. per MD5 a 128 bit bastano circa `2^64` tentativi; con algoritmi di ricerca cicli come Pollard rho il consumo di memoria è `O(1)`).
> - Esempio (attacco alla firma digitale): l'attaccante prepara due famiglie di documenti con significato opposto — una lettera innocua (es. rifiuto di acquisto) e una lettera fraudolenta (es. acquisto di quote) — generando circa `1.2 * sqrt(N)` varianti sintattiche impercettibili per ciascuna (usando spazi o sinonimi come `{Egr.|Spett.}`, `{acquistare|comprare}`). Con probabilità elevata (~0.25-0.3) esisteranno una variante innocua `m1` e una fraudolenta `m2` con lo stesso identico hash `h(m1) = h(m2)`. L'attaccante fa firmare alla vittima `m1`: poiché la firma digitale è calcolata sull'hash (`[h(m1)]`), la firma risulterà matematicamente valida anche per la lettera fraudolenta `m2`.
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 2.2. Descrivi l’attacco per mezzo di rainbow table e la struttura del database utilizzato.

> **Risposta**
>
> - Principio dell'attacco: le *rainbow tables* servono a invertire gli hash delle password (negli attacchi off-line quando non viene usato il salting) realizzando un trade-off ottimale spazio-tempo tra il brute force on-line (spazio `O(1)`, tempo `O(n)`) e un database precalcolato completo di tutte le coppie `(password, hash)` (spazio `O(n)`, tempo `O(log n)`): con le rainbow tables lo spazio si riduce a `O(n/k)` e il tempo di ricerca diventa `O(k log n)`.
> - Struttura del database: si introduce una funzione deterministica di riduzione `r: hashes -> passwords` che rimappa un valore hash nello spazio delle password ammissibili (non è l'inversa dell'hash). Si generano catene (*rainbow chains*) di lunghezza `k` alternando hash e riduzione: `p1 -> h1=h(p1) -> p2=r(h1) -> h2=h(p2) ->.. -> hn=h(pk)`. Nel database (tabella) si memorizza per ciascuna catena esclusivamente la coppia composta dal punto iniziale e dal punto finale `(p1, hn)`, lasciando impliciti tutti i valori intermedi e risparmiando così un fattore `k` di spazio.
> - Ricerca (attacco): dato un hash target `g1` da invertire, si controlla se `g1` è presente tra gli `hn` della tabella; in caso positivo si rigenera la catena a partire dal corrispondente `p1` fino a trovare la password il cui hash è `g1`. Se non è presente, si calcola `g2 = h(r(g1))` e si verifica se compare tra gli `hn`, iterando fino a `k` volte. Usando tabelle multiple si raggiungono tassi di successo superiori al 90% (la contromisura definitiva è il salting).
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 3. Considera la rete in figura.

```text
                                                                       10.2.0.0/16
                                                   firewall     eth0
                                                                                          Milano
                                                         eth1

                                                                                      …

                            Internet

                                            firewall     eth4
                                                            eth1       10.1.0.0/16
                                         eth0                                             Roma1
                                                eth3            eth2

                                                                        10.3.0.0/16
                                                                                     Roma2
                                                       www
```

Supponi che le tabelle di routing dei firewall siano correttamente configurate per assicurare la raggiungibilità
completa e le configurazioni dei due firewall siano:
Milano
```text
       :FORWARD DROP
       -A FORWARD -i eth0 -m state --state NEW -j ACCEPT
       -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
```

Roma
```text
       :FORWARD DROP
       -A FORWARD -i eth1 -m state --state NEW -j ACCEPT
       -A FORWARD -i eth2 –o eth0 -m state --state NEW -j ACCEPT
       -A FORWARD -i eth4 –o eth3 -m state --state NEW -j ACCEPT
       -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
```

#### 3.1. Mostra un matrice di accesso del sistema dei due firewall per traffico tcp/udp. Inserisci nelle caselle “Q ” per richiesta, “R” per risposta o “-” per filtrato.

```text
                        A Milano            Roma1         Roma2        www            Internet

             Da
             Milano         ------------
             Roma1                         -----------
             Roma2                                         -----------
             www                                                          -----------
             Internet                                                                   ------------
```

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 3.2. Supponi di avere un secondo ISP presso milano. Ciascuna sede usa il suo ISP per tutte le comunicazioni. Nessuna ridondanza sul fault dell’ISP. Il link tra le sedi è usato solo per le comunicazioni tra le due sedi. Descrivi la configurazione del routine e del firewalling, o problemi che riscontrati che ne impediscono la realizzazione (ignora l’esistenza di www). Routing:

Firewalling:
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 3.3. Come sopra, ma Entrambe le sedi usano l’ISP di Roma se questo è disponibile, altrimenti usano l’ISP di Milano. Il link tra le sedi è utilizzato anche per l’accesso ad Internet dalla sede di Milano in situazione normale e da Roma in caso di backup. Descrivi la configurazione del routine e del firewalling, o problemi che riscontrati che ne impediscono la realizzazione (ignora l’esistenza di www). Routine

Firewalling
> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 4. Documento Programmatico di Sicurezza e Piano di Sicurezza.

#### 4.1. Confronta i due documenti

```text
                          DPS                                 Piano di sicurezza
```

Obiettivi

Contenuti

Obbligatorietà

Altro
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 4.2. Descrivi, per ciascuno dei due documenti, quale è il rapporto con la normativa antiterrorismo specificando cosa i due documenti conterranno in relazione a tale normativa.

Rapporto con il DPS

Rapporto con il Piano di Sicurezza
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 5. Descrivi le maggiori vulnerabilità degli switch e delle reti locali.

> **Risposta**
>
> Nonostante le reti locali moderne siano commutate (switched), esse presentano diverse vulnerabilità critiche a livello 1 e 2 e nei protocolli locali:
> - MAC Address Flooding: inviando una miriade di indirizzi MAC fittizi, l'attaccante satura la tabella CAM (*source address table*) dello switch; quest'ultimo degenera comportandosi come un hub e inoltra tutti i pacchetti su tutte le porte, rendendo possibile lo sniffing del traffico della LAN (e talvolta causando il crash dello switch).
> - MAC Address Spoofing: falsificazione dell'indirizzo MAC per deviare/intercettare frame o aggirare controlli deboli come il MAC Address Lock.
> - ARP Poisoning / Spoofing (e Neighbor Discovery in IPv6): poiché le implementazioni ARP sono stateless, gli host aggiornano la propria ARP cache alla ricezione di *gratuitous ARP reply* non richieste; l'attaccante avvelena la cache delle vittime associando il proprio MAC agli IP altrui per interporsi come Man-in-the-Middle (sniffing passivo, modifica attiva o TCP Session Hijacking) oppure per causare un DoS su singola macchina. In IPv6 il protocollo Neighbor Discovery (ND) eredita gli stessi problemi.
> - Broadcast Storm (DoS su tutta la LAN): generazione di tempeste di frame broadcast che saturano la banda e sovraccaricano le CPU di tutti gli host della LAN generando interrupt continui.
> - IP Address Spoofing e protocolli in chiaro/non autenticati: in LAN è facile falsificare l'indirizzo IP sorgente e ricostruire sessioni o sottrarre password in chiaro con uno sniffer (es. Wireshark, ettercap, dsniff) o effettuare DNS spoofing locale.
> - Attacchi al protocollo Spanning Tree (STP), errori di configurazione e bug nel firmware degli switch.
> - Vulnerabilità del mezzo trasmissivo (livello 1): wiretapping ed emissioni elettromagnetiche (TEMPEST) sui cavi in rame, micro-piegatura sulla fibra ottica, copertura broadcast non delimitata e jamming radio sulle reti Wi-Fi.
>
> **Fonti:** `055_vulnerabiliyNetwork.pdf`, `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

### 6. Descrivi le proprietà della struttura dati autenticata (ADS) Merkle Hash Tree e il metodo per produrre un certificato della presenza di un elemento in tale struttura e il metodo per produrre un certificato della assenza di un elemento in tale struttura. MHT

Certificazione della presenza di un elemento

Certificazione della assenza di un elemento
> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

---

## Appello del 05.02.2009

*File originale: `exams/sicurezza_2009.02.05.pdf`*

> *File non scaricabile dal sito: il server restituisce errore HTTP 403 Forbidden*

---

## Appello del 02.07.2008

*File originale: `exams/sicurezza_2008.07.02.pdf`*

> *File non scaricabile dal sito: il server restituisce errore HTTP 403 Forbidden*

---

## Appello del 31.01.2008

*File originale: `exams/sicurezza_2008.01.31.pdf`*

> *File non scaricabile dal sito: il server restituisce errore HTTP 403 Forbidden*

---

## Appello del 20.09.2007

*File originale: `exams/sicurezza_2007.09.20.pdf`*

### 1. Rispondi alle seguenti domande sulle vulnerabilità del software.

#### 1.1. Descrivi la tecnica di attacco nota come SQL injection facendo un esempio.

Descrizione

esempio
> **Risposta**
>
> - Descrizione: la SQL Injection (SQLi) è una vulnerabilità che si verifica quando dati non fidati forniti dall'utente vengono concatenati direttamente in una stringa di query SQL inviata a un DBMS relazionale senza separare le istruzioni di controllo dai dati. Il database non è in grado di distinguere quali frammenti appartengano alla sintassi originaria voluta dallo sviluppatore e quali siano input utente, eseguendo così istruzioni SQL iniettate dall'attaccante (consentendo login bypass, estrazione di tabelle tramite `UNION` e `INFORMATION_SCHEMA`, oppure attacchi Blind e Time-based).
> - Esempio (Login Bypass): dato il codice PHP vulnerabile `$userQuery = mysqli_query($db, "SELECT * FROM users WHERE email = '" $_POST['email'] "' AND password = '" $_POST['password'] "'");`, se l'attaccante inserisce nel campo `email` il payload `' or 1=1 -- `, la query eseguita diventa `SELECT * FROM users WHERE email = '' or 1=1 -- ' AND password = ''`. Il primo apice `'` chiude la stringa `email`, `or 1=1` introduce una tautologia sempre vera per tutte le righe della tabella, e `-- ` commenta il resto della query facendo ignorare il controllo della password; la query restituisce gli utenti (tipicamente il primo record è l'amministratore), autenticando l'attaccante senza conoscere la password.
>
> **Fonti:** `04_SQL_Injection.pdf`

#### 1.2. Input fidato e non fidato. Perché è importante distinguere tra i due casi quando si parla di vulnerabilità del software?

> **Risposta**
>
> Le vulnerabilità software (come buffer overflow, command injection o SQL injection) diventano concretamente sfruttabili da un attaccante quando il software elabora input non fidato, ovvero dati provenienti da sorgenti esterne o controllabili da potenziali attaccanti (es. dati ricevuti dalla rete su un server o P2P, scaricati via email, parametri HTTP o input forniti da utenti locali non privilegiati); inoltre spesso il software implementa i meccanismi delle politiche di sicurezza e riceve proprio input non fidato.
> Distinguere tra input fidato e non fidato è essenziale per valutare correttamente il rischio e stabilire le contromisure necessarie: ogni dato proveniente da fonte non fidata deve essere trattato come potenzialmente ostile e quindi validato/sanitizzato (con controlli sui limiti dei buffer, whitelist, prepared statements o wrapping se l'eseguibile non è modificabile), applicando prioritariamente confinamento, minimizzazione dei privilegi e patching tempestivo sui processi esposti a input non fidato.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`, `08_Hardening.pdf`, `02_Command_and_Code_Injections.pdf`, `04_SQL_Injection.pdf`

### 2. Che cosa e’ il “security target” in Common Criteria?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 3. Considera la rete in figura con la matrice di accesso indicata, in cui i servizi di interesse sono tre: dns, web, e db. La macchina “web proxy” ha solo funzionalità di proxy web sia per richieste in ingresso che in uscita.

```text
                                                 Web proxy      firewall
                                                                                                   A
                           Internet                                        eth1
                                                                                                   B
                                                                     eth0

                                                         dbms      www nameserver

           A A                B              Dbms            www                  Nameserver Internet
```

Da
```text
A                             -              Rich. db        -                    Rich. dns     -
B              -                             Rich. db        -                    Rich. dns     -
Dbms           Risp. db       Risp. db                       Risp. db             -             -
www            -              -              Rich. db                             -             Risp. web
Nameserver     Risp. dns      Risp. dns      -               -                                  Risp./Rich.
                                                                                                dns
Internet       -              -              -               Rich. web            Risp./Rich.
                                                                                  dns
```

Rispondi alle seguenti domande.
#### 3.1. Evidenzia sulla matrice di accesso le parti che non sono realizzabili con la rete data. Spiegane il perche’.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 3.2. Che tecnica suggeriresti per realizzare le parti della matrice di accesso identificate nella domanda precedente?

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 3.3. Dai la configurazione del firewall, usando preferibilmente la sintassi di netfilter. Al posto degli indirizzi usa i nomi delle macchine, al posto delle porte usa i nomi dei servizi (dbms, dns, www).

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 4. Mandatory Access Control vs. Discretionary Access Control. Descrivi i due modelli ed evidenziane vantaggi e svantaggi.

> **Risposta**
>
> La differenza tra DAC e MAC riguarda i "metadiritti", ovvero chi ha il diritto di modificare la policy di sicurezza:
> - Discretionary Access Control (DAC): gli utenti possono modificare i diritti sulle risorse a propria discrezione (es. il proprietario di un file può concedere l'accesso ad altri utenti; nella Access Matrix è caratterizzato dalla presenza di diritti `grant`). È implementato dai sistemi operativi standard (Linux standard, Windows NT/.../10). Vantaggi: è il modello più diffuso e flessibile, comodo perché delega la gestione della sicurezza e della condivisione agli utenti/proprietari. Svantaggi: è meno sicuro di MAC perché gli utenti possono modificare arbitrariamente i diritti sulle risorse, e i meccanismi DAC standard (come i permessi Unix) hanno espressività limitata rendendo difficile applicare la minimalità dei diritti.
> - Mandatory Access Control (MAC): gli utenti non possono cambiare i diritti sulle risorse; la policy è definita centralmente dall'amministratore o dallo sviluppatore (il proprietario effettivo è l'organizzazione e può persino non esistere un'utenza admin o questa è soggetta a procedure stringenti). Esempi: SELinux, AppArmor (Linux), Mandatory Integrity Control - MIC (Windows). Spesso viene combinato con DAC (un accesso è autorizzato solo se entrambi i controlli danno esito positivo, creando "isole di discrezionalità" confinate da muri mandatori). Vantaggi: è considerato più sicuro, ideale per ambito militare e server (es. isolare un web server dagli utenti). Svantaggi: è scomodo e meno flessibile per gli utenti (es. per condividere un file serve l'intervento dell'amministratore).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `072_systemSecurityUnix.pdf`

### 5. Rispondi alle seguenti domande circa la normativa italiana in materia di sicurezza informatica.

#### 5.1. Cosa sono i “requisiti minimi” introdotti dall’allegato B della 196/2003? Dai degli esempi.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.2. Che cosa e’ il Documento Programmatico di Sicurezza?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

#### 5.3. In che rapporto sono il Documento Programmatico di Sicurezza previsto dalla legge 196/2003 e il piano di sicurezza?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 6. Descrivi il concetto di perfect forward secrecy e mostra un protocollo che gode di questa proprieta’.

Descrizione

Esempio di protocollo
> **Risposta**
>
> - Descrizione: la Perfect Forward Secrecy (PFS) è la proprietà di un protocollo crittografico per cui la compromissione futura delle credenziali a lungo termine (chiavi private o segreti permanenti) di uno o entrambi i partecipanti non compromette la riservatezza delle sessioni di comunicazione svolte nel passato. Nei sistemi senza PFS, un attaccante che registra passivamente il traffico cifrato e ottiene anni dopo la chiave privata a lungo termine del server può decifrare tutte le chiavi di sessione passate e l'intero archivio storico. Per ottenere PFS occorre usare chiavi effimere generate per la singola sessione e irrevocabilmente distrutte dalla memoria al termine della negoziazione/sessione.
> - Esempio di protocollo — Diffie-Hellman Effimero Autenticato (DHE / ECDHE): concordati un numero primo grande `p` e un generatore `g`, Alice genera un segreto casuale effimero `R_A`, calcola `X = g^(R_A) mod p` e invia a Bob `X, [X]Alice` (firmato con la propria chiave privata a lungo termine); Bob genera `R_B`, calcola `Y = g^(R_B) mod p` e invia ad Alice `Y, [Y]Bob`. Ciascuna parte verifica la firma dell'altra tramite il certificato a lungo termine (prevenendo attacchi Man-in-the-Middle). Entrambi calcolano la chiave condivisa `K = g^(R_A * R_B) mod p` (`Y^(R_A) mod p` per Alice e `X^(R_B) mod p` per Bob) e cancellano immediatamente dalla memoria i segreti effimeri `R_A` e `R_B`. Anche se in futuro le chiavi private a lungo termine vengono compromesse, esse erano servite solo a firmare `X` e `Y`, quindi non permettono di ricavare `K` dalle registrazioni passate (occorrerebbe risolvere il problema del logaritmo discreto).
>
> **Fonti:** `092_cryptographicMethods_protocols.pdf`

### 7. Radius e 802.1X, mostra il funzionamento dei due protocolli assieme.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 8. Rispondi alle seguenti domande sulle Public key Infrastructure

#### 8.1. Descrivi il concetto di certificato.

> **Risposta**
>
> Un certificato digitale è un messaggio o documento firmato digitalmente da un *issuer* (tipicamente una Certification Authority - CA) che stabilisce in modo verificabile l'associazione tra una chiave pubblica e un determinato "nome", riconducibile in modo univoco a un soggetto reale (*subject*, es. persona, organizzazione o server), ad esempio `[name=pippo, key=823764]pluto`. Nel formato standard X.509v3 (descritto in ASN.1 e codificato in `.der` o `.pem`), il certificato contiene versione, numero di serie univoco (per le revoche), algoritmo di firma, nome X.500 dell'issuer, intervallo di validità (`Not Before` / `Not After`), nome X.500 del subject (con Common Name `CN`), informazioni sulla chiave pubblica del subject ed estensioni (come `Basic Constraints` / campo `usage` per indicare se la chiave può firmare solo dati o anche altri certificati).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 8.2. Descrivi il modello di PKI oligarchica (quello usato nei browser).

> **Risposta**
>
> Il modello di fiducia oligarchico (+ eventuali deleghe), adottato dai moderni web browser, prevede la coesistenza di molteplici Trust Anchor indipendenti: un insieme preconfigurato di Root CA (con certificati self-signed) di cui il browser (*verifier*) si fida a priori secondo le scelte del produttore del browser. Ciascuna Root CA può inoltre delegare l'emissione di certificati a CA subordinate (intermedie) generando catene di certificati che il verifier valida per transitività fino a una delle trust anchor preinstallate.
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`

#### 8.3. Elenca alcune vulnerabilita’ delle PKI e del modello oligarchico.

> **Risposta**
>
> Tra le principali vulnerabilità e punti critici delle PKI e del modello oligarchico vi sono:
> - Opacità delle verifiche della CA e conflitto di interesse strutturale: il verifier ignora quasi sempre quali controlli effettivi la CA (o le sue delegate/RA) abbia eseguito; inoltre le verifiche rigorose tutelano il verifier ma hanno costi elevati, mentre a pagare è il subject che preferisce certificati rapidi ed economici (es. Domain Validation via ACME senza verifica dell'identità legale).
> - Gestione opaca e compromissione delle Trust Anchor: non è sempre trasparente chi selezioni le molteplici trust anchor preinstallate nel modello oligarchico, e l'iniezione di una trust anchor spuria su un sistema non fidato consente attacchi Man-in-the-Middle.
> - Comportamento non rigoroso dei verifier (browser): il controllo di revoca (CRL/OCSP) viene frequentemente ignorato o bypassato di default per non degradare le prestazioni, e possono esservi eccezioni anche nel controllo di scadenze e Common Name.
> - Criticità lato utente: scarsa consapevolezza del significato di certificato, CN e CA; effetto assuefazione ("click-through") agli avvisi di sicurezza; abitudine a limitarsi al lucchetto chiuso senza verificare il subject.
> - Compromissione della chiave privata e latenza della revoca: se una chiave privata viene esposta prima della scadenza, chiunque può impersonare il subject fino alla revoca effettiva e alla sua propagazione (le CRL periodiche introducono una finestra di latenza).
>
> **Fonti:** `095_1_cryptographicApplications_PKI.pdf`, `085_networkSecurity_proxy_nids_livelli_1e2.pdf`

---

## Appello del 19.07.2007

*File originale: `exams/sicurezza_2007.07.19.pdf`*

### 1. Considera il seguente codice C relativo all’eseguibile “pippo” e rispondi alle seguenti domande.

```text
       int main(int argc, char** argv)
       {
       char b[100];
       char a[1000];
```

char* c;
```text
       char d[101];
       scanf("%9999s", a);
       if (argc >= 2)
             strncpy(b, argv[1], 1000); /*copia da argv[1] in b*/
```

c=getenv(“INPUT”);
```text
       strncpy(d, c, 100); /* copia da c in d */
```

…
```text
       }
```

#### 1.1. Sottolinea il codice che secondo te dà luogo a vulnerabilità e descrivi schematicamente il problema.

> **Risposta**
>
> Le istruzioni vulnerabili a buffer overflow sono due:
> - `scanf("%9999s", a);` (con `char a[1000];`): il buffer locale `a` sullo stack contiene al massimo 1000 byte, ma `scanf` permette di leggere fino a 9999 caratteri (+ terminatore nullo) da standard input, causando uno stack-based buffer overflow (stack smashing).
> - `strncpy(b, argv[1], 1000);` (con `char b[100];`): il buffer locale `b` sullo stack ha dimensione di soli 100 byte, ma `strncpy` copia fino a 1000 byte da `argv[1]` in `b`, causando uno stack-based buffer overflow (stack smashing).
> Nota su `c=getenv("INPUT"); strncpy(d, c, 100);`: poiché `d` ha dimensione 101 byte e `strncpy` copia al massimo 100 byte, questa istruzione non genera buffer overflow (può solo causare un crash se la variabile d'ambiente `INPUT` non è definita e `c` vale `NULL`, oppure lasciare `d` privo di terminatore nullo se `c` ha 100 o più caratteri).
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.2. Supponi che un programma pluto richiami pippo, ad esempio usando la system call execve(). Pluto ottiene tre stringhe X, Y, Z in input dall’utente (fonte non fidata) che passa a pippo con le seguenti modalità  i primi 999 caratteri di X sono passati a pippo tramite standard input, seguiti da un “\n” (a capo)  i primi 999 caratteri di Y sono passati a pippo come primo parametro (argv[1])  i primi 100000 caratteri di Z sono passati a pippo come contenuto della variabile di ambiente “INPUT”.

```text
              Un utente malevolo che usi il programma pluto che vulnerabilità di pippo riesce a sfruttare? Perché
```

> **Risposta**
>
> L'utente malevolo riesce a sfruttare esclusivamente lo stack-based buffer overflow su `b` tramite il parametro `argv[1]` (stringa Y):
> - Stringa X (standard input -> `scanf("%9999s", a)`): `pluto` passa al massimo 999 caratteri seguiti da `\n`; poiché `scanf("%s")` si interrompe al newline `\n`, vengono scritti in `a` al massimo 999 caratteri più il terminatore nullo (1000 byte totali), che rientrano esattamente nella capacità di `char a[1000]`. Quindi l'overflow su `a` non è sfruttabile.
> - Stringa Y (`argv[1]` -> `strncpy(b, argv[1], 1000)`): `pluto` passa fino a 999 caratteri in `argv[1]`, mentre `b` è lungo solo 100 byte (`char b[100]`); `strncpy` copia fino a 1000 byte in `b`, sforando il buffer di 900 byte sullo stack e consentendo un attacco di stack smashing (sovrascrittura delle variabili locali e del Return Pointer di `main()`).
> - Stringa Z (variabile d'ambiente `INPUT` -> `strncpy(d, c, 100)`): anche se `INPUT` contiene 100000 caratteri, `strncpy` copia al massimo 100 byte in `char d[101]`, quindi non si verifica alcun buffer overflow su `d`.
>
> **Fonti:** `035_vulnerabiliySoftware_bufferOverflow.pdf`

#### 1.3. Supponi che ti venga richiesto di mettere in sicurezza il sistema ma non hai possibilità di modificare gli eseguibili né di pluto né di pippo che approccio puoi usare? Descrivilo.

> **Risposta**
>
> Non potendo modificare gli eseguibili, l'approccio di hardening da adottare è il wrapping, affiancato dal confinamento e dalla minimizzazione dei privilegi:
> - Si sviluppa un programma wrapper interposto (tipicamente in C) che riceve gli input dall'utente non fidato, li controlla e li filtra/valida prima di avviare l'eseguibile vulnerabile (imponendo in particolare che la stringa Y passata come `argv[1]` a `pippo` abbia lunghezza massima di 99 caratteri + terminatore nullo, e verificando che lo standard input X non superi i 999 caratteri, rifiutando o troncando gli input eccedenti).
> - Si modificano i permessi degli eseguibili originali (`pluto` e `pippo`) in modo che gli utenti non fidati non possano eseguirli direttamente, ma soltanto passando attraverso il wrapper.
> - Si esegue il software con utenze non privilegiate (confinamento tramite permessi DAC/MAC o isolamento) per limitare l'impatto di eventuali altre vulnerabilità.
>
> **Fonti:** `08_Hardening.pdf`, `035_vulnerabiliySoftware_bufferOverflow.pdf`, `059_designPrinciples.pdf`

### 2. Considera la rete in figura con la matrice di accesso indicata, in cui i servizi di interesse sono tre: dns, web, e db.

```text
                                                      firewall
                                                                                           A
                                                eth0             eth1
                              Internet
                                                                                          B
                                                           eth2

                                                                                          proxy

                                               dbms      www          nameserver

           A A                B              Proxy                Dbms             www            Nameserver Internet
```

Da
```text
A                             -              Rich. web            Rich. db         -              Rich. dns     -
B              -                             Rich web             Rich. db         -              Rich. dns     -
Proxy          Risp. web      Risp. web                           -                Rich. web      Rich. dns     Rich. web
Dbms           Risp. db       Risp. db       -                                     Risp. db       -             -
www            -              -              Risp. web            Rich. db                        -             Risp. web
Nameserver     Risp. dns      Risp. dns      Risp. dns            -                -                            Risp./Rich.
                                                                                                                dns
Internet       -              -              Risp. web            -                Rich. web      Risp./Rich.
                                                                                                  dns
```

Rispondi alle seguenti domande.
#### 2.1. Evidenzia sulla matrice di accesso le parti che non sono realizzabili per mezzo del firewall.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.2. Che tecnica suggeriresti per realizzare le parti della matrice di accesso identificate nella domanda precedente? Cerca di dare una soluzione che non preveda l’acquisto di ulteriori apparati.

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.3. Per l’implementazione pensi che possa essere impiegato facilmente un firewall stateless? Perché?

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

#### 2.4. Dai la configurazione del firewall, usando preferibilmente la sintassi di netfilter delle parti sottolineate della matrice di accesso. Al posto degli indirizzi usa i nomi delle macchine, al posto delle porte usa i nomi dei servizi (dbms, dns, www).

> **Risposta non fornita:** *esercizio basato su figura/schema di rete non leggibile integralmente dal solo file di testo.*

### 3. Bob, per chiedere a Charlie di effettuare una certa azione, deve dimostrare che Alice e’ d’accordo. La richiesta è contenuta in un messaggio M in linguaggio naturale creato da Bob. Il protocollo usato è il seguente, dove Ka e’ un segreto condiviso tra Alice e Charlie.

```text
                         Alice                            Bob                            Charlie
                          Ka                                                                 Ka
                                 Per favore autorizza M
                                        mess. 1

                                    hash(M | Ka)
                                        mess. 2

                                                                   M, hash(M| Ka)
                                                                          mess. 3
```

Se l’hash inviato in messaggio 3 e’ corretto Charlie accetta la richiesta. Rispondi alle seguenti domande
#### 3.1. Supponi che Alice voglia far credere a Charlie che Bob abbia richiesto di autorizzare il messaggio M’. Pensi sia possibile? Come?

> **Risposta**
>
> Sì, è possibile. Il valore `hash(M | Ka)` è un MAC (Message Authentication Code) calcolato con la chiave segreta `Ka` condivisa tra Alice e Charlie, mentre Bob non è autenticato in alcun modo nei confronti di Charlie (non appone alcun MAC o firma sul messaggio). Di conseguenza, Alice (che conosce `Ka`) può creare autonomamente un messaggio arbitrario `M'`, calcolare `hash(M' | Ka)` e inviare direttamente a Charlie il messaggio 3 (`M', hash(M' | Ka)`) spacciandosi per Bob; Charlie verificherà correttamente il MAC tramite `Ka` e accetterà la richiesta credendo che provenga da Bob.
>
> **Fonti:** `090_cryptographicMethods.pdf`

#### 3.2. Suggerisci un protocollo, sempre basato su chiave simmetrica, che non abbia il problema riscontrato al punto precedente.

> **Risposta**
>
> Per impedire ad Alice di impersonare Bob verso Charlie, si introduce un secondo segreto condiviso `Kb` tra Bob e Charlie (ignoto ad Alice), in modo che anche Bob autentichi la richiesta con un proprio MAC (preferibilmente usando HMAC per evitare vulnerabilità della concatenazione grezza):
> 1. Messaggio 1 (Bob -> Alice): `M` ("Per favore autorizza M").
> 2. Messaggio 2 (Alice -> Bob): `MAC_A = HMAC(Ka, M)` (oppure `hash(M | Ka)`).
> 3. Messaggio 3 (Bob -> Charlie): `M, MAC_A, MAC_B`, dove `MAC_B = HMAC(Kb, M)` (oppure `hash(M | Kb)`).
> Charlie accetta la richiesta solo se entrambi i codici sono validi: `MAC_A` dimostra che Alice ha autorizzato `M`, mentre `MAC_B` dimostra che la richiesta proviene effettivamente da Bob, poiché Alice non conosce `Kb` e non può forgiare `MAC_B`.
>
> **Fonti:** `090_cryptographicMethods.pdf`, `092_cryptographicMethods_protocols.pdf`

#### 3.3. Supponi che ci siano un gran numero di richieste che Alice autorizza facilmente (messaggi buoni) e un gran numero di richieste che Alice non autorizza (messaggi cattivi). Bob vuol far credere a Charlie che Alice ha autorizzato un messaggio cattivo qualsiasi. La lunghezza dell’hash è 64 bit ma per bob è possibile fare in

tempi ragionevoli una ricerca su uno spazio di ricerca di 2 34 elementi. Pensi che Bob possa riuscire
nell’impresa? In caso affermativo che approccio potrebbe adottare?
> **Risposta**
>
> Sì, Bob può riuscire nell'impresa adottando un Birthday Attack (attacco del compleanno):
> - Fattibilità: poiché l'hash è lungo `b = 64` bit (spazio `N = 2^64`), per il paradosso del compleanno la complessità per trovare una collisione è di circa `1.2 * sqrt(N) ≈ 2^(b/2) = 2^32` operazioni, un numero ben inferiore allo spazio di ricerca di `2^34` elementi che Bob riesce a esplorare in tempi ragionevoli.
> - Approccio: Bob genera due famiglie di circa `2^32` varianti sintattiche in linguaggio naturale (sinonimi, spazi, punteggiatura), una di messaggi "buoni" (che Alice autorizzerebbe) e una di messaggi "cattivi" (che Alice rifiuterebbe). Sfruttando il fatto che la costruzione grezza `hash(M | Ka)` usa una funzione hash iterata (vulnerabile rispetto a HMAC), Bob può cercare off-line una coppia `(M_buono, M_cattivo)` (di uguale lunghezza a blocchi) avente la stessa impronta `hash(M_buono) = hash(M_cattivo)`, il che comporta che anche concatenando il suffisso segreto `Ka` risulti `hash(M_buono | Ka) = hash(M_cattivo | Ka)`. Bob sottopone quindi `M_buono` ad Alice (mess. 1), ottiene l'autorizzazione `hash(M_buono | Ka)` (mess. 2), e invia a Charlie `M_cattivo, hash(M_buono | Ka)` (mess. 3): Charlie verifica positivamente l'hash e accetta il messaggio cattivo.
>
> **Fonti:** `090_cryptographicMethods.pdf`

### 4. Rispondi alle seguenti domande circa la pianificazione della sicurezza.

#### 4.1. Elenca almeno tre motivi per cui è utile pianificare la sicurezza

> **Risposta**
>
> Tre motivi fondamentali per cui è utile pianificare la sicurezza sono:
> 1. Definire chi fa cosa e quando (assegnando compiti, responsabilità e tempistiche tramite una roadmap / piano di rientro).
> 2. Allocare i fondi necessari (predisponendo i piani finanziari dedicati alla sicurezza).
> 3. Razionalizzare gli interventi per ottenere buoni risultati di sicurezza con una spesa contenuta (dando precedenza ai rischi maggiori).
> Inoltre, documentare il piano consente di condividere obiettivi e processi con direzione e team sicurezza, capitalizzare il lavoro come asset aziendale, tracciare le decisioni e verificarne l'efficacia nel tempo.
>
> **Fonti:** `057_pianificazione.pdf`

#### 4.2. Elenca in sintesi le parti che ritieni fondamentali in un piano di sicurezza.

> **Risposta**
>
> Le parti fondamentali della struttura tipica di un piano di sicurezza sono:
> 1. Perimetro: definisce l'ambito coperto dal piano (sistemi, reti, servizi, dipartimenti o categorie di dati).
> 2. Policy: documento ad alto livello concordato con il management (criteri, priorità, conformità normativa, responsabilità e risorse).
> 3. Stato attuale (Inventario): censimento degli asset rilevanti (dati, utenti, apparati, servizi, contromisure esistenti) con criticità e dipendenze.
> 4. Analisi dei rischi: tabella ordinata per importanza decrescente basata su impatto, frequenza e trattabilità.
> 5. Vincoli: requisiti trasversali che tutte le contromisure devono rispettare.
> 6. Contromisure: dettagli delle soluzioni scelte valutate per efficacia (rischio residuo) e costi (TCO).
> 7. Piano di rientro (Roadmap): pianificazione temporale e incrementale degli interventi dando priorità ai rischi maggiori.
> 8. Responsabilità: distribuzione dell'attuazione secondo l'organigramma con supervisione del management.
> 9. Piano di revisione: tempi e soggetti incaricati della revisione, evitando conflitti di interesse.
> 10. Risposta agli incidenti (Incident Response): team, obblighi legali/notifiche, conservazione prove (forensics), log, comunicazione e revisione post-incidente.
> 11. Business Continuity Plan (BCP) e Disaster Recovery Plan (DRP): gestione di minacce rare ad altissimo impatto (catastrofi).
>
> **Fonti:** `057_pianificazione.pdf`

#### 4.3. In che rapporto sono il Documento Programmatico di Sicurezza previsto dalla legge 196/2003 e il piano di sicurezza?

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 5. Considera i seguenti file e directory in un filesystem unix con i loro permessi. Gli utenti Pluto e Paperino appartengono al gruppo Disney, mentre Pippo non appartiene a tale gruppo.

```text
                      Permessi         Utente           Gruppo         Path
                      d r-x r-x r-x    Root             Root           /
                      - rw- r-- ---    Pippo            Disney         /file1

d r-x rwx r-x     Paperino          Disney           /repository
                         - r-- rw- rw-     Paperino          Disney           /repository/file2
                         - --- --- r--     Pluto             Disney           /repository/file3
```

Supponendo i permessi immutabili, esprimi con una matrice di accesso su S={Pippo, Pluto, Paperino}, O={file1,
file2, file3, repository} lo stato del sistema. I diritti da indicare nella matrice sono: per i file Rfile={R (read), W
(write), D (cancella il file), N (rinomina)}, per la directory Rdir={L (lista della directory), C (creazione di un nuovo
file nella directory)}.
```text
                         File1                    File2                    File3                    repository
```

Pippo
Pluto
Paperino
> **Risposta**
>
> Applicando l'algoritmo di access control Unix (attraversamento con `x` sulle directory del percorso; selezione esclusiva di una sola tripletta `user` -> `group` -> `others`; `R` richiede `r` sul file, `W` richiede `w` sul file, `D` e `N` richiedono `w` sulla directory contenitore; `L` richiede `r` sulla directory, `C` richiede `w` sulla directory):
> - Su `/` (`r-x r-x r-x`, Root:Root): tutti attraversano (`/`) con `x`, nessuno ha `w` (quindi nessuno ha `D` o `N` su `/file1`).
> - Su `/repository` (`r-x rwx r-x`, Paperino:Disney): Paperino usa solo la tripletta `user` (`r-x`: ha `L`, non ha `w`/`C`); Pluto usa la tripletta `group` (`rwx`: ha `L, C` e quindi `D, N` sui file in `/repository`); Pippo usa la tripletta `others` (`r-x`: ha `L`, non ha `w`/`C`).
> Matrice di accesso risultante:
> - Pippo: `File1 = {R, W}` (tripletta `user` `rw-`, no `w` su `/`) | `File2 = {R, W}` (tripletta `others` `rw-`, no `w` su `/repository`) | `File3 = {R}` (tripletta `others` `r--`, no `w` su `/repository`) | `repository = {L}` (tripletta `others` `r-x`).
> - Pluto: `File1 = {R}` (tripletta `group` `r--`, no `w` su `/`) | `File2 = {R, W, D, N}` (tripletta `group` `rw-` + `w` su `/repository`) | `File3 = {D, N}` (tripletta `user` `---` quindi né `R` né `W`, ma ha `w` su `/repository`) | `repository = {L, C}` (tripletta `group` `rwx`).
> - Paperino: `File1 = {R}` (tripletta `group` `r--`, no `w` su `/`) | `File2 = {R}` (tripletta `user` `r--`, selezione esclusiva quindi no `W`, e no `w` su `/repository`) | `File3 = {}` (nessun diritto: tripletta `group` `---` e no `w` su `/repository`) | `repository = {L}` (tripletta `user` `r-x`, selezione esclusiva quindi no `C`).
>
> **Fonti:** `072_systemSecurityUnix.pdf`

### 6. Cosa è SELinux? in che senso è considerato “più sicuro” di Linux?

> **Risposta**
>
> - Cos'è SELinux: SELinux è un esempio di strumento / security kernel per Linux (e Android) che implementa il controllo di accesso obbligatorio (MAC - Mandatory Access Control) in aggiunta al modello DAC standard.
> - Perché è considerato più sicuro di Linux standard: il sistema standard di permessi di Linux realizza il modello DAC (Discretionary Access Control), che consente agli utenti/proprietari di modificare i diritti sulle risorse a propria discrezione e ha un'espressività limitata che rende difficile applicare il principio di minimalità dei diritti. Con SELinux (combinazione MAC + DAC), la policy mandatoria è definita centralmente dall'amministratore o dallo sviluppatore e non può essere modificata dagli utenti; inoltre un accesso è consentito solo se sia i controlli MAC sia quelli DAC danno esito positivo, permettendo di confinare rigidamente processi e servizi creando "isole di discrezionalità" delimitate da muri mandatori (es. MAC isola il web server dagli utenti mentre DAC isola gli utenti tra loro).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`, `072_systemSecurityUnix.pdf`

### 7. Se leggi su un data sheet che un prodotto è certificato Common Criteria “eal 4”, pensi che questa informazione sia sufficiente per valutare il suo livello di sicurezza? Quali ulteriori indagini suggeriresti? Illustra brevemente il concetto di “livello di garanzia” in Common Criteria rispetto a questo problema.

> **Risposta non fornita:** *argomento non presente nei PDF caricati nella cartella.*

### 8. Considera la seguente matrice di accesso. S={u1, u2, u3, u4, u5}, O={f1, f2, f3, f4, f5 }, R={r, w, x, g} (read, write, execution, grant con attenuazione del privilegio, cioè non si può cedere diritti che non si hanno).

```text
                        f1       f2      f3      f4
                u1      r        r       g
                u2      w        w                            Rispondi alle seguenti domande.
                u3               r       wg      r
                u4                       r       w
```

#### 8.1. La politica mostrata è MAC, DAC o altro? motiva la risposta.

```text
 mac       dac      altro
```

Motivazione:
> **Risposta**
>
> La politica mostrata è di tipo **DAC** (Discretionary Access Control). Motivazione: nella Access Matrix, la presenza del metadirito `g` (grant, presente in `A[u1, f3]` e `A[u3, f3]`) consente ai soggetti di modificare a propria discrezione i diritti di altri soggetti sulle risorse (nel rispetto del principio di attenuazione del privilegio), il che rende la politica di tipo DAC.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 8.2. Pensi sia possibile per u1 comunicare informazioni a u4 eventualmente con la collaborazione di altri utenti? in che modo?

> **Risposta**
>
> Sì, è possibile con la collaborazione di `u3`. Sebbene inizialmente `u1` non possieda alcun diritto di scrittura (`w`), `u3` possiede sia `w` sia `g` (grant) sull'oggetto `f3`. Applicando il diritto `grant` (rispettando il principio di attenuazione del privilegio, poiché `u3` possiede `w` su `f3`), `u3` può concedere a `u1` il diritto `w` su `f3`. A questo punto `u1` può scrivere l'informazione in `f3` e `u4` (che possiede `r` su `f3`) può leggerla direttamente da `f3`.
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 8.3. Una “comunità” è un insieme di soggetti tali che ciascuna coppia di soggetti di una comunità può scambiare informazioni (anche indirettamente) in entrambi i versi. Quali comunità nascono dalla matrice di accesso mostrata nel caso in cui nessuno applichi il diritto di grant?.

> **Risposta**
>
> Senza applicare `grant`, i flussi di informazione diretti (da chi ha `w` a chi ha `r` sullo stesso oggetto) sono: `u2 -> u1` (via `f1` e `f2`), `u2 -> u3` (via `f2`), `u3 -> u4` (via `f3`) e `u4 -> u3` (via `f4`). Di conseguenza, l'unica comunità non banale che nasce è **`{u3, u4}`** (poiché `u3` e `u4` possono scambiarsi informazioni in entrambi i versi tramite `f3` e `f4`), mentre `u1` può solo ricevere, `u2` può solo inviare e `u5` è isolato (restano quindi solo comunità banali di singolo soggetto `{u1}`, `{u2}`, `{u5}`).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 8.4. Quali comunità nascono dalla matrice di accesso mostrata nel caso in cui si possa applicare il dirtto di grant?.

> **Risposta**
>
> Considerando che `g` consente di trasferire ad altri soggetti solo i diritti di accesso posseduti (`r, w, x`) sull'oggetto (e non il metadirito `g` stesso), `u1` (che ha solo `g` su `f3`) non può concedere diritti di accesso, mentre `u3` (che ha `wg` su `f3`) può concedere il diritto `w` su `f3` agli altri soggetti (`u1`, `u2`, `u4`, `u5`). Ciò abilita nuovi flussi verso `u4` (`u1 -> u4`, `u2 -> u4`, `u5 -> u4`), ma nessuno tra `u3` e `u4` può comunque inviare informazioni a `u1`, `u2` o `u5` (che non hanno `r` su `f3` né su `f4`, e nessuno possiede `rg` su alcun file). Pertanto l'unica comunità non banale rimane **`{u3, u4}`** (oltre ai singoletti `{u1}`, `{u2}`, `{u5}`). (Nota: se invece si ammettesse la cessione anche del metadirito `g` stesso, `u3` potrebbe concedere `g` su `f3` a `u4`, che avendo `r` su `f3` potrebbe poi concedere `r` su `f3` a tutti, creando un'unica comunità `{u1, u2, u3, u4, u5}`; tuttavia la domanda successiva 8.5 conferma l'interpretazione standard in cui `u3` cede solo i diritti di accesso posseduti).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

#### 8.5. Se i diritti di u3 su f3 fossero “rwg” quali comunità nascerebbero dall’applicazione di grant?.

> **Risposta**
>
> Se `u3` possedesse i diritti `rwg` su `f3`, applicando il diritto `grant` (nel rispetto del principio di attenuazione del privilegio) `u3` potrebbe concedere sia `r` sia `w` su `f3` a tutti gli altri soggetti del sistema. In questo modo ogni soggetto potrebbe sia scrivere sia leggere su `f3`, formando un'unica grande comunità composta da tutti i soggetti **`{u1, u2, u3, u4, u5}`** (tutti i soggetti della tabella `{u1, u2, u3, u4}` più `u5`).
>
> **Fonti:** `060_models_AAA_DAC_MAC_AM.pdf`

---

## Appello del 20.02.2007

*File originale: `exams/sicurezza_2007.02.20.pdf`*

> *File non scaricabile dal sito: il server restituisce errore HTTP 403 Forbidden*

