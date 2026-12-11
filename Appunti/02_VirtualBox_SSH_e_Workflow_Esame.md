# Guida Rapida: VirtualBox, SSH e Workflow per l'Esame di Hardening

Riferimento pratico per:
1. Collegarti via SSH alla tua VM Debian 13 a casa (Arch Linux)
2. Importare, avviare e collegarti alla VM fornita dal professore all'esame in laboratorio Campus
3. Scrivere, trasferire e testare gli **script bash automatizzati** usando gli **snapshot** di VirtualBox

---

## Indice

1. [Connessione SSH e SCP alla tua VM a casa](#1-connessione-ssh-e-scp-alla-tua-vm-a-casa)
    - [Configurazione iniziale della VM (sudo NOPASSWD e snapshot)](#configurazione-iniziale-della-vm-sudo-nopasswd-e-snapshot)
2. [All'esame: avviare la VM del prof e connettersi via SSH](#2-allesame-avviare-la-vm-del-prof-e-connettersi-via-ssh)
3. [Troubleshooting SSH rapido](#3-troubleshooting-ssh-rapido)
4. [Gestione Snapshot e comandi VirtualBox utili](#4-gestione-snapshot-e-comandi-virtualbox-utili)
5. [Workflow esame: scrivere e testare gli script Bash automatizzati](#5-workflow-esame-scrivere-e-testare-gli-script-bash-automatizzati)
6. [Conversione comandi interattivi in comandi per script Bash](#6-conversione-comandi-interattivi-in-comandi-per-script-bash)

---

## 1. Connessione SSH e SCP alla tua VM a casa

Con la configurazione **NAT + Port Forwarding** (`127.0.0.1:2222 → 22`) impostata su VirtualBox:

```bash
# Collegarsi via SSH dal terminale del tuo Arch
ssh -p 2222 <utente>@127.0.0.1

# Variante "usa e getta" (ignora errori di fingerprint dopo un ripristino snapshot)
ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p 2222 <utente>@127.0.0.1
```

### Trasferire file e script con `scp` (dal terminale dell'host)
> Attenzione alle maiuscole: `ssh` usa **`-p`** minuscola, `scp` usa **`-P`** maiuscola!

```bash
# Copiare uno script dall'host dentro la home della VM
scp -P 2222 es1.sh <utente>@127.0.0.1:~/

# Copiare un'intera cartella dall'host alla VM
scp -P 2222 -r ./miei_script <utente>@127.0.0.1:~/

# Copiare uno script dalla VM all'host (es. per salvarlo prima di ripristinare lo snapshot!)
scp -P 2222 <utente>@127.0.0.1:~/es1.sh ./
```

### Comodo: scorciatoia in `~/.ssh/config` (sull'host)
Se vuoi collegarti scrivendo semplicemente `ssh vm` e copiare con `scp es1.sh vm:~/`, aggiungi al tuo `~/.ssh/config`:

```sshconfig
Host vm
    HostName 127.0.0.1
    Port 2222
    User <utente>
    StrictHostKeyChecking no
    UserKnownHostsFile /dev/null
```

### Configurazione iniziale della VM (sudo NOPASSWD e snapshot)

Per preparare la tua VM Debian 13 a casa in modo identico a quella d'esame (e capire esattamente cosa fa ogni comando, visto che gli stessi meccanismi tornano utili negli script d'esame):

#### 1) Abilitare `sudo NOPASSWD` per il tuo utente

```bash
echo "$USER ALL=(ALL) NOPASSWD: ALL" | sudo tee /etc/sudoers.d/$USER-nopasswd
sudo chmod 440 /etc/sudoers.d/$USER-nopasswd
sudo visudo -c
```

Come funziona pezzo per pezzo:
- `echo "$USER ALL=(ALL) NOPASSWD: ALL"`: genera la regola di `sudoers`:
  - `$USER`: variabile di shell che contiene lo username corrente (es. `studente`).
  - primo `ALL`: regola valida su qualsiasi host.
  - `(ALL)`: permette di eseguire comandi come qualsiasi utente (incluso `root`).
  - `NOPASSWD:`: non chiede la password quando si invoca `sudo` (indispensabile per eseguire script bash automatizzati).
  - ultimo `ALL`: permette di eseguire qualsiasi comando.
- `| sudo tee /etc/sudoers.d/$USER-nopasswd`:
  - **Perché `| sudo tee` e NON `sudo echo ... > /etc/sudoers.d/...`?** Perché il redirect `>` viene aperto dalla tua shell *non privilegiata* prima che `sudo` venga eseguito, generando `Permission denied`. Con la pipe `| sudo tee <file>` invece è `tee` (che gira come `root`) ad aprire e scrivere il file di sistema. *(Questo pattern è fondamentale anche negli script d'esame ogni volta che devi scrivere file in `/etc/`!)*
  - **Perché in `/etc/sudoers.d/` invece di `/etc/sudoers`?** Perché `/etc/sudoers` include automaticamente tutti i file dentro `/etc/sudoers.d/` (`@includedir`), quindi creare un file separato è più pulito e riduce il rischio di corrompere il file principale.
- `sudo chmod 440 /etc/sudoers.d/$USER-nopasswd`:
  - `sudo` rifiuta o ignora i file in `/etc/sudoers.d/` se hanno permessi troppo permissivi (es. scrivibili da altri): richiede `0440` (`-r--r-----`, sola lettura per `root` e gruppo `root`).
- `sudo visudo -c`:
  - Verifica (`-c` = check) la sintassi di `/etc/sudoers` e di tutti i file in `/etc/sudoers.d/` senza aprire l'editor. Usalo sempre dopo aver creato/modificato regole sudoers (anche dentro gli script con `sudo visudo -cf /etc/sudoers.d/nomefile`).

#### 2) Spegnere in modo pulito e creare lo snapshot `Base_Pulita`

```bash
sudo poweroff
```

- `sudo poweroff`: spegne la VM in modo pulito (chiude i processi e fa il flush del filesystem su disco, evitando corruzioni).
- **Perché fare lo snapshot a VM spenta**: VirtualBox salva solo lo stato pulito del disco (snapshot velocissimo e leggero, senza dover salvare l'intera RAM). Da VirtualBox → **Istantanee (Snapshots) → Cattura** → `Base_Pulita`.

---

## 2. All'esame: avviare la VM del prof e connettersi via SSH

### Passo 1 — Importare / Aprire la VM in VirtualBox
A seconda del formato fornito dal professore:
- **File `.ova` / `.ovf`**: VirtualBox → **File → Importa applicazione virtuale (Import Appliance)** → seleziona il file → Importa.
- **Cartella con `.vbox` + `.vdi`**: VirtualBox → **Macchina → Aggiungi (Add)** → seleziona il file `.vbox`.
- **Solo disco `.vdi` / `.vmdk`**: VirtualBox → **Nuova** → Tipo `Linux`, Versione `Debian (64-bit)` → alla scelta del disco seleziona **"Usa un file di disco fisso virtuale esistente"** e scegli il `.vdi` del prof.

### Passo 2 — Fare subito un backup pulito PRIMA di fare modifiche!
- **Metodo 1 (Snapshot, consigliato)**: in VirtualBox seleziona la VM → **Istantanee (Snapshots) → Cattura (Take)** → chiamala `Base_Pulita`.
- **Metodo 2 (Copia del disco, suggerito dal prof)**: prima di avviare la VM, fai una copia del file `.vdi` in un'altra cartella:

  ```bash
  cp /percorso/vm/disco.vdi ~/disco_backup.vdi
  ```

### Passo 3 — Capire come collegarsi via SSH alla VM del prof
Controlla le impostazioni di rete della VM in **Impostazioni → Rete → Scheda 1** (in VirtualBox 7 passa in modalità **`Expert`** in alto a sinistra se non vedi *Port Forwarding*):

#### Caso A — Scheda su **NAT** (il più comune)
1. Controlla **Avanzate → Inoltro delle porte (Port Forwarding)**:
   - Se esiste già una regola con porta guest `22`, guarda qual è la **Host Port** (es. `2222`) e collegati con:

     ```bash
     ssh -p <HOST_PORT> <utente_prof>@127.0.0.1
     ```

   - Se **non c'è nessuna regola**, aggiungila tu in 10 secondi (puoi farlo anche a VM già accesa dal menu in alto della VM: **Dispositivi → Rete → Impostazioni di rete → Avanzate → Port Forwarding**):
     - Name: `SSH` | Protocol: `TCP` | Host IP: `127.0.0.1` | Host Port: `2222` | Guest IP: *(vuoto)* | Guest Port: `22`
     - Poi dal terminale del PC di laboratorio:

       ```bash
       ssh -p 2222 <utente_prof>@127.0.0.1
       ```

#### Caso B — Scheda su **Host-Only (Scheda solo host)** o **Bridged (Scheda con bridge)**
1. Apri la finestra della VM, fai login con le credenziali fornite e trova l'IP della VM:

   ```bash
   ip -br a
   # oppure:
   hostname -I
   ```

   *(Cerca un IP tipo `192.168.56.x` per Host-Only o l'IP di rete locale per Bridged; ignora `127.0.0.1` e `10.0.2.15`.)*
2. Dal terminale del PC di laboratorio collegati direttamente sulla porta standard `22`:

   ```bash
   ssh <utente_prof>@<IP_DELLA_VM>
   ```

   *(Per `scp` senza `-P`: `scp es1.sh <utente_prof>@<IP_DELLA_VM>:~/`.)*

### Scorciatoie utili sul terminale Linux in laboratorio
- **Copia** da terminale: `Ctrl + Shift + C`
- **Incolla** nel terminale: `Ctrl + Shift + V`
- **Liberare mouse/tastiera** se bloccati dentro la finestra VirtualBox: premi **`Ctrl destro`** (Host Key).

---

## 3. Troubleshooting SSH rapido

| Problema | Causa | Soluzione immediata |
|---|---|---|
| `Connection refused` | Il server SSH è fermo oppure la porta nel Port Forwarding è sbagliata. | Dentro la VM verifica: `sudo systemctl enable --now ssh` e `sudo ss -tulnp \| grep 22`. Controlla la regola `Host Port → 22` in VirtualBox. |
| `Connection timed out` | Un firewall (`iptables`) sta droppando i pacchetti o IP sbagliato. | Controlla l'IP (`ip -br a`) e le regole firewall nella VM (`sudo iptables -L -n -v`). |
| `WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!` | Hai cambiato VM o ripristinato una VM diversa sulla stessa porta `127.0.0.1:2222`. | Rimuovi la vecchia chiave con `ssh-keygen -R "[127.0.0.1]:2222"` (oppure per un IP normale `ssh-keygen -R <IP>`), poi riprova. |
| `Permission denied (publickey,password)` | Username o password errati, oppure `PasswordAuthentication no` in `sshd_config`. | Ricontrolla lo username esatto (`whoami` dentro la VM) e la password. |

---

## 4. Gestione Snapshot e comandi VirtualBox utili

### Da interfaccia grafica (GUI)
- **Creare snapshot**: seleziona la VM → menu VM → **Istantanee (Snapshots) → Cattura (Take)**.
- **Ripristinare snapshot**: spegni la VM → seleziona `Base_Pulita` → **Ripristina (Restore)** (togli la spunta *"Crea un'istantanea dello stato corrente"* se non vuoi salvare lo stato sporco) → **Avvia**.

### Da riga di comando (`VBoxManage`, opzionale)

```bash
VBoxManage list vms                                        # elenca tutte le VM
VBoxManage startvm "Debian13-Cyber" --type headless        # avvia senza finestra grafica (solo SSH)
VBoxManage controlvm "Debian13-Cyber" acpipowerbutton      # spegnimento pulito
VBoxManage controlvm "Debian13-Cyber" poweroff             # spegnimento forzato
VBoxManage snapshot "Debian13-Cyber" take "Base_Pulita"    # crea snapshot
VBoxManage snapshot "Debian13-Cyber" restore "Base_Pulita" # ripristina snapshot (a VM spenta)
```

---

## 5. Workflow esame: scrivere e testare gli script Bash automatizzati

Ricorda le regole della consegna del professore:
- **Uno script bash per ogni esercizio**, completamente automatizzato (zero input manuale durante l'esecuzione).
- Lo script viene eseguito **dalla home dell'utente fornito** (`~`), che ha **`sudo NOPASSWD`** già configurato → usa `sudo` davanti a tutti i comandi amministrativi.

### Ciclo di lavoro sicuro (per non perdere mai i tuoi script!)
1. **Scrivi e conserva sempre gli script sul PC host** (fuori dalla VM!), es. in una cartella `~/consegna/` sul computer di laboratorio: così quando ripristini lo snapshot della VM **non perdi nessuno script**!
2. Trasferisci lo script nella home della VM con `scp`:

   ```bash
   scp -P 2222 ~/consegna/es1.sh <utente>@127.0.0.1:~/
   ```

3. Entra via SSH, rendilo eseguibile e lancialo dalla home (`~`):

   ```bash
   ssh -p 2222 <utente>@127.0.0.1
   cd ~
   chmod +x es1.sh
   ./es1.sh
   ```

4. Verifica che l'esercizio sia risolto correttamente (test con utenti, `iptables -L -n -v`, `sudo -l -U ...`, ecc.).
5. **Test finale su VM vergine**: spegni la VM → **Ripristina lo snapshot `Base_Pulita`** → avvia → ricopia `es1.sh` → rilancialo da zero e verifica che funzioni senza errori al primo colpo!

### Template consigliato per ogni script di consegna

```bash
#!/bin/bash
set -euo pipefail

# I tuoi comandi qui (usando sudo dove necessario)
```

- `set -e`: interrompe lo script se un comando fallisce (utile per accorgerti subito di errori nei test).
- `set -u`: segnala errore se usi una variabile non definita.
- `set -o pipefail`: rileva errori anche dentro le pipe (`|`).

---

## 6. Conversione comandi interattivi in comandi per script Bash

Negli script consegnati **non puoi usare** `nano`, `vim`, `visudo` interattivo o `passwd` interattivo. Ecco le esatte controparti automatizzate pronte per Debian 13:

| Operazione | Comando interattivo (NO negli script) | Equivalente automatizzato (SÌ negli script) |
|---|---|---|
| Creare/sovrascrivere un file come root | `sudo nano /etc/percorso/file` | `cat << 'EOF' \| sudo tee /etc/percorso/file > /dev/null`<br>`contenuto...`<br>`EOF` |
| Aggiungere righe in fondo a un file | `sudo nano /etc/percorso/file` | `cat << 'EOF' \| sudo tee -a /etc/percorso/file > /dev/null`<br>`righe...`<br>`EOF` |
| Sostituire una riga in un file | `sudo nano /etc/file` | `sudo sed -i 's/^vecchio=.*/nuovo=valore/' /etc/file` |
| Configurare `sudoers` in sicurezza | `sudo visudo` | Scrivi con `sudo tee /etc/sudoers.d/regola`, poi `sudo chmod 440 /etc/sudoers.d/regola && sudo visudo -cf /etc/sudoers.d/regola` |
| Impostare password a un utente | `sudo passwd mario` | `echo "mario:Password!1" \| sudo chpasswd` |
| Installare pacchetti `apt` senza prompt | `sudo apt install pkg` | `DEBIAN_FRONTEND=noninteractive sudo apt-get update && DEBIAN_FRONTEND=noninteractive sudo apt-get install -y pkg` |
| Generare hash password GRUB | `grub-mkpasswd-pbkdf2` | `HASH=$(printf 'MyGrubPass\nMyGrubPass\n' \| grub-mkpasswd-pbkdf2 \| awk '/grub\.pbkdf2/{print $NF}')` |
| Salvare `iptables` senza prompt | `sudo apt install iptables-persistent` | `echo iptables-persistent iptables-persistent/autosave_v4 boolean true \| sudo debconf-set-selections`<br>`echo iptables-persistent iptables-persistent/autosave_v6 boolean true \| sudo debconf-set-selections`<br>`DEBIAN_FRONTEND=noninteractive sudo apt-get install -y iptables-persistent`<br>`sudo netfilter-persistent save` |
