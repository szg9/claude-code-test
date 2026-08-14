# Fejlesztői workflow

Ez a dokumentum azt írja le, hogyan jut el egy ötlet a `main` branchig ebben a repóban:
mit csinálsz te, mit csinálnak a skillek, mit csinál a Sandcastle, és hol kapcsolódik be
a kollégád.

> Ez üzleti/folyamat dokumentáció, ezért magyar. A repó minden más tartalma — kód,
> kommentek, tesztek, commit üzenetek, GitHub issue-k — angol, ahogy a `CLAUDE.md` előírja.

---

## Áttekintés

```
   TE                          SANDCASTLE                    KOLLÉGÁD
   ──                          ──────────                    ────────

1. Tervezés (skillek)
   grill → prototype
   → to-spec → to-tickets
        │
        ▼
2. GitHub issue-k  ─────────►  3. npm run sandcastle
   Sandcastle címke               ├── Plan
   + blocking edges               ├── Implement + Review
                                  └── Publish
                                        │
                                        ▼
4. Draft PR-ek  ◄─────────────────────  N darab draft PR
   review, javítás
        │
        ▼
5. Ready for review  ──────────────────────────────────►  6. Review + Merge
                                                                │
                                                                ▼
                                                          issue automatikusan zár
```

A lényeg egy mondatban: **a Sandcastle draft PR-ig viszi a munkát, onnantól emberi
döntés minden.**

---

## 1. Tervezés — a skillekkel

Itt még nincs Sandcastle, csak te és a skillek. A cél: az ötletből **ticketek** legyenek.

| Helyzet | Skill |
|---|---|
| Van kódbázis, élesíteni akarod az ötletet | `/grill-with-docs` |
| Nincs kódbázis | `/grill-me` |
| Túl nagy és ködös az egész (greenfield, óriási feature) | `/wayfinder` |
| Egy kérdést csak futó kóddal lehet eldönteni | `/prototype` |
| Utánaolvasás kell | `/research` |

Ha a beszélgetésben minden kérdés eldőlt:

```
/to-spec      → a szálból egy spec lesz
/to-tickets   → a specből tracer-bullet ticketek, blocking edge-ekkel
```

### Kontextushigiénia

**Az 1. lépés végig egy megszakítatlan kontextusablakban fusson** — ne `/compact`-olj és
ne törölj a `/to-tickets`-ig, hogy a grillezés, a spec és a ticketek ugyanarra a
gondolatmenetre épüljenek. Ha az ablak megtelik előbb, `/handoff` és folytatás friss
szálban.

### Ami a ticketekből fontos

A `/to-tickets` minden ticketnek megadja a **blocking edge**-eit — hogy mely más ticketek
készüljenek el előbb. Ez GitHub issue-ként vagy natív „blocked by" relációként, vagy a body
`## Blocked by` szekciójaként jelenik meg.

**Ez nem dísz.** A Sandcastle plannere ebből dönti el, mi futhat párhuzamosan. Ha az élek
hiányoznak vagy rosszak, egymásra épülő ticketek indulnak el egyszerre, és a végén
konfliktus vagy csendben hibás kód lesz belőle.

> A `/to-tickets` által készített ticketeket **ne triage-eld** — már agent-ready állapotban
> vannak. A `/triage` a kívülről beeső bugreportokra és kérésekre való.

Egy dolog viszont hátravan: a ticketek még **címkézetlenül** jönnek létre. A Sandcastle csak a
`Sandcastle` címkéjűeket látja — lásd a [2. szakaszt](#a-sandcastle-címke). Ez az utolsó emberi
kapu a futás előtt.

---

## 2. Az issue-k

A ticketek GitHub issue-ként élnek ebben a repóban, a `gh` CLI-vel kezelve.

### A `Sandcastle` címke

**A planner csak a `Sandcastle` címkével ellátott issue-kat veszi figyelembe.** A címke nélküli
issue-k akkor sem indulnak el, ha egyébként szabadok és jól megírtak.

Ez nem formaság. Ebbe a repóba más forrásból is érkeznek issue-k — a `/wayfinder` felderítő
ticketjei, kézzel írt feladatok, kívülről beeső bugreportok —, és ezek egy részét kifejezetten
**nem szabad** a Sandcastle-nek implementálnia. A címke az explicit engedély: *ezen a ticketen
dolgozhat agent, felügyelet nélkül, egészen a draft PR-ig.*

A `/to-tickets` által generált ticketekre tedd rá a címkét, amikor átnézted őket:

```
gh issue edit <id> --add-label Sandcastle
```

> Ha egy futás üres tervvel lép ki, és biztos vagy benne, hogy van szabad munka: **először a
> címkét nézd meg.** Ez a leggyakoribb ok.

Egy issue akkor van jól megírva a Sandcastle számára, ha:

- a **What to build** felhasználói szemszögből mondja el a viselkedést, nem rétegenkénti
  implementációs listát ad,
- vannak **acceptance criteria**, kipipálható formában,
- a **Blocked by** szekció valós — vagy „None — can start immediately".

---

## 3. A Sandcastle futás

```
npm run sandcastle
```

Ez először `git pull --ff-only`-t csinál (erről lentebb, a *Miért* szekcióban), majd
lefuttatja a `.sandcastle/main.mts`-t. **Egy futás = egy kör**, három fázissal.

### Fázis 1 — Plan

Egy agent behúzza a nyitott, **`Sandcastle` címkéjű** issue-kat, az **összes** nyitott PR-t, és
azt is, hogy **melyik PR mely fájlokat módosítja**. Ebből dönt, mi indulhat most.

A PR-listát szándékosan nem szűrjük címkére: egy idegen — mondjuk `/wayfinder`-ből származó —
PR is módosíthat olyan fájlt, amibe egy jelölt belenyúlna, és ezt az ütközést látni kell.

Kizárja:

- **a címke nélküli issue-kat** — ezek a plannerhez el sem jutnak, a `gh issue list --label
  Sandcastle` szűri ki őket.
- **az in-flight issue-kat** — amiknek már van nyitott PR-jük (a draft is ilyen). Fontos:
  a PR nyitása **nem** zárja az issue-t, tehát „nyitott issue" nem jelenti azt, hogy még
  senki nem csinálta meg.
- **a blokkolt issue-kat**, három szabály szerint:

  1. **A deklarált él nyer.** Ha az issue megmondja, mi blokkolja, azt nem bíráljuk felül.
  2. **Következtetés csak ott**, ahol nincs deklarált él (pl. kézzel írt vagy triage-ből
     jött issue).
  3. **Fájl-ütközés mindig.** Ha két jelölt ugyanabba a fájlba nyúlna, vagy egy jelölt olyan
     fájlt módosítana, amit egy **nyitott PR** már módosít — blokkolt. Ezt az élt a
     `/to-tickets` sosem tudja megadni, mert szándékosan kerüli a fájlneveket.

Ha minden jelölt blokkolt vagy in-flight, a terv **üres**, és a futás kilép. Ez normális, nem
hiba — azt jelenti, hogy emberi merge-re vár a rendszer. Ha viszont *nincs* jelölt, mert egy
issue sem címkézett, az szintén üres tervet ad, csak épp egészen más okból.

### Fázis 2 — Implement + Review

Minden kiválasztott issue-hoz **külön Docker sandbox és külön git worktree** készül, és
ezek **párhuzamosan futnak**. Branchnév determinisztikusan `sandcastle/issue-{id}`.

Issue-nként két agent, egymás után:

1. **Implementer** (max 100 lépés) — behúzza az issue-t és a szülő PRD-t, felfedezi a
   kódbázist, RED-GREEN-REFACTOR ciklusban dolgozik, futtatja a `npm run typecheck`-et és
   `npm run test`-et, majd commitol `RALPH:` prefixszel. **Nem zárja le az issue-t.**
2. **Reviewer** (1 lépés) — csak akkor fut, ha az implementer commitolt. Betölti a
   `.sandcastle/CODING_STANDARDS.md`-t, keres egyszerűsítést, korrektségi és biztonsági
   gondokat, és **közvetlenül belejavít a branchbe**.

> **Nincs felső korlát a párhuzamosságon.** Ahány issue-t a planner kiad, annyi konténer
> indul. Hat-nyolc egyszerre reális egy valódi repóban — ez RAM-ot és tokent is egyszerre
> eszik.

### Fázis 3 — Publish

Egy agent minden branchet felpushol, és **draft pull requestet** nyit rá `main` ellen.

A PR body tartalma:

- `Closes #<id>` — ettől zárul az issue merge-kor, automatikusan,
- **What changed** — mit csinál a változtatás, emberi nyelven,
- **Review notes** — hol hozott az implementer olyan döntést, ami mehetett volna másképp,
  mit feltételezett, mit nem tudott befejezni.

A publisher **soha nem**: mergel, zár issue-t, ad hozzá reviewert, vált élesre draftot,
töröl branchet.

Ezen felül **átvizsgálja az árva brancheket** — azokat, amiken van nem landolt commit, nincs
nyitott PR-jük, és az issue-juk még nyitva van. Ilyen akkor keletkezik, ha egy korábbi futás
a commitolás és a publikálás között halt el; magától ez soha nem gyógyulna meg, mert
újrafuttatáskor az implementer késznek látja a branchet és nem commitol semmit.

---

## 4. A te köröd — review

A futás után N darab **draft** PR van. A kollégád ekkor még **semmit nem lát belőle**
értesítésként, és mergelni sem tudja: pontosan ezért draft.

### Mit nézel meg és mivel

1. **Végigfutod a PR-ek „Review notes" szekcióit.** Ez a szűrő. Amelyik konkrét döntést vagy
   befejezetlen részt említ, az gyanús.
2. **A gyanúsakra ráengeded a `/code-review`-t**, PR-enként külön:

   ```
   git fetch origin
   git checkout sandcastle/issue-5
   /code-review origin/main
   ```

   A skill két tengelyen, párhuzamos sub-agentekkel dolgozik: **Standards** (követi-e a repó
   szabályait) és **Spec** (azt csinálja-e, amit a ticket kért). A spec-forrást magától
   megtalálja, mert a Sandcastle commit üzenetei tartalmazzák az issue számát.

   Ha nem akarod a checkoutodat rángatni: `git worktree add /tmp/review-5 sandcastle/issue-5`

3. **Ne reviewold mind az N-et így.** A `/code-review` mély és drága. A széles, olcsó szűrő a
   Sandcastle saját reviewere, ami már lefutott mindegyiken.

### Mit kezdesz a találatokkal

| Találat | Teendő |
|---|---|
| Kicsi javítás | javítod a branchen, commit + push → a draft PR frissül |
| Érdemi spec-hiány | kommenteld az issue-ra, és döntsd el, blokkolja-e a PR-t |

> **Ne várd, hogy a Sandcastle újrafuttatása megjavítja.** Az implementer visszaül a
> branchre, késznek látja, és nulla commitot csinál.

---

## 5. Átadás — Ready for review

Amikor egy PR-rel elégedett vagy, a GitHub webes felületén:

1. **Ready for review** gomb → a draft élesre vált,
2. jobb oldali sáv, **Reviewers** → hozzáadod a kollégádat.

Ez szándékosan kézi lépés. A PR létrejötte nem ugyanaz, mint az átadás — a draft pont ezt a
kettőt választja szét.

---

## 6. A kollégád köre — review és merge

A kollégád a PR-en reviewol, és **ő mergel**. Semmilyen agent nem mergel ebbe a repóba.

Merge után:

- a `Closes #<id>` miatt **az issue automatikusan lezárul** (`CLOSED` / `COMPLETED`),
- ha be van kapcsolva a repó **„Automatically delete head branches"** beállítása, a távoli
  branch is eltűnik.

---

## 7. A következő kör

Merge után egyszerűen:

```
npm run sandcastle
```

A planner most már látja, hogy a blokkoló landolt, és kiadja a felszabadult ticketeket.
Az újrafuttatás **bármikor biztonságos**: az in-flight issue-kat kihagyja, a félkész
brancheket folytatja, nem kezdi elölről.

---

## Miért így — a nem magától értetődő döntések

### Miért `MAX_ITERATIONS = 1`?

A külső ciklus egyetlen dolgot csinál: újratervez, hátha felszabadult valami. Felszabadulni
viszont csak attól tud valami, ha egy blokkoló **beolvad a `main`-be** — ez pedig ebben a
workflow-ban emberi merge, ami nem fog megtörténni a futás négy perce alatt. Egy második
iteráció ugyanazokat a nyitott issue-kat látná, és újrafuttatná az implementert olyan
brancheken, amik már review-ra várnak.

**A haladás kapcsolója nem ez a szám, hanem az újrafuttatás.**

### Miért `git pull --ff-only` a futás előtt?

A Sandcastle a **host gép aktuális branchéből** vágja a worktree-ket. Egy elavult lokális
`main` minden fázist megmérgez: a planner nem látja, hogy egy blokkoló már landolt, az
implementer pedig elavult alapról vágja a branchet — ami később merge konfliktust okoz.

A `--ff-only` szándékos: ha a lokális `main` elágazott, a parancs **leáll**, ahelyett hogy
csendben mergelne.

### Miért draft PR?

Valaminek létre **kell** jönnie minden issue után, különben a munka láthatatlan és nem
újraindítható. De a létrejövés nem kell, hogy egyben átadás is legyen. A draft:

- nem mergelhető,
- látható jelzést hordoz, hogy még nem kész,
- nem értesíti a kollégádat.

### Miért nem használjuk a `/implement` és `/code-review` skilleket a Sandcastle-ben?

Két okból. Egyrészt a skillek **nincsenek gitben**, a Sandcastle pedig worktree-ből dolgozik,
ami csak követett fájlokat anyagosít — a sandboxban futó agent nem is látja őket. Másrészt a
Sandcastle promptjai szándékosan **agent-agnosztikusak**: sima szöveges utasítások, hogy
bármelyik agenttel működjenek.

A `/code-review` ráadásul párhuzamos sub-agenteket indít és **jelentést ír, nem javít** — a
Sandcastle reviewere ezzel szemben belejavít a branchbe. A kettő kimeneti szerződése
ellentétes, nem cserélhetők.

---

## Karbantartás

### Worktree-k

A Sandcastle minden issue-hoz worktree-t hagy maga után, mindegyikben egy teljes
`node_modules` másolattal. Ez gyorsan felhalmozódik.

```
npm run sandcastle:clean              # csak lokális worktree + branch
npm run sandcastle:clean -- --remote  # az origin-on is törli a branchet
```

A script **csak a már bemergelt** brancheket takarítja, `origin/main` ellen ellenőrizve
(nem a lokális `main` ellen, ami elavult lehet). A futó munkához nem nyúl.

> **Squash merge esetén nem működik.** A `git merge-base --is-ancestor` nem látja mergeltnek
> a squasholt branchet, így a script örökre kihagyja. Semmit nem ront el, de nem is takarít.
> Ha squash merge-re álltok át, szólni kell — a feltételt át kell írni.

### GitHub beállítás

Kapcsold be: **Settings → General → Automatically delete head branches**. Ez a merge
pillanatában törli a távoli branchet, squash merge-nél is működik, és a kollégád PR-jeire is
hat. Ezzel a `--remote` kapcsolóra gyakorlatilag soha nem lesz szükséged.

---

## Hibaesetek

### Kifogytam a tokenekből futás közben

| Hol halt el | Mi történik |
|---|---|
| Planner | A futás megszakad, **semmi nem történt**. Tiszta állapot, futtasd újra. |
| Implementer / reviewer | Csak az az egy issue esik ki, a többi megkapja a draft PR-jét. A branchen már megszületett commitok megmaradnak, újrafuttatáskor onnan folytatja. Az még nem commitolt munka vész el. |
| Publisher | Néhány branch PR nélkül marad. Ezt a következő futás **árva-branch sweepje** magától megjavítja. |

### A futás azonnal kilép, üres tervvel

Sorrendben ezt nézd meg:

```
gh issue list --state open --label Sandcastle          # van egyáltalán címkézett issue?
gh issue list --state open                             # …és címkézetlen?
gh pr list --state open                                # in-flight-ok elviszik a többit?
```

Ha az első üres, a másik kettő nem: **hiányzik a címke**. Ez a leggyakoribb eset, főleg friss
`/to-tickets` futás után — a skill nem teszi rá magától.

Ha a címkézett lista nem üres, de a terv mégis üres, akkor tényleg blokkolt minden: vagy nyitott
PR-ek fedik le, vagy egymást blokkolják. Ez utóbbi lehet **kör** is — a planner ilyenkor kiírja
az indoklásában, és kézzel kell feloldani a deklarált éleket.

### „cannot delete branch ... used by worktree"

Előbb a worktree megy, aztán a branch:

```
git worktree remove --force .sandcastle/worktrees/sandcastle-issue-N
git branch -d sandcastle/issue-N
```

### Bezártam egy PR-t, de a branch megmaradt

Ez a planner vakfoltja: nincs nyitott PR (tehát nem in-flight), de a branchen ott a kód. Ha
egy PR-t munka elvetése miatt zársz, mindig `--delete-branch`-csel, és a lokális worktree-t
is takarítsd — különben a következő futás egy félkész branchre ül rá.

### Konfliktus a PR-en

A GitHub „Resolve conflicts" szerkesztője a **`main`-t húzza be a PR branchébe** — ettől a
PR mergelhetővé válik, de **nem lesz mergelve**. Utána még meg kell nyomni a „Merge pull
request" gombot.

Ha gyakran van konfliktus, az jelzés: vagy elavult `main`-ről indultak a branchek (lásd
`git pull --ff-only`), vagy a `/to-tickets` szeletelése túl sok ticketet enged ugyanabba a
fájlba.

---

## Előfeltételek

- `gh` CLI telepítve és bejelentkezve
- Docker fut, és a sandbox image megépítve: `npx sandcastle docker build-image`
- `.sandcastle/.env`: `CLAUDE_CODE_OAUTH_TOKEN` (vagy `ANTHROPIC_API_KEY`) és `GH_TOKEN`
- A `GH_TOKEN` jogosultságai: **Issues (RW)**, **Pull requests (RW)**, **Contents (RW)**,
  Metadata (R)
- A kollégád collaborator a repón, és elfogadta a meghívást

---

## Nyitott kérdés

A Sandcastle reviewere jelenleg **csak a diffet látja, az issue-t nem** — tehát a Standards
tengelyt lefedi, a Spec tengelyt nem. Senki nem ellenőrzi automatikusan, hogy a kód a kért
dolgot csinálja-e; ezt most a te célzott `/code-review`-d és a kollégád emberi reviewja fogja
el.

Ez ~10 sorral orvosolható lenne a `review-prompt.md`-ben (egy `gh issue view` expanzió és egy
Spec szekció), anélkül hogy az agent-agnosztikusságot feladnánk. Szándékos halasztás, amíg
kiderül, hogy a gyakorlatban hiányzik-e.
