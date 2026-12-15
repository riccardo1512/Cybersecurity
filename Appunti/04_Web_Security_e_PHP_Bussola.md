# Bussola PHP, JavaScript e Web Security — Guida Teorico-Pratica

Guida ragionata ai concetti fondamentali di **PHP**, **JavaScript** e **Web Security** per il corso di **Cybersecurity** (UniRoma3 – Prof. Pizzonia, slide `01_HTTP_HTML`, `02_Command_and_Code_Injections`, `03_File_Disclosure_and_SSRF`, `04_SQL_Injection`, `05_XSS_CSRF`) e per capire al volo **come leggere il codice sorgente** di una web app e classificare una vulnerabilità.

> **File nella cartella**
> - **Teoria e pratica Linux/Hardening**: [01_Fondamenti_Linux_Security_e_Hardening.md](./01_Fondamenti_Linux_Security_e_Hardening.md)
> - **VirtualBox, SSH e Workflow d'esame**: [02_VirtualBox_SSH_e_Workflow_Esame.md](./02_VirtualBox_SSH_e_Workflow_Esame.md)
> - **Esercizi di preparazione svolti**: [03_Esercizi_di_Preparazione_Svolti.md](./03_Esercizi_di_Preparazione_Svolti.md)
> - **Bussola PHP, JavaScript e Web Security** *(questo file)*: [04_Web_Security_e_PHP_Bussola.md](./04_Web_Security_e_PHP_Bussola.md)

---

## Indice

1. [Come funziona PHP sul web: sintassi base e Superglobal (`$_GET`, `$_POST`, ...)](#1-come-funziona-php-sul-web-sintassi-base-e-superglobal-_get-_post-)
   - [1.1 Sintassi minima per leggere uno script PHP](#11-sintassi-minima-per-leggere-uno-script-php)
   - [1.2 Le Superglobal: da dove PHP legge i dati HTTP](#12-le-superglobal-da-dove-php-legge-i-dati-http)
   - [1.3 Come PHP costruisce la risposta HTTP e i metodi magici (`__get`, `__destruct`, ...)](#13-come-php-costruisce-la-risposta-http-e-i-metodi-magici-__get-__destruct-)
2. [Come funziona JavaScript sul web (Browser e Node.js / Express)](#2-come-funziona-javascript-sul-web-browser-e-nodejs--express)
   - [2.1 JavaScript nel Browser (Client-Side)](#21-javascript-nel-browser-client-side)
   - [2.2 JavaScript sul Server (Node.js / Express) — confronto diretto con PHP](#22-javascript-sul-server-nodejs--express--confronto-diretto-con-php)
   - [2.3 Bug tipici di JavaScript da riconoscere](#23-bug-tipici-di-javascript-da-riconoscere)
3. [La regola fondamentale: input interpretato vs logica PHP](#3-la-regola-fondamentale-input-interpretato-vs-logica-php)
4. [Contesti dove l'input viene interpretato (Injection)](#4-contesti-dove-linput-viene-interpretato-injection)
   - [4.1 SQL Injection](#41-sql-injection)
   - [4.2 Command Injection e Code Injection](#42-command-injection-e-code-injection)
   - [4.3 Path Traversal e Local File Inclusion (LFI)](#43-path-traversal-e-local-file-inclusion-lfi)
5. [Contesti dove l'input NON viene interpretato: PHP Type Juggling e bug logici](#5-contesti-dove-linput-non-viene-interpretato-php-type-juggling-e-bug-logici)
   - [5.1 Confronto lasco (`==`) vs stretto (`===`) e notazione scientifica (`0e...`)](#51-confronto-lasco--vs-stretto--e-notazione-scientifica-0e)
   - [5.2 Passaggio di Array al posto di Stringhe (`param[]=...`)](#52-passaggio-di-array-al-posto-di-stringhe-param)
   - [5.3 Casting implicito, `intval()` ed `extract()`](#53-casting-implicito-intval-ed-extract)
6. [Vulnerabilità lato client: XSS e CSRF](#6-vulnerabilità-lato-client-xss-e-csrf)
7. [Autenticazione, Sessioni, JWT e Controllo d'Accesso (IDOR)](#7-autenticazione-sessioni-jwt-e-controllo-daccesso-idor)
8. [File Upload: errori comuni di validazione](#8-file-upload-errori-comuni-di-validazione)
9. [Checklist rapida di analisi del codice sorgente](#9-checklist-rapida-di-analisi-del-codice-sorgente)

---

## 1. Come funziona PHP sul web: sintassi base e Superglobal (`$_GET`, `$_POST`, ...)

PHP gira **sul server**: quando il browser chiede `/pagina.php`, il web server esegue il codice racchiuso tra `<?php ... ?>` e manda al browser **solo l'output generato** (HTML, JSON o testo), mai il sorgente PHP.

### 1.1 Sintassi minima per leggere uno script PHP

```php
<?php
$nome = "mario";                    // tutte le variabili iniziano con $
$saluto = "Ciao " . $nome;          // concatenazione di stringhe con il PUNTO ".", NON "+"!
$lista = ["a", "b", "c"];           // array indicizzato
$utente = ["id" => 1, "role" => "user"];  // array associativo (come un dict Python)
echo $utente["role"];               // accesso a una chiave
echo $oggetto->proprieta;           // accesso a proprietà/metodo di un oggetto con "->"

// Controlli comuni sui parametri
isset($_GET['id']);                 // true se il parametro esiste e non è null
empty($_POST['user']);              // true se manca, è "", "0", 0, false o []
$id = $_GET['id'] ?? 0;             // valore di default se $_GET['id'] non c'è

// Includere altri file PHP
require_once "config.php";          // carica config.php (errore fatale se manca)
include "header.php";               // carica header.php (solo warning se manca)
?>
```

### 1.2 Le Superglobal: da dove PHP legge i dati HTTP

PHP mette automaticamente tutti i dati ricevuti nella richiesta HTTP dentro array globali speciali chiamati **Superglobal** (si scrivono con **`$_NOME`**, un solo underscore!):

| Superglobal | Cosa contiene | Da dove arriva nella richiesta HTTP |
|---|---|---|
| **`$_GET`** | Parametri nella *query string* dell'URL | `GET /shop.php?id=3&cat=meme` → `$_GET['id'] === "3"` |
| **`$_POST`** | Dati inviati nel body di un form POST (`application/x-www-form-urlencoded` o `multipart/form-data`) | `<form method="POST">` o `requests.post(url, data={...})` |
| **`$_REQUEST`** | Unione di `$_GET`, `$_POST` (e talvolta `$_COOKIE`) | Comodo ma ambiguo: accetta parametri da più sorgenti |
| **`$_COOKIE`** | Cookie inviati dal browser nell'header `Cookie:` | `Cookie: session=abc; tema=dark` → `$_COOKIE['tema'] === "dark"` |
| **`$_SESSION`** | Dati salvati **sul server** per l'utente corrente (serve `session_start()` in cima!) | Legato al cookie `PHPSESSID`: il client NON può modificarlo direttamente |
| **`$_FILES`** | Metadati e percorso temporaneo dei file caricati via form multipart | `$_FILES['f']['name']`, `['tmp_name']`, `['type']`, `['size']` |
| **`$_SERVER`** | Info su richiesta HTTP e server | `REQUEST_METHOD`, `REQUEST_URI`, `HTTP_USER_AGENT`, `HTTP_X_FORWARDED_FOR`, `REMOTE_ADDR` |

> **Attenzione al body JSON in PHP!**  
> Se il client manda JSON (`Content-Type: application/json`, es. `requests.post(url, json={...})`), **`$_POST` resta vuoto!** In quel caso lo script PHP legge il body grezzo così:
> ```php
> $data = json_decode(file_get_contents("php://input"), true);
> ```

> **Quali campi di `$_SERVER` sono controllabili dall'utente?**  
> Tutto ciò che inizia con `HTTP_` (es. `HTTP_USER_AGENT`, `HTTP_REFERER`, `HTTP_X_FORWARDED_FOR`, `HTTP_HOST`) arriva direttamente dagli **header HTTP del client**, quindi è **input non fidato** esattamente come `$_GET` e `$_POST`! Al contrario `REMOTE_ADDR` arriva dal socket TCP del server.

### 1.3 Come PHP costruisce la risposta HTTP e i metodi magici (`__get`, `__destruct`, ...)

**Risposta HTTP in PHP**:
```php
http_response_code(403);                 // imposta lo status code HTTP (es. 200, 302, 403, 404)
header("Content-Type: application/json");// imposta un header HTTP (prima di qualunque echo!)
setcookie("tema", "dark", [              // invia Set-Cookie al browser
    "httponly" => true,
    "samesite" => "Lax"
]);
header("Location: /login.php");          // redirect 302...
exit();                                  // ...MA ricorda sempre exit/die! Senza exit PHP continua a eseguire le righe sotto!
```

> **Bug classico del redirect senza `exit`**: se un controllo fa `if (!$logged) { header("Location: /login.php"); }` **senza** `exit;` o `die();`, il browser segue il redirect ma nella risposta HTTP il server ha comunque eseguito e stampato tutto il codice sottostante!

**Non confondere `$_GET` (Superglobal) con `__get()` (Metodo magico OOP)**:
- **`$_GET`** (con `$` e un underscore) = array dei parametri URL della richiesta HTTP.
- **`__get($name)`** (senza `$`, due underscore dentro una `class`) = **metodo magico** di PHP chiamato automaticamente quando si legge una proprietà privata o inesistente di un oggetto. Altri metodi magici frequenti nei sorgenti PHP (soprattutto se c'è `unserialize()`):
  - `__construct()` → costruttore dell'oggetto;
  - `__destruct()` → eseguito automaticamente quando l'oggetto viene distrutto (a fine script);
  - `__wakeup()` → eseguito automaticamente appena `unserialize()` ricostruisce l'oggetto;
  - `__toString()` → eseguito quando l'oggetto viene usato come stringa (es. `echo $obj`).

---

## 2. Come funziona JavaScript sul web (Browser e Node.js / Express)

JavaScript può girare in **due posti completamente diversi** — è fondamentale distinguerli subito:
1. **Client-Side (nel Browser)**: codice `.js` scaricato ed eseguito sul PC dell'utente → l'utente può **leggerlo tutto** (DevTools / `view-source`) e **modificarlo o aggirarlo**!
2. **Server-Side (Node.js / Express)**: codice `.js` che gira sul server esattamente come PHP → gestisce database, autenticazione e risposte HTTP.

### 2.1 JavaScript nel Browser (Client-Side)

Ecco le API principali che incontri leggendo gli script `.js` di una pagina web:

```javascript
// 1. Leggere l'URL e i parametri GET (equivalente client di $_GET)
window.location.href;                          // URL completo (es. http://sito/page?id=5#top)
window.location.search;                        // solo la query string: "?id=5"
window.location.hash;                          // solo il frammento: "#top" (non viene mai inviato al server!)
const params = new URLSearchParams(window.location.search);
const id = params.get("id");                   // estrae il valore di ?id=...

// 2. Leggere/scrivere Cookie e Storage del browser
document.cookie;                               // cookie leggibili da JS (NON mostra quelli con flag HttpOnly!)
localStorage.getItem("token");                 // storage persistente nel browser (SEMPRE leggibile da JS!)
sessionStorage.getItem("step");                // storage valido solo per la scheda corrente

// 3. Leggere e modificare la pagina (DOM)
const input = document.getElementById("user").value;  // legge il valore di un <input>
const el = document.querySelector(".box");
el.textContent = input;                        // SICURO: inserisce testo puro (non interpreta tag HTML)
el.innerHTML = input;                          // PERICOLOSO: interpreta HTML/JS -> rischio DOM XSS!

// 4. Fare richieste HTTP asincrone al backend (AJAX / API)
fetch("/api/buy", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    credentials: "include",                    // allega automaticamente i cookie di sessione
    body: JSON.stringify({ item_id: 1, qty: 2 })
})
.then(res => res.json())
.then(data => console.log(data));
```

> **Perché leggere i file `.js` del sito è utilissimo**: dentro i file `/static/js/*.js` trovi spesso **endpoint API nascosti** (`/api/admin/...`), il formato esatto dei body JSON attesi dal server, oppure **controlli fatti solo lato client** (es. `if (qty <= 0) alert("Errore")`) che il server potrebbe essersi dimenticato di ricontrollare!

### 2.2 JavaScript sul Server (Node.js / Express) — confronto diretto con PHP

Molte web app moderne (e challenge) usano **Node.js + Express** al posto di PHP. Il mapping tra i due è quasi 1-a-1:

| Cosa vuoi leggere/fare | In PHP | In Node.js (Express) |
|---|---|---|
| Parametro query string (`?id=5`) | `$_GET['id']` | `req.query.id` |
| Parametro nel body POST / JSON | `$_POST['user']` o `php://input` | `req.body.user` *(con middleware `express.json()` / `urlencoded()`)* |
| Parametro nel percorso URL (`/note/5`) | parsing manuale di `$_SERVER['REQUEST_URI']` | `req.params.id` *(su route `/note/:id`)* |
| Cookie ricevuto dal browser | `$_COOKIE['session']` | `req.cookies.session` *(con `cookie-parser`)* |
| Header HTTP (es. `User-Agent`, `Authorization`) | `$_SERVER['HTTP_AUTHORIZATION']` | `req.headers['authorization']` o `req.get('Authorization')` |
| Dati di sessione lato server | `$_SESSION['user']` | `req.session.user` *(con `express-session`)* |
| Inviare testo / HTML / JSON | `echo ...` / `echo json_encode(...)` | `res.send(...)` / `res.json(...)` / `res.render('view', data)` |
| Impostare cookie / Redirect | `setcookie(...)` / `header("Location: ...")` | `res.cookie(...)` / `res.redirect('/login')` |

### 2.3 Bug tipici di JavaScript da riconoscere

1. **Validazione solo client-side**: qualunque controllo scritto nel JS del browser (`disabled`, `maxlength`, `if (price > 0)`, controllo codice invito in React/Vue) non offre alcuna sicurezza reale perché un client può sempre inviare una richiesta HTTP diretta al server (es. via `curl` o Python `requests`).
2. **Confronto lasco `==` vs stretto `===`**: proprio come in PHP, in JS `==` fa conversioni implicite sorprendenti (`"" == 0` → `true`, `"0" == false` → `true`, `[] == 0` → `true`, `null == undefined` → `true`). Usare sempre `===`.
3. **DOM XSS (sink pericolosi nel browser)**: passare dati derivati da `location.search`, `location.hash` o `postMessage` a `innerHTML`, `outerHTML`, `document.write()`, `eval()`, `setTimeout(stringa)` o `location.href = userInput` (dove uno schema `javascript:...` esegue codice nel browser).
4. **NoSQL Injection (tipico di Node.js + MongoDB)**: se un endpoint accetta JSON (`req.body`) e passa direttamente `req.body.password` a una query MongoDB senza verificare `typeof req.body.password === "string"`, un oggetto JSON con operatori di query (es. `$ne`, `$gt`, `$regex`) può venire interpretato dal driver come operatore invece che come stringa letterale!
5. **Prototype Pollution**: in JS tutti gli oggetti ereditano da `Object.prototype`. Funzioni di *deep merge* / copia ricorsiva scritte male che non bloccano le chiavi speciali `__proto__`, `constructor` e `prototype` permettono di inquinare proprietà globali ereditate da tutti gli oggetti dell'applicazione (es. proprietà di configurazione o flag come `isAdmin` non inizializzati sull'oggetto locale).

---

## 3. La regola fondamentale: input interpretato vs logica PHP

Quando analizzi uno script PHP o un endpoint web, la prima domanda da farti è sempre questa: **dove finisce l'input dell'utente (`$_GET`, `$_POST`, `$_COOKIE`, header HTTP)?**

| Caso | Cosa succede all'input | Tipo di vulnerabilità | Difesa principale |
|---|---|---|---|
| **L'input entra in un parser / interprete** | Viene concatenato dentro una query SQL, un comando di shell, codice PHP (`eval`), un percorso file o una pagina HTML | **Injection** (SQLi, Command/Code Injection, Path Traversal, XSS) | Separare dati e codice (prepared statements, escaping specifico per il contesto, whitelist) |
| **L'input NON entra in un parser** | Viene solo passato a funzioni di confronto o manipolazione (`==`, `strcmp`, `md5`, `strlen`, `intval`, `extract`) | **Bug logici / PHP Type Juggling** (tipi inattesi come array, notazione scientifica `0e...`, sovrascrittura variabili) | Confronto stretto (`===`), controllo esplicito dei tipi (`is_string()`), mai `extract()` su input utente |

> **Intuizione chiave**: non ha senso provare apici `'` o `;` se l'input finisce solo dentro `md5($input)` o `strcmp($input, $secret)` — lì nessun parser SQL o shell leggerà mai quei caratteri! Al contrario, i trucchi sui tipi di PHP (`param[]`, `0e...`) servono proprio quando l'input viene elaborato da funzioni e confronti PHP senza passare da un parser esterno.

---

## 4. Contesti dove l'input viene interpretato (Injection)

Un'iniezione è possibile **solo** quando l'input dell'utente viene concatenato come stringa grezza dentro un linguaggio che un altro componente dovrà interpretare.

### 4.1 SQL Injection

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

### 4.2 Command Injection e Code Injection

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

### 4.3 Path Traversal e Local File Inclusion (LFI)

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

## 5. Contesti dove l'input NON viene interpretato: PHP Type Juggling e bug logici

Se l'input non entra in alcun parser ma viene solo confrontato o passato a funzioni PHP, occorre verificare come PHP gestisce i **tipi dinamici**.

### 5.1 Confronto lasco (`==`) vs stretto (`===`) e notazione scientifica (`0e...`)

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

### 5.2 Passaggio di Array al posto di Stringhe (`param[]=...`)

In PHP, aggiungere `[]` al nome di un parametro HTTP (sia in query string `?password[]=x` sia in un body POST `password[]=x`) fa sì che PHP popoli `$_GET['password']` o `$_POST['password']` come **array** invece che come stringa!

In **PHP 7.x e precedenti**, molte funzioni che si aspettano una stringa, ricevendo un array, emettono un Warning e restituiscono **`NULL`**:
- `strcmp(array, string)` → `NULL` → e con confronto lasco `NULL == 0` è **`true`**!
- `strlen(array)` → `NULL` → `NULL == 0` è **`true`**!
- `md5(array)` / `sha1(array)` → `NULL` → `md5($a) == md5($b)` diventa `NULL == NULL` (**`true`**)!

*(Nota: in **PHP 8+**, passare un array a `strcmp`/`strlen`/`md5` lancia un `TypeError` fatale invece di restituire `NULL`; nelle challenge CTF spesso gira ancora PHP 7 o viene gestito esplicitamente.)*

**Codice sicuro**: verificare sempre `is_string($input)` prima di elaborarlo e usare `===`.

---

### 5.3 Casting implicito, `intval()` ed `extract()`

- **`intval()` / cast `(int)`**: legge le cifre iniziali e scarta tutto ciò che segue non appena incontra un carattere non numerico (`intval("1abc")` restituisce `1`). Se il controllo usa `intval($x) == 1` ma poi usa `$x` come stringa, i due valori divergono!
- **`extract($_GET)` / `extract($_POST)`**: crea automaticamente una variabile locale PHP per ogni chiave dell'array HTTP. Se usato senza flag di protezione (`EXTR_SKIP`), un parametro `?admin=1` può creare o sovrascrivere variabili interne dello script (come `$admin` o `$is_authenticated`).
  - **Regola d'oro**: non usare mai `extract()` su input provenienti dall'utente.

---

## 6. Vulnerabilità lato client: XSS e CSRF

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

## 7. Autenticazione, Sessioni, JWT e Controllo d'Accesso (IDOR)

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

## 8. File Upload: errori comuni di validazione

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

## 9. Checklist rapida di analisi del codice sorgente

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
