# Python YouTube ID Extractor

[English](#english) | [Italiano](#italiano)

## English

A small command-line Python exercise for extracting a video ID from a YouTube URL. This version improves an earlier exercise from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas): it parses the URL instead of taking its final characters and checks the ID's format.

### Usage

Requires Python 3; no external packages or API key are needed.

```bash
python3 extractor.py 'https://www.youtube.com/watch?v=AbCdEf123_4&t=30'
# AbCdEf123_4
python3 extractor.py 'https://youtu.be/AbCdEf123_4'
# AbCdEf123_4
```

The example ID is fictional. Supported formats include `watch`, `youtu.be`, `embed`, `shorts` and `live` URLs on the recognized YouTube domains. The program parses locally: it does not contact YouTube, verify that a video exists or download content. Invalid or unsupported URLs produce an error.

## Italiano

Un piccolo esercizio Python da riga di comando per estrarre l'ID di un video da un URL YouTube. Questa versione migliora un precedente esercizio di [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas): analizza l'URL invece di prendere gli ultimi caratteri e controlla il formato dell'ID.

### Utilizzo

È necessario Python 3; non servono pacchetti esterni o chiavi API.

```bash
python3 extractor.py 'https://www.youtube.com/watch?v=AbCdEf123_4&t=30'
# AbCdEf123_4
python3 extractor.py 'https://youtu.be/AbCdEf123_4'
# AbCdEf123_4
```

L'ID dell'esempio è fittizio. Sono supportati i formati `watch`, `youtu.be`, `embed`, `shorts` e `live` sui domini YouTube riconosciuti. L'analisi è locale: il programma non contatta YouTube, non verifica l'esistenza del video e non scarica contenuti. Gli URL non validi o non supportati producono un errore.
