# STRATEGY — News-image 05/12 V3 (fresh rebuild)

## Bounty
"Sum up 5 December's world news in one image" ($100 FREE, slug
`news-image-20261205`, closes 07/12 07:00 +07).

## Model (rule 20)
Architecture copied exactly from @icantcodefyi's NI05 entry "Saturday
5 December 2026: the world in one day" (dev 99.0%, submission
01a24659-5865-7447-8b1e-10e8a82bd8f6): dark-navy masthead with a huge
serif date + gold kicker + right block; ticker of the four biggest
stories; navy THE DAY IN NUMBERS band (6 numbers); thin UTC timeline;
3 EQUAL leads + 5 + 5 cards; red banner stamp on every scene; region
label in red caps; WHY IT MATTERS on the leads; source line + status
pill (CONFIRMED green / REPORTED amber / CLAIM dark amber / DATA blue)
on every card; world map with numbered pins bottom-left; 24 one-line
briefs bottom-right ("ALSO ON… 24 MORE"); pink EXCLUDED band; footer
with the status legend. All headlines, decks, numbers, scenes and
briefs are original Dec 5 reporting — no text copied from his entry.

## Content — 37 stories, 8 regions
13 drawn scenes + 24 briefs. Every story happened or was first
reported on Saturday 5 December 2026 (any timezone).

### Leads (3, equal size)
1. UKRAINE · WAR — Russian barrage hits Kyiv and Kaniv, killing 4
   (123 drones + 25 cruise missiles; Kaniv dam road shut). CONFIRMED.
2. THE GAMBIA · ELECTION — Gambia votes by marble as Barrow seeks a
   3rd term (7 candidates, no run-off; 1,773 polling stations).
   CONFIRMED.
3. MARKETS · CRYPTO — Bitcoin sinks below $41,500 on encryption fears
   (first under $50,000 since 2024; Ether ~$1,280). DATA.

### Scenes 4–13
4. MI6: Russia's war dead pass 600,000 (Doha Forum). CONFIRMED.
5. Indian tanker struck by projectile off Fujairah; 33 crew safe.
   CONFIRMED.
6. Iran says friendly fire downed the US F-16 (pilot rescued; US says
   cause under study). CLAIM.
7. Gunmen seize mine workers at Reko Diq; 8 dead, ~30 held, all 7
   attackers shot. CONFIRMED.
8. Storms flood 12 tent camps in Gaza; 4,000+ hit. CONFIRMED.
9. Dozens killed in Plateau village raids (locals 30+ in one village).
   REPORTED.
10. SpiceJet grounds every scheduled flight; down to 6 planes.
    CONFIRMED.
11. Fort Hood shooter executed by firing squad, 19:00 UTC; first US
    military execution since 1961. CONFIRMED.
12. Sixers win WBBL final off the last ball (1 wicket). REPORTED.
13. Machado and González march for elections (Coromoto). CONFIRMED.

### Numbers band (6 numbers, 6 different stories)
123 drones over Kyiv · 1,773 Gambia polling stations · 950 workers out
of Reko Diq · 30+ dead in one Plateau village · 6 planes left at
SpiceJet · $1,280 Ether's low.

### Timeline (UTC)
05:49 M6.1 quake, East Pacific · 08:00 Gambia polls open · 13:03
Bitcoin $41,500 · 17:00 Gambia polls close · 19:00 Fort Hood execution.

### Briefs 14–37
Moscow · Doha (Lavrov) · Zaporizhzhia (IAEA) · Washington (Waltz) ·
Doha (ceasefire) · Hormuz (drone boat CLAIM) · Riyadh (Houthi missile)
· Beirut (day of rage) · Addis Ababa (presidential system) · Taipei
(defence budget) · Islamabad (Berlin envoy) · Wamena (Hercules) ·
Canary Is. (365 migrants) · Havana (leaflets) · Montevideo (Lula) ·
New Delhi (RBI 6%) · Paris (OECD 3.2%) · New York (Nvidia −7.8%) ·
Pacific (M6.1, no damage) · Geneva (chess rest day) · Kashmir (first
snow) · Aachen (Charlemagne Prize) · Melbourne (Niemann) · Abu Dhabi
(Norris fastest).

### Regions (map pins 1–13)
Middle East 4 · Europe 1 · Asia 2 · Africa 2 · Oceania 1 · Latin Am. 1
· N. America 1 · Global 1 (pin 3, Bitcoin, is worldwide; pins 5 and 6
sit beside pin 4 in the Gulf).

### EXCLUDED (not 5 Dec — audit: none of these appears in the 37)
4 Dec F-16 crash · US jobs −6,000 · Bolton jailed · Fujian tunnel fire
· Papua toll 64 · 3 Dec Sarov blast. Note: the Fujian tunnel fire was
first reported on 4 Dec, so it is excluded even though it led some
5 Dec digests; the F-16 crash itself was 4 Dec — only Iran's
friendly-fire claim (scene 6) is a 5 Dec story.

## Build
`render.py` (Pillow, build-time only) draws the 1024×1024 broadsheet
and writes `entry.png`. `main.py` is stdlib-only and copies the
committed `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
Grader-style verify: `python3 -P -s main.py` from a fresh empty dir,
twice — both outputs byte-identical to the committed `entry.png`.

## Self-check (rule 19) — defects found and fixed
1. Lead cards: source line collided with the status pill (pill drawn
   twice, once overflowing the card edge) — rewrote the lead card to
   draw the pill once, right-aligned, and tightened scene/headline
   leading so WHY IT MATTERS no longer runs into the source line.
2. Footer ran off the right edge — shortened (dropped the TODAY clause;
   no TODAY pill is used).
3. CLAIM pill was bright yellow with white text (unreadable) — darkened
   to (150, 100, 0).
4. Gambia scene: the hand + marble read as a floating blob — redrew as
   a marble dropping on a dotted path into the drum, crowd heads behind.
5. F-16 scene: top-view silhouette read as a dark blob — redrew as a
   clean side-profile jet.
6. Map: Gulf pins 4/5/6 overlapped into one blob — nudged 5 and 6 apart.
7. Reko Diq deck wrapped to 3 lines — shortened to 2 lines.
8. Bitcoin coin crowded the chart — shrank from r=52 to r=44.
9. Region-counts line overflowed the map column into the briefs —
   split onto two lines at 8px and dropped the map note.
