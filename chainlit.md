# Presentazione Progetto: Chatbot Nexis Cloud
### Sviluppo di un Assistente Virtuale per l'Innovazione IT

## Competenze e Obiettivi del Progetto

Questo progetto nasce con l'obiettivo di integrare diverse tecnologie e concetti di programmazione in un'applicazione reale e funzionante, combinando la logica di sviluppo software tradizionale con le potenzialità dei modelli di intelligenza artificiale di ultima generazione.


## Descrizione Generale dell'Applicazione

L'applicazione è un chatbot intelligente sviluppato su misura per **Nexis Cloud** (payoff: *"Innovating the future of cloud"*). Il sistema implementa un assistente virtuale avanzato che sfrutta le API di OpenAI e il framework Chainlit. 

Il chatbot è progettato per interagire dinamicamente con gli utenti, rispondendo in modo mirato alle richieste basandosi su una knowledge base aziendale incentrata su servizi cloud, architetture IT e soluzioni di cybersecurity. Inoltre, integra funzionalità di automazione per gestire l'invio di email di benvenuto o di riepilogo tecnico non appena l'utente fornisce il proprio indirizzo email.

L'intera architettura del software segue i principi della programmazione orientata agli oggetti (OOP) e adotta le migliori pratiche di sviluppo in Python, inclusa la gestione sicura e centralizzata delle credenziali tramite variabili d'ambiente.

## Descrizione Dettagliata del Funzionamento

### 1. Struttura dei File
Il progetto è organizzato in tre moduli principali che ne separano nettamente le responsabilità:
- `__init__.py`: Punto di ingresso dell'applicazione che si occupa dell'inizializzazione del framework e della gestione del flusso della chat in tempo reale.
- `chat_logic.py`: Il cuore operativo, contenente l'intera logica computazionale e di interazione del chatbot.
- `create_assistant.py`: Script dedicato alla creazione, configurazione e istruzione dell'assistente sui server di OpenAI.

### 2. Componenti Chiave del Sistema

#### Inizializzazione (`__init__.py`)
- Caricamento sicuro delle configurazioni e delle chiavi segrete dal file `.env` (`OPENAI_KEY`, `RESEND_KEY`, `ASSISTANT_ID`).
- Definizione degli handler per l'avvio della sessione utente e la ricezione dei messaggi.
- Gestione dell'interfaccia utente web tramite il framework Chainlit.

#### Logica di Chat (`chat_logic.py`)
- Classe `ChatLogic`: Incapsula i metodi per dialogare con le API di OpenAI, gestire i thread di conversazione persistenti e processare i messaggi in entrata e in uscita.
- Integrazione con il servizio Resend per l'invio automatico di email (es. conferme di prenotazione consulenze con i Cloud Architect o invio di brochure commerciali).
- Gestione avanzata del Function Calling per mappare i prompt degli utenti ed eseguire dinamicamente i tool di controllo delle disponibilità tecniche e dei workshop in partenza.

#### Creazione e Training dell'Assistente (`create_assistant.py`)
- Configurazione del comportamento dell'assistente virtuale Nexis Cloud tramite prompt di sistema verticalizzati sul settore IT.
- Attivazione degli strumenti nativi dell'assistente (File Search e integrazione di funzioni esterne).
- Caricamento della documentazione aziendale (servizi cloud, listini prezzi e specifiche tecniche).
- Configurazione e indicizzazione del Vector Store per abilitare la ricerca semantica e la generazione aumentata dal recupero di documenti (RAG).




