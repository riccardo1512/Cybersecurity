# Fondamenti di Linux Security, Hardening e Firewalling (Debian 12/13)

Guida teorico-pratica unificata per la prova di **Hardening** del corso di **Cybersecurity** (UniRoma3 – Prof. Pizzonia), integrata con tutti i concetti operativi e i comandi estratti dalle slide del corso (`00_Prerequisiti`, `06_Linux-Security-Base`, `08_Hardening`, `035_bufferOverflow`, `060_models`, `070_systemSecurity`, `071_Network-Firewalling-Netfilter`, `072_systemSecurityUnix`, `080_networkSecurity`, `085_networkSecurity_proxy_nids`, `095_PKI_TLS`).

> **File nella cartella**
> - **Teoria e pratica completa** *(questo file)*: [01_Fondamenti_Linux_Security_e_Hardening.md](./01_Fondamenti_Linux_Security_e_Hardening.md)
> - **VirtualBox, SSH e Workflow d'esame**: [02_VirtualBox_SSH_e_Workflow_Esame.md](./02_VirtualBox_SSH_e_Workflow_Esame.md)
> - **Esercizi di preparazione svolti**: [03_Esercizi_di_Preparazione_Svolti.md](./03_Esercizi_di_Preparazione_Svolti.md)

---

## Indice

1. [Checklist di Manual Vulnerability Assessment e Hardening](#1-checklist-di-manual-vulnerability-assessment-e-hardening)
2. [Comandi Base di Terminale e Directory Chiave](#2-comandi-base-di-terminale-e-directory-chiave)
    - [Ricerca di file, directory e testi (`ls`, `find`, `grep`, `which`)](#ricerca-di-file-directory-e-testi-ls-find-grep-which)
    - [Python, pacchetti e venv in laboratorio (Debian)](#python-pacchetti-e-venv-in-laboratorio-debian)
3. [Servizi e systemd](#3-servizi-e-systemd)
4. [Access Control Unix, Permessi, SUID, SGID e Sticky Bit](#4-access-control-unix-permessi-suid-sgid-e-sticky-bit)
5. [Utenti, Gruppi, Password e PAM](#5-utenti-gruppi-password-e-pam)
6. [Privilegi Amministrativi: sudo e /etc/sudoers](#6-privilegi-amministrativi-sudo-e-etcsudoers)
7. [Protezione del Bootloader: GRUB](#7-protezione-del-bootloader-grub)
8. [Logging, Processi, File Descriptor e Porte Aperte](#8-logging-processi-file-descriptor-e-porte-aperte)
9. [Hardening di SSH e Parametri Kernel](#9-hardening-di-ssh-e-parametri-kernel)
10. [Sicurezza Docker e Gruppo docker](#10-sicurezza-docker-e-gruppo-docker)
11. [Firewalling su Linux: Netfilter e iptables](#11-firewalling-su-linux-netfilter-e-iptables)
    - [11.1 Architettura di Linux Netfilter](#111-architettura-di-linux-netfilter)
    - [11.2 Firewall Stateful e Connection Tracking](#112-firewall-stateful-e-connection-tracking)
    - [11.3 Riferimento Rapido ai Comandi iptables](#113-riferimento-rapido-ai-comandi-iptables)
    - [11.4 Regole pratiche, ordine delle regole e blocco SSH](#114-regole-pratiche-ordine-delle-regole-e-blocco-ssh)
    - [11.5 Pattern Classici dalle Slide (Host, DMZ, Transparent Proxy — pronti come script Bash)](#115-pattern-classici-dalle-slide-host-dmz-transparent-proxy--pronti-come-script-bash)
        - [A. Configurazione base di un host (slide `071`)](#a-configurazione-base-di-un-host-slide-071)
        - [B. Firewall con DMZ (slide `071` e `080`)](#b-firewall-con-dmz-slide-071-e-080)
        - [C. Transparent Web Proxy con Netfilter (slide `085`)](#c-transparent-web-proxy-con-netfilter-esercizio-citato-in-slide-085)
    - [11.6 Script Bash pronti per i moduli estesi (`-m mac`, `limit`, `iprange`, `multiport`, `conntrack`, `ICMP`/`REJECT`)](#116-script-bash-pronti-per-i-moduli-estesi--m-mac-limit-iprange-multiport-conntrack-icmpreject)
        - [1) Modulo `-m mac` — Filtrare per MAC address](#1-modulo--m-mac--filtrare-per-indirizzo-mac-livello-2)
        - [2) Modulo `-m iprange` — Filtrare per intervallo di IP](#2-modulo--m-iprange--filtrare-per-intervallo-di-ip-esempio-delle-slide-192168113-192168219)
        - [3) Modulo `-m limit` — Rate Limiting (anti-DoS, anti-ping-flood, anti-bruteforce, anti-SYN-flood)](#3-modulo--m-limit--rate-limiting-anti-dos-anti-ping-flood-anti-bruteforce--anti-scan)
        - [4) Modulo `-m multiport` — Più porte in un'unica regola](#4-modulo--m-multiport--più-porte-in-ununica-regola)
        - [5) Stato `INVALID`, `ICMP` (ping) e target `REJECT` vs `DROP`](#5-stato-invalid-icmp-ping-e-target-reject-vs-drop)
        - [6) Modulo `-m conntrack` — Variante moderna di `-m state`](#6-modulo--m-conntrack--variante-moderna-di--m-state-citato-in-slide-071)
    - [11.7 Salvataggio e Persistenza delle Regole su Debian 13](#117-salvataggio-e-persistenza-delle-regole-su-debian-13)
12. [Script Bash automatizzati per l'esame: come funzionano e come si eseguono](#12-script-bash-automatizzati-per-lesame-come-funzionano-e-come-si-eseguono)
13. [Client HTTP da terminale senza `requests`: `curl`, `wget` e Python `urllib`](#13-client-http-da-terminale-senza-requests-curl-wget-e-python-urllib)
    - [13.1 Tabella rapida: Python `requests` ↔ `curl` ↔ `wget`](#131-tabella-rapida-python-requests--curl--wget)
    - [13.2 Comandi `curl` pronti all'uso](#132-comandi-curl-pronti-alluso)
    - [13.3 Comandi `wget` essenziali](#133-comandi-wget-essenziali)
    - [13.4 Piano B in Python senza librerie esterne: `urllib.request`](#134-piano-b-in-python-senza-librerie-esterne-urllibrequest)

---

## 1. Checklist di Manual Vulnerability Assessment e Hardening

Dalle slide (`08_Hardening.pdf`), l'approccio operativo su una macchina Linux da mettere in sicurezza segue due fasi: **Vulnerability Assessment (VA) manuale** per individuare i rischi e **Hardening** per ridurre la superficie d'attacco.

### Cosa controllare durante il Manual VA
1. **Processi e servizi attivi**: eliminare/disabilitare tutto ciò che non è strettamente necessario (`systemctl list-units --type=service --state=running`, `ps aux`).
2. **Permessi di filesystem e processi**: file/directory world-writable, eseguibili SUID/SGID anomali, ownership di `/etc`, `/var/log`, `/home/*`.
3. **Utenti e privilegi**: account inutili o con UID 0, appartenenza a gruppi sensibili (`sudo`, `docker`, `adm`), regole in `/etc/sudoers` e `/etc/sudoers.d/`, policy password (PAM e `chage`).
4. **Rete e porte aperte**: servizi in ascolto su `0.0.0.0` invece di `127.0.0.1` (`ss -tulnp` / `netstat -tulnp`), regole firewall (`iptables -L -n -v`).
5. **Log e auditing**: integrità e permessi di `/var/log`, controllo di `journalctl`, configurazione `logrotate`.
6. **Aggiornamenti e patch**: `apt update && apt upgrade`; se una patch non esiste ancora, considerare spegnimento del servizio, riduzione dei privilegi o wrapping (es. `sudo`).

### Principi e strumenti citati nelle slide
- **Principi**: *Least Privilege*, *Minimum Exposure*, *Secure Fail-Safe Defaults*, *Complete Mediation*, *Compartmentalization*, *Traceability*, *Defense in Depth*.
- **Strumenti di hardening / auditing**:
  - `lynis`: tool automatico di auditing e suggerimenti di hardening su Linux (`sudo lynis audit system`).
  - `logwatch`: reporting periodico automatico sui log.
  - `Wazuh`: piattaforma SIEM / HIDS per correlazione eventi e integrità di sistema.

---

## 2. Comandi Base di Terminale e Directory Chiave

Richiamati in `00_Prerequisiti.pdf` per lavorare agevolmente in laboratorio su Debian:

| Ambito | Comandi / Percorsi |
|---|---|
| Navigazione e file | `ls -la`, `cd`, `pwd`, `mkdir`, `cp`, `mv`, `rm`, `which`, `find`, `ln` |
| Lettura / Editing | `cat`, `head`, `tail -f`, `less`, `grep`, `nano`, `man <comando>` |
| Processi e ambiente | `ps aux`, `htop`, `env`, `$PATH`, `$IFS`, `~`, `!!` (ripete ultimo comando, es. `sudo !!`) |
| Redirect e concatenazione | `>` (sovrascrive), `>>` (append), `2>/dev/null` (scarta errori), `\|` (pipe), `&&` (se successo), `;` (sequenza), `&` (background) |
| Directory critiche | `/etc` (configurazioni), `/var/log` (file di log), `/proc` (stato kernel e processi), `/dev` (device), `/home` (home utenti) |

### Ricerca di file, directory e testi (`ls`, `find`, `grep`, `which`)

#### `ls` — Elencare file, cartelle e permessi

```bash
ls -l                    # lista dettagliata (tipo, permessi, owner, group, dimensione, data)
ls -la                   # include anche i file nascosti (che iniziano con ".")
ls -lh                   # dimensioni leggibili (K, M, G)
ls -ld /var/log          # mostra i permessi della CARTELLA stessa (senza elencarne il contenuto!)
ls -laR /home/mario      # elenco ricorsivo (-R) di tutte le sottocartelle
ls -ltr                  # ordina per data di modifica (i più recenti in fondo)
```

*(Prima lettera dell'output di `ls -l` = tipo di oggetto: `-` file normale, `d` directory, `l` link simbolico, `s` socket Unix, `p` pipe, `b`/`c` device.)*

#### `find` — Ricerca ricorsiva di file e cartelle

Sintassi generale: `find <cartella_partenza> [filtri...] [azione]`  
Di default `find` è **sempre ricorsivo** (scende in tutte le sottocartelle). Aggiungi `2>/dev/null` in fondo quando cerchi da `/` per nascondere i `Permission denied`.

```bash
# Per tipo (-type): f = file normale, d = directory, l = symlink
find /home/mario -type f                      # tutti i file dentro /home/mario
find /home/mario -type d                      # tutte le directory dentro /home/mario

# Per nome (-name case-sensitive, -iname case-insensitive)
find /etc -name "*.conf" 2>/dev/null          # tutti i file .conf in /etc
find /home -iname "*password*" 2>/dev/null    # cerca "password" ignorando maiuscole/minuscole

# Limitare la profondità della ricorsione
find /var/log -maxdepth 1 -type f             # SOLO primo livello (non scende nelle sottocartelle)
find /var/log -maxdepth 2 -type d             # massimo 2 livelli di profondità

# Per proprietario o gruppo
find / -user mario 2>/dev/null                # tutti i file di proprietà di mario
find / -group docker 2>/dev/null              # tutti i file del gruppo docker

# Per dimensione o data di modifica
find /var/log -type f -size +10M              # file più grandi di 10 MB (-10M = più piccoli)
find /etc -type f -mtime -1 2>/dev/null       # file modificati nelle ultime 24 ore

# Per permessi (-perm) — versione OTTALE:
#   -perm 600    -> permessi ESATTAMENTE uguali a 600
#   -perm -XXXX  -> ALMENO tutti i bit indicati (AND)
#   -perm /XXXX  -> ALMENO UNO dei bit indicati (OR)
find / -type f -perm -4000 2>/dev/null                            # SUID
find / -type f -perm -2000 2>/dev/null                            # SGID
find / -type f -perm /6000 2>/dev/null                            # SUID OPPURE SGID
find / -type f -perm -6000 2>/dev/null                            # SUID E SGID insieme
find /home/mario -type f -perm -0002 2>/dev/null                  # file scrivibili da tutti (o+w)
find /home/mario -type d -perm -0002 ! -perm -1000 2>/dev/null    # dir scrivibili da tutti SENZA sticky bit

# Per permessi (-perm) — versione SIMBOLICA (con lettere, molto più leggibile!):
#   -perm u=rw        -> ESATTAMENTE rw------- (equivale a 600; in find si parte da 0000)
#   -perm -<lettere>  -> ALMENO tutti i bit indicati (AND)
#   -perm /<lettere>  -> ALMENO UNO dei bit indicati (OR)
find / -type f -perm -u=s 2>/dev/null                             # SUID (equiv: -4000)
find / -type f -perm -g=s 2>/dev/null                             # SGID (equiv: -2000)
find / -type f -perm /u=s,g=s 2>/dev/null                         # SUID OPPURE SGID (equiv: /6000)
find / -type f -perm -u=s,g=s 2>/dev/null                         # SUID E SGID insieme (equiv: -6000)
find /home/mario -type f -perm -o=w 2>/dev/null                   # file scrivibili da tutti (equiv: -0002)
find /home/mario -type d -perm -o=w ! -perm -o=t 2>/dev/null      # dir scrivibili da tutti SENZA sticky bit (equiv: -0002 ! -1000)

# Operatori logici: -a (AND, implicito), -o (OR, raggruppa con \( ... \)), ! (NOT)
find / -type f \( -name "*.sh" -o -name "*.py" \) 2>/dev/null

# Azioni sui risultati (-ls, -exec, -delete)
find /home/mario -type f -perm -0002 -ls                          # stampa come ls -l
find /home/mario -type f -perm -0002 -exec chmod o-w {} \;        # esegue chmod o-w su ogni file trovato
find /tmp -name "*.tmp" -delete                                   # elimina (testa sempre PRIMA senza -delete!)
```

#### `grep` — Cercare testo dentro i file (anche ricorsivamente)

```bash
grep "root" /etc/passwd                  # righe che contengono "root"
grep -i "error" /var/log/boot.log        # -i = ignora maiuscole/minuscole
grep -n "PermitRootLogin" /etc/ssh/sshd_config   # -n = mostra numero di riga
grep -v "^#" /etc/ssh/sshd_config        # -v = inverte (nasconde le righe che iniziano con #)
grep -rn "password" /etc/pam.d/          # -r = ricorsivo su tutta la cartella, -n = numero riga
grep -E "PermitRootLogin|PasswordAuthentication" /etc/ssh/sshd_config   # -E = regex estese (OR con |)
```

#### `which` e `whereis` — Trovare il percorso di un comando

```bash
which nmap                               # percorso assoluto nel $PATH (es. /usr/bin/nmap — serve per sudoers!)
whereis nmap                             # mostra binario, sorgenti e pagine man
```

### Python, pacchetti e venv in laboratorio (Debian)
- **Non copiare una cartella `venv/` da un altro PC/distro** (es. da Arch a Debian tramite chiavetta): i `venv` contengono symlink e binari legati alla versione esatta di Python e `glibc` locale. Sulla chiavetta porta **solo gli script `.py`** (e gli appunti).
- **Pacchetti di sistema su Debian**: librerie base come `requests` e `bs4` sono spesso già preinstallate; in alternativa (se hai `sudo` e rete):

  ```bash
  sudo apt install python3-requests python3-bs4
  ```

- **Se manca una libreria e non hai `sudo` (ma hai accesso a PyPI)**: su Debian 12/13 `pip install` globale è bloccato (PEP 668), quindi crea un `venv` al volo direttamente sulla macchina Debian:

  ```bash
  python3 -m venv venv && source venv/bin/activate && pip install requests beautifulsoup4
  ```

  *(Nota: `re`, `time`, `string`, `statistics`, `base64`, `json`, `urllib`, `hashlib` sono già nella libreria standard di Python e non vanno installate.)*
- **In assenza di accesso a Internet esterno**: dovrai affidarti alle librerie già preinstallate sul sistema di laboratorio (di norma `requests`, `bs4` e la libreria standard Python).

---

## 3. Servizi e systemd

Su Debian tutti i servizi di sistema sono gestiti da **systemd** tramite il comando `systemctl`.

### Comandi `systemctl` essenziali

```bash
systemctl                                    # panoramica di tutte le unit caricate
systemctl list-units --type=service          # servizi caricati/attivi
systemctl list-unit-files --type=service     # stato enable/disable di tutti i servizi
systemctl status <servizio>                  # stato dettagliato + ultime righe di log
sudo systemctl start <servizio>              # avvia subito
sudo systemctl stop <servizio>               # ferma subito
sudo systemctl restart <servizio>            # riavvia
sudo systemctl reload <servizio>             # ricarica configurazione senza interrompere (se supportato)
sudo systemctl enable <servizio>             # abilita avvio automatico al boot
sudo systemctl enable --now <servizio>       # abilita al boot E avvia subito
sudo systemctl disable --now <servizio>      # disabilita al boot E ferma subito
sudo systemctl daemon-reload                 # OBBLIGATORIO dopo aver creato/modificato uno unit file
```

### Dove si trovano gli Unit File (regola d'oro delle slide)
- `/lib/systemd/system/` (o `/usr/lib/systemd/system/`): unit file **di default** forniti dai pacchetti Debian. **NON modificarli mai direttamente** (verrebbero sovrascritti dagli aggiornamenti).
- `/etc/systemd/system/`: unit file **personalizzati** dall'amministratore oppure override di quelli di default (hanno priorità su `/lib/systemd/system/`).
- Directory `*.d/` (es. `/etc/systemd/system/ssh.service.d/override.conf`, o `sudo systemctl edit <unit>`): usate per includere modifiche parziali senza copiare l'intero file.

### Workflow sicuro per modificare la configurazione di un servizio
Le modifiche ai file in `/etc/<servizio>/` non si applicano automaticamente:
1. Modifica il file di configurazione.
2. **Testa la sintassi** prima di riavviare (es. `sudo sshd -t`, `sudo nginx -t`, `sudo apache2ctl configtest`, `sudo visudo -c`).
3. Applica con `sudo systemctl reload <servizio>` (o `restart`).
4. Verifica con `systemctl status <servizio>` e `journalctl -u <servizio> -n 50`.

### Anatomia di uno Unit File `.service` (esempio benigno + hardening)
File di esempio `/etc/systemd/system/mio-servizio.service`:

```ini
[Unit]
Description=Servizio applicativo di esempio
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=www-data
Group=www-data
ExecStart=/usr/bin/python3 -m http.server 8080 --bind 127.0.0.1 --directory /var/www/static
Restart=on-failure
RestartSec=5

# Direttive di hardening systemd (principio del minimo privilegio)
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true

[Install]
WantedBy=multi-user.target
```

Dopo il salvataggio:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now mio-servizio.service
systemctl status mio-servizio.service
```

---

## 4. Access Control Unix, Permessi, SUID, SGID e Sticky Bit

Concetti fondamentali delle slide `072_systemSecurityUnix.pdf` e `060_models_AAA_DAC_MAC_AM.pdf`.

### Credenziali di un processo Unix
Il kernel controlla l'accesso alle risorse ad ogni system call usando le credenziali del processo (soggetto):
- **UID** / **GID**: utente e gruppo *reali* (chi ha lanciato il processo, visibili con `ps`).
- **EUID** / **EGID**: utente e gruppo *effettivi*, usati dal kernel per il **controllo di accesso** (e `EGID` come gruppo dei file creati).
- **Supplementary groups**: gruppi aggiuntivi dell'utente, anch'essi usati nell'access control.
- **Processi privilegiati (`EUID=0`, root)**: nessuna limitazione DAC; possono fare bind su porte `< 1024`, aprire raw socket (es. `ping`), inviare segnali/`ptrace` a qualsiasi processo, cambiare credenziali, `mount`, `chroot`, caricare moduli kernel.
- **Processi non privilegiati (`EUID!=0`)**: porte `>= 1024`, solo socket TCP/UDP/Unix regolari, `kill`/`ptrace` solo su propri processi (ulteriormente limitabile via YAMA LSM).

### Inode, Hardlink e Permessi su File vs Directory
- Un file è un **inode** (permessi, proprietario, timestamp `atime`/`mtime`/`ctime`, puntatori ai blocchi dati). I nomi nel filesystem sono **hardlink** (`ln`, `rm`). Un inode viene liberato solo quando non ha più hardlink (e nessun processo lo tiene aperto).
- **Permessi su file**: `r` (lettura), `w` (scrittura/modifica contenuto), `x` (esecuzione).
- **Permessi su directory**:
  - `r`: elencare i nomi dei file contenuti (`ls` / `readdir`).
  - `w`: creare, rinominare o cancellare file (`open create`, `unlink`, `mkdir`, `rmdir`) nella directory — **attenzione**: per cancellare un file serve `w` sulla *directory contenitore*, non sul file!
  - `x` (**search/attraversamento**): **richiesto su TUTTE le directory del pathname** per accedere a qualsiasi oggetto al loro interno (anche se si conosce già il nome esatto del file).

#### Caso classico: cartella padre non leggibile vs file leggibile dentro (`r` vs `x`)
Supponiamo che dentro `/dir` esista un file `segreto.txt` leggibile da tutti (`r--`):

| Permessi sulla cartella padre `/dir` | `ls /dir` (vedere i nomi)? | `cat /dir/segreto.txt` (leggere il file)? | Motivo |
|---|---|---|---|
| **`--x`** (solo `x`, **senza `r`**) | **NO** (`Permission denied`) | **SÌ** *(se conosci il nome esatto!)* | `x` permette di **attraversare** la cartella per aprire il file; manca solo `r` per fare `ls`. |
| **`r--`** (solo `r`, **senza `x`**) | Solo i nomi (senza `ls -l`) | **NO** (`Permission denied`) | Senza **`x`** sul padre non puoi accedere a **nessun** file o sottocartella dentro, anche se il file è `777`! |
| **`---`** (né `r` né `x`, es. `u=rwx,go=`) | **NO** | **NO** | Mancando **`x`**, tutta la sotto-gerarchia è bloccata. |

> **Unica eccezione per cui ha senso fare anche `chmod -R go=` sui file interni**: se un utente aveva già un **hardlink** (da un'altra cartella accessibile) verso lo stesso inode di un file dentro `/dir`, oppure un processo aveva già aperto il file prima del `chmod`, i permessi della cartella padre non bastano da soli — restringere anche i file interni (`chmod -R go=`) copre pure quel caso (*defense in depth*).

### Algoritmo di Selezione della Tripletta (domanda classica!)
Quando un processo non privilegiato (`EUID != 0`) accede a una risorsa con proprietario `(UID_res, GID_res)`:
1. Se `EUID == UID_res` → si usa **SOLO** la tripletta **`user`** (anche se `group` o `others` avessero più permessi!).
2. Altrimenti, se `EGID == GID_res` oppure `GID_res` è nei *supplementary groups* → si usa **SOLO** la tripletta **`group`**.
3. Altrimenti → si usa **SOLO** la tripletta **`others`**.

> **Nota su file già aperti**: il controllo dei permessi avviene alla `open()`. Su un file descriptor già aperto il kernel verifica solo la modalità di apertura (`O_RDONLY`, `O_WRONLY`, ecc.), non i permessi attuali sul filesystem.

### `chmod`, `chown` e Notazione Ottale

```bash
# Sintassi simbolica
chmod u+rwx,g+rx,o-rwx file        # u=user, g=group, o=others, a=all
chmod ug=r pippo.txt               # imposta esattamente r per u e g, toglie il resto
chmod -R go-rwx /var/log           # ricorsivo (-R)

# Sintassi ottale: r=4, w=2, x=1  |  bit speciali: SUID=4, SGID=2, Sticky=1
chmod 700 /var/log                 # drwx------
chmod 640 file.conf                # -rw-r-----
chmod 4755 eseguibile              # -rwsr-xr-x (SUID)
chmod 2755 cartella                # drwxr-sr-x (SGID)
chmod 1777 /tmp                    # drwxrwxrwt (Sticky bit)

# Cambio proprietario e gruppo
chown root:root /var/log
chown -R utente:gruppo /percorso

# umask: permessi SOTTRATTI ai nuovi file (base 666) e directory (base 777) alla creazione
umask                              # mostra la umask corrente (default tipico: 0022 -> file 644, dir 755)
umask 027                          # nuovi file 640 (rw-r-----), nuove dir 750 (rwxr-x---) -> niente a others!
umask 077                          # nuovi file 600 (rw-------), nuove dir 700 (rwx------) -> solo proprietario!
```

*(Per rendere `umask 027` persistente per tutti gli utenti da script: `echo "umask 027" | sudo tee /etc/profile.d/99-umask.sh` e in `/etc/login.defs` aggiornare `UMASK 027`.)*

### Bit Speciali: SUID, SGID, Sticky Bit
| Bit | Ottale | Simbolo `ls -l` | Effetto su **File eseguibile** | Effetto su **Directory** |
|---|---|---|---|---|
| **SUID** | `4000` (`u+s`) | `-rwsr-xr-x` (`s` se `x` presente, `S` se manca `x`) | Il processo gira con `EUID` = proprietario del file (es. `passwd`, `sudo`). **Alto rischio di privilege escalation** se assegnato a binari insicuri o vulnerabili. | Nessun effetto standard su Linux. |
| **SGID** | `2000` (`g+s`) | `-rwxr-sr-x` (`s`/`S` nella tripletta group) | Il processo gira con `EGID` = gruppo del file (es. `wall`, `crontab`). | I nuovi file/dir creati dentro ereditano il **gruppo** della directory. |
| **Sticky** | `1000` (`+t`) | `drwxrwxrwt` (`t`/`T` nella tripletta others) | Ignorato su Linux moderno. | Solo il proprietario del file, il proprietario della dir o `root` può cancellare/rinominare i file al suo interno (es. `/tmp`). |

### Ricerche di Audit con `find`

```bash
# Tutti gli eseguibili con bit SUID
find / -type f -perm -4000 2>/dev/null

# Tutti gli eseguibili con bit SGID
find / -type f -perm -2000 2>/dev/null

# File con SUID oppure SGID (con dettagli)
find / -type f \( -perm -4000 -o -perm -2000 \) -ls 2>/dev/null

# File scrivibili da tutti (world-writable) in una home
find /home/<utente> -type f -perm -0002 2>/dev/null

# Directory scrivibili da tutti in una home (o senza sticky bit: ! -perm -1000)
find /home/<utente> -type d -perm -0002 2>/dev/null
```

> **Differenza tra `-perm 4000` e `-perm -4000`**: senza il trattino `-` cerca permessi *esattamente* uguali a `4000` (quasi mai vero); con `-4000` cerca tutti i file che hanno *almeno* il bit SUID impostato.

### Cenni MAC (Mandatory Access Control)
Poiché il DAC Unix standard ha espressività limitata, Linux supporta i **Linux Security Modules (LSM)** per il MAC:
- **AppArmor** (attivo di default su Debian): profili basati sui percorsi dei programmi (`aa-status`).
- **SELinux**: etichette/contesti di sicurezza su soggetti e oggetti.

---

## 5. Utenti, Gruppi, Password e PAM

### Fasi del login
1. Richiesta credenziali (es. username e password).
2. Verifica nel database utenti (tramite PAM).
3. Cambio credenziali del processo (`setreuid()` + `setregid()`).
4. `execve()` della shell (es. `/bin/bash`).

### I file del database utenti
Non modificare mai a mano `/etc/passwd` o `/etc/shadow`: usa sempre i comandi dedicati (`useradd`, `usermod`, `passwd`, `chage`).

- **`/etc/passwd`** (leggibile da tutti, `644`): 7 campi separati da `:`:
  `username:x:UID:GID:GECOS:/home/username:/bin/bash`
  (`x` indica che l'hash della password è in `/etc/shadow`; `UID=0` è `root`).
- **`/etc/group`** (leggibile da tutti, `644`): 4 campi:
  `groupname:x:GID:utente1,utente2`
- **`/etc/shadow`** (leggibile solo da `root`/gruppo `shadow`, `640`): 9 campi:
  `username:$id$salt$hash:lastchg:min:max:warn:inactive:expire:reserved`
  - `$id$salt$hash`: algoritmo (`$6$` SHA-512, `$y$` yescrypt su Debian 12/13) + salt casuale (previene rainbow tables) + hash.
  - `lastchg`: giorni dal 1/1/1970 dell'ultimo cambio password.
  - `min`: giorni minimi prima di poter cambiare password.
  - `max`: giorni massimi di validità della password (scadenza!).
  - `warn`: giorni di preavviso prima della scadenza.
  - `inactive`: giorni dopo la scadenza prima che l'account venga disabilitato.
  - `expire`: data assoluta (giorni dal 1/1/1970) di disabilitazione dell'account.

### Comandi di gestione utenti e scadenza password

```bash
sudo useradd -m -s /bin/bash mario       # crea utente con home (-m) e shell bash
sudo adduser mario                       # versione interattiva Debian (crea anche home e chiede password)
sudo passwd mario                        # imposta/cambia password
sudo usermod -aG sudo mario              # aggiunge mario al gruppo sudo (-aG = append!)
sudo gpasswd -d mario docker             # rimuove mario dal gruppo docker
sudo userdel -r mario                    # elimina utente e relativa home

# Gestione scadenza password con chage
sudo chage -M 1 mario                    # password scade ogni 1 giorno (max days = 1)
sudo chage -M 30 -m 1 -W 5 mario         # max 30gg, min 1gg, preavviso 5gg
sudo chage -d 0 mario                    # forza cambio password al prossimo login
sudo chage -l mario                      # mostra policy di scadenza dell'utente

# Bloccare / disabilitare un account (es. disabilitare login password di root o di un utente)
sudo passwd -l mario                     # blocca la password (mette "!" davanti all'hash in /etc/shadow)
sudo passwd -u mario                     # sblocca la password
sudo usermod -L mario                    # equivalente di passwd -l (-U per sbloccare)
sudo usermod -s /usr/sbin/nologin mario  # impedisce login interattivo via shell (anche con chiave SSH!)
sudo passwd -l root                      # disabilita il login diretto con password di root
```

### Comandi di lettura e ispezione (utenti e gruppi)

```bash
# Utente corrente
whoami                                   # stampa lo username corrente
id                                       # stampa UID, GID primario e tutti i gruppi dell'utente corrente
groups                                   # stampa solo i nomi dei gruppi dell'utente corrente

# Ispezionare UN utente specifico
id <utente>                              # UID, GID e lista completa dei gruppi di <utente>
groups <utente>                          # lista dei gruppi a cui appartiene <utente>
getent passwd <utente>                   # riga di /etc/passwd di <utente> (home, shell, UID, GID)

# Vedere TUTTI gli utenti del sistema
getent passwd                            # elenco completo di tutti gli utenti (sistema + umani)
cut -d: -f1 /etc/passwd                  # solo gli username di tutti gli utenti
awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd   # SOLO utenti umani (UID >= 1000, escluso nobody)
who                                      # utenti attualmente loggati (e da dove)
w                                        # utenti loggati + comando che stanno eseguendo

# Vedere i gruppi e TUTTI gli utenti di un gruppo
getent group                             # elenco completo di tutti i gruppi e relativi membri
getent group <gruppo>                    # tutti gli utenti nel gruppo (es. getent group sudo, getent group docker)
```

### Gestione dei gruppi (tutte le varianti generiche)

```bash
# 1) Aggiungere UN utente a un gruppo (-aG = append! Senza -a sovrascrive gli altri gruppi!)
sudo usermod -aG <gruppo> <utente>       # equivalente: sudo gpasswd -a <utente> <gruppo>

# 2) Rimuovere UN utente da un gruppo
sudo gpasswd -d <utente> <gruppo>        # equivalente Debian: sudo deluser <utente> <gruppo>

# 3) Aggiungere TUTTI gli utenti umani (UID >= 1000, escluso nobody) a un gruppo
for u in $(awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd); do
    sudo usermod -aG <gruppo> "$u"
done

# 4) Rimuovere TUTTI gli utenti da un gruppo specifico
sudo gpasswd -M "" <gruppo>              # -M "" imposta la lista dei membri del gruppo a vuota

# 5a) Rimuovere UN singolo utente da TUTTI i suoi gruppi secondari (mantiene solo il gruppo primario)
sudo usermod -G "" <utente>              # -G "" senza -a azzera tutti i gruppi secondari

# 5b) Rimuovere TUTTI gli utenti umani da TUTTI i gruppi secondari (ESCLUSO te stesso $USER!)
for u in $(awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd); do
    [ "$u" = "$USER" ] && continue
    sudo usermod -G "" "$u"
done

# 5c) Rimuovere PROPRIO TUTTI gli utenti umani da TUTTI i gruppi secondari (incluso $USER — ATTENZIONE a sudo!)
for u in $(awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd); do
    sudo usermod -G "" "$u"
done
```

> **Attenzione sulla variante 5 (rimuovere tutti gli utenti da tutti i gruppi)**:
> - **NON farlo MAI sugli utenti di sistema (`UID < 1000`) né svuotando tutto `/etc/group`**: **romperebbe servizi dell'OS** (demoni come `gdm`, `cups`, `www-data`, `systemd-*` dipendono dai propri gruppi secondari per accedere a log, socket, certificati e dispositivi).
> - **Attenzione anche a `$USER` (il tuo utente)**: se togli tutti i gruppi secondari anche a te stesso, ti rimuovi dal gruppo `sudo` e rischi di **chiuderti fuori da `sudo`**! Ecco perché nel ciclo `5b` saltiamo sempre `$USER` (e usiamo `usermod -G ""`, che tocca solo i gruppi secondari lasciando intatto il gruppo primario di ogni utente).
> - Dopo qualsiasi aggiunta/rimozione da un gruppo, la modifica ha effetto al **prossimo login** dell'utente (o subito nella shell con `newgrp <gruppo>`).

### Creare un utente di test e loggarsi come quell'utente (per non sporcare il proprio account)

```bash
# 1. Crea l'utente di test con home (/home/mario) e shell bash + imposta password
sudo useradd -m -s /bin/bash mario
echo "mario:Test!123" | sudo chpasswd    # versione non-interattiva (oppure: sudo passwd mario)

# 2. Loggarsi come l'utente di test
su - mario                               # chiede la password di mario e apre una login shell pulita nella sua home
sudo -iu mario                           # entra come mario via sudo SENZA chiedere la password di mario (equivalente: sudo su - mario)
sudo -u mario ls /var/log                # esegue un singolo comando come mario senza aprire una shell
su - mario -c "sudo -l"                  # esegue un comando in login shell come mario (chiede la password di mario)

# 3. Verificare identità, gruppi e permessi sudo dell'utente corrente
whoami                                   # stampa lo username corrente
id                                       # stampa UID, GID e tutti i gruppi
sudo -l                                  # elenca quali comandi sudo può eseguire l'utente corrente

# 4. Tornare al tuo utente principale ed eventualmente ripulire
exit                                     # chiude la shell di mario e torna al tuo utente (oppure Ctrl+D)
sudo userdel -r mario                    # elimina mario e la sua cartella /home/mario
```

> **Nota sul trattino `-` in `su - mario` (e `-i` in `sudo -iu mario`)**: il trattino simula un login vero e proprio (imposta `HOME=/home/mario`, `USER=mario`, `PATH` pulito e sposta la directory corrente nella home di `mario`). Senza `-`, resti nell'ambiente del vecchio utente.

### PAM (Pluggable Authentication Modules)
PAM separa i programmi che richiedono autenticazione (`login`, `sshd`, `sudo`, `passwd`, ...) dalle politiche di autenticazione configurate in `/etc/pam.d/`.

Ogni riga nei file `/etc/pam.d/*` ha la struttura:
`<type> <control> <module_path> [module_arguments]`

- **Tipi (`type`)**:
  - `auth`: verifica identità dell'utente (password, token, biometria).
  - `account`: verifica validità account (scadenza, orari, lock).
  - `password`: gestisce il cambio/aggiornamento della password (es. complessità).
  - `session`: azioni all'apertura/chiusura sessione (es. log, mount home, `pam_lastlog.so`).
- **Control flags (`control`)**:
  - `required`: deve avere successo; se fallisce, continua comunque gli altri moduli ma alla fine nega l'accesso.
  - `requisite`: deve avere successo; se fallisce, **interrompe subito** e nega l'accesso.
  - `sufficient`: se ha successo (e nessun `required` precedente è fallito), **concede subito** l'accesso; se fallisce, viene ignorato.
  - `optional`: il risultato conta solo se è l'unico modulo per quel tipo.

#### Complessità password su Debian 13 con `pam_pwquality`

```bash
sudo apt update && sudo apt install -y libpam-pwquality
```

Configurare `/etc/security/pwquality.conf`:

```ini
minlen = 8
ucredit = -1
lcredit = -1
ocredit = -1
# Opzionale:
# dcredit = -1
# enforce_for_root
```

> **Attenzione al segno negativo!** In `pwquality`:
> - Valore **negativo** (`-N`) = numero **minimo obbligatorio** di caratteri di quella classe (`ucredit` maiuscole, `lcredit` minuscole, `dcredit` cifre, `ocredit` simboli).
> - Valore **positivo** (`+N`) = credito massimo aggiunto al calcolo di `minlen` (NON obbliga la presenza della classe!).
> - Senza `enforce_for_root`, se `root` esegue `passwd mario` il vincolo viene solo segnalato come warning ma non bloccato.

#### Altre configurazioni PAM utili per l'hardening (Debian 13)

1. **Blocco account dopo N tentativi falliti (`pam_faillock.so`, citato in slide `070`)**:
   Su Debian 12/13 `pam_faillock` sostituisce il vecchio `pam_tally2`. I parametri si impostano in `/etc/security/faillock.conf` (`deny` = tentativi massimi, `unlock_time` = secondi di blocco, `0` = blocco permanente finché root non sblocca):

   ```bash
   #!/bin/bash
   # Configura il blocco dopo 5 tentativi falliti per 600 secondi (10 minuti)
   cat << 'EOF' | sudo tee /etc/security/faillock.conf
   deny = 5
   fail_interval = 900
   unlock_time = 600
   EOF

   # Attiva pam_faillock in /etc/pam.d/common-auth (se non già presente)
   if ! grep -q "pam_faillock.so" /etc/pam.d/common-auth; then
       sudo sed -i '/pam_unix\.so/i auth    required    pam_faillock.so preauth' /etc/pam.d/common-auth
       sudo sed -i '/pam_unix\.so/a auth    [default=die]    pam_faillock.so authfail' /etc/pam.d/common-auth
   fi
   if ! grep -q "pam_faillock.so" /etc/pam.d/common-account; then
       echo "account    required    pam_faillock.so" | sudo tee -a /etc/pam.d/common-account
   fi
   ```

   Comandi di verifica e sblocco:
   ```bash
   sudo faillock --user mario            # mostra i tentativi falliti di mario
   sudo faillock --user mario --reset    # sblocca subito l'account mario
   ```

2. **Ritardo dopo tentativi falliti (`pam_faildelay.so`, citato in slide `070`)**:
   Aggiunge una pausa (in microsecondi, es. `4000000` = 4 secondi) dopo ogni password errata per rallentare attacchi brute-force online:

   ```bash
   # In /etc/pam.d/login (o /etc/pam.d/common-auth):
   echo "auth    optional    pam_faildelay.so delay=4000000" | sudo tee -a /etc/pam.d/common-auth
   ```

3. **Impedire il riutilizzo delle ultime N password (`remember=5`)**:
   Aggiunge `remember=5` sulla riga `pam_unix.so` in `/etc/pam.d/common-password` (oppure usa `pam_pwhistory.so`):

   ```bash
   sudo sed -i '/^password.*pam_unix\.so/ { /remember=/! s/$/ remember=5/ }' /etc/pam.d/common-password
   ```

4. **Vietare password vuote (rimuovere `nullok`) e blocco manutentivo (`/etc/nologin`)**:

   ```bash
   # Rimuove l'opzione nullok da /etc/pam.d/common-auth (impedisce login con password vuota)
   sudo sed -i 's/\bnullok\b//g' /etc/pam.d/common-auth

   # Blocco temporaneo di TUTTI gli utenti non-root (gestito da pam_nologin.so in /etc/pam.d/login e sshd)
   echo "Sistema in manutenzione" | sudo tee /etc/nologin    # blocca i login non-root
   sudo rm -f /etc/nologin                                   # ripristina i login
   ```

---

## 6. Privilegi Amministrativi: sudo e /etc/sudoers

L'uso diretto del login come `root` è sconsigliato: `sudo` permette **tracciabilità** (log dei comandi) e **minimo privilegio** (delegare singoli comandi).

### Regole fondamentali per modificare `sudoers`
- Usa **sempre** `sudo visudo` (oppure `sudo visudo -f /etc/sudoers.d/nomefile`): controlla la sintassi prima di salvare evitando di bloccare `sudo` sul sistema.
- I file in `/etc/sudoers.d/` devono avere permessi `0440` (`chmod 440`) e proprietario `root:root`, e non devono contenere `.` o `~` nel nome.
- Verifica sintassi: `sudo visudo -c` (oppure `sudo visudo -cf /etc/sudoers.d/nomefile` per un singolo file).
- Verifica privilegi effettivi di un utente: `sudo -l -U <utente>`.

### Come abilitare un utente a usare `sudo` e configurare regole (pratica)

#### 1) Dare privilegi `sudo` completi a un utente (amministratore)
Su Debian `/etc/sudoers` contiene già la regola `%sudo ALL=(ALL:ALL) ALL`, quindi basta aggiungere l'utente al gruppo `sudo`:

```bash
sudo usermod -aG sudo mario            # aggiunge mario al gruppo sudo (richiede nuovo login di mario)
sudo gpasswd -d mario sudo             # rimuove mario dal gruppo sudo
```

In alternativa (o per abilitare `NOPASSWD`), crea un file dedicato in `/etc/sudoers.d/`:

```bash
echo "mario ALL=(ALL:ALL) NOPASSWD: ALL" | sudo tee /etc/sudoers.d/mario-nopasswd
sudo chmod 440 /etc/sudoers.d/mario-nopasswd
sudo visudo -cf /etc/sudoers.d/mario-nopasswd
```

> **Come funziona `NOPASSWD:`**: è un'opzione che si scrive subito prima dell'elenco dei comandi e dice a `sudo` di **non chiedere la password** quando l'utente lancia quel comando (fondamentale per far girare script automatizzati con `sudo` senza bloccarsi sul prompt password).
> - Su **tutti i comandi**: `studente ALL=(ALL:ALL) NOPASSWD: ALL` (è così che il prof configura l'utente della VM d'esame).
> - Su **un singolo comando**: `mario ALL=(root) NOPASSWD: /usr/bin/nmap`.
> - Siccome `/etc/sudoers.d/*` viene incluso **alla fine** di `/etc/sudoers` (e in `sudoers` vince l'ultima regola), una regola `NOPASSWD:` lì dentro sovrascrive automaticamente `%sudo ALL=(ALL:ALL) ALL`. Verifica con `sudo -l -U <utente>`.

#### 2) Configurare `sudo` solo per comandi specifici (minimo privilegio)
> **Attenzione**: l'utente **NON** deve appartenere al gruppo `sudo` (controlla con `groups mario`), altrimenti eredita i privilegi completi di `%sudo`!

- **Modo interattivo** (apre l'editor controllato da `visudo`):

  ```bash
  sudo visudo -f /etc/sudoers.d/mario-nmap
  # Inserisci dentro il file:
  mario ALL=(root) /usr/bin/nmap
  ```

- **Modo automatizzato** (pronto per gli script bash dell'esame):

  ```bash
  echo "mario ALL=(root) /usr/bin/nmap" | sudo tee /etc/sudoers.d/mario-nmap > /dev/null
  sudo chmod 440 /etc/sudoers.d/mario-nmap
  sudo visudo -cf /etc/sudoers.d/mario-nmap
  ```

- **Verifica dei permessi effettivi**:

  ```bash
  sudo -l -U mario                     # elenca i comandi concessi/negati a mario
  groups mario                         # verifica che mario NON sia nel gruppo sudo
  sudo -iu mario                       # entra come mario per testare i comandi consentiti e negati
  ```

### Sintassi di una regola `sudoers`

```sudoers
utente   HOST=(RUNAS_USER:RUNAS_GROUP)   [NOPASSWD:]   COMANDO1, COMANDO2
```

- `utente` (o `%gruppo` per un gruppo).
- `ALL=(root)` significa su qualsiasi host, eseguibile come `root`.
- Specificare **sempre il percorso assoluto** del comando (trovalo con `which nmap` → `/usr/bin/nmap`).
- **Ordine delle regole**: se più regole fanno match per lo stesso utente/comando, vince **l'ULTIMA regola** che matcha! Quindi metti sempre eventuali negazioni (`!`) **dopo** la regola permissiva.

### Argomenti, Wildcard, Negazioni e Regex (Debian 12/13, sudo ≥ 1.9.10)
- **Nessun argomento specificato** (`/usr/bin/nmap`): permette di eseguire il comando con *qualsiasi* argomento.
- **Doppi apici vuoti** (`/usr/bin/nmap ""`): permette di eseguire il comando **senza alcun argomento**.
- **Argomenti fissi** (`/usr/bin/systemctl restart nginx`): permette solo quella esatta combinazione.
- **Negazione (`!`)**: esclude un comando o una combinazione di argomenti (es. `!/usr/bin/nmap ...`).
- **Espressioni Regolari (`^...$`)**:
  - Supportate nativamente da `sudo >= 1.9.10` (Debian 12 e 13 usano 1.9.13+).
  - Usano la sintassi **POSIX Extended Regular Expressions (ERE)** (come `grep -E` — **non** usare lookahead PCRE tipo `(?!...)`!).
  - Devono **iniziare con `^` e finire con `$`**.
  - Il percorso del binario e gli argomenti vengono valutati **separatamente** (non puoi mettere comando e argomenti in un'unica regex).
  - Esempio (dalla man page `man sudoers`):

    ```sudoers
    john ALL=(root) /usr/bin/passwd ^[a-zA-Z0-9_]+$, !/usr/bin/passwd root
    ```

- **Attenzione ai bypass comuni**:
  - Wildcard `*` in `sudoers` matcha anche `/` e spazi! Scrivere `/usr/bin/cat /var/log/*` permette `sudo cat /var/log/../etc/shadow` o `sudo cat /var/log/syslog /etc/shadow`. Con le regex si evita facilmente.
  - Alcuni comandi (`vim`, `less`, `find`, `nmap --interactive`, `awk`, ecc.) permettono shell escape se lanciati come `root`: ove possibile limitare gli argomenti o usare `NOEXEC:` (es. `utente ALL=(root) NOEXEC: /usr/bin/less ...`).

---

## 7. Protezione del Bootloader: GRUB

Senza password su GRUB, chiunque abbia accesso fisico (o alla console della VM) può premere `e` al boot, aggiungere `init=/bin/bash` ai parametri del kernel e ottenere una shell `root` senza conoscere alcuna password.

### Procedura completa su Debian 13
1. **Generare l'hash PBKDF2 della password**:

   ```bash
   grub-mkpasswd-pbkdf2
   ```

   Copia tutta la stringa che inizia con `grub.pbkdf2.sha512.10000....`.
2. **Configurare superuser e password** in `/etc/grub.d/40_custom`:

   ```bash
   cat << 'EOF' | sudo tee -a /etc/grub.d/40_custom
   set superusers="admin"
   password_pbkdf2 admin grub.pbkdf2.sha512.10000.<INCOLLA_HASH_QUI>
   EOF
   sudo chmod 700 /etc/grub.d/40_custom
   ```

3. **Consentire l'avvio normale senza password, bloccando solo la modifica dei parametri (`e`) e la console GRUB (`c`)** *(opzionale ma spesso voluto)*:
   In `/etc/grub.d/10_linux`, individua la riga `CLASS=...` e aggiungi `--unrestricted`:

   ```bash
   CLASS="--class gnu-linux --class gnu --class os --unrestricted"
   ```

   *(Senza `--unrestricted`, GRUB chiederà la password anche per l'avvio standard del SO.)*
4. **Rigenerare la configurazione di GRUB e proteggere il file**:

   ```bash
   sudo update-grub
   sudo chmod 600 /boot/grub/grub.cfg
   ```

---

## 8. Logging, Processi, File Descriptor e Porte Aperte

### Logging (`journald` + `/var/log`)
- **Journald** cattura automaticamente `stdout` e `stderr` dei servizi systemd e i messaggi del kernel:

  ```bash
  journalctl -u ssh                    # log di un servizio specifico
  journalctl -u nginx -f               # segue i log in tempo reale
  journalctl -p err -b                 # solo errori dall'ultimo boot
  journalctl --since "1 hour ago"      # filtra per tempo
  ```

- **File di log tradizionali** in `/var/log/` (es. `/var/log/auth.log`, `/var/log/syslog`, `/var/log/apache2/`, `/var/log/nginx/`):
  - Gestiti e compressi periodicamente da **`logrotate`** (`/etc/logrotate.conf`, `/etc/logrotate.d/`).
  - Ispezione sicura su file grandi: `tail -n 50`, `tail -f`, `head`, `grep`, `less`.
  - **Hardening dei log**: proteggere da lettura/manomissione non autorizzata (permessi su `/var/log`, eventuale invio a log server centralizzato).

### Ispezione Processi e File Descriptor (`ps`, `lsof`)

```bash
ps aux                               # tutti i processi con utente, PID, comando
ps -ef --forest                      # albero dei processi
sudo lsof +D /var/log                # TUTTI i processi con file descriptor aperti dentro /var/log (ricorsivo)
sudo lsof +d /var/log                # solo direttamente in /var/log (non ricorsivo)
sudo lsof -p <PID>                   # file e socket aperti da uno specifico PID
sudo lsof -u <utente>                # file aperti da uno specifico utente
sudo lsof -i :80                     # processi che usano la porta 80
sudo lsof -i -P -n                   # tutte le connessioni/porte di rete aperte
```

### Porte Aperte e Binding (`ss` / `netstat`)
Dalle slide (`06_Linux-Security-Base.pdf`):
- Le porte di rete sono il principale punto di ingresso degli attacchi: chiudere i servizi non necessari **anche se c'è un firewall** (*defense in depth*).
- Preferire il binding su **`127.0.0.1`** (loopback) anziché **`0.0.0.0`** per servizi che devono essere raggiungibili solo localmente.

```bash
sudo ss -tulnp                       # comando moderno (presente di default su Debian 13)
sudo netstat -tulnp                  # comando classico citato nelle slide (pacchetto net-tools)
```

Significato dei flag: `-t` (TCP), `-u` (UDP), `-l` (listening), `-n` (porte/IP numerici senza DNS), `-p` (PID e nome processo).

---

## 9. Hardening di SSH e Parametri Kernel

### Hardening del server SSH (`/etc/ssh/sshd_config`)
Dalle slide (`06_Linux-Security-Base.pdf` e `095_2_cryptographicApplications_TLS.pdf`):
- Usare **SSHv2** (v1 è vulnerabile).
- L'autenticazione con password è attiva di default ma è molto più debole dell'autenticazione a **chiave pubblica** (`ssh-keygen -t ed25519`, `ssh-copy-id utente@host`, file `~/.ssh/authorized_keys` con permessi `600` e `~/.ssh` con `700`).
- Direttive di hardening consigliate in `/etc/ssh/sshd_config` (o `/etc/ssh/sshd_config.d/99-hardening.conf`):

  ```sshdconfig
  PermitRootLogin no
  PasswordAuthentication no
  PubkeyAuthentication yes
  PermitEmptyPasswords no
  AllowUsers mario admin
  MaxAuthTries 3
  ```

- Test e applicazione (senza chiudere la sessione SSH corrente finché non si testa in un secondo terminale!):

  ```bash
  sudo sshd -t
  sudo systemctl reload ssh
  ```

- **Versione da script Bash (`ssh_hardening.sh`)** — usa `/etc/ssh/sshd_config.d/99-hardening.conf` (così non tocchi il file principale e puoi decommentare solo le direttive richieste all'esame!):

  ```bash
  #!/bin/bash
  cat << 'EOF' | sudo tee /etc/ssh/sshd_config.d/99-hardening.conf
  PermitRootLogin no
  PermitEmptyPasswords no
  MaxAuthTries 3
  # Decommenta solo se richiesto (ATTENZIONE: con PasswordAuthentication no servono chiavi SSH già configurate!):
  # PasswordAuthentication no
  # PubkeyAuthentication yes
  # AllowUsers studente mario
  EOF

  sudo sshd -t
  sudo systemctl reload ssh
  ```

- *Nota dalle slide*: SSH supporta anche tunneling (`-L` local port forwarding, `-R` remote port forwarding) e trasferimento file (`scp`, `sftp`).

### Parametri Kernel di Sicurezza citati nelle slide (`sysctl`)
1. **SYN Cookies** (protezione da SYN flood, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`):

   ```bash
   cat /proc/sys/net/ipv4/tcp_syncookies        # verifica (1 = attivo)
   sudo sysctl -w net.ipv4.tcp_syncookies=1     # attiva a runtime
   # Persistente in /etc/sysctl.d/99-hardening.conf:
   # net.ipv4.tcp_syncookies = 1
   ```

2. **ASLR – Address Space Layout Randomization** (mitigazione buffer overflow, `035_vulnerabiliySoftware_bufferOverflow.pdf`):

   ```bash
   cat /proc/sys/kernel/randomize_va_space      # 0=disabilitato, 1=parziale, 2=completo (default sicuro)
   sudo sysctl -w kernel.randomize_va_space=2
   ```

3. **Applicare file sysctl**: `sudo sysctl --system`.

---

## 10. Sicurezza Docker e Gruppo docker

Nel contesto dell'hardening Linux è fondamentale comprendere il modello di sicurezza di Docker:

### Perché esiste il rischio di Privilege Escalation
- Il demone **`dockerd`** gira normalmente con privilegi di **`root`** (`EUID=0`) e ascolta sul socket Unix `/var/run/docker.sock` (tipicamente di proprietà `root:docker`, permessi `srw-rw----`).
- Qualunque utente locale inserito nel gruppo **`docker`** può inviare istruzioni direttamente a `dockerd` senza autenticazione aggiuntiva e senza passare da `sudo`.
- Poiché `dockerd` può creare container con mount arbitrari del filesystem host, namespace condivisi dell'host o privilegi elevati, **dare accesso al gruppo `docker` a un utente equivale di fatto a dargli accesso `root` completo sulla macchina** (senza nemmeno la tracciabilità di `sudo`).

### Audit e Hardening Docker
- **Verificare chi può controllare Docker**:

  ```bash
  getent group docker
  ls -la /var/run/docker.sock
  id <utente>
  ```

- **Contromisure difensive**:
  1. **Rimuovere utenti non amministratori dal gruppo `docker`**: `sudo gpasswd -d <utente> docker`.
  2. **Rootless Docker**: eseguire il demone Docker con i privilegi di un utente non privilegiato (`user namespaces`), così anche il root dentro il container non corrisponde al root dell'host.
  3. **User Namespace Remapping (`userns-remap`)**: mappare `UID 0` dentro il container a un UID non privilegiato sull'host in `/etc/docker/daemon.json`.
  4. **Principio del minimo privilegio nei container**: eseguire con utente non-root (`USER` nel Dockerfile o `--user`), rimuovere capabilities non necessarie (`--cap-drop=ALL`), impedire l'acquisizione di nuovi privilegi (`--security-opt=no-new-privileges:true`), filesystem in sola lettura (`--read-only`).

---

## 11. Firewalling su Linux: Netfilter e iptables

Riferimento completo basato sulle slide `071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf` e `085_networkSecurity_proxy_nids_livelli_1e2.pdf` per **Debian 12/13**.

### 11.1 Architettura di Linux Netfilter

**Netfilter** è il framework integrato nel kernel Linux che fornisce gli hook nello stack di rete per filtraggio pacchetti, firewall stateful e NAT.  
Su Debian 13, il comando `iptables` utilizza come backend moderno **`iptables-nft`** (sopra `nftables`), mantenendo la sintassi classica di `iptables`.

#### Tabelle e Catene principali
| Tabella (`-t`) | Scopo | Catene di default |
|---|---|---|
| **`filter`** *(default)* | Filtraggio pacchetti (accetta/scarta) | `INPUT`, `OUTPUT`, `FORWARD` |
| **`nat`** | Traduzione indirizzi/porte (SNAT, DNAT, REDIRECT) | `PREROUTING`, `POSTROUTING`, `OUTPUT` |
| **`mangle`** | Modifica campi/marcatura pacchetti | `PREROUTING`, `INPUT`, `FORWARD`, `OUTPUT`, `POSTROUTING` |

#### Flusso dei pacchetti nella tabella `filter`

```text
                        [Pacchetto in ingresso da rete]
                                       │
                              (Decisione di Routing)
                              /                     \
             Destinato a QUESTO host          Destinato ad ALTRO host
                       │                                 │
                   ┌───▼───┐                        ┌────▼────┐
                   │ INPUT │                        │ FORWARD │
                   └───┬───┘                        └────┬────┘
                       │                                 │
             [Processi Locali]                           │
                       │                                 │
               (Decisione Routing)                       │
                       │                                 │
                  ┌────▼───┐                             │
                  │ OUTPUT │                             │
                  └────┬───┘                             │
                       └───────────────┬─────────────────┘
                                       ▼
                        [Pacchetto in uscita su rete]
```

**Flusso semplice (slide `071`):**

![Flusso semplice Netfilter](./img/netfilter_flow_semplice.png)

**Flusso completo Netfilter con tabelle `raw`, `mangle`, `nat`, `filter` (slide `071`):**

![Flusso completo Netfilter](./img/netfilter_flow_completo.png)

- **`INPUT`**: traffico destinato alla macchina stessa (es. qualcuno si connette al nostro server SSH o webserver).
- **`OUTPUT`**: traffico generato dalla macchina stessa (es. un utente sulla macchina naviga su Internet, oppure il webserver invia la risposta HTTP al client).
- **`FORWARD`**: traffico che *attraversa* la macchina (quando fa da router/firewall tra più interfacce di rete, es. DMZ/Intranet).

#### Target principali (`-j`)
- `ACCEPT`: fa passare il pacchetto.
- `DROP`: scarta silenziosamente il pacchetto (il mittente va in timeout).
- `REJECT`: scarta il pacchetto e invia un messaggio ICMP di errore al mittente.
- `<nome_catena>`: salta a una catena definita dall'utente.
- `RETURN`: ritorna alla catena chiamante.
- `REDIRECT` *(solo tabella `nat`)*: redirige il pacchetto su una porta locale (es. transparent proxy).

> Ogni catena di default ha una **policy di default** (`-P`), applicata se nessuna regola della catena ha fatto match. Le regole dentro una catena vengono valutate **in ordine dall'alto verso il basso** (first match wins).

### 11.2 Firewall Stateful e Connection Tracking

Un firewall **stateful** tiene traccia delle connessioni attive (tupla `<src_ip, src_port, dst_ip, dst_port>` per TCP/UDP, `<src_ip, dst_ip>` per ICMP) tramite il modulo **`-m state --state`** (usato nelle slide del corso; esiste anche la variante moderna equivalente **`-m conntrack --ctstate`**).

| Stato | Significato |
|---|---|
| `NEW` | Primo pacchetto di una nuova connessione (es. TCP `SYN`, prima query DNS UDP). |
| `ESTABLISHED` | Pacchetto appartenente a una connessione già stabilita (sia in andata che in risposta). |
| `RELATED` | Nuova connessione correlata a una già stabilita (es. canali dati FTP, errori ICMP relativi a una connessione). |
| `INVALID` | Pacchetto malformato o non associabile ad alcuna connessione valida (spesso droppato). |

### 11.3 Riferimento Rapido ai Comandi iptables

#### Gestione e Ispezione

```bash
sudo iptables -L -n -v --line-numbers     # elenca regole filter con contatori e numeri di riga (no DNS)
sudo iptables -t nat -L -n -v             # elenca regole della tabella nat
sudo iptables -S                          # stampa le regole nel formato dei comandi
sudo iptables -F                          # svuota (--flush) tutte le regole della tabella filter
sudo iptables -X                          # elimina eventuali catene utente vuote
sudo iptables -P INPUT DROP               # imposta policy di default di INPUT a DROP
sudo iptables -P INPUT ACCEPT             # imposta policy di default di INPUT a ACCEPT
```

#### Inserimento e Rimozione Regole

```bash
sudo iptables -A INPUT ...                # append (aggiunge in fondo alla catena)
sudo iptables -I INPUT 1 ...              # insert (inserisce alla posizione 1, in cima!)
sudo iptables -D INPUT 3                  # delete (elimina la regola numero 3 della catena INPUT)
sudo iptables -D INPUT -p tcp --dport 80 -j ACCEPT   # elimina per specifica esatta
```

#### Parametri di Match più usati
| Parametro | Significato | Esempio |
|---|---|---|
| `-p <proto>` | Protocollo (`tcp`, `udp`, `icmp`, `all`) | `-p tcp` |
| `-s <ip/cidr>` | IP/rete sorgente (`!` per negare) | `-s 1.2.3.4`, `-s 192.168.1.0/24` |
| `-d <ip/cidr>` | IP/rete destinazione | `-d 10.0.0.5` |
| `--dport <port>` | Porta destinazione (richiede `-p tcp` o `-p udp`) | `--dport 22`, `--dport 80:90` |
| `--sport <port>` | Porta sorgente | `--sport 443` |
| `-m multiport --dports` | Più porte in un'unica regola | `-p tcp -m multiport --dports 80,443` |
| `-i <iface>` | Interfaccia di ingresso (`INPUT`, `FORWARD`, `PREROUTING`) | `-i lo`, `-i eth0` |
| `-o <iface>` | Interfaccia di uscita (`OUTPUT`, `FORWARD`, `POSTROUTING`) | `-o eth1` |
| `--syn` | Solo pacchetti TCP con `SYN=1, ACK=0` | `-p tcp --syn` |
| `-m state --state` | Stato connessione **(sintassi slide del prof)** | `-m state --state RELATED,ESTABLISHED` |
| `-m conntrack --ctstate` | Stato connessione *(variante moderna equivalente)* | `-m conntrack --ctstate ESTABLISHED,RELATED` |
| `-m limit --limit` | Rate limiting (anti-DoS / anti-scan) | `-m limit --limit 10/min` |
| `-m mac --mac-source` | Filtro su MAC address sorgente | `-m mac --mac-source AA:BB:CC:DD:EE:FF` |
| `-m iprange --src-range` | Intervallo di IP | `-m iprange --src-range 192.168.1.10-192.168.1.20` |

### 11.4 Regole pratiche, ordine delle regole e blocco SSH

#### Come funziona l'ordine in `iptables` (policy `-P` vs regole `-A`)
Bisogna distinguere **due cose**:
1. **Ordine tra le policy (`-P`) e le regole (`-A`)**:
   - L'output di `iptables-save` (visto nelle slide) stampa *sempre* prima le policy (`:INPUT DROP`, `:FORWARD ACCEPT`, `:OUTPUT ACCEPT`) e poi le regole (`-A`), ma è solo il formato di stampa.
   - Quando lanci i comandi `iptables` uno alla volta (a mano o da script), **metti sempre `-P INPUT DROP` per ULTIMO**: se lo mettessi prima mentre sei collegato via SSH, chiuderesti subito il traffico in ingresso prima di aver aggiunto `RELATED,ESTABLISHED` / porta 22 e **verresti buttato fuori da SSH all'istante**.
   - A esecuzione finita il risultato nel kernel è **identico**: la policy di default (`-P`) scatta *sempre* solo se nessuna regola `-A` ha fatto match (e `sudo iptables-save` mostrerà comunque `:INPUT DROP` in cima).
2. **Ordine tra le regole `-A` dentro la stessa catena**:
   - Qui **l'ordine è fondamentale**: `iptables` legge le regole **dall'alto verso il basso e vince la PRIMA che fa match** *(al contrario di `sudoers`, dove vince l'ultima!)*.
   - Se tutte le regole `-A` sono `-j ACCEPT`, invertirle non cambia *cosa* passa (mettere `lo` e `RELATED,ESTABLISHED` in cima è solo più veloce).
   - Se invece mescoli `ACCEPT` e `DROP` nella stessa catena, un `DROP` generico messo sopra un `ACCEPT` specifico blocca il pacchetto prima che arrivi all'`ACCEPT`.

#### Checklist operativa sicura
1. **Ordine sicuro per applicare o resettare le regole (senza bloccare SSH)**:
   1. Prima ripristina `-P INPUT ACCEPT` e `-P OUTPUT ACCEPT` se devi resettare, poi `-F`.
   2. Inserisci tutte le regole `ACCEPT` (loopback, `RELATED,ESTABLISHED`, SSH, servizi...).
   3. Verifica con `iptables -L -n -v`.
   4. **Per ultimo** imposta `-P INPUT DROP` (e/o `-P OUTPUT DROP`, `-P FORWARD DROP`).
2. **Permetti sempre il traffico su loopback (`lo`)**: `lo` è l'interfaccia interna `127.0.0.1` (non entra traffico esterno, quindi è sicuro al 100%); senza di essa, con `INPUT DROP` si bloccano servizi locali (DNS locale, DB, IPC, test su `127.0.0.1`):

   ```bash
   sudo iptables -A INPUT -i lo -j ACCEPT
   sudo iptables -A OUTPUT -o lo -j ACCEPT
   ```

3. **Differenza tra `INPUT` e `OUTPUT` quando blocchi la navigazione**:
   - Se `OUTPUT` ha policy `ACCEPT`, gli utenti locali possono uscire verso Internet.
   - Se devi bloccare la navigazione in uscita mantenendo attivo un webserver locale (porte 80/443), imposti `OUTPUT DROP` ma consenti `-A OUTPUT -m state --state RELATED,ESTABLISHED -j ACCEPT` così il webserver può *rispondere* alle richieste in ingresso senza che nessuno sulla macchina possa aprire *nuove* connessioni verso Internet.

### 11.5 Pattern Classici dalle Slide (Host, DMZ, Transparent Proxy — pronti come script Bash)

#### A. Configurazione base di un host (slide `071`)
Blocca tutto in ingresso tranne le risposte alle connessioni iniziate dall'host stesso (e loopback). *(Architettura classica intranet/host protetto da Internet, slide `080`)*:

![Architettura firewall base e intranet](./img/firewall_base_intranet.png)

```bash
#!/bin/bash
# Reset sicuro (prima ACCEPT, poi flush)
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

# Regole consentite in ingresso
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT

# Policy di default (sempre per ultime!)
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
```

*(Nota: la variante moderna equivalente usa `-m conntrack --ctstate ESTABLISHED,RELATED` al posto di `-m state --state RELATED,ESTABLISHED`.)*

#### B. Firewall con DMZ (slide `071` e `080`)
Scenario con 3 interfacce sul firewall: `eth0` = Intranet, `eth1` = DMZ, `eth2` = Internet.

![Architettura Firewall con DMZ](./img/firewall_dmz_architettura.png)

![Matrice di policy Intranet e DMZ](./img/firewall_dmz_policy.png)

Policy dalla matrice delle slide:
- Intranet (`eth0`) → DMZ (`eth1`): permesso (`NEW`)
- Intranet (`eth0`) → Internet (`eth2`): permesso (`NEW`)
- Internet (`eth2`) → DMZ (`eth1`): permesso (`NEW`, idealmente ristretto alle sole porte dei servizi esposti es. 80/443)
- Tutte le risposte: permesse tramite `RELATED,ESTABLISHED`
- Tutto il resto (es. Internet → Intranet, DMZ → Intranet): **bloccato** (`FORWARD DROP`)

```bash
#!/bin/bash
# Reset sicuro della catena FORWARD
sudo iptables -P FORWARD ACCEPT
sudo iptables -F FORWARD

# Regole della matrice DMZ (slide 071)
sudo iptables -A FORWARD -i eth0 -o eth1 -m state --state NEW -j ACCEPT
sudo iptables -A FORWARD -i eth0 -o eth2 -m state --state NEW -j ACCEPT
sudo iptables -A FORWARD -i eth2 -o eth1 -m state --state NEW -j ACCEPT
sudo iptables -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT

# Policy di default per il traffico di passaggio
sudo iptables -P FORWARD DROP
```

*(Per restringere Internet → DMZ solo al webserver 80/443, sostituisci la riga `eth2 -> eth1` con due righe che aggiungono `-p tcp --dport 80` e `-p tcp --dport 443`.)*

#### C. Transparent Web Proxy con Netfilter (esercizio citato in slide `085`)
Per intercettare il traffico HTTP (porta 80) proveniente dalla rete interna (`eth0`) e redirigerlo trasparentemente verso un proxy locale (es. Squid sulla porta `3128`) *(la slide `085` non ha uno schema grafico, quindi ecco il flusso)*:

```mermaid
flowchart LR
    C["Client Intranet (eth0)\nHTTP :80"] --> FW["Firewall / Gateway\n-t nat PREROUTING\nREDIRECT :80 -> :3128"]
    FW --> P["Proxy locale (Squid)\nPorta :3128"]
    P --> I["Internet\nWebserver :80"]
```

```bash
#!/bin/bash
sudo iptables -t nat -F PREROUTING
sudo iptables -t nat -A PREROUTING -i eth0 -p tcp --dport 80 -j REDIRECT --to-port 3128
```

### 11.6 Script Bash pronti per i moduli estesi (`-m mac`, `limit`, `iprange`, `multiport`, `conntrack`, `ICMP`/`REJECT`)

Tutti i moduli estesi elencati dal professore nella slide `071_Network-Firewalling-Netfilter.pdf`, pronti come **script `.sh` completi** da consegnare all'esame (sempre con reset sicuro, loopback, `RELATED,ESTABLISHED` e policy `DROP` per ultima).

#### 1) Modulo `-m mac` — Filtrare per indirizzo MAC (Livello 2)
*(Funziona solo sulle catene `INPUT`, `FORWARD` e `PREROUTING`, mai in `OUTPUT`.)*

- **Permettere SSH solo da un MAC specifico (bloccando tutto il resto)**:

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -m mac --mac-source AA:BB:CC:DD:EE:FF -m state --state NEW -j ACCEPT

sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

- **Bloccare tutto il traffico proveniente da un MAC specifico (lasciando passare il resto)**:

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -m mac --mac-source AA:BB:CC:DD:EE:FF -j DROP
```

#### 2) Modulo `-m iprange` — Filtrare per intervallo di IP (esempio delle slide: `192.168.1.13-192.168.2.19`)
*(Utile quando l'intervallo di IP non corrisponde a una singola subnet CIDR `/24`; usa `--src-range` per sorgente e `--dst-range` per destinazione.)*

- **Permettere SSH (o webserver) solo da un intervallo di IP**:

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -m iprange --src-range 192.168.1.13-192.168.2.19 -m state --state NEW -j ACCEPT

sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

- **Bloccare un intervallo di IP in uscita (es. impedire l'accesso a un range di server)**:

```bash
#!/bin/bash
sudo iptables -A OUTPUT -m iprange --dst-range 192.168.1.13-192.168.2.19 -j DROP
```

#### 3) Modulo `-m limit` — Rate Limiting (anti-DoS, anti-ping-flood, anti-bruteforce / anti-scan)
*(Regola chiave: `-m limit` fa match **finché il traffico resta SOTTO la soglia**! Tutto ciò che supera il limite non matcha la regola `ACCEPT` e cade nella policy `DROP` — oppure in una regola `DROP` subito sotto. Unità: `/s`, `/minute`, `/hour`, `/day`; `--limit-burst` è il picco iniziale consentito.)*

- **Anti-ping-flood (`ICMP`) + anti-bruteforce SSH (`max 5 nuove connessioni/minuto`)**:

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT

# Permetti al massimo 1 ping/secondo (con picco iniziale di 4); i ping in eccesso vanno in DROP
sudo iptables -A INPUT -p icmp --icmp-type echo-request -m limit --limit 1/s --limit-burst 4 -j ACCEPT

# Permetti nuove connessioni SSH con limite di frequenza (anti brute-force / anti scan)
sudo iptables -A INPUT -p tcp --dport 22 -m state --state NEW -m limit --limit 5/minute --limit-burst 5 -j ACCEPT

sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

- **Anti-SYN-flood su webserver (porta 80/443 con `--syn` + `-m limit`)**:

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -m state --state NEW -j ACCEPT
sudo iptables -A INPUT -p tcp -m multiport --dports 80,443 --syn -m limit --limit 20/s --limit-burst 50 -j ACCEPT

sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

#### 4) Modulo `-m multiport` — Più porte in un'unica regola
*(Richiede `-p tcp` o `-p udp` prima di `-m multiport`; accetta liste separate da virgola come `22,80,443` o intervalli `8000:8080`.)*

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp -m multiport --dports 22,80,443 -m state --state NEW -j ACCEPT

sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

#### 5) Stato `INVALID`, `ICMP` (ping) e target `REJECT` vs `DROP`
- Scartare subito i pacchetti malformati (`INVALID`), bloccare i ping rispondendo con errore (`REJECT`) oppure silenziosamente (`DROP`):

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m state --state INVALID -j DROP
sudo iptables -A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -m state --state NEW -j ACCEPT

# Esempio REJECT esplicito sui ping (invia ICMP unreachable invece di far andare in timeout)
sudo iptables -A INPUT -p icmp --icmp-type echo-request -j REJECT

sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

#### 6) Modulo `-m conntrack` — Variante moderna di `-m state` (citato in slide `071`)
Identico a `-m state --state`, sostituendo `-m state --state` con `-m conntrack --ctstate`:

```bash
#!/bin/bash
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
sudo iptables -F

sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m conntrack --ctstate INVALID -j DROP
sudo iptables -A INPUT -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW -j ACCEPT

sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

### 11.7 Salvataggio e Persistenza delle Regole su Debian 13

Le regole `iptables` vivono **solo in RAM** e spariscono al riavvio se non vengono salvate!

#### Salvataggio e ripristino manuale (citati nelle slide)

```bash
sudo iptables-save | sudo tee /etc/iptables.rules > /dev/null   # salva configurazione attuale su file
sudo iptables-restore < /etc/iptables.rules                     # ricarica da file
```

#### Persistenza automatica al boot su Debian (manuale)

```bash
sudo apt update && sudo apt install -y iptables-persistent
sudo netfilter-persistent save                 # salva in /etc/iptables/rules.v4 e rules.v6
sudo netfilter-persistent reload               # ricarica le regole salvate
```

#### Persistenza automatica al boot — versione da script Bash (non interattiva)
*(Senza `debconf-set-selections`, `apt install iptables-persistent` aprirebbe una schermata blu interattiva bloccando lo script!)*

```bash
#!/bin/bash
echo iptables-persistent iptables-persistent/autosave_v4 boolean true | sudo debconf-set-selections
echo iptables-persistent iptables-persistent/autosave_v6 boolean true | sudo debconf-set-selections
sudo DEBIAN_FRONTEND=noninteractive apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y iptables-persistent
sudo netfilter-persistent save
```

---

## 12. Script Bash automatizzati per l'esame: come funzionano e come si eseguono

All'esame pratico di Hardening consegnerai **un file `.sh` per ogni esercizio** che risolve il problema in modo **completamente automatico** (senza interventi manuali a tastiera), eseguito dalla home (`~`) dell'utente fornito (che ha `sudo NOPASSWD`).

### Cos'è, che estensione usa e come va scritto uno script Bash
Uno script Bash è un normale file di testo che contiene i comandi Linux che digiteresti a mano nel terminale, eseguiti uno dopo l'altro dall'alto verso il basso.

- **Estensione**: per convenzione si usa **`.sh`** (es. `es1.sh`, `esercizio1.sh`). Su Linux l'estensione non è obbligatoria per il kernel (contano la prima riga `#!/bin/bash` e il permesso `+x`), ma usarla è lo standard e rende chiaro il file.
- **Fine riga**: usa sempre fine riga Unix (**`LF`**, default su Linux/VS Code). Se un file arriva da Windows con `CRLF`, Linux dà errore `bad interpreter: /bin/bash^M`; si ripara con `sed -i 's/\r$//' es1.sh`.
- **Regole di scrittura per l'esame**:
  - Inizia sempre con `#!/bin/bash` (prima riga) e `set -euo pipefail` (seconda riga).
  - Metti sempre `sudo` davanti ai comandi amministrativi (lo script viene lanciato dalla home `~` dell'utente fornito, che ha `sudo NOPASSWD`).
  - Metti sempre le variabili tra doppi apici (`"$UTENTE"`, `"$FILE"`) per evitare errori se contengono spazi.
  - Non usare mai comandi interattivi (`nano`, `vim`, `visudo` senza `-c`, `passwd`, `apt install` senza `-y`).

Struttura minima di ogni script:

```bash
#!/bin/bash
set -euo pipefail

# I commenti iniziano con #
echo "Avvio configurazione..."
```

Significato delle prime 2 righe:
- **`#!/bin/bash`** (*shebang*): dice al sistema operativo di eseguire il file usando `/bin/bash`. Deve essere sempre la **prima riga** del file.
- **`set -euo pipefail`** (consigliata):
  - `-e`: ferma subito lo script se un comando restituisce errore (evita di continuare su uno stato rotto).
  - `-u`: segnala errore se usi una variabile non definita (es. errore di battitura nel nome).
  - `-o pipefail`: intercetta gli errori anche dentro una pipe (`cmd1 | cmd2`).
  *(Nota: se un comando può fallire "normalmente" — es. `grep` che non trova nulla — aggiungi `|| true` in fondo alla riga.)*

### Come creare, rendere eseguibile ed eseguire uno script

```bash
# 1. Creare o modificare il file (sull'host in VS Code/editor, oppure nella VM con nano)
nano es1.sh

# 2. Dare il permesso di esecuzione (+x)
chmod +x es1.sh

# 3. Eseguirlo dalla directory corrente
./es1.sh

# Alternativa che funziona anche senza chmod +x:
bash es1.sh

# 4. Controllare se lo script è terminato senza errori (exit code)
echo $?    # 0 = tutto OK, diverso da 0 = c'è stato un errore
```

> **Perché serve `./es1.sh` e non solo `es1.sh`?** Per sicurezza Linux non include la cartella corrente (`.`) nella variabile `$PATH`: scrivendo `./es1.sh` specifichi esplicitamente il percorso relativo del file nella cartella attuale.

### Regola d'oro per l'esame: ZERO comandi interattivi!
Dentro uno script **non puoi usare** `visudo` (per aprire l'editor), `nano`, `vim`, `passwd` o `apt install` senza `-y`: lo script si bloccherebbe in attesa di input umano!

#### Esempio pratico — Esercizio 1 (`sudo` solo per `nmap`) come script Bash
Invece di lanciare `sudo visudo -f ...` a mano, nello script scrivi il file in `/etc/sudoers.d/` con `tee`, imposti i permessi `440` e verifichi la sintassi con `visudo -cf`:

```bash
#!/bin/bash
set -euo pipefail

# (Opzionale) Assicura che nmap sia installato senza chiedere conferme
sudo DEBIAN_FRONTEND=noninteractive apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y nmap

# (Opzionale) Se l'utente mario è nel gruppo sudo, rimuovilo così non resta admin
sudo gpasswd -d mario sudo 2>/dev/null || true

# Scrive la regola in /etc/sudoers.d/ senza aprire alcun editor interattivo
echo "mario ALL=(root) /usr/bin/nmap" | sudo tee /etc/sudoers.d/mario-nmap > /dev/null
sudo chmod 440 /etc/sudoers.d/mario-nmap

# Controlla la sintassi (se è sbagliata visudo -cf esce con errore e lo script si ferma)
sudo visudo -cf /etc/sudoers.d/mario-nmap
```

*(Versione ancora più prudente per `sudoers`: scrivi prima in `/tmp/mario-nmap`, valida con `sudo visudo -cf /tmp/mario-nmap`, e solo se valido installalo con `sudo install -m 440 -o root -g root /tmp/mario-nmap /etc/sudoers.d/mario-nmap && rm -f /tmp/mario-nmap` — così in caso di errore di sintassi non lasci mai un file rotto in `/etc/sudoers.d/`!)*

### Mattoncini Bash essenziali da avere sempre sotto mano

- **Variabili** (nessuno spazio attorno a `=`!):

  ```bash
  UTENTE="mario"
  echo "Configuro $UTENTE"
  ```

- **Scrivere un file multi-riga come root (heredoc + `sudo tee`)** — sostituisce `nano`:

  ```bash
  cat << 'EOF' | sudo tee /etc/systemd/system/demo.service > /dev/null
  [Unit]
  Description=Servizio di esempio
  [Service]
  ExecStart=/usr/bin/python3 -m http.server 8080 --bind 127.0.0.1
  [Install]
  WantedBy=multi-user.target
  EOF
  ```

  *(Usando `'EOF'` tra apici singoli, eventuali `$variabili` dentro il testo NON vengono espanse; con `EOF` senza apici invece sì. Usa `tee -a` invece di `tee` per aggiungere in fondo al file senza sovrascriverlo.)*

  **Alternativa più semplice con `echo` su più righe** (senza `<< 'EOF'`, purché il testo interno non contenga apici singoli `'`):

  ```bash
  echo '[Unit]
  Description=Servizio di esempio
  [Service]
  ExecStart=/usr/bin/python3 -m http.server 8080 --bind 127.0.0.1
  [Install]
  WantedBy=multi-user.target' | sudo tee /etc/systemd/system/demo.service
  ```

- **Modificare una riga in un file esistente (`sed -i`)** — sostituisce `nano`:

  ```bash
  sudo sed -i 's/^# minlen = .*/minlen = 8/' /etc/security/pwquality.conf
  ```

- **Impostare una password senza prompt (`chpasswd`)** — sostituisce `passwd`:

  ```bash
  echo "mario:Password!123" | sudo chpasswd
  ```

- **Redirect e concatenazione**:
  - `> /dev/null`: nasconde l'output normale (`stdout`), es. per non stampare a video ciò che scrive `tee`.
  - `2>/dev/null`: nasconde gli errori (`stderr`).
  - `cmd1 && cmd2`: esegue `cmd2` solo se `cmd1` ha avuto successo.
  - `cmd1 || true`: impedisce a `set -e` di fermare lo script se `cmd1` fallisce in modo innocuo.
  - `$(comando)`: *command substitution*, salva l'output di un comando dentro una variabile (es. `NMAP_PATH=$(which nmap)`).

---

## 13. Client HTTP da terminale senza `requests`: `curl`, `wget` e Python `urllib`

Se in laboratorio `python3-requests` non fosse installato o preferissi interagire con un endpoint HTTP direttamente da terminale, puoi fare **tutte le stesse operazioni** usando `curl`, `wget` o la libreria standard Python `urllib.request` (sempre presente in Python 3 senza alcuna installazione).

### 13.1 Tabella rapida: Python `requests` ↔ `curl` ↔ `wget`

| Operazione HTTP | Python `requests` | `curl` | `wget` |
|---|---|---|---|
| Semplice `GET` | `requests.get(url)` | `curl -s "$URL"` | `wget -qO- "$URL"` |
| `GET` con query string | `requests.get(url, params={'a': '1'})` | `curl -s -G --data-urlencode "a=1" "$URL"` | `wget -qO- "$URL?a=1"` |
| Header personalizzato | `headers={'X-Key': 'val'}` | `curl -s -H "X-Key: val" "$URL"` | `wget -qO- --header="X-Key: val" "$URL"` |
| Header `Accept` | `headers={'Accept': 'application/xml'}` | `curl -s -H "Accept: application/xml" "$URL"` | `wget -qO- --header="Accept: application/xml" "$URL"` |
| Cookie manuale | `cookies={'role': 'user'}` | `curl -s -b "role=user" "$URL"` | `wget -qO- --header="Cookie: role=user" "$URL"` |
| Sessione (salva/invia cookie) | `s = requests.Session()` | `-c cookies.txt` (salva) e `-b cookies.txt` (invia) | `--save-cookies c.txt` e `--load-cookies c.txt` |
| Metodo `HEAD` | `requests.head(url)` | `curl -sI "$URL"` | `wget --spider -S "$URL"` |
| `POST` form (`x-www-form-urlencoded`) | `requests.post(url, data={'k': 'v'})` | `curl -s -X POST -d "k=v" "$URL"` | `wget -qO- --post-data="k=v" "$URL"` |
| `POST` con body JSON | `requests.post(url, json={'k': 'v'})` | `curl -s -X POST -H "Content-Type: application/json" -d '{"k":"v"}' "$URL"` | `wget -qO- --header="Content-Type: application/json" --post-data='{"k":"v"}' "$URL"` |
| Metodo `OPTIONS` | `requests.options(url)` | `curl -si -X OPTIONS "$URL"` | *(usa `curl`)* |
| **NON** seguire redirect (`302`) | `allow_redirects=False` | **default di `curl`!** *(usa `-L` per seguirli)* | `wget -qO- --max-redirect=0 "$URL"` |
| Vedere status + header risposta | `r.status_code`, `r.headers` | `curl -si "$URL"` (o `-v` verbose) | `wget -S -qO- "$URL"` |
| Misurare tempo di risposta | `time.perf_counter()` | `curl -s -o /dev/null -w "%{time_total}\n" "$URL"` | *(usa `curl`)* |

### 13.2 Comandi `curl` pronti all'uso

*(Flag utili di `curl`: `-s` silenzioso senza barra di avanzamento, `-i` include gli header di risposta sopra al body, `-v` mostra tutta la richiesta e risposta HTTP, `-L` segue i redirect `301`/`302`, `-k` ignora certificati HTTPS self-signed, `--max-time 5` imposta timeout.)*

```bash
URL="http://127.0.0.1:8080"

# 1. GET semplice e GET con parametri (query string)
curl -s "$URL/"
curl -s "$URL/search?q=ciao&page=1"
curl -s -G --data-urlencode "q=testo con spazi" "$URL/search"

# 2. Header personalizzati (es. Accept, Authorization, X-Custom)
curl -s -H "Accept: application/json" "$URL/api/data"
curl -s -H "Authorization: Bearer <TOKEN>" "$URL/api/profile"

# 3. Cookie manuali
curl -s -b "session=abc123; tema=dark" "$URL/dashboard"

# 4. Sessione persistente (salva i cookie ricevuti al login e riutilizzali dopo)
curl -s -c cookies.txt -X POST -d "user=mario&pass=Test123" "$URL/login"
curl -s -b cookies.txt "$URL/area-riservata"

# 5. HEAD e OPTIONS (mostra header di risposta e metodi consentiti)
curl -sI "$URL/"
curl -si -X OPTIONS "$URL/"

# 6. POST tradizionale (form) e POST con JSON
curl -s -X POST -d "chiave1=valore1&chiave2=valore2" "$URL/submit"
curl -s -X POST -H "Content-Type: application/json" -d '{"username":"mario","id":1}' "$URL/api/register"

# 7. Upload file multipart (equivalente a requests.post(..., files=...))
curl -s -X POST -F "file=@documento.txt" "$URL/upload"

# 8. Redirect: di default curl NON segue i 302 (perfetto per leggere il body prima del redirect!)
curl -si "$URL/redirect"        # mostra 302 + header Location + eventuale body nascosto
curl -sL "$URL/redirect"        # segue automaticamente i redirect

# 9. Estrarre solo status code o tempo di risposta (utile in script Bash)
curl -s -o /dev/null -w "status=%{http_code} size=%{size_download} time=%{time_total}s\n" "$URL/"
```

### 13.3 Comandi `wget` essenziali

```bash
# Stampa la pagina su stdout (-q = quiet, -O - = scrivi su stdout invece di salvare su file)
wget -qO- "http://127.0.0.1:8080/"

# Mostra anche gli header HTTP della risposta (-S = --server-response)
wget -S -qO- "http://127.0.0.1:8080/"

# Scaricare un file in locale
wget "http://127.0.0.1:8080/risorsa.txt"

# Con header, cookie e POST
wget -qO- --header="Accept: application/xml" "http://127.0.0.1:8080/"
wget -qO- --header="Cookie: session=abc" --post-data="a=1&b=2" "http://127.0.0.1:8080/form"

# Sessione con salvataggio cookie e senza seguire redirect
wget -qO- --save-cookies cookies.txt --keep-session-cookies --post-data="user=mario&pass=123" "http://127.0.0.1:8080/login"
wget -qO- --load-cookies cookies.txt "http://127.0.0.1:8080/home"
wget -S -qO- --max-redirect=0 "http://127.0.0.1:8080/redirect"
```

### 13.4 Piano B in Python senza librerie esterne: `urllib.request`

Se devi scrivere uno script Python ma sulla macchina manca `requests` (e non puoi installarlo), usa la libreria standard di Python 3 (`urllib.request`, `urllib.parse`, `http.cookiejar`, `json` — **zero dipendenze esterne**):

```python
import json
import urllib.request
import urllib.parse
import http.cookiejar

# Opener con gestione automatica dei cookie (equivalente a requests.Session())
cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

# 1. GET semplice con header custom
req = urllib.request.Request(
    "http://127.0.0.1:8080/api?id=1",
    headers={"Accept": "application/json", "X-Custom": "valore"}
)
with opener.open(req, timeout=10) as resp:
    print(resp.status, dict(resp.headers))
    print(resp.read().decode("utf-8", errors="replace"))

# 2. POST form (x-www-form-urlencoded)
form_data = urllib.parse.urlencode({"user": "mario", "pass": "Test123"}).encode()
req_form = urllib.request.Request("http://127.0.0.1:8080/login", data=form_data, method="POST")
with opener.open(req_form, timeout=10) as resp:
    print(resp.read().decode("utf-8", errors="replace"))

# 3. POST JSON
json_data = json.dumps({"username": "mario", "id": 1}).encode()
req_json = urllib.request.Request(
    "http://127.0.0.1:8080/api/data",
    data=json_data,
    headers={"Content-Type": "application/json"},
    method="POST"
)
with opener.open(req_json, timeout=10) as resp:
    print(json.loads(resp.read().decode()))
```
