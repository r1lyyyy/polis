# Anti-AI-Slop Empirical Research Methodology

`skills/runtime/sim-anti-slop/` is grounded in peer-reviewed corpus linguistics, Wikipedia editorial forensics, and open-source LLM stylistic benchmarks rather than intuition alone.

## Primary Empirical Sources

1. **Kobak, González-Márquez, Horvát & Lause (*Science Advances*, 2024/2025)** — *"Delving into LLM-assisted writing in biomedical publications through excess vocabulary."* Analyzed 15M+ PubMed abstracts (2010–2024) and quantified sharp post-2022 excess spikes in stylistic verbs and adjectives (*delve*, *underscore*, *meticulous*, *notably*, *showcase*, *intricate*, *pivotal*).
2. **Liang, Zou et al. (Stanford University, 2024)** — *"Mapping the Increasing Use of LLMs in Scientific Papers"* and peer-review excess-word studies identifying statistical over-indexing on elevated evaluative qualifiers (*realm*, *intricate*, *meticulous*, *commendable*, *pivotal*, *showcasing*, *versatile*).
3. **Wikipedia:Signs of AI writing (`WP:AISIGNS`, WikiProject AI Cleanup)** — Community-maintained field guide documenting structural and rhetorical LLM tells:
   - Puffery and inflated significance (*stands as a testament*, *watershed moment*, *pivotal*, *beacon*).
   - Tailing participial significance clauses (*", marking a pivotal moment in..."*, *", underscoring the broader..."*).
   - Negative parallelism (*"It is not just X, it is Y"* / *"not only... but also"*).
   - Overused geographic/atmospheric filler (*nestled in*, *vibrant*, *tapestry*, *shifting landscape*).
   - Compulsive Rule of Three (tricolon listing).
4. **Sam Paech (`slop-forensics` / `EQ-Bench`)** — Large-scale cross-model phylogenetic slop profiling documenting statistical convergence across independent LLM families onto identical character names (*Elara*, *Elias*, *Silas*, *Aethelred*, *Thorne*) and structural phrase clichés.
5. **Journalism, Political Worldbuilding & Creative-Writing Trope Audits** — Documented LLM defaults in automated news (*raises questions*, *sparks outrage*, *sparked debate*, *amidst*, *only time will tell*, *sends shockwaves*), fictional media (*The Daily Sentinel*, *The Global Herald*, *The Truth Seeker*), fictional corporations (*OmniCorp*, *Apex Consortium*, *Meridian Group*, *Global Dynamics*), fictional parties (*New Dawn*, *Progressive Vanguard*, *Ascendant Future*, *Crimson Directorate*), and dialogue micro-expression loops (*let out a breath they didn't know they were holding*, *knuckles turned white*, *a beat of silence*, *eyes narrowed*).

## Design Principles Derived From Research

- **Prohibit statistical outliers; guide structural cadence.** Single-word blacklists alone are brittle; `check_slop.py` pairs curated `prohibited` / `discouraged` databases with algorithmic detectors for negative parallelism, tailing participial clauses, consecutive repeated sentence openers, and low sentence-length variance.
- **Explicit historical exceptions.** Every entry records an `exceptions[]` list and `check_slop.py` accepts `--allow` so authentic historical/modern names (*Cyrus Vance*, *JD Vance*, *Reform UK*, *The Daily Chronicle* in 1929 London) are never censored.
- **Census-grounded replacement, not cliché rotation.** `references/voice-and-style-guide.md` instructs models to generate names from era/country birth-cohort distributions and ground parties/outlets in real geography and economic blocs.
