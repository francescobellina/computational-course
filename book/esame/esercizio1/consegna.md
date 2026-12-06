(sec:es1-intro)=
# Consegna e piano

L'**Esercizio 1** (*MD simulations of LJ-Ag*) è il primo dei tre esercizi
d'esame. Riguarda la dinamica molecolare; il secondo e il terzo riguarderanno
il Monte Carlo cinetico e il Metropolis Monte Carlo. Questa pagina riporta la
consegna completa, *Exercise 1*, in 4 punti, con la divisione in
sotto-esercizi e lo stato del lavoro. Il testo completo è stato scaricato il
4 dicembre 2026 (`materials/Exercise-MD-full.pdf`). I punti 1–2 sono identici,
parola per parola, alla consegna parziale del 24 novembre, *Exercise 1 (PART 1 + 2)*;
i punti 3–4 sono nuovi. Tutti e quattro sono risolti in un solo notebook,
[Exercise 1](../../../notebooks/esame/esercizio1.ipynb), dove le parti in più
rispetto al testo stanno nelle sezioni «Approfondimento», in riquadri blu. Il
notebook della sola consegna parziale è in archivio
(`notebooks/archivio/esercizio1_part1_2.ipynb`).

## Parametri comuni

| Grandezza | Valore |
|---|---|
| Potenziale | Lennard-Jones, $\varepsilon=0.345$ eV, $\sigma=2.644$ Å |
| Raggio di taglio e raccordo | $r_c=4.5$ Å; polinomio di grado 7 per $r_p<r<r_c$, $r_p=4.2$ Å, coefficienti A…H di `poly7.py` (**in tutte le simulazioni**) |
| Tempo di termalizzazione | $t_{th}=3$ ps, scartato dalle medie |
| Cella | 256 atomi, file `fcc100a256.txt` (elearning), salvo indicazione diversa |
| Bulk (punto 3) | stessa cella, PBC in $x$, $y$, $z$, $L_x=L_y=L_z=16.6416$ Å $=4a$ |
| Lastre (punto 4) | (100): `fcc100a256.txt` + adatomo, PBC in $x$, $y$; (111): `fcc111a336+1.txt` (adatomo già incluso), $L_x=L_y=20.3817$ Å |
| Criterio sul passo temporale | $\delta E/\lvert\langle E\rangle\rvert<10^{-5}$ ([](#eq:dt-criterion)) |
| *Steepest descent* (dal punto 2) | $C=0.005$ Å²/eV, stop quando $F_\text{max}<10^{-3}$ eV/Å |

## Il testo

In tutte le simulazioni le interazioni tra gli atomi di Ag sono descritte dal
potenziale LJ ($\varepsilon=0.345$ eV, $\sigma=2.644$ Å) con raggio di taglio
$r_c=4.5$ Å e un raccordo polinomiale di grado 7 per $r_p<r<r_c$, con
$r_p=4.2$ Å. Si usano i coefficienti A, B, …, H per i termini di grado
0, 1, …, 7, come forniti nel file `poly7.py` sulla pagina elearning. Si assume
$t_{th}=3$ ps come tempo di termalizzazione e si usa la cella di 256 atomi
(file `fcc100a256.txt`), salvo indicazione diversa.

1. **Passo temporale ottimale.** Trovare il passo ottimale, cioè il più grande
   che dà $\delta E/|\langle E\rangle|<10^{-5}$, per simulazioni con
   temperatura iniziale $T_\text{ini}=30$, 300, 1200 e 2500 K. Considerare
   l'intervallo $[1,25]$ fs ed eseguire almeno 8000 passi di integrazione per
   ogni prova. Verificare se alle stesse temperature esisterebbe un passo
   valido usando un potenziale con **taglio netto**. Visualizzare la
   traiettoria di un atomo al **centro** del cluster e di uno a un **vertice**
   del cubo, alla temperatura più bassa e a quella più alta, e confrontarle.

*Per i punti seguenti, usare sempre i passi ottimali trovati nel punto 1 e
implementare una procedura di steepest descent per far partire la simulazione
da una configurazione di minimo dell'energia (usare $C=0.005$ e fermarsi quando
la forza massima scende sotto $0.001$ eV/Å).*

2. **Temperatura ed equipartizione.** Eseguire simulazioni lunghe 50 ps per
   $T_\text{ini}$ nell'intervallo $[30,2500]$ K e tracciare $\langle T\rangle$ in
   funzione di $T_\text{ini}$. Confrontare i risultati con quelli trovati nel
   punto 2 [*sic*, vedi le note] e verificare quando vale la condizione
   $\langle T\rangle=T_\text{ini}/2$, e perché non vale per ogni $T_\text{ini}$.
3. **Bulk periodico e ampiezza di vibrazione.** Considerare un cristallo
   infinito, implementando condizioni periodiche al contorno
   ($L_x=L_y=L_z=16.6416$ Å). Ripetere l'analisi del punto 2 e confrontare il
   risultato. Per le stesse simulazioni calcolare il quadrato dell'ampiezza di
   vibrazione, cioè la media temporale dello spostamento quadratico medio di
   tutti gli atomi rispetto alla configurazione di equilibrio,
   $\langle u^2\rangle=\big\langle|\vec r(t)-\vec r(0)|^2\big\rangle_{N,t}$, e
   tracciarlo in funzione di $\langle T\rangle$.
4. **Adatomo su (100) e su (111).** Considerare una lastra cristallina con
   superfici libere nella direzione $z$. Aggiungere un adatomo al centro della
   superficie superiore, con coordinata $z$ 2.4 Å sopra la $z$ massima degli
   atomi della cella. Eseguire una simulazione lunga (almeno 250 ps) partendo
   dalla configurazione minimizzata. Scegliere $T_\text{ini}$ in modo da
   ottenere una temperatura di equilibrio $T=800\pm30$ K e usare un passo
   adeguato. Tracciare la traiettoria dell'adatomo nel tempo. Ripetere l'analisi
   con una cella orientata (111) (file `fcc111a336+1.txt`,
   $L_x=L_y=20.3817$ Å) e confrontare i risultati per le due orientazioni.

## Sotto-esercizi e stato

| | Cosa fare | Risultato | Stato |
|---|---|---|---|
| **1a** | $\Delta t$ ottimale con il $P_7$ a 30, 300, 1200, 2500 K ($[1,25]$ fs, 8000 passi) | 20, 8, 3, 2 fs, validi con 4 semi su 4; a 1200 K, 4 fs passa con 3 semi su 4 | fatto (§1) |
| **1b** | Stesse temperature con il taglio netto | valido solo a 30 K (fino a 20 fs); da 300 K nessun passo, per gli attraversamenti di $r_c$ (50 in 8 ps a 300 K) | fatto (§1) |
| **1c** | Traiettorie di un atomo al centro e di uno al vertice, a 30 e 2500 K | a 30 K il vertice oscilla 3 volte più del centro; a 2500 K lascia il sito (fino a 3.5 Å), il centro no | fatto (§1) |
| **SD** | *Steepest descent* con $C=0.005$ Å²/eV e $F_\text{tol}=10^{-3}$ eV/Å | 598 iterazioni, $\Delta E=-0.22$ eV | fatto (§2; [teoria](../../teoria/06_steepest_descent.md), [verifiche](../../../notebooks/laboratori/steepest_descent.ipynb)) |
| **2a** | 50 ps dal minimo per $T_\text{ini}$ in $[30,2500]$ K, $\langle T\rangle$ contro $T_\text{ini}$ | 12 temperature, 3 semi ciascuna | fatto (§2) |
| **2b** | Confronto con il punto 1 (partenza non minimizzata) | $+\Delta U/(3Nk_B)=+3.3$ K a ogni $T$: rapporto 1.21 a 30 K | fatto (§2) |
| **2c** | Quando vale $\langle T\rangle=T_\text{ini}/2$, e perché non sempre | 1.00 a 30 K; sopra 1 fino a +3% (effetto del $P_7$); 0.86 a 2500 K (anarmonicità, atomi fuori dal bacino) | fatto (§2) |
| **3a** | Bulk con PBC: *steepest descent*, poi 50 ps per $T_\text{ini}$ in $[30,2500]$ K, $\langle T\rangle$ contro $T_\text{ini}$ | la SD si ferma subito (forze nulle per simmetria); rapporto 1.00 a 30 K, poi tra 1.02 e 1.04 fino a 2500 K | fatto (§3) |
| **3b** | Confronto bulk e cluster (punto 2) | quasi uguali fino a 500 K, entro l'1% (irrigidimento del $P_7$ in entrambi); a 2500 K bulk 1.02, cluster 0.86: nel bulk nessun atomo lascia il sito, il calo del cluster viene dalla superficie | fatto (§3) |
| **3c** | $\langle u^2\rangle$ dalle stesse simulazioni, in funzione di $\langle T\rangle$ | lineare, da 0.0015 Å² a 50 K a 0.030 Å² a 1280 K (rms 5.9% di $r_1$); costante nel tempo, niente diffusione | fatto (§3) |
| **4a** | Lastra (100) con adatomo: minimizzazione, $T_\text{ini}$ per avere $800\pm30$ K, almeno 250 ps, traiettoria dell'adatomo | $T_\text{ini}=1593$ K → $\langle T\rangle=800.5$ K, 2 fs; 3 salti in 247 ps (8 in media su 4 semi), passo 2.94 Å | fatto (§4) |
| **4b** | Stessa analisi sulla lastra (111), `fcc111a336+1.txt`; confronto tra le due orientazioni | $T_\text{ini}=1577$ K → 800.3 K; 101 salti (109 in media), passo 1.70 Å, metà del tempo in *hcp*; barriere 0.42 eV (100) e 0.22 eV (111) | fatto (§4) |
| *approfondimenti* | Nel notebook, sezioni in blu: Verlet cage (§0); cluster contro cristallo, energia ombra, transiente, anarmonicità, $P_7$, bacino (punti 1–2); modi normali, fusione del bulk e del cluster, curva calorica (punto 3); barriere, statistica su 4 semi, $L_y$ commensurato (punto 4) | | fatto |
| *extra* | [Domande per l'orale](../orale_domande.md), [approfondimento](../../appendici/approfondimento_proteine_hpc4ai.md) su MD di proteine e HPC4AI | | in corso |

## Note di lettura

:::{warning} Un cluster, non un cristallo periodico
Il punto 1 parla di «centro del cluster» e di «vertici del cubo»: i 256 atomi
formano un **cluster isolato**, senza condizioni periodiche. La differenza
conta. Con il taglio netto, già a 300 K le coppie attraversano $r_c$, perché gli
atomi di superficie sono meno legati, e il criterio fallisce. Con gli stessi atomi
resi un cristallo periodico, senza superfici, a 300 K nessuna coppia attraversa
$r_c$ e il taglio netto rispetta il criterio
([Exercise 1](../../../notebooks/esame/esercizio1.ipynb), §1, approfondimento «cluster contro cristallo periodico»).
:::

- **«Compare with point 2».** Il punto 2 chiede di confrontare «con i
  risultati del punto 2»: è quasi certamente un refuso per **punto 1**, cioè
  i run che partono dal reticolo non minimizzato.
- **Il raccordo $P_7$ si usa sempre.** Il taglio netto serve solo come
  controllo nel punto 1.
- **Punto 1 senza minimizzazione.** La *steepest descent* è chiesta «per i
  punti seguenti», quindi nel punto 1 si parte dal reticolo del file.
- **Almeno 8000 passi.** La durata di una prova dipende da $\Delta t$: 8 ps a
  1 fs (5 ps di statistica dopo $t_{th}$), 200 ps a 25 fs.
- **Passo per le temperature intermedie del punto 2.** Si usa il passo della
  prima temperatura del punto 1 non inferiore (ad esempio 700 K → passo di
  1200 K). È la scelta prudente, perché il passo valido scende con $T$.
- **Unità di $C$.** Da $\delta\mathbf r=C\,\mathbf F$ si ha $[C]=$ Å²/eV, non
  Å/eV. Il valore resta 0.005.
- **Soglia sulle forze.** La slide 37 indica $F_\text{tol}\sim10^{-5}$ eV/Å,
  mentre il testo d'esame (e il codice della slide 38) usa $10^{-3}$ eV/Å.
  Vale il testo d'esame.
- **Momento angolare.** `assign_vel` annulla la quantità di moto, ma non il
  momento angolare. Un cluster isolato ruoterebbe rigidamente per tutto il run,
  e la rotazione nasconderebbe la traiettoria del vertice. Lo si toglie
  (`remove_angular_momentum`) prima di riscalare a $T_\text{ini}$.
- **Vertici del cubo.** Con la costruzione dei file del corso solo 4 degli 8
  vertici sono occupati da un atomo.
- **La cella.** `fcc100a256.txt` è in `data/raw/` dal 4 dicembre. Ha le stesse
  posizioni della cella ricostruita con `fcc_supercell` ($4\times4\times4$
  celle, $a=4.1604$ Å; scarto massimo $2\cdot10^{-15}$ Å), ma gli atomi sono in
  un **ordine diverso**, quindi le velocità iniziali dello stesso seme finiscono
  su atomi diversi. Il notebook PART 1 + 2, in archivio, usava la cella
  ricostruita; il notebook completo legge il file. I numeri cambiano di poco.
- **Passo ottimale con 4 semi.** Con un solo seme, a 1200 K, il passo ottimale
  passava da 3 a 4 fs cambiando l'ordine degli atomi: 4 fs è al limite. Nel
  notebook completo un passo è valido se rispetta il criterio con tutti e 4 i
  semi, e il risultato (20, 8, 3, 2 fs) non dipende più dall'ordine.
- **⟨u²⟩ nel punto 3.** $\vec r(0)$ è la configurazione di equilibrio, perché
  dal punto 2 si parte dal minimo. Con le PBC lo spostamento va calcolato su
  coordinate non riportate nella cella.
- **Il passo del punto 4.** $T_\text{ini}$ viene circa 1600 K; con la regola
  del punto 2 il passo è quello di 2500 K, 2 fs. Sulle MD da 250 ps
  $\delta E/|\langle E\rangle|=3\times10^{-6}$.
- **La lastra (100) del punto 4.** Il testo non ripete $L_x$, $L_y$: si usano
  quelli del punto 3 (16.6416 Å), con PBC solo in $x$ e $y$. Il «centro della
  superficie» conta. Al centro della cella, in $(2a,2a)$, l'adatomo sta su un
  sito cavo a quattro (4 vicini a 3.18 Å). Al centro del riquadro occupato
  dagli atomi, in $(1.75a,1.75a)$, starebbe invece su un ponte (2 vicini a 2.82 Å).
- **La lastra (111) del punto 4.** `fcc111a336+1.txt` ha 6 piani da 56 atomi
  (distanza tra piani 2.402 Å) più l'adatomo, che è l'ultima riga:
  $(9.3, 10.3, 14.4)$ Å, 2.39 Å sopra l'ultimo piano, in un sito cavo a tre,
  sopra un atomo del secondo piano (sito *hcp*). Con il valore del testo
  $L_x=L_y=20.3817$ Å, $L_x$ è commensurato col reticolo (8 file
  a $a\sqrt6/4$), $L_y$ no. Lungo $y$ le file hanno 7 atomi a $a/\sqrt2$, e
  servirebbe $L_y=20.5929$ Å. Con 20.3817 Å le coppie a cavallo del bordo in
  $y$ stanno a 2.731 Å invece che a 2.942 Å. Se la minimizzazione distribuisce
  lo scarto, la lastra resta compressa dell'1% circa lungo $y$. Nel notebook si
  usa il valore del testo; un approfondimento rifà il conto con quello
  commensurato: la barriera cambia di 8 meV e il numero di salti meno della
  differenza tra un seme e l'altro.

Per i dettagli numerici (unità del codice, numerica del raccordo, energia
«ombra» di Verlet, controlli sul codice) vedi le
[Note tecniche](note_tecniche.md).

## Il codice

- `src/computational_course/md_p7.py` contiene:
  - `lj_p7_model`: LJ con taglio netto o raccordo $P_7$, e PBC scelte per
    direzione (cluster, lastra o bulk);
  - `run_nve`: *velocity Verlet* in NVE, con il conteggio degli
    attraversamenti di $r_c$;
  - `production_stats`: le medie dopo $t_{th}$;
  - `remove_angular_momentum`: toglie la rotazione rigida dalle velocità;
  - `steepest_descent`;
  - `VerletCage` (`lj_p7_model(..., verlet_radius=...)`): la lista dei vicini
    con la *Verlet cage* di CMS.7, ricostruita solo quando serve. Dà la stessa
    dinamica della somma su tutte le coppie, 2–3 volte più in fretta con questi
    sistemi; il notebook la prova in un approfondimento, ma le MD usano la
    somma su tutte le coppie.

  I test sono in `tests/test_md_p7.py`.
- `src/computational_course/poly7.py` è il file dei coefficienti del corso, usato così com'è
  (`from computational_course.poly7 import poly7`).
- Le consegne in PDF stanno solo in locale (`materials/*.pdf` è nel
  `.gitignore`).

:::{note} Un'altra versione del testo
Il 24 novembre è arrivata per errore anche una versione dell'esercizio a 5
punti (`materials/Exercise-MD.pdf`, da non confondere con il testo completo
`Exercise-MD-full.pdf`, che ha lo stesso nome sull'elearning), con
temperature diverse e due punti sull'adatomo in superficie. I punti 1–3 sono
stati risolti comunque, e sono conservati
nell'[archivio](../../appendici/archivio_esercizio1_5_punti.md). I suoi punti 4–5 corrispondono, con
parametri diversi (850 K, 300 ps), al punto 4 del testo completo, e non
erano stati fatti.
:::
