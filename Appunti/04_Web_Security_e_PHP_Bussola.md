# Bussola PHP e Web Security — Guida Teorico-Pratica

Guida ragionata ai concetti fondamentali di **PHP** e **Web Security** per il corso di **Cybersecurity** (UniRoma3 – Prof. Pizzonia, slide `01_HTTP_HTML`, `02_Command_and_Code_Injections`, `03_File_Disclosure_and_SSRF`, `04_SQL_Injection`, `05_XSS_CSRF`) e per capire al volo **come classificare una vulnerabilità** leggendo il codice sorgente di una web app.

> **File nella cartella**
> - **Teoria e pratica Linux/Hardening**: [01_Fondamenti_Linux_Security_e_Hardening.md](./01_Fondamenti_Linux_Security_e_Hardening.md)
> - **VirtualBox, SSH e Workflow d'esame**: [02_VirtualBox_SSH_e_Workflow_Esame.md](./02_VirtualBox_SSH_e_Workflow_Esame.md)
> - **Esercizi di preparazione svolti**: [03_Esercizi_di_Preparazione_Svolti.md](./03_Esercizi_di_Preparazione_Svolti.md)
> - **Bussola PHP e Web Security** *(questo file)*: [04_Web_Security_e_PHP_Bussola.md](./04_Web_Security_e_PHP_Bussola.md)

---

## Indice

1. [La regola fondamentale: input interpretato vs logica PHP](#1-la-regola-fondamentale-input-interpretato-vs-logica-php)
2. [Contesti dove l'input viene interpretato (Injection)](#2-contesti-dove-linput-viene-interpretato-injection)
   - [2.1 SQL Injection](#21-sql-injection)
   - [2.2 Command Injection e Code Injection](#22-command-injection-e-code-injection)
   - [2.3 Path Traversal e Local File Inclusion (LFI)](#23-path-traversal-e-local-file-inclusion-lfi)
3. [Contesti dove l'input NON viene interpretato: PHP Type Juggling e bug logici](#3-contesti-dove-linput-non-viene-interpretato-php-type-juggling-e-bug-logici)
   - [3.1 Confronto lasco (`==`) vs stretto (`===`) e notazione scientifica (`0e...`)](#31-confronto-lasco--vs-stretto--e-notazione-scientifica-0e)
   - [3.2 Passaggio di Array al posto di Stringhe (`param[]=...`)](#32-passaggio-di-array-al-posto-di-stringhe-param)
   - [3.3 Casting implicito, `intval()` ed `extract()`](#33-casting-implicito-intval-ed-extract)
4. [Vulnerabilità lato client: XSS e CSRF](#4-vulnerabilità-lato-client-xss-e-csrf)
5. [Autenticazione, Sessioni, JWT e Controllo d'Accesso (IDOR)](#5-autenticazione-sessioni-jwt-e-controllo-daccesso-idor)
6. [File Upload: errori comuni di validazione](#6-file-upload-errori-comuni-di-validazione)
7. [Checklist rapida di analisi del codice sorgente](#7-checklist-rapida-di-analisi-del-codice-sorgente)

---

## 1. La regola fondamentale: input interpretato vs logica PHP

Quando analizzi uno script PHP o un endpoint web, la prima domanda da farti è sempre questa: **dove finisce l'input dell'utente (`$_GET`, `$_POST`, `$_COOKIE`, header HTTP)?**

| Caso | Cosa succede all'input | Tipo di vulnerabilità | Difesa principale |
|---|---|---|---|
| **L'input entra in un parser / interprete** | Viene concatenato dentro una query SQL, un comando di shell, codice PHP (`eval`), un percorso file o una pagina HTML | **Injection** (SQLi, Command/Code Injection, Path Traversal, XSS) | Separare dati e codice (prepared statements, escaping specifico per il contesto, whitelist) |
| **L'input NON entra in un parser** | Viene solo passato a funzioni di confronto o manipolazione (`==`, `strcmp`, `md5`, `strlen`, `intval`, `extract`) | **Bug logici / PHP Type Juggling** (tipi inattesi come array, notazione scientifica `0e...`, sovrascrittura variabili) | Confronto stretto (`===`), controllo esplicito dei tipi (`is_string()`), mai `extract()` su input utente |

> **Intuizione chiave**: non ha senso provare apici `'` o `;` se l'input finisce solo dentro `md5($input)` o `strcmp($input, $secret)` — lì nessun parser SQL o shell leggerà mai quei caratteri! Al contrario, i trucchi sui tipi di PHP (`param[]`, `0e...`) servono proprio quando l'input viene elaborato da funzioni e confronti PHP senza passare da un parser esterno.

---

## 2. Contesti dove l'input viene interpretato (Injection)

Un'iniezione è possibile **solo** quando l'input dell'utente viene concatenato come stringa grezza dentro un linguaggio che un altro componente dovrà interpretare.

### 2.1 SQL Injection

**Pattern vulnerabile** (concatenazione diretta nella query):

```php
$q = "SELECT * FROM users WHERE user='$user' AND pass='$pass'";
$res = mysqli_query($conn, $q);
```

Se `$user` non è separato dalla struttura SQL, caratteri sintattici come `'`, `--` o `#` possono chiudere la stringa letterale e alterare la logica della clausola `WHERE` (es. commentare il controllo della password o forzare una condizione sempre vera).

**Le 4 categorie viste nel corso** (slide `04_SQL_Injection`):
1. **Logic / Error-based**: altera la condizione booleana della query (es. bypass login) o sfrutta errori SQL esposti.
2. **UNION-based**: quando l'output della query viene mostrato nella pagina, permette di accodare i risultati di una seconda `SELECT` con lo stesso numero di colonne.
3. **Boolean-based Blind**: la pagina non mostra dati né errori, ma risponde in modo diverso tra condizione vera e falsa (si ricostruisce l'informazione un carattere alla volta).
4. **Time-based Blind**: la risposta HTTP è identica; si deduce vero/falso misurando un ritardo introdotto lato DB (es. funzioni di `SLEEP`).

**Codice sicuro (Prepared Statements)**:

```php
$stmt = $pdo->prepare("SELECT * FROM users WHERE user = ? AND pass = ?");
$stmt->execute([$user, $pass]);
```

Con i prepared statements la query viene compilata prima e i parametri sono trattati **sempre e solo come dati**, mai come sintassi SQL.

---

### 2.2 Command Injection e Code Injection

**Funzioni PHP critiche da individuare subito in code review**:
- **Esecuzione comandi di sistema (shell)**: `system()`, `exec()`, `passthru()`, `shell_exec()`, operatore backtick `` `...` ``, `popen()`, `proc_open()`.
- **Valutazione di codice PHP**: `eval()`, `assert()` (PHP < 8), `preg_replace()` con modificatore `/e` (rimosso in PHP 7), `include`/`require` su percorsi controllati dall'utente.
- **Deserializzazione insicura**: `unserialize()` su dati controllati dall'utente (può attivare metodi magici come `__wakeup()` o `__destruct()` di classi già presenti nell'app).

**Perché `addslashes()` NON protegge in contesto shell**:
- `addslashes()` aggiunge `\` solo davanti a `'`, `"`, `\` e NUL.
- Una shell POSIX (`sh`/`bash`) interpreta molti altri metacaratteri: `;`, `|`, `&&`, `||`, `` `...` ``, `$(...)`, redirezioni `<`/`>`, e variabili d'ambiente come `$IFS` (separatore di campo usato al posto degli spazi).
- In particolare, **dentro doppi apici `"..."`**, la shell espande comunque `$VAR` e `$(...)`!

**Codice sicuro**:
- Evitare del tutto chiamate a shell quando esistono funzioni native PHP.
- Se indispensabile, validare l'input con una **whitelist stretta** (es. solo IP/caratteri alfanumerici) e usare `escapeshellarg()` o API che passano gli argomenti come array senza invocare `/bin/sh`.

---

### 2.3 Path Traversal e Local File Inclusion (LFI)

**Pattern vulnerabile**:

```php
$file = "static/css/" . $_GET['tema'];
echo file_get_contents($file);
```

**Errori tipici nei filtri deboli**:
1. **Regex con punti non escapati**: in una regex `.` significa *"qualsiasi carattere"*, non il punto letterale (`\.`).
2. **Sostituzione singola non ricorsiva**: `str_replace('../', '', $path)` rimuove `../` una sola volta; una sequenza annidata come `....//` dopo una singola rimozione collassa di nuovo in `../`.
3. **Null byte (`%00`)**: solo in versioni storiche di PHP (< 5.3.4), un byte nullo troncava il percorso a livello C bypassando i controlli sull'estensione finale.
4. **Stream wrapper PHP** (quando l'input controlla l'inizio del path passato a `include` / `file_get_contents`):
   - `php://filter/convert.base64-encode/resource=index.php` permette di leggere il sorgente PHP codificato in Base64 senza eseguirlo.

**Codice sicuro**:
- Usare una **whitelist** di nomi consentiti (es. mappa `'dark' => 'dark.css'`), oppure estrarre solo il nome file con `basename()` e verificare che `realpath($target)` inizi con la directory base consentita.

---

## 3. Contesti dove l'input NON viene interpretato: PHP Type Juggling e bug logici

Se l'input non entra in alcun parser ma viene solo confrontato o passato a funzioni PHP, occorre verificare come PHP gestisce i **tipi dinamici**.

### 3.1 Confronto lasco (`==`) vs stretto (`===`) e notazione scientifica (`0e...`)

In PHP:
- **`==` (confronto lasco)**: esegue conversioni automatiche di tipo (*type juggling*) prima di confrontare.
- **`===` (confronto stretto)**: verifica che siano uguali **sia il valore sia il tipo** (nessuna conversione).

**Il classico bug degli hash con `==`**:
Se entrambi i lati di `==` sono stringhe che sembrano numeri, PHP (anche in PHP 8 quando entrambe sono stringhe numeriche!) le confronta **come numeri**.
Una stringa composta da `0e` seguita da **sole cifre** (es. `0e081409...`) viene interpretata in notazione scientifica come `0 * 10^... = 0`.

```php
// VULNERABILE: se entrambi gli hash iniziano con "0e" seguito da sole cifre,
// PHP li converte entrambi a float 0.0 e 0.0 == 0.0 risulta TRUE!
if (md5($a) == md5($b)) { ... }

// Esempio classico di "magic hash" MD5:
// md5("240610708") -> "0e462097431906509019562988736854"  (letto come 0)
// md5("QNKCDZO")   -> "0e830400451993494058024219903391"  (letto come 0)
```

Lo stesso principio vale per confronti tra stringhe numeriche come `"1e3" == "1000"` (`true` con `==`, `false` con `===`).

**Codice sicuro**: usare sempre `===` (e per confronti di segreti/hash usare `hash_equals($expected, $provided)`, che previene anche attacchi *timing*!).

---

### 3.2 Passaggio di Array al posto di Stringhe (`param[]=...`)

In PHP, aggiungere `[]` al nome di un parametro HTTP (sia in query string `?password[]=x` sia in un body POST `password[]=x`) fa sì che PHP popoli `$_GET['password']` o `$_POST['password']` come **array** invece che come stringa!

In **PHP 7.x e precedenti**, molte funzioni che si aspettano una stringa, ricevendo un array, emettono un Warning e restituiscono **`NULL`**:
- `strcmp(array, string)` → `NULL` → e con confronto lasco `NULL == 0` è **`true`**!
- `strlen(array)` → `NULL` → `NULL == 0` è **`true`**!
- `md5(array)` / `sha1(array)` → `NULL` → `md5($a) == md5($b)` diventa `NULL == NULL` (**`true`**)!

*(Nota: in **PHP 8+**, passare un array a `strcmp`/`strlen`/`md5` lancia un `TypeError` fatale invece di restituire `NULL`; nelle challenge CTF spesso gira ancora PHP 7 o viene gestito esplicitamente.)*

**Codice sicuro**: verificare sempre `is_string($input)` prima di elaborarlo e usare `===`.

---

### 3.3 Casting implicito, `intval()` ed `extract()`

- **`intval()` / cast `(int)`**: legge le cifre iniziali e scarta tutto ciò che segue non appena incontra un carattere non numerico (`intval("1abc")` restituisce `1`). Se il controllo usa `intval($x) == 1` ma poi usa `$x` come stringa, i due valori divergono!
- **`extract($_GET)` / `extract($_POST)`**: crea automaticamente una variabile locale PHP per ogni chiave dell'array HTTP. Se usato senza flag di protezione (`EXTR_SKIP`), un parametro `?admin=1` può creare o sovrascrivere variabili interne dello script (come `$admin` o `$is_authenticated`).
  - **Regola d'oro**: non usare mai `extract()` su input provenienti dall'utente.

---

## 4. Vulnerabilità lato client: XSS e CSRF

### XSS (Cross-Site Scripting)
Si verifica quando input utente viene inserito nell'HTML/DOM della pagina **senza codifica adeguata al contesto**, permettendo al browser della vittima di interpretarlo come markup o JavaScript:
- **Lato server (PHP)**: stampare `echo $_GET['msg']` è vulnerabile; usare sempre `htmlspecialchars($msg, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')`.
- **Lato client (JavaScript)**: assegnare dati non fidati a `element.innerHTML` li fa parsare come HTML; usare **`element.textContent`** (o `innerText`) per testo puro.
- **Difese in profondità**:
  - **CSP (`Content-Security-Policy`)**: es. `default-src 'self'` blocca script inline e caricamenti da domini esterni non autorizzati.
  - **Cookie `HttpOnly`**: impedisce a JavaScript di leggere il cookie di sessione tramite `document.cookie`.

### CSRF (Cross-Site Request Forgery)
Sfrutta il fatto che il browser allega **automaticamente** i cookie di sessione alle richieste inviate verso un sito in cui l'utente è già autenticato, anche quando la richiesta parte da un altro sito.
- **Condizioni tipiche di vulnerabilità**: endpoint che modifica stato (es. cambio password, trasferimento) senza token anti-CSRF e cookie senza `SameSite=Lax`/`Strict` (es. `SameSite=None`).
- **Difese**:
  - **Token anti-CSRF** imprevedibile legato alla sessione e verificato lato server su ogni operazione che cambia stato.
  - Attributo **`SameSite=Lax`** o **`SameSite=Strict`** sui cookie di sessione.

---

## 5. Autenticazione, Sessioni, JWT e Controllo d'Accesso (IDOR)

### JWT (JSON Web Token)
Un JWT è composto da tre parti in Base64URL separate da punti: `header.payload.signature`.  
Ricorda: **header e payload NON sono cifrati**, sono solo codificati in Base64URL (chiunque può leggerli!). La sicurezza dipende interamente dalla **verifica della firma** lato server.

**Errori di implementazione più comuni**:
1. **Accettare `alg: "none"`**: il server si fida dell'algoritmo dichiarato nell'header del token e accetta token privi di firma.
2. **Chiave HMAC (`HS256`) debole/prevedibile**: se il segreto è corto o da dizionario, la firma può essere indovinata offline.
3. **Algorithm Confusion (`RS256` → `HS256`)**: il server usa una chiave asimmetrica (pubblica/privata), ma accetta un token firmato in `HS256` verificandolo usando la chiave pubblica come segreto simmetrico.
4. **Header `kid` / `jku` / `x5u` non validati**: se il server usa campi dell'header per scegliere un file su disco o scaricare chiavi da un URL senza whitelist, l'attaccante può influenzare la chiave usata per la verifica.

**Difese**: forzare esplicitamente l'algoritmo atteso lato server nella libreria di verifica, usare segreti casuali lunghi (≥ 256 bit) e non fidarsi mai di `kid`/`jku` arbitrari.

### IDOR (Insecure Direct Object Reference)
Si verifica quando un endpoint (es. `/api/note/<id>` o `/api/user/<id>`) restituisce o modifica una risorsa basandosi su un ID passato dal client **senza verificare lato server** che l'utente autenticato sia effettivamente autorizzato ad accedere a quella specifica risorsa.
- **Difesa**: ogni endpoint deve verificare l'**autorizzazione** (es. `WHERE id = ? AND owner_id = ?` usando l'ID preso dalla sessione/JWT verificato sul server, mai dal client).

---

## 6. File Upload: errori comuni di validazione

Un form di caricamento file può diventare critico se permette di caricare file eseguibili dal web server (es. `.php`, `.phtml`, `.phar`) dentro una directory servita pubblicamente.

| Controllo debole (insufficiente da solo) | Perché non basta |
|---|---|
| Controllo solo client-side (JavaScript) | Facilmente aggirabile inviando richieste HTTP dirette (es. con `curl` o Python `requests`). |
| Blacklist di estensioni (es. bloccare solo `.php`) | Possono esistere estensioni alternative o maiuscole/minuscole interpretate dal server (`.phtml`, `.php5`, `.pHp`). |
| Controllo solo dell'header `Content-Type` | L'header HTTP è impostato dal client e può essere modificato arbitrariamente. |
| Controllo solo dei *magic bytes* iniziali | Un file può iniziare con header di immagine validi (es. `GIF89a`) e contenere comunque codice nella parte successiva (*polyglot*). |
| Uso diretto del `filename` originale | Senza sanitizzazione (`basename()`) un nome file con `../` può scrivere in altre directory. |

**Upload sicuro**: whitelist rigida delle estensioni consentite, generazione lato server di un nome file casuale (UUID), salvataggio **fuori dalla webroot** (o con esecuzione PHP disabilitata nella cartella upload) e verifica reale del contenuto (es. ricodifica dell'immagine).

---

## 7. Checklist rapida di analisi del codice sorgente

Quando apri una web app o una challenge CTF:

1. **Cerca subito il codice e le superfici esposte**:
   - Eventuali parametri sorgente (`?source`, `highlight_file(__FILE__)`), HTML (`view-source:`), file JS frontend (`/static/js/*.js`), `robots.txt`, `sitemap.xml`, header HTTP di risposta (`Allow`, `Server`, `X-Powered-By`, `Set-Cookie`).
2. **Traccia dove finisce ogni input utente**:
   - **Query SQL** (concatenazione) → controlla se mancano i prepared statements (**SQLi**).
   - **Shell / `eval` / `unserialize`** → controlla se manca validazione/escaping per quel contesto (**Command/Code Injection**).
   - **`file_get_contents` / `include`** → controlla filtri su `../`, estensioni e wrapper (**Path Traversal / LFI**).
   - **Confronti `==`, `strcmp`, `md5`, `strlen`, `intval`, `extract`** → cerca bug di tipi (**PHP Type Juggling**, `param[]`, `0e...`).
   - **Output in HTML o `innerHTML`** → controlla `htmlspecialchars`, CSP e `HttpOnly` (**XSS**).
   - **Cookie / JWT / API `/api/.../<id>`** → controlla validazione algoritmo/firma JWT, token CSRF, `SameSite` e controlli di proprietà lato server (**JWT / CSRF / IDOR**).
   - **Form con validazione solo in JS** → verifica sempre cosa accetta realmente il backend inviando richieste HTTP dirette.
