# Enriching LLMs: Agents, Tools & Harnesses


## 0. Cine suntem noi?

### @axbg: Alex Bișag
- Absolvent CSIE: Informatică economică și ISM
- Peste 7 ani experiență în industrie ca full-stack developer
- Trainer Devmind pe track-urile de Java Software Development și Full-stack Development & asistent universitar CSIE la seminarul de Tehnologii Web 
![Eu](https://codeberg.org/avatars/61a162faa728f150d707ab00709792cc8dfbe8c87c321d7baab2bce1bc28b5cf?size=512)

### Devmind
- O academie ce ajută cursanții să își înceapă sau să avanseze în carieră în domeniul IT
- O echipă formată din profesori universitari și specialiști din industrie
- Nanodegree-uri actualizate pe topic-uri relevante: **Full-Stack Development**, **DevOps**, **Agentic AI**
![Devmind](https://www.devmind.ro/static/imgs/big-cfff50737b308dbc4c7fe9d3504e6081.jpg)

### Plot twist: nu vom vorbi despre web, ci despre AI 🤖


## 1. Cine sunteți voi?


## 2. Ce simțim față de AI?
![Scary](https://i.ibb.co/N68XRkPN/scary.png)
![Not scary](https://i.ibb.co/cc6fsCwJ/not-scary.png)

### Scopul workshop-ului
- Înțelegem cum funcționează LLM-urile și agenții în termeni tehnici, ce pot face în practică și cum putem să ne folosim de această tehnologie pentru a implementa sisteme complexe
- Reducem anxietatea provocată de AI prin separarea hype-ului de realitatea tehnică
- Folosim tehnologii tari ⚡

## 3. Large Language Models

### Ce este un LLM?
![Large Language Models](https://miro.medium.com/v2/resize:fit:1350/1*-6Hji3nkXYGnRBy7q6FVqA.png)

### Ce face un LLM?
![Predicție LLM](https://miro.medium.com/v2/resize:fit:1200/1*8TANZYj-I-w2lKK6RnUYRg.png)

### Cum 'știe' un LLM lucruri?
- În cadrul procesului de training, o cantitate enormă de date este tokenizată
- **Tokenii** sunt valori numerice finite
- Fiecărui token îi este asociat un vector inițial aleatoriu într-un spațiu vectorial imens: acest vector poartă denumirea de **embedding**
- Pe parcursul trainingului, vectorii sunt actualizați astfel încât aceștia se apropie în spațiul vectorial pe măsură ce valoarea lor semantică este mai asemănătoare
- Prima parte a procesului de training reprezintă încercarea modelului de a **prezice următorul token** și actualizarea valorilor interne pentru a crește **acuratețea predicției**
- Sensul fiecărui vector nu este predefinit, ci este actualizat în repetate rânduri pe baza sensurilor deduse din datele de training
- La finalul procesului de training sunt obținute valori ce poartă denumirea de **weights** (embeddings și alte valori), date numerice care reprezintă cunoașterea unui model
- Pe baza acestor 'greutăți', în utilizare modelul poate să prezică următorul token, generând conținut
- Un LLM este o funcție foarte complexă de calcul probabilistic a unei valori pe baza altor valori primite ca input, ținând cont de sensul acestora conform 'greutăților' calculate anterior

### Cum interacționăm cu un LLM?
![Interacțiunea cu un LLM](https://i.ibb.co/Df7BNsBW/2026-04-04-011712-hyprshot.png)

### Cum 'își amintește' un LLM interacțiunea?
- Modelele sunt **stateless**: nu își amintesc interacțiunile anterioare
- Pentru ca un model să țină cont de acestea, mesajele trebuie introduse în contextul modelului
- În cele mai multe sisteme, modelul recunoaște 4 tipuri de mesaje diferite: **assistent**, **user**, **system** și **tool**
- La fiecare interacțiune cu un model, toate mesajele din cadrul conversației sunt reintroduse în context

### Cum poate un LLM să învețe lucruri noi?
- Toate datele 'știute' de către un model sunt 'înghețate' la momentul trainingului
- Pentru a face modelul să învețe lucruri noi, putem aplica mai multe strategii
- **Retraining**: foarte costisitor și consumator de timp
- **Fine-tunning** prin actualizarea 'greutăților': dacă nu este realizat corect poate produce supraspecializare și chiar scăderea performanței modelului
- **Îmbogățirea contextului**: foarte dinamic și ușor de aplicat

### Cum putem să îmbogățim contextul unui LLM?
- Inserare directă de date: mesaje
- Parsarea și inserarea de date: fișiere
- RAG

### Ce este RAG?
![RAG](https://miro.medium.com/v2/1*8eLGJBNzL9TQBkrgBOiBfw.png)
- Retrieval Augmented Generation este un proces de îmbogățire a contextului cu informații relevante cerinței utilizatorului
- Presupune preprocesarea unui corp nou de date prin calcularea unor embedding-uri și stocarea lor într-o bază de date vectorială
- Similar modului în care modelul asociază concepte, la nivelul bazei de date vectoriale, conceptele similare vor fi în proximitatea altor concepte similare
- În momentul în care un utilizator scrie un prompt, este calculat embedding-ul acestuia și, pe baza similarității, sunt extrase informații de la nivelul bazei de date vectoriale, care sunt 'transformate' în text și injectate la nivelul prompt-ului
- Astfel, modelul va primi întotdeauna date relevante din punct de vedere semantic pentru a putea produce un răspuns mai corect

### Cum putem face ca modelul să 'afle' lucruri întâmplate după training?
- Prin îmbogățirea contextului în funcție de context 🧠
- Acest lucru presupune ca modelul să poată cere informații din exterior atunci când decide că nu poate răspunde în mod corect unei întrebări
- Cea mai bună sursă de date: **web-ul**

### Poate un model să caute date noi pe web de unul singur?
![Nope](https://media.tenor.com/9Lo3-IF0vPsAAAAe/bugs-bunny-no-bugs-bunny.png)

### Ce putem face pentru a îmbunătăți rezultatele generate de un LLM?
- Modelul poate fi utilizat în cadrul unui agent 🤖


## 4. Agenți AI

### Ce este un agent AI?
- Un program autonom ce integrează modele AI
- Poate să genereze conținut
- Este independent în executarea unor acțiuni
- Poate să interacționeze cu o persoană sau cu un alt agent 

### Cum poate fi un LLM folosit de către un agent?
- Modelul reprezintă creierul agentului
- Agentul dispune de o serie de instrumente, denumite **tools and harnesses**, pe care le poate utiliza pentru a furniza informații modelului sau pentru a executa diverse acțiuni atunci când modelul o cere

### Ce sunt 'tool-urile'?
- Tool-urile sunt acțiuni pe care un agent le poate face atunci când modelul o cere
- Decizia de invocare a unui tool este probabilistică: cerută de model pe baza contextului pentru a produce un rezultat mai bun
- Rezultatul invocării unui tool este deterministic: execută un algoritm

### Exemple de tool-uri
- Căutarea pe web
- Crearea unui meeting într-un calendar
- Trimiterea unui e-mail

### Ce sunt 'harness-urile'
- Harness-urile reprezintă toate funcționalitățile complementare ce permit unui agent să utilizeze eficient un model

### Exemple de operațiuni de tip harness
- Managementul conversațiilor
- Executarea tool-urilor & îmbogățirea contextului
- Direcționarea inputurilor și a răspunsurilor

![Tools & harnesses](https://www.philschmid.de/static/blog/agent-harness-2026/agent-harness.jpeg)

### Apelul unui tool
- Apelarea unui tool este un mecanism integrat în procesele de training pentru modelele moderne, ce pot, pe baza unei liste de tool-uri și a descrierii acestora, să determine, folosind un răspuns structurat, apelarea acestora atunci când este nevoie
- Modelele mai vechi nu dispuneau de această funcționalitate în mod nativ, dar, cu ajutorul îmbogățirii contextului cu un prompt de sistem, comportamentul acestora poate fi modelat
- În ceea ce privește standardizarea, protocolul de integrare a unui agent cu tool-uri poartă denumirea de MCP

### Ce este MCP?
![MCP](https://mintcdn.com/mcp/bEUxYpZqie0DsluH/images/mcp-simple-diagram.png?fit=max&auto=format&n=bEUxYpZqie0DsluH&q=85&s=35268aa0ad50b8c385913810e7604550)
- Model Context Protocol este un standard open-source care definește o interfață standard de conectare a unui agent la un tool extern
- Definește un client (modelul) și un server ce poate expune, în mod structurat, accesul la tool-uri, surse de date sau prompt-uri predefinite

### Poate un model să scrie și să execute propriile tool-uri?
- În teorie: **da**
- În practică: **depinde**

### Enough talk, show me the code


## 5. Ce vom construi?

### openclaw? 🦀

### TapThatClaw: asistent pentru studenți
![TapThatClaw](https://i.ibb.co/dJD3Ykh7/2026-04-04-005707-hyprshot.png)
- Un agent care îi poate ajuta pe studenți să își organizeze materialele de studiu și să primească răspunsuri pe baza acestora

### Tehnologii utilizate
![Python](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQTIDJ9ROr2gL_1Dbt8G8e5j5Crbp5iElJxJA&s)
![Slack bots](https://i.pcmag.com/imagery/reviews/07td46ju7p6lLVb0QGwc5VF-30.fit_lim.size_1200x630.v1756229870.png)
![WebSockets](https://www.datocms-assets.com/22695/1751322485-1741706705-websocket-connection.webp)
![SQLite](https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/SQLite370.svg/500px-SQLite370.svg.png)
![OpenRouter](https://files.buildwithfern.com/openrouter.docs.buildwithfern.com/docs/5a7e2b0bd58241d151e9e352d7a4f898df12c062576c0ce0184da76c3635c5d3/content/assets/logo.svg)

### Funcționalități
- Managementul unei liste de materii
- Managementul unor fișiere pentru fiecare materie
- Prin utilizarea tool-urilor, modelul va citi fișierele atunci când decide că are nevoie de date și se va folosi de acestea pentru a răspunde întrebărilor primite

### Cele două moduri de utilizare
- **Deterministică** - comenzi ce execută o operațiune exactă
- **Stocastică** - conversația cu un model

### Code deep-dive
![Let's read some code](https://cdn-icons-png.flaticon.com/512/45/45137.png)

### Setup servicii externe
- Slack
- OpenRouter

### Setup TapThatClaw


## 6. CustomClaw

### Brainstorming: funcționalități noi

### Plan de implementare
- Fiecare persoană va utiliza un LLM conversațional pentru implementarea unor funcționalități noi
- Fiecare persoană va fi asignată unui grup
- Fiecare grup va utiliza un LLM diferit

### Coding time 💻


## 7. Feedback


## 8. Q&A


# Enriching LLMs: Agents, Tools & Harnesses
