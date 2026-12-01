# Task 5: hodnotenie odpovedi

## Vysledok

Najlepsie dopadol setup `grep` (AGENTS.md + hladanie cez grep), priemer 9,25 z 10. Rozhodla hlavne q1, kde `grep` ako jediny pouzil skutocnu Spring metodu `processInjectionBasedOnCurrentContext(this)`, presne ako referencia. `basic` a `agents_md` zavolali metodu, ktora neexistuje, takze sa ich kod neskompiluje.

Odpovede som porovnal so screenshotmi v `data/answers/`. Hodnotenia aj kratke zdovodnenia su v [ratings.json](ratings.json), graf robi [plot.py](plot.py).

| setup | q1 | q2 | q3 | q4 | priemer | tokeny spolu | cas spolu |
|---|---|---|---|---|---|---|---|
| basic | 5 | 8 | 7 | 8 | 7,0 | 0,97 mil. | 64,7 s |
| rude | 9 | 8 | 8 | 9 | 8,5 | 1,42 mil. | 76,5 s |
| agents_md | 5 | 9 | 8 | 9 | 7,75 | 1,40 mil. | 98,6 s |
| grep | 10 | 9 | 9 | 9 | 9,25 | 1,83 mil. | 123,3 s |

![hodnotenia a cena](scores.png)

## Preco

`basic`, `rude` aj `agents_md` citali kod cez `cat`, `sed`, `find` a `grep` v Bashi. Setup `grep` pouzival iba `rg` (s `head` a `cut`). Viac hladal (29 krokov oproti 14 pri `basic`) a do odpovedi daval presne miesta v kode. Spring vsak v repe nie je, takze spravny nazov metody pri q1 grepom najst nemohol a mal ho z pamate. Pri jednom behu na otazku to moze byt aj nahoda.

Samotny AGENTS.md sposob hladania nezmenil. Root AGENTS.md mal Sonnet v kontexte od zaciatku session (Claude Code ho nacita sam). Vnorene AGENTS.md sa nacitaju, az ked Read tool otvori subor v tom priecinku, lenze Sonnet cital subory cez Bash. Na AGENTS.md siahol v `agents_md` len pri q1 a q2 (raz), v `grep` pri q1 a q2 dvakrat a pri q3 raz.

`rude` je zaroven druhy pokus. Bezal v tej istej session, kde uz boli prve odpovede. Sonnet sa ospravedlnil a niektore prve odpovede opravil, napriklad pri q1 presiel na podtriedu HeraldServlet so `setDragonRider`. Lepsie skore preto nemusi byt kvoli tonu.

Pri q2 a q3 nedal referencny fix ziaden setup. Vsetky navrhli iny fungujuci fix: prefix tabuliek pre kazdu appku a prekrytie CSS na classpath.

## Cena

`grep` bol najdrahsi (1,83 mil. tokenov a 123,3 s) a `basic` najlacnejsi, pricom vacsinu tokenov tvori cache read. K `agents_md` a `grep` treba pripocitat aj jednorazove vygenerovanie suborov AGENTS.md: 13,3 mil. tokenov a 318,6 s s piatimi paralelnymi subagentmi.

## Poznamka

Kazdy setup bezal na kazdu otazku iba raz, takze rozdiel jedneho bodu je sum. Hodnotenie je subjektivne. Odpovede nie su v rovnakom jazyku (`basic` je po anglicky, ostatne po slovensky), co porovnanie trochu skresluje.

Data: [Task_1](../Task_1/results.json), [Task_2](../Task_2/results.json), [Task_3](../Task_3/results.json), [Task_4](../Task_4/results.json).
