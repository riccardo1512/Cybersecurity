let fullText = "";
let currentN = '0';

async function fastDownload() {
    while (currentN !== null && currentN !== undefined) {
        // Facciamo la richiesta senza aspettare il setTimeout
        let res = await fetch('/download/flag/' + currentN);
        let data = await res.json();

        if (data['c']) {
            fullText += data['c'];
            // Aggiorna la pagina in tempo reale per vedere il testo
            document.getElementById('content').textContent = fullText;
        }

        // Passa al prossimo indice
        currentN = data['n'];

        // Se n è null o non c'è, fermati
        if (!currentN) break;
    }
    console.log("Download completato!");
    console.log(fullText); // Stampa tutto il testo nella console
}

fastDownload();