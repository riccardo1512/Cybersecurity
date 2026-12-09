# Appunti – Esercizio TIMP (Olicyber)

## Soluzione

```bash
cowsay "$(sort /flag.txt)"
```

Output ottenuto:
```text
flag{1t's_4_l0ng_fl4g_but_s0me0n3_h4d_t0_re4d_1t!}
```

## Perché funziona

1. **`sort /flag.txt`**  
   Il comando `sort` legge le righe di un file e le stampa su `stdout` in ordine alfabetico. Se il file contiene una sola riga, la restituisce esattamente com'è: funziona quindi come alternativa a `cat` quando quest'ultimo non è disponibile o è filtrato.

2. **Command substitution `$(...)`**  
   Prima di eseguire `cowsay`, la shell Bash valuta il comando dentro `$(...)` e sostituisce l'intera espressione con il suo output (`stdout`).

3. **Doppi apici `"..."`**  
   Racchiudere la command substitution tra doppi apici fa sì che il risultato venga passato a `cowsay` come un **unico argomento**, evitando problemi con spazi o caratteri speciali interpretati dalla shell.

4. **`cowsay`**  
   Riceve la stringa restituita da `sort` come argomento e la visualizza a schermo.

## Lezione di sicurezza

Filtrare singoli comandi (es. bloccare `cat` tramite blacklist) non è una misura di sicurezza efficace se l'input viene comunque interpretato da una shell: esistono molte utility standard in grado di leggere file (`sort`, `head`, `tail`, `nl`, ecc.) e costrutti della shell come `$(...)`. Per prevenire questo tipo di problema occorre evitare di invocare una shell (`shell=False` / `execve` diretto con lista di argomenti) e validare rigorosamente gli input tramite allowlist.
