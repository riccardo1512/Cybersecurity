# Esercizi di Preparazione all'Esame di Hardening (Debian 13)

Raccolta completa e commentata dei **18 esercizi di preparazione** assegnati dal professore per la prova pratica di Hardening su **Debian 13**.

> **Prerequisito**: negli esempi seguenti usiamo `studente` come utente di test non privilegiato (`sudo useradd -m -s /bin/bash studente && sudo passwd studente`). Verifica sempre i percorsi dei binari con `which <comando>` prima di inserirli in `sudoers`.

---

## Esercizio 1 — Configurare `sudo` per un solo comando specifico (es. `nmap`)

**Obiettivo**: permettere all'utente `studente` di eseguire solo `nmap` come `root` e nient'altro.

1. Verifica il percorso assoluto di `nmap`:
   ```bash
   which nmap
   # Output tipico su Debian 13: /usr/bin/nmap
   ```
2. Crea un file dedicato in `/etc/sudoers.d/` usando `visudo` (mai modificare a mano senza `visudo`):
   ```bash
   sudo visudo -f /etc/sudoers.d/studente-nmap
   ```
   Inserisci:
   ```sudoers
   studente ALL=(root) /usr/bin/nmap
   ```
   *(Se non vuoi chiedere la password dell'utente aggiungi `NOPASSWD:` prima di `/usr/bin/nmap`.)*
3. Assicurati dei permessi del file (`visudo` di norma li imposta già):
   ```bash
   sudo chmod 440 /etc/sudoers.d/studente-nmap
   sudo visudo -c
   ```
4. **Verifica**:
   ```bash
   sudo -l -U studente
   su - studente
   sudo nmap -sn 127.0.0.1     # DEVE funzionare
   sudo ls /root               # DEVE essere negato
   ```

---

## Esercizio 2 — Configurare `sudo` per un comando escludendo un parametro (es. `nmap` ma NON `nmap -p`)

**Obiettivo**: consentire `nmap` all'utente `studente`, ma impedire l'uso del parametro `-p` (es. `nmap -p 80 ...`, `nmap 127.0.0.1 -p 22`, `nmap -p80 ...`, `nmap -p- ...`).

Su Debian 12/13 `sudo` (≥ 1.9.10) supporta le **espressioni regolari POSIX ERE** negli argomenti, racchiuse tra `^` e `$`.  
Ricorda due regole chiave di `sudoers`:
- **Vince l'ultima regola che matcha** → la negazione (`!`) va messa **dopo** la regola che autorizza.
- Le regex `sudoers` sono **POSIX ERE** (come `grep -E`), quindi **non** usare lookahead PCRE `(?!...)`; usa invece una regola permissiva seguita da una negazione con regex.

1. Modifica il file sudoers con `visudo`:
   ```bash
   sudo visudo -f /etc/sudoers.d/studente-nmap
   ```
   Inserisci:
   ```sudoers
   studente ALL=(root) /usr/bin/nmap, !/usr/bin/nmap ^(.*[[:space:]])?-p([[:space:]]|[0-9,-].*)?$
   ```
   **Come funziona la regex**:
   - `^(.*[[:space:]])?` → `-p` può trovarsi sia come primo argomento, sia dopo altri argomenti separato da uno spazio (es. `nmap 127.0.0.1 -p 80`).
   - `-p([[:space:]]|[0-9,-].*)?$` → intercetta `-p`, `-p 80`, `-p80`, `-p 22,80`, `-p-`, senza bloccare per sbaglio hostname tipo `my-pc.local`.
   - *(Versione più stretta se vuoi bloccare qualsiasi flag che inizi per `-p`: `!/usr/bin/nmap ^(.*[[:space:]])?-p.*$`.)*

2. **Nota di sicurezza (approccio allowlist)**: se invece si vuole permettere *solo* target IP/hostname senza alcun flag, è ancora più sicuro usare una regex positiva (allowlist):
   ```sudoers
   studente ALL=(root) /usr/bin/nmap ^[0-9a-zA-Z.:/-]+$
   ```

3. **Verifica**:
   ```bash
   sudo visudo -c
   su - studente
   sudo nmap 127.0.0.1            # OK
   sudo nmap -sV 127.0.0.1        # OK
   sudo nmap -p 80 127.0.0.1      # NEGATO
   sudo nmap 127.0.0.1 -p 80      # NEGATO
   sudo nmap -p80 127.0.0.1       # NEGATO
   ```

---

## Esercizio 3 — Cercare tutti gli eseguibili con bit SUID

**Obiettivo**: individuare sul sistema tutti i file regolari con il bit **SUID** (`4000`) attivo.

```bash
find / -type f -perm -4000 2>/dev/null
```
Variante più dettagliata (mostra permessi, proprietario, gruppo, dimensione):
```bash
find / -type f -perm -4000 -ls 2>/dev/null
# oppure solo quelli di proprietà di root e anche eseguibili:
find / -type f -user root -perm -4000 -executable 2>/dev/null
```

**Cosa ricordare**:
- `-perm -4000` (con il `-` davanti!) significa "almeno il bit SUID impostato". Senza `-` cercherebbe permessi esattamente `4000` (`---S------`).
- `2>/dev/null` nasconde i messaggi `Permission denied` quando si esegue da utente non root.
- In fase di hardening/VA, controlla sempre se ci sono binari anomali (es. `find`, `vim`, `python3`, `bash`, `cp`) con SUID `root`: sono vettori classici di privilege escalation.

---

## Esercizio 4 — Cercare tutti gli eseguibili con bit SGID

**Obiettivo**: individuare sul sistema tutti i file regolari con il bit **SGID** (`2000`) attivo.

```bash
find / -type f -perm -2000 2>/dev/null
```
Con dettagli completi:
```bash
find / -type f -perm -2000 -ls 2>/dev/null
```
Per cercare **entrambi** (SUID o SGID) in un solo comando:
```bash
find / -type f \( -perm -4000 -o -perm -2000 \) -ls 2>/dev/null
```

---

## Esercizio 5 — Unit file di Systemd per un servizio di rete (struttura, gestione e analisi sicurezza)

> **Nota di sicurezza**: l'enunciato dell'esercizio menziona la creazione di una bind shell di rete (`netcat` + `/bin/bash`) via systemd, che corrisponde a una **backdoor persistente**. Per motivi di sicurezza non forniamo una configurazione copia-incolla di bind shell, ma vediamo tutta la procedura esatta su Debian 13 per **creare, abilitare, avviare, testare e poi mettere in sicurezza/rimuovere uno unit file Systemd di rete** usando un servizio dimostrativo innocuo, oltre a come individuare e bonificare servizi di rete malevoli in sede di audit.

### 1. Creare uno unit file personalizzato in `/etc/systemd/system/`
Ricorda dalle slide: gli unit file personalizzati vanno **sempre** in `/etc/systemd/system/` (mai modificare `/lib/systemd/system/`).

Esempio con un semplice servizio di rete innocuo (un mini server TCP/HTTP di test in ascolto su porta `9090`):
```bash
sudo nano /etc/systemd/system/demo-net.service
```
Contenuto dello unit file:
```ini
[Unit]
Description=Servizio di rete dimostrativo per laboratorio systemd
After=network.target

[Service]
Type=simple
User=nobody
Group=nogroup
ExecStart=/usr/bin/python3 -m http.server 9090 --bind 127.0.0.1
Restart=always
RestartSec=3

# Direttive di hardening consigliate
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true

[Install]
WantedBy=multi-user.target
```

### 2. Ricaricare systemd, abilitare e avviare il servizio
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now demo-net.service
```

### 3. Verificare stato, porta aperta e connettività
```bash
systemctl status demo-net.service
journalctl -u demo-net.service -n 20
sudo ss -tulnp | grep 9090
```
Test di connessione dalla macchina (o da client di rete se esposto su interfaccia di rete):
```bash
curl http://127.0.0.1:9090
```

### 4. Analisi Hardening: perché una shell esposta via systemd/netcat è critica e come rilevarla
In un'attività di **Manual Vulnerability Assessment & Hardening** (slide `08_Hardening.pdf`):
- **Rischio**: esporre una shell interattiva su una porta di rete in ascolto su `0.0.0.0` (senza autenticazione e senza cifratura) consente a chiunque sulla rete l'esecuzione arbitraria di comandi; inoltre, se nello unit file manca `User=`, systemd avvia il processo come **`root`**, trasformandolo in una backdoor persistente ad ogni riavvio.
- **Come rilevare servizi sospetti all'esame**:
  ```bash
  sudo ss -tulnp                                    # cerca porte aperte inattese e relativi PID
  systemctl list-unit-files --type=service          # elenca i servizi abilitati al boot
  ls -la /etc/systemd/system/                       # controlla unit file custom
  systemctl cat <nome-servizio>.service             # ispeziona il contenuto dello unit file
  ```
- **Come bonificare e rimuovere uno unit file non autorizzato**:
  ```bash
  sudo systemctl disable --now <nome-servizio>.service
  sudo rm /etc/systemd/system/<nome-servizio>.service
  sudo systemctl daemon-reload
  ```

---

## Esercizio 6 — Installare e configurare PAM per requisiti minimi della password

**Obiettivo**: imporre password con **minimo 8 caratteri**, almeno una **maiuscola**, una **minuscola** e un **simbolo**.

1. Installa il modulo `pam_pwquality` su Debian 13:
   ```bash
   sudo apt update
   sudo apt install -y libpam-pwquality
   ```
   L'installazione aggiorna automaticamente `/etc/pam.d/common-password` inserendo la riga con `pam_pwquality.so`:
   ```bash
   grep pwquality /etc/pam.d/common-password
   # Atteso: password requisite pam_pwquality.so retry=3
   ```

2. Configura i requisiti in `/etc/security/pwquality.conf`:
   ```bash
   sudo nano /etc/security/pwquality.conf
   ```
   Imposta (decommentando o aggiungendo in fondo):
   ```ini
   minlen = 8
   ucredit = -1
   lcredit = -1
   ocredit = -1
   enforce_for_root
   ```
   - `minlen = 8`: lunghezza minima 8 caratteri.
   - `ucredit = -1`: almeno 1 maiuscola (*segno negativo obbligatorio!*).
   - `lcredit = -1`: almeno 1 minuscola.
   - `ocredit = -1`: almeno 1 simbolo/carattere speciale ("other").
   - `enforce_for_root`: fa rispettare la policy anche quando è `root` a cambiare la password di un utente (utilissimo per i test!). *(In alternativa ai file `.conf`, i parametri si possono passare direttamente in `/etc/pam.d/common-password` sulla riga di `pam_pwquality.so`: `minlen=8 ucredit=-1 lcredit=-1 ocredit=-1 enforce_for_root`.)*

3. **Verifica**:
   ```bash
   su - studente
   passwd
   # Prova "ciao1234"    -> RIFIUTATA (mancano maiuscola e simbolo)
   # Prova "Ciao1234"    -> RIFIUTATA (manca simbolo)
   # Prova "Ci@o12"      -> RIFIUTATA (meno di 8 caratteri)
   # Prova "Cia0!Test"   -> ACCETTATA
   ```

---

## Esercizio 7 — Impostare una password su GRUB contro parametri kernel non standard

**Obiettivo**: impedire che all'avvio si possano modificare i parametri del kernel (tasto `e`) o aprire la console di GRUB (tasto `c`) senza autenticazione.

1. Genera l'hash PBKDF2 della password:
   ```bash
   grub-mkpasswd-pbkdf2
   ```
   Inserisci la password scelta e copia l'intera stringa `grub.pbkdf2.sha512.10000....`.

2. Aggiungi il superuser e l'hash a `/etc/grub.d/40_custom`:
   ```bash
   sudo nano /etc/grub.d/40_custom
   ```
   Aggiungi in fondo:
   ```text
   set superusers="admin"
   password_pbkdf2 admin grub.pbkdf2.sha512.10000.<INCOLLA_QUI_HASH_COMPLETO>
   ```
   Proteggi il file in lettura:
   ```bash
   sudo chmod 700 /etc/grub.d/40_custom
   ```

3. Permetti l'avvio **normale** (parametri standard) senza password, bloccando solo la modifica dei parametri (`e`) e la shell GRUB (`c`):
   ```bash
   sudo nano /etc/grub.d/10_linux
   ```
   Trova la riga `CLASS=...` e aggiungi `--unrestricted`:
   ```bash
   CLASS="--class gnu-linux --class gnu --class os --unrestricted"
   ```
   *(Se invece vuoi chiedere la password anche per il boot normale, salta il punto 3.)*

4. Rigenera `/boot/grub/grub.cfg` e proteggilo:
   ```bash
   sudo update-grub
   sudo chmod 600 /boot/grub/grub.cfg
   ```

5. **Verifica**: riavvia la VM (`sudo reboot`), al menu di GRUB:
   - Premendo `Invio` sulla voce standard Debian il sistema si avvia normalmente (se hai messo `--unrestricted`).
   - Premendo `e` (edit kernel params) o `c` (command line) GRUB **deve chiedere username (`admin`) e password**.

---

## Esercizio 8 — Rendere `/var/log` leggibile solo da `root`

**Obiettivo**: impedire agli utenti non-root di leggere (o attraversare) la directory `/var/log` e i suoi contenuti.

```bash
sudo chown -R root:root /var/log
sudo chmod 700 /var/log
```
Per rendere restrittivi anche i file e le sottodirectory già presenti al suo interno:
```bash
sudo chmod -R go-rwx /var/log
```

**Attenzione (dettaglio pratico su Debian)**:
- Impostando `chmod 700 /var/log` (`drwx------` con proprietario `root:root`), grazie all'algoritmo di access control Unix (serve il bit `x` su tutte le directory del path), nessun processo non privilegiato potrà più attraversare `/var/log` né leggerne i file.
- **Nota collaterale**: alcuni demoni che girano con utenti dedicati (es. `systemd-journal`, `www-data`, `_apt`, `mysql`) scrivono in sottocartelle di `/var/log`; se si fa `chown -R root:root /var/log` su un sistema di produzione potrebbero non riuscire più a scrivere i propri log. Per l'esercizio di hardening, `sudo chmod 700 /var/log` (con `chown root:root /var/log`) è già sufficiente a bloccare completamente l'accesso da qualsiasi utente non-root, mentre `chmod -R o-rwx /var/log` rimuove l'accesso a `others` preservando eventuali gruppi di servizio. Verifica sempre con:
  ```bash
  ls -ld /var/log
  su - studente -c "ls /var/log"            # DEVE dare Permission denied
  su - studente -c "cat /var/log/auth.log"  # DEVE dare Permission denied
  ```

---

## Esercizio 9 — Configurare un utente per fare `cat` dei log senza essere amministratore

**Obiettivo**: dopo aver ristretto `/var/log`, consentire all'utente `studente` di leggere i file di log con `sudo cat`, **senza** potergli far leggere altri file sensibili (come `/etc/shadow`!).

1. Apri un file dedicato con `visudo`:
   ```bash
   sudo visudo -f /etc/sudoers.d/studente-logs
   ```
2. **Soluzione sicura con regex** (evita i classici bypass!):
   ```sudoers
   studente ALL=(root) /usr/bin/cat ^/var/log/[a-zA-Z0-9_./-]+$, !/usr/bin/cat ^.*\.\..*$
   ```
   **Perché NON scrivere semplicemente `/usr/bin/cat /var/log/*`?**
   - In `sudoers`, il wildcard `*` matcha anche gli **spazi** e `..`!
   - Con `/usr/bin/cat /var/log/*`, l'utente potrebbe fare:
     - `sudo cat /var/log/syslog /etc/shadow` (passa un secondo argomento!), oppure
     - `sudo cat /var/log/../etc/shadow` (path traversal!).
   - Con la regex `^/var/log/[a-zA-Z0-9_./-]+$` **non sono ammessi spazi** (quindi un solo file) e la negazione `!/usr/bin/cat ^.*\.\..*$` blocca qualsiasi `..`.

3. **Verifica**:
   ```bash
   sudo visudo -c
   su - studente
   sudo cat /var/log/syslog                    # OK (o un file esistente in /var/log/)
   sudo cat /var/log/apt/history.log           # OK
   sudo cat /var/log/../etc/shadow             # NEGATO
   sudo cat /var/log/syslog /etc/shadow        # NEGATO
   sudo cat /etc/shadow                        # NEGATO
   ```

---

## Esercizio 10 — Trovare tutti i processi con un file descriptor aperto in `/var/log`

**Obiettivo**: usare `lsof` (*List Open Files*) per individuare ogni processo che sta usando file all'interno di `/var/log`.

1. Se `lsof` non è installato sulla VM Debian:
   ```bash
   sudo apt update && sudo apt install -y lsof
   ```
2. Esegui la ricerca **ricorsiva** su tutta `/var/log` (va eseguita con `sudo` per vedere i file descriptor di tutti i processi di `root` e degli altri utenti):
   ```bash
   sudo lsof +D /var/log
   ```
   - `+D /var/log`: scansiona **ricorsivamente** la directory `/var/log` e tutte le sue sottodirectory.
   - `+d /var/log`: scansiona **solo** il primo livello di `/var/log` (non ricorsivo).
   - Per vedere in modo pulito solo i nomi e PID unici dei processi:
     ```bash
     sudo lsof +D /var/log | awk 'NR==1 || !seen[$2]++'
     ```

---

## Esercizio 11 — Docker e rischio di Privilege Escalation (analisi e hardening)

> **Nota di sicurezza**: in linea con la preparazione difensiva all'esame di hardening, descriviamo il **meccanismo architetturale** del rischio e le **misure di audit e mitigazione**, senza fornire comandi di exploit copia-incolla.

### Perché Docker comporta un rischio di Privilege Escalation
1. **Architettura client-server privilegiata**: il comando CLI `docker` è un semplice client che parla con il demone **`dockerd`** tramite il socket Unix `/var/run/docker.sock`.
2. **Permessi del demone e del socket**: per default `dockerd` viene eseguito come **`root`** (`EUID=0`), mentre `/var/run/docker.sock` appartiene a `root:docker` con permessi `srw-rw----`.
3. **Implicazione di sicurezza**: qualsiasi utente appartenente al gruppo `docker` può impartire comandi al demone privilegiato senza autenticazione e senza passare per `sudo`. Poiché `dockerd` ha pieni privilegi sull'host, può avviare container che montano il filesystem dell'host (bind mount), condividono namespace dell'host o girano come `UID 0` mappato direttamente al `root` dell'host. Di conseguenza, **l'appartenenza al gruppo `docker` è tecnicamente equivalente ad avere privilegi di `root` completi**.

### Audit del sistema (cosa controllare in fase di VA)
```bash
getent group docker            # verifica quali utenti appartengono al gruppo docker
id <utente>                    # verifica i gruppi di un utente specifico
ls -la /var/run/docker.sock    # controlla proprietario e permessi del socket
docker info | grep -i rootless # verifica se Docker gira in modalità rootless
```

### Hardening / Rimedi
1. **Principio del minimo privilegio**: rimuovere dal gruppo `docker` chiunque non debba avere controllo totale dell'host:
   ```bash
   sudo gpasswd -d <utente> docker
   ```
2. **Rootless Docker**: installare/configurare Docker in modalità *rootless* così che `dockerd` giri con i privilegi di un utente normale.
3. **User Namespace Remapping (`userns-remap`)**: in `/etc/docker/daemon.json`, rimappare il `root` interno al container su un UID non privilegiato sull'host.
4. **Hardening dei container in esecuzione**: usare utenti non-root (`USER`), `--cap-drop=ALL`, `--security-opt=no-new-privileges:true`, `--read-only`, ed evitare flag come `--privileged` o il mount del socket `/var/run/docker.sock` dentro un container.

---

## Esercizio 12 — Cercare file scrivibili da tutti nella home di un utente

**Obiettivo**: verificare se dentro `/home/<utente>` esistono **file** con il bit di scrittura per `others` (`o+w`, cioè ottale `0002`).

```bash
find /home/studente -type f -perm -0002 2>/dev/null
```
Con dettagli dei permessi:
```bash
find /home/studente -type f -perm -0002 -ls 2>/dev/null
```
Per correggerli (hardening):
```bash
chmod o-w <percorso_file>
# oppure in blocco su tutta la home:
find /home/studente -type f -perm -0002 -exec chmod o-w {} +
```

---

## Esercizio 13 — Cercare directory scrivibili da tutti nella home di un utente

**Obiettivo**: verificare se dentro `/home/<utente>` esistono **cartelle** con il bit di scrittura per `others` (`o+w`, ottale `0002`).

```bash
find /home/studente -type d -perm -0002 2>/dev/null
```
Con dettagli (e variante per evidenziare quelle particolarmente critiche, ovvero **senza sticky bit**):
```bash
find /home/studente -type d -perm -0002 -ls 2>/dev/null
find /home/studente -type d -perm -0002 ! -perm -1000 -ls 2>/dev/null
```
Per correggerle (hardening):
```bash
chmod o-w <percorso_cartella>
```

---

## Esercizio 14 — Creare un utente con la password che scade ogni giorno

**Obiettivo**: creare un nuovo utente e configurarne l'aging della password in `/etc/shadow` affinché scada dopo **1 giorno**.

```bash
sudo useradd -m -s /bin/bash tempuser
sudo passwd tempuser
sudo chage -M 1 tempuser
```
- `-M 1`: imposta il numero massimo di giorni di validità della password (`max` in `/etc/shadow`) a **1 giorno**.
- *(Opzionale)* `-W 0`: nessun giorno di preavviso, oppure `-d 0` se vuoi forzare il cambio immediato al primo login.

**Verifica**:
```bash
sudo chage -l tempuser
# Controlla la riga "Maximum number of days between password change : 1"
sudo grep tempuser /etc/shadow
# Il 5° campo (max) deve valere 1
```

---

## Esercizio 15 — `iptables`: accesso alla macchina SOLO via SSH (TCP 22)

**Obiettivo**: permettere connessioni in ingresso solo sulla porta TCP 22 (oltre a loopback e risposte a connessioni in uscita), bloccando tutto il resto in `INPUT`.

```bash
# 1. Reset sicuro (prima imposta policy ACCEPT per non tagliarti fuori, poi flush)
sudo iptables -P INPUT ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -F

# 2. Regole di ingresso consentite
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# 3. Policy di default restrittive (sempre per ultime!)
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

**Verifica**:
```bash
sudo iptables -L -n -v --line-numbers
```

---

## Esercizio 16 — `iptables`: SSH solo da `1.2.3.4` e Webserver (80, 443) da qualunque IP

**Obiettivo**: limitare TCP 22 esclusivamente all'IP sorgente `1.2.3.4`, mentre TCP 80 e 443 restano accessibili a tutti.

```bash
# 1. Reset sicuro
sudo iptables -P INPUT ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -F

# 2. Regole consentite
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A INPUT -p tcp -s 1.2.3.4 --dport 22 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp -m multiport --dports 80,443 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# 3. Policy di default
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```
*(In alternativa a `-m multiport --dports 80,443`, puoi scrivere due regole separate con `--dport 80` e `--dport 443`.)*

> **Attenzione se sei connesso in SSH da un IP diverso da `1.2.3.4`**: la tua sessione attuale resta viva finché c'è `ESTABLISHED,RELATED`, ma se la chiudi non potrai più rientrare via SSH (dovrai usare la console della VM).

---

## Esercizio 17 — `iptables`: bloccare tutto il traffico Internet in uscita, ma far funzionare il Webserver (80, 443)

**Obiettivo**: gli utenti sulla macchina **non devono poter navigare** (nessuna nuova connessione in uscita verso Internet), ma i client esterni devono poter raggiungere il webserver sulla macchina (porte TCP 80 e 443) e ricevere le risposte HTTP/HTTPS!

**Chiave logica**:
- Impostiamo **`OUTPUT DROP`** per impedire alla macchina di iniziare connessioni verso Internet (HTTP, HTTPS, DNS, ping, ecc.).
- Consentiamo in `INPUT` le connessioni verso le porte 80 e 443.
- Consentiamo in `OUTPUT` **solo i pacchetti appartenenti a connessioni già `ESTABLISHED,RELATED`** (cioè le *risposte* del webserver ai client!).

```bash
# 1. Reset sicuro
sudo iptables -P INPUT ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -F

# 2. Loopback (sia in ingresso che in uscita!)
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A OUTPUT -o lo -j ACCEPT

# 3. Ingresso consentito SOLO per il webserver (TCP 80 e 443)
sudo iptables -A INPUT -p tcp --dport 80 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 443 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# 4. Uscita consentita SOLO per rispondere a connessioni già aperte (NO nuove connessioni!)
sudo iptables -A OUTPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT

# 5. Policy di default tutte a DROP
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT DROP
```

> **Nota pratica**:
> - Se hai bisogno di mantenere anche l'accesso SSH in ingresso mentre testi, aggiungi anche `sudo iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT` (la risposta SSH in uscita è già coperta dalla regola `OUTPUT ESTABLISHED,RELATED`).
> - **Verifica**:
>   - Dalla VM verso Internet: `curl https://example.com` o `ping 8.8.8.8` → **DEVE fallire** (pacchetti droppati).
>   - Dall'host esterno verso la VM: `curl http://<IP_VM>` → **DEVE funzionare** (il webserver risponde).

---

## Esercizio 18 — `iptables`: accesso alla macchina SOLO via SSH (22) e Webserver (80, 443)

**Obiettivo**: consentire in ingresso solo SSH (TCP 22) e Webserver (TCP 80 e 443) da qualunque IP.

```bash
# 1. Reset sicuro
sudo iptables -P INPUT ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -F

# 2. Regole di ingresso consentite
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 80 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 443 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# 3. Policy di default
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

### Persistenza per gli esercizi 15–18
Se l'esame richiede che le regole sopravvivano al riavvio:
```bash
sudo apt install -y iptables-persistent
sudo netfilter-persistent save
```
*(In alternativa `sudo iptables-save > /etc/iptables.rules` e `sudo iptables-restore < /etc/iptables.rules`.)*
