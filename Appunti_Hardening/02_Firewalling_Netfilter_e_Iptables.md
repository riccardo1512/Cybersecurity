# Firewalling su Linux: Netfilter e `iptables`

Guida pratica completa basata sulle slide del corso (`071_Network-Firewalling-Netfilter.pdf`, `080_networkSecurity_firewalls_antiDDoS_HA.pdf`, `085_networkSecurity_proxy_nids_livelli_1e2.pdf`) e pensata per **Debian 12/13**.

---

## 1. Architettura di Linux Netfilter

**Netfilter** è il framework integrato nel kernel Linux che fornisce gli hook nello stack di rete per filtraggio pacchetti, firewall stateful e NAT.  
Su Debian 13, il comando `iptables` utilizza come backend moderno **`iptables-nft`** (sopra `nftables`), mantenendo la sintassi classica di `iptables`.

### Tabelle e Catene principali
| Tabella (`-t`) | Scopo | Catene di default |
|---|---|---|
| **`filter`** *(default)* | Filtraggio pacchetti (accetta/scarta) | `INPUT`, `OUTPUT`, `FORWARD` |
| **`nat`** | Traduzione indirizzi/porte (SNAT, DNAT, REDIRECT) | `PREROUTING`, `POSTROUTING`, `OUTPUT` |
| **`mangle`** | Modifica campi/marcatura pacchetti | `PREROUTING`, `INPUT`, `FORWARD`, `OUTPUT`, `POSTROUTING` |

### Flusso dei pacchetti nella tabella `filter`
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

- **`INPUT`**: traffico destinato alla macchina stessa (es. qualcuno si connette al nostro server SSH o webserver).
- **`OUTPUT`**: traffico generato dalla macchina stessa (es. un utente sulla macchina naviga su Internet, oppure il webserver invia la risposta HTTP al client).
- **`FORWARD`**: traffico che *attraversa* la macchina (quando fa da router/firewall tra più interfacce di rete, es. DMZ/Intranet).

### Target principali (`-j`)
- `ACCEPT`: fa passare il pacchetto.
- `DROP`: scarta silenziosamente il pacchetto (il mittente va in timeout).
- `REJECT`: scarta il pacchetto e invia un messaggio ICMP di errore al mittente.
- `<nome_catena>`: salta a una catena definita dall'utente.
- `RETURN`: ritorna alla catena chiamante.
- `REDIRECT` *(solo tabella `nat`)*: redirige il pacchetto su una porta locale (es. transparent proxy).

> Ogni catena di default ha una **policy di default** (`-P`), applicata se nessuna regola della catena ha fatto match. Le regole dentro una catena vengono valutate **in ordine dall'alto verso il basso** (first match wins).

---

## 2. Firewall Stateful e Connection Tracking

Un firewall **stateful** tiene traccia delle connessioni attive (tupla `<src_ip, src_port, dst_ip, dst_port>` per TCP/UDP, `<src_ip, dst_ip>` per ICMP) tramite i moduli `-m conntrack --ctstate` (moderno, consigliato) o `-m state --state` (classico, usato nelle slide).

| Stato | Significato |
|---|---|
| `NEW` | Primo pacchetto di una nuova connessione (es. TCP `SYN`, prima query DNS UDP). |
| `ESTABLISHED` | Pacchetto appartenente a una connessione già stabilita (sia in andata che in risposta). |
| `RELATED` | Nuova connessione correlata a una già stabilita (es. canali dati FTP, errori ICMP relativi a una connessione). |
| `INVALID` | Pacchetto malformato o non associabile ad alcuna connessione valida (spesso droppato). |

---

## 3. Riferimento Rapido ai Comandi `iptables`

### Gestione e Ispezione
```bash
sudo iptables -L -n -v --line-numbers     # elenca regole filter con contatori e numeri di riga (no DNS)
sudo iptables -t nat -L -n -v             # elenca regole della tabella nat
sudo iptables -S                          # stampa le regole nel formato dei comandi
sudo iptables -F                          # svuota (--flush) tutte le regole della tabella filter
sudo iptables -X                          # elimina eventuali catene utente vuote
sudo iptables -P INPUT DROP               # imposta policy di default di INPUT a DROP
sudo iptables -P INPUT ACCEPT             # imposta policy di default di INPUT a ACCEPT
```

### Inserimento e Rimozione Regole
```bash
sudo iptables -A INPUT ...                # append (aggiunge in fondo alla catena)
sudo iptables -I INPUT 1 ...              # insert (inserisce alla posizione 1, in cima!)
sudo iptables -D INPUT 3                  # delete (elimina la regola numero 3 della catena INPUT)
sudo iptables -D INPUT -p tcp --dport 80 -j ACCEPT   # elimina per specifica esatta
```

### Parametri di Match più usati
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
| `-m conntrack --ctstate` | Stato connessione (moderno) | `-m conntrack --ctstate ESTABLISHED,RELATED` |
| `-m state --state` | Stato connessione (sintassi slide) | `-m state --state RELATED,ESTABLISHED` |
| `-m limit --limit` | Rate limiting (anti-DoS / anti-scan) | `-m limit --limit 10/min` |
| `-m mac --mac-source` | Filtro su MAC address sorgente | `-m mac --mac-source AA:BB:CC:DD:EE:FF` |
| `-m iprange --src-range` | Intervallo di IP | `-m iprange --src-range 192.168.1.10-192.168.1.20` |

---

## 4. Regole d'Oro per NON Tagliarsi Fuori all'Esame

1. **Mai fare `iptables -P INPUT DROP` prima di aver inserito le regole `ACCEPT`** se sei collegato in SSH: verresti disconnesso all'istante!
   - Ordine corretto:
     1. Prima ripristina eventualmente `-P INPUT ACCEPT` e `-P OUTPUT ACCEPT` se devi resettare, poi `-F`.
     2. Inserisci tutte le regole `ACCEPT` (loopback, `ESTABLISHED,RELATED`, SSH, servizi...).
     3. Verifica con `iptables -L -n -v`.
     4. **Per ultimo** imposta `-P INPUT DROP` (e/o `-P OUTPUT DROP`, `-P FORWARD DROP`).
2. **Permetti sempre il traffico su loopback (`lo`)**: molti servizi locali (DNS locale, DB, IPC) comunicano su `127.0.0.1`.
   ```bash
   sudo iptables -A INPUT -i lo -j ACCEPT
   sudo iptables -A OUTPUT -o lo -j ACCEPT
   ```
3. **Ricorda la differenza tra `INPUT` e `OUTPUT` quando blocchi la navigazione**:
   - Se `OUTPUT` ha policy `ACCEPT`, gli utenti locali possono uscire verso Internet.
   - Se devi bloccare la navigazione in uscita mantenendo attivo un webserver locale (porte 80/443), imposti `OUTPUT DROP` ma consenti `-A OUTPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT` così il webserver può *rispondere* alle richieste in ingresso senza che nessuno sulla macchina possa aprire *nuove* connessioni verso Internet.

---

## 5. Pattern Classici dalle Slide

### A. Configurazione base di un host (slide `071`)
Blocca tutto in ingresso tranne le risposte alle connessioni iniziate dall'host stesso (e loopback):
```bash
sudo iptables -F
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT
```

### B. Firewall con DMZ (slide `071` e `080`)
Scenario con 3 interfacce sul firewall: `eth0` = Intranet, `eth1` = DMZ, `eth2` = Internet.  
Policy dalla matrice delle slide:
- Intranet (`eth0`) → DMZ (`eth1`): permesso (`NEW`)
- Intranet (`eth0`) → Internet (`eth2`): permesso (`NEW`)
- Internet (`eth2`) → DMZ (`eth1`): permesso (`NEW`, idealmente ristretto alle sole porte dei servizi esposti es. 80/443)
- Tutte le risposte: permesse tramite `ESTABLISHED,RELATED`
- Tutto il resto (es. Internet → Intranet, DMZ → Intranet): **bloccato** (`FORWARD DROP`)

```bash
sudo iptables -F FORWARD
sudo iptables -A FORWARD -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A FORWARD -i eth0 -o eth1 -m conntrack --ctstate NEW -j ACCEPT
sudo iptables -A FORWARD -i eth0 -o eth2 -m conntrack --ctstate NEW -j ACCEPT
sudo iptables -A FORWARD -i eth2 -o eth1 -p tcp -m multiport --dports 80,443 -m conntrack --ctstate NEW -j ACCEPT
sudo iptables -P FORWARD DROP
```

### C. Transparent Web Proxy con Netfilter (esercizio citato in slide `085`)
Per intercettare il traffico HTTP (porta 80) proveniente dalla rete interna (`eth0`) e redirigerlo trasparentemente verso un proxy locale (es. Squid sulla porta `3128`):
```bash
sudo iptables -t nat -A PREROUTING -i eth0 -p tcp --dport 80 -j REDIRECT --to-port 3128
```

---

## 6. Salvataggio e Persistenza delle Regole su Debian 13

Le regole `iptables` vivono **solo in RAM** e spariscono al riavvio se non vengono salvate!

### Salvataggio e ripristino manuale (citati nelle slide)
```bash
sudo iptables-save > /etc/iptables.rules       # salva configurazione attuale su file
sudo iptables-restore < /etc/iptables.rules    # ricarica da file
```

### Persistenza automatica al boot su Debian
```bash
sudo apt update && sudo apt install -y iptables-persistent
sudo netfilter-persistent save                 # salva in /etc/iptables/rules.v4 e rules.v6
sudo netfilter-persistent reload               # ricarica le regole salvate
```
*(In alternativa `sudo sh -c "iptables-save > /etc/iptables/rules.v4"` se `iptables-persistent` è già installato.)*
