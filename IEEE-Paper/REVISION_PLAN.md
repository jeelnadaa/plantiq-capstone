# Short paper revision: findings and plan

Source: `IEEE-Paper/short_content.tex` (shared by `short.tex` two-column and `short_onecol.tex` one-column).
Input: six photos of the printed two-column `short.pdf` with the guide's red-ink corrections, plus the team's list.
Status: **applied (see section G).**

---

## A. Guide's marked corrections (transcribed from the photos)

### Page 1: title, authors, abstract, introduction
| # | Where | Marked change |
|---|---|---|
| A1 | Author block | "Prof." struck before Deepti C. |
| A2 | Abstract | "the advice they ~~can~~ get" |
| A3 | Abstract | "~~A~~ **The** ResNet-50 **model** classifies a leaf photograph" |
| A4 | Abstract | "into four diseases, or healthy" reworded (classifies a leaf image as one of four diseases or healthy); "~~and~~ flags" becomes a new clause ("it flags") |
| A5 | Abstract | "~~every~~ **Each** dose" (new sentence) |
| A6 | Abstract | "voice, ~~and a~~ marketplace helps" becomes "**It also includes a** marketplace **dedicated to helping** nearby buyers" |
| A7 | Abstract | "so ~~we evaluate the~~ classifier **was evaluated** with group-aware cross-validation. **It** reaches..." |
| A8 | Abstract | "~~On~~ **For** 75 coffee questions" |
| A9 | Abstract | 0.87 / 0.50 / 0.94 / 0.61 written as **87% / 50% / 94% / 61%** |
| A10 | Abstract | "pipeline, ~~and~~ **G**rounded answers" (split sentence) |
| A11 | Abstract | "chatbot ~~behaved~~ **behaves**" |
| A12 | Intro | "spread across a block ~~between two visits of an extension officer~~ **very quickly, before manual supervision can detect them**" |
| A13 | Intro | "fungicide off. ~~and the~~ **The** doses and timings **in extension guides** are in English, ~~that cannot~~ **which also does not** account for..." |
| A14 | Intro | `[3]` circled: first citation in the text is [3] because [1] and [2] were forced to the top with `\nocite`. Numbering must follow order of first appearance. |

### Page 2: introduction, related work, system overview
| # | Where | Marked change |
|---|---|---|
| A15 | Intro para 2 | Whole "Earlier coffee work..." paragraph bracketed with an arrow into **Related Work** (moved). Heading phrase rewritten "**Earlier work based on coffee cultivation**". Citations renumbered in reading order. "a YOLOv8 detector has been combined" becomes "**each combination**..." |
| A16 | Intro end | "re-implementation of earlier ~~coffee~~ work on the same ~~data~~ **coffee-cultivation-based data**" |
| A17 | Related Work | "**Work on image classifiers by** Anudeep K.S. et al. classify **images of** rust..." |
| A18 | Related Work | "Selva Kumar et al. ~~with YOLOv8~~ ... **in order to** detect rust, miner and Phoma. **The system** read the label..." |
| A19 | Related Work | "a remedy, **but** the pipeline uses no environmental data" |
| A20 | Related Work | Sentence "PlantIQ's marketplace does not forecast, so we do not compare it with them" **struck** |
| A21 | Related Work | Table I sits above the text that first refers to it: move so it appears after its first reference |
| A22 | System Overview | "(Fig. 1)" becomes "**Figure 1**" |
| A23 | System Overview | "Each outside service has a fallback..." bracketed (sentence too long; split) |
| A24 | System Overview | "When the weather cannot be fetched, the app says so and shows no numbers" becomes "**When weather data is not available, the app displays an error message and no weather information to users.**" |
| A25 | Methodology | `ResNet-50 [10]` citation circled (citations only in Intro and Related Work) |
| A26 | Equations | "(1)", "(2)" marked "**Equation**": every equation must be referred to by name in the text |

### Page 3: methodology, evaluation setup
| # | Where | Marked change |
|---|---|---|
| A27 | Eq. 3 | Marked "Equation"; needs a text reference |
| A28 | Spray window | "~~and the~~ **The** spray window..." (new sentence) |
| A29 | Chatbot | "a follow-up **question** such as ... is searched ~~as a question~~ about the Bordeaux mixture" |
| A30 | Chatbot | "~~Without a language model~~, **Without the help of a language model**, the chatbot answers..." |
| A31 | Marketplace | "~~computed with the Haversine formula~~" struck, with "(4)" written in the margin. **Decision (team): keep it and show the formula as Equation (4)**, introduced in the text before it appears |
| A32 | Evaluation | "~~We therefore use~~ **Stratified group five-fold cross-validation is used**" |
| A33 | Evaluation | "~~we re-implement~~ GoogLeNet transfer learning **is implemented** ~~after Anudeep K.S. et al. [1] and YOLOv8 after Selva Kumar et al. [2]~~" (citations removed) |

### Page 4: evaluation setup, results
| # | Where | Marked change |
|---|---|---|
| A34 | Advisory setup | "~~We wrote~~ 54 English questions **were written** on..." |
| A35 | Advisory setup | "~~Because of free-tier API limits,~~" struck |
| A36 | Advisory setup | "without ~~seeing~~ **checking** the gold answers" |
| A37 | Chatbot setup | "~~We wrote~~ 43 test conversations (53 turns) **were written**" |
| A38 | Chatbot setup | "which ~~rewrites~~ **rewrites**" re-phrased (passive) |
| A39 | Results | "~~Our~~ **The** revised training recipe"; "(accuracy 0.971 to 0.979)" parenthesis/capitalisation tidy |
| A40 | Results | "Fig. 2" becomes "**Figure 2**" |
| A41 | Results | "so ~~we replaced~~ the filter **was replaced** with the soft preference described ~~above~~ **in Section IV-B**" |
| A42 | Results | "(for example pH 7 instead of 9 to 10 for Bordeaux mixture)" put in parentheses |
| A43 | Results | "three faults, which ~~we~~ **were** fixed before the run in Table IV. The router..." (new sentence) |

### Page 5: results, limitations, conclusion, acknowledgment
| # | Where | Marked change |
|---|---|---|
| A44 | Chatbot results | "~~Since~~ **The** fixes were checked on the same conversations, **due to which** these figures are optimistic" |
| A45 | Chatbot results | "~~printed~~ **prints** its own instructions" |
| A46 | Limitations | "photographs from Karnataka estates ~~are needed~~ **will help provide more accurate results**" |
| A47 | Limitations | "written ~~by the authors~~" |
| A48 | Limitations | "~~The knowledge base has no readable Phoma document, the infection risk is a fixed rule rather than a validated model,~~" struck |
| A49 | Conclusion | "uncovered ~~three~~ **the** faults, that are now fixed" |
| A50 | Acknowledgment | "~~Prof. Deepti C.~~" replaced by "**CCRI**" |

---

## B. Additional problems found in the source (not marked on paper)

### Voice (passive rule)
| # | Location | Problem |
|---|---|---|
| B1 | Abstract | "so we evaluate" (A7) |
| B2 | Intro | "This paper describes its design and compares..." active; becomes "The design is described and each of the first three modules is compared..." |
| B3 | Related Work | "we do not compare it" (removed by A20) |
| B4 | System Overview | "Sellers list lots", "Buyers filter", "The phone's GPS ... give", "A rule sets", "The language model receives" and similar active forms: rewrite where it reads naturally in passive |
| B5 | Evaluation | "We therefore use", "we re-implement", "We wrote" x2, "Claude Opus 5.5 wrote all answers ... and then scored them" |
| B6 | Results | "Our revised", "we replaced", "which we fixed" |
| B7 | Results | Present/past tense mixed in the same paragraph ("behaved", "answered", "printed", "did answer"); results will be in one tense |

### Long sentences (short-sentence rule)
The following run over 35 words and will be split into sentences of roughly 25 words or fewer:
abstract (5 sentences, including the 47-word retriever sentence and the 41-word chatbot/marketplace sentence),
Intro sentence 3 ("Treating them also depends..."), System Overview "All models run on a FastAPI server..." and
"Each outside service has a fallback...", Methodology "Chunks on the diagnosed disease get +0.1...", spray window
sentence, "After generation, every number...", Evaluation "Its 58,549 images...", "On the same folds and
training budget...", Results "Our revised training recipe..." (42 words), Chatbot results "The baseline has no
weather...", Limitations first sentence (34 words), Conclusion first sentence.

### Citations (only in Introduction and Related Work)
| # | Location | Problem |
|---|---|---|
| B8 | Methodology | `ResNet-50 [10]` (A25) |
| B9 | Evaluation | `JMuBEN dataset [11]`, `[1]`, `[2]` |
| B10 | Table II | `GoogLeNet [1]`, `YOLOv8s-cls [2]` in row labels |
| B11 | Table III | `Dense RAG [2]` in row label |
| B12 | Top of file | `\nocite{anudeep,selvakumar}` forces [1],[2] ahead of first use, so the first number read is [3] (A14) |

Fix: ResNet [He et al.] and JMuBEN [Jepkoech et al.] are introduced in Related Work instead; later sections name
the work in words ("the GoogLeNet baseline of Anudeep K.S. et al.") with no bracket number; table rows become
"GoogLeNet (baseline A)", "YOLOv8s-cls (baseline B)", "Dense RAG (baseline)". `\nocite` removed so numbering is
pure first-appearance order and no number is reused unless needed.

### Figures, tables, equations
| # | Problem | Fix |
|---|---|---|
| B13 | "Fig." used for Figure 1 and Figure 2 captions and text | Text says "Figure n"; IEEEtran caption label changed from "Fig." to "Figure" |
| B14 | Equations (1) to (3) never referred to in the text | Each is introduced as "Equation (n) gives ..." immediately before it |
| B15 | Table I floats above its first mention; Tables II to IV and Figures 1, 2 are `[t]` floats that may land before their first mention | Place each float after the paragraph that first refers to it (`[!h]`/`[b]` or moved source position), check final PDF page by page |
| B16 | Table IV is cited in text ("before the run in Table IV") before Table III's results text in some layouts | Order of first mention will be I, II, III, IV, V; Figure 1, 2; Equation 1 to 4 |
| B17 | Table headers use abbreviations ("Leaf diag.", "Acc.", "Faithful.", "Kan-nada" broken across lines) | Spell out or define in the caption |

### Grammar, consistency, tone
| # | Problem | Fix |
|---|---|---|
| B18 | Mixed number formats for the same quantity (0.87 in abstract, 0.867 in results, 87% after A9) | Use percentages for shares/recall/accuracy in prose (87%), keep 3-decimal values only inside tables |
| B19 | "cheap phone", "cheap phones" | "low-cost phone" |
| B20 | "Central Coffee Research Institute" in abstract, acronym "CCRI" only defined in Section IV | Define once at first use in Introduction; abstract keeps the full name |
| B21 | "answered 0.91 of the 29 knowledge questions" | "answered 91% of the 29 knowledge questions correctly" |
| B22 | "Claude Opus 5.5" named as answer writer and judge, but "one model both answered and judged" is a limitation | Keep the fact, passive: "All answers were generated and scored by one language model (Claude Opus 5.5)" |
| B23 | Mixed British/American ("favours", "normalisation", "behaviour") | Keep British/Indian English consistently |
| B24 | "Speech recognition was not evaluated" in Evaluation | Replaced by the new speech evaluation (section D) |
| B25 | Comma splices with semicolons in several places ("...differs; ...", "...wrong value; keyword matching...") | Split into separate sentences |

---

## C. Team's list: how each item is handled

| Item | Plan |
|---|---|
| References to 15 | Section E: the report's 7 + 8 verified extras (coffee cultivation, CNN, dataset, RAG) |
| Passive voice throughout | B1 to B7 plus every guide mark |
| Short sentences | Split every sentence over ~25 words (list above) |
| Remove designations | Drop "Prof." (only designation present); department, university, SRN and e-mail stay |
| Citations only in Intro and Literature Survey | B8 to B12 |
| References in first-appearance order | Remove `\nocite`; renumber; no number reused unless necessary |
| Grammar | Guide marks + B18 to B25 |
| Figure/Table/Equation referenced before they appear, full names, sequential numbering | B13 to B17; add text reference "Equation (n)" for every equation |
| Speech test | Section D |
| Limitations | Remove Phoma document and infection-risk text (A48) and the speech limitation |
| Acknowledgment | Remove Prof. Deepti C.; thank CCRI and two test users with placeholders |
| Keep formal and simple | Final read-through after edits |
| Document everything | This file, updated with a "done" column after the edits, plus `progress.md` entry |

Acknowledgment draft:
> The authors thank the Central Coffee Research Institute (CCRI), Balehonnur, for its published guidance on coffee
> cultivation. The authors also thank [NAME 1], [ORGANISATION / ESTATE 1] and [NAME 2], [ORGANISATION / ESTATE 2], for
> testing the application. The Department of Computer Science and Engineering, PES University, is thanked for its
> support and facilities.

---

## D. Speech evaluation (new)

What is in the repo: `backend/app/services/voice.py` runs IndicConformer-600M (Kannada) and the Svarah
Indian-English Whisper model (English) locally, with Groq/Gemini fallbacks. Neither model is cached on this machine,
there is no `backend/.env`, and no TTS or WER library is installed.

Plan:
1. Test set: the 75 advisory questions already in `compare/03_rag/questions_curated.json` (54 English, 21 Kannada),
   so every spoken question also has a gold evidence passage.
2. Synthesis: `edge-tts` Indian voices, two per language (en-IN Neerja and Prabhat, kn-IN Sapna and Gagan), giving
   108 English and 42 Kannada clips. A copy of each clip with café/field noise at 10 dB SNR is optional.
3. Recognition: the local models exactly as the app calls them (`SpeechToText.transcribe`, fallbacks off).
4. Metrics: word error rate (English), character error rate (Kannada), median latency on the RTX 3070, and the
   end-to-end effect: Recall@3 of retrieval run on the transcript versus on the typed question.
5. Output: `compare/06_speech/` (script, clips list, results JSON, `RESULTS_speech.md`), a new Table V and one
   paragraph each in Evaluation Setup and Results.
6. Stated honestly in the paper: the clips are synthetic, so field accuracy with real growers may be lower.

Needs from you (downloads/external): installing `edge-tts` and `jiwer` into the backend venv; `edge-tts` sends the
question text (no personal data) to Microsoft's TTS service; downloading the two models from Hugging Face
(IndicConformer-600M about 2.4 GB and gated, so an HF token with its licence accepted is needed; Svarah Whisper about
290 MB).

---

## E. References: 7 base + 8 extras = 15

Base list = the 7 references of the Phase 3 report (`Phase-3-Review3/35_Phase3_Report.pdf`, page 61). Both comparison
papers are already in it (Selva Kumar = YOLOv8 + RAG baseline, Anudeep = GoogLeNet baseline):

| Base | Reference |
|---|---|
| R1 | Selva Kumar et al., ICETCS 2024, doi:10.1109/ICETCS61022.2024.10543859 (comparison paper) |
| R2 | Zhao et al., *Agriculture* 14(8):1359, 2024, doi:10.3390/agriculture14081359 |
| R3 | Anudeep et al., *Grenze Int. J. Eng. Technol.* 10(2), 2024 (comparison paper) |
| R4 | Sapkota et al., "Multi-modal LLMs in agriculture: A comprehensive review," preprint, 2024 |
| R5 | Singh et al., "Farmer.Chat," arXiv:2409.08916, 2024 |
| R6 | Santhosha and Umesh, *ASEAN Eng. J.* 13(3):29-38, 2023, doi:10.11113/aej.V13.18846 |
| R7 | Patil et al., *J. Plantation Crops* 50(2):78-84, 2022, doi:10.25081/jpc.2022.v50.i2.7981 |

The current short paper has 4 more that were added later and are not in the report: Lewis (RAG), He (ResNet),
Jepkoech (JMuBEN dataset), Xavier (price forecasting). They are treated as candidates for the 8 extras.
Also: the short paper's entries lack the DOIs the report gives; the DOIs will be added so both lists match.

### The 8 extras (all verified to exist)
| # | Area | Reference (IEEE style) | Verify | Why |
|---|---|---|---|---|
| E1 | Coffee cultivation | P. Talhinhas *et al.*, "The coffee leaf rust pathogen *Hemileia vastatrix*: One and a half centuries around the tropics," *Molecular Plant Pathology*, vol. 18, no. 8, pp. 1039-1051, 2017. | doi:10.1111/mpp.12512 | Rust biology and spread (Introduction) |
| E2 | Coffee cultivation | J. Avelino *et al.*, "The coffee rust crises in Colombia and Central America (2008-2013): Impacts, plausible causes and proposed solutions," *Food Security*, vol. 7, no. 2, pp. 303-321, 2015. | doi:10.1007/s12571-015-0446-9 | Weather-driven outbreaks hit smallholders (Introduction) |
| E3 | CNN, plant disease | S. P. Mohanty, D. P. Hughes, and M. Salathe, "Using deep learning for image-based plant disease detection," *Frontiers in Plant Science*, vol. 7, art. 1419, 2016. | doi:10.3389/fpls.2016.01419 | Foundational CNN leaf diagnosis (Related Work) |
| E4 | CNN, coffee | J. G. M. Esgario, R. A. Krohling, and J. A. Ventura, "Deep learning for classification and severity estimation of coffee leaf biotic stress," *Computers and Electronics in Agriculture*, vol. 169, art. 105162, 2020. | doi:10.1016/j.compag.2019.105162 ; arXiv:1907.11561 | Coffee-leaf CNN incl. ResNet-50 (Related Work) |
| E5 | CNN architecture | K. He, X. Zhang, S. Ren, and J. Sun, "Deep residual learning for image recognition," in *Proc. IEEE CVPR*, 2016, pp. 770-778. | doi:10.1109/CVPR.2016.90 | The ResNet-50 used by PlantIQ (Related Work) |
| E6 | Dataset | J. Jepkoech, D. M. Mugo, B. K. Kenduiywo, and E. C. Too, "Arabica coffee leaf images dataset for coffee leaf disease detection and classification," *Data in Brief*, vol. 36, art. 107142, 2021. | doi:10.1016/j.dib.2021.107142 | JMuBEN, the evaluation dataset (Related Work) |
| E7 | RAG | P. Lewis *et al.*, "Retrieval-augmented generation for knowledge-intensive NLP tasks," in *Advances in Neural Information Processing Systems*, vol. 33, 2020, pp. 9459-9474. | arXiv:2005.11401 ; papers.nips.cc | Origin of RAG (Related Work) |
| E8 | Hybrid retrieval | G. V. Cormack, C. L. A. Clarke, and S. Buettcher, "Reciprocal rank fusion outperforms Condorcet and individual rank learning methods," in *Proc. 32nd Int. ACM SIGIR Conf.*, 2009, pp. 758-759. | doi:10.1145/1571941.1572114 | The RRF used in Equation (2) (Related Work) |

Dropped: Xavier (price forecasting; the sentence that cited it is struck by the guide, A20).
Verified spares if any extra is rejected: Kamilaris and Prenafeta-Boldu, "Deep learning in agriculture: A survey,"
*Comput. Electron. Agric.* 147:70-90, 2018 (doi:10.1016/j.compag.2018.02.016); Gao *et al.*, "Retrieval-augmented
generation for large language models: A survey," arXiv:2312.10997, 2023; Chen *et al.*, "M3-Embedding," *Findings of
ACL 2024*, pp. 2318-2335 (doi:10.18653/v1/2024.findings-acl.137), the bge-m3 model used for dense search.

Every reference is cited only in Introduction or Related Work, numbered by first appearance.

---

## F. Execution order (after approval)
1. Speech evaluation (section D) so its numbers exist before writing.
2. `references.bib`: add new entries; `scripts/make_refs.py`; remove `\nocite`.
3. Rewrite `short_content.tex` section by section (guide marks A1 to A50, then B1 to B25).
4. Caption label "Figure", float placement, Haversine shown as Equation (4).
5. Build `short.pdf` and `short_onecol.pdf` with Tectonic, re-tune `\IEEEtriggeratref`, check every page:
   float order, citation order, no citation outside Sections I and II, no "we/our", sentence-length scan.
6. Update this file with a done column, `progress.md`, IEEE-Paper `README.md`; commit.

---

## G. What was done (applied 2026-11-29)

| Item | Result |
|---|---|
| Guide's marks A1 to A50 | All applied in `short_content.tex`. A31: Haversine kept and shown as Equation (4) (team decision). A15: the "Earlier work" paragraph moved from the Introduction into Related Work. |
| Passive voice | No "we", "our" or "us" left in the paper body (scripted check). Results written in present tense, setup in past tense. |
| Short sentences | Long sentences split; mean sentence length about 16 words. |
| Designations | "Prof." removed. |
| Citations only in Sections I and II | All `\cite` commands sit in the Introduction, Related Work and Table I (which belongs to Related Work). Later sections name the compared work in words ("the GoogLeNet method of Anudeep K.S. *et al.*"); table rows use footnotes a/b instead of numbers. |
| Correct paper for each comparison | GoogLeNet baseline = Anudeep K.S. *et al.*; YOLOv8 classifier, dense RAG baseline and LangChain chatbot baseline = Selva Kumar *et al.*; dataset = Jepkoech *et al.* (JMuBEN); backbone = He *et al.* (ResNet); fusion = Cormack *et al.* (RRF); RAG = Lewis *et al.* |
| Reference order | `\nocite` removed; numbering is first-appearance order [1] to [15], no number reused outside Table I. |
| References | 15 = the report's 7 + 8 verified extras (Section E). DOIs added to every entry that has one (`make_refs.py` now appends them; this also adds DOIs to the full paper's list). |
| Figures, tables, equations | Caption label "Figure" (not "Fig."); text says "Figure n", "Table n", "Equation (n)" before each one appears; order Table I, Figure 1, Equations (1) to (4), Table II, Figure 2, Tables III, IV, V. Checked on the rendered pages. |
| Table headers | "Leaf diag.", "Acc.", "Faithful.", "Params", "Kan-nada" spelled out. |
| Figure 2 | X-axis labels wrapped so they no longer overlap. |
| Numbers | Percentages in prose (87%, 94%...), three decimals only inside tables. |
| Limitations | Phoma document, infection-risk and speech sentences removed; "by the authors" removed. |
| Acknowledgment | Prof. Deepti C. removed (she is an author); CCRI thanked; two testers as placeholders `[NAME 1], [ESTATE / ORGANISATION 1]`, `[NAME 2], [ESTATE / ORGANISATION 2]`. **Fill these in before submission.** |
| Speech test | New: `compare/06_speech/speech_bench.py`, results in `compare/results/RESULTS_speech.md`. WER 8.6% (EN) / 9.9% (KN) clean, 11.0% / 12.4% at 10 dB; Recall@3 typed vs spoken 0.852 vs 0.824 (EN), 0.619 vs 0.595 (KN, router off). New Evaluation paragraph, Section VI-D, Table V, abstract and conclusion sentences, keyword "speech recognition". |
| Answer scoring wording | Team asked to write "scored by the team"; not done because the scores came from the LLM judge. Text now says, in passive voice, that answers were scored by the same language model (model not named). `compare/03_rag/team_review_sheet.csv` lets the team review all 162 scores; after that, "the scores were reviewed by the team" can be added truthfully. |
| Build | `short.pdf` 7 pages, `short_onecol.pdf` 8 pages, no overfull lines; reference columns re-balanced (`\IEEEtriggeratref{11}`). |
| Table IV n/a (follow-up, 2026-11-30) | "Correct" needs a gold answer. Greeting and injection conversations have none (only behaviour is checked), so n/a stays, now with a footnote. The Weather row wrongly showed n/a: one weather conversation (wx08) has a gold answer and was already counted in the "All (43)" row (29 = 10 + 10 + 8 + 1). Now 1.00 / 0.50 with a footnote, matching the full paper. |
| Table IV redesign (follow-up, 2026-11-30) | Footnote markers (1.00a, n/ab) removed. The "Expected behaviour" column was 1.00 in every PlantIQ row (also before the fixes), because each check tests whether a built-in feature is present (live weather, Kannada reply, past scan, refusing injection). It moved from the table into the text with that explanation (43/43 vs 15/43). Table IV now shows only correctness on the 29 knowledge questions (no n/a). The text adds faithfulness, which shows a real weakness: 93% overall, 73% for photo answers. Abstract and conclusion now lead with correctness (91% vs 38%) instead of "all 43 conversations". Reference columns re-balanced (`\IEEEtriggeratref{9}`). |
| Equation labels and float placement (follow-up, 2026-11-30) | Equation tags print "Equation 1" to "Equation 4" instead of "(1)" (amsmath `\tagform@` redefined), and the text says "Equation 1" etc. Figure 1 redrawn as a one-column, top-to-bottom diagram (it was a page-wide `figure*`, which LaTeX can only put at the top of a later page, two paragraphs after its mention). Every float now uses `[H]` (float package) and sits in the source right after the paragraph that first names it; `\raggedbottom` stops headings being stretched apart. Checked on the rendered pages: Table I, Figure 1, Table II, Figure 2, Tables III, IV, V each appear directly after their first mention (or at the top of the next column/page when they cannot fit below it). |
