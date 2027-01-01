# One Queue for Precatórios

## A queue no one can silently jump: append-only registry, Merkle commitments and public anchors for Brazil's constitutional court-debt payment order

*Technical and institutional proposal. Not an endorsement by any public body. Norms and facts were checked against the cited sources on 31 December 2026, with a verified update on 1 January 2027 (EC 143/2026 and CNJ Resolution 716/2026); anything that could not be verified is marked as unverified.*

---

## 1. The problem

Winning a lawsuit against the Brazilian State does not pay like an ordinary debt. The creditor receives a **precatório** — a payment requisition that joins a constitutional queue. Article 100 of the Federal Constitution orders that payments owed by public treasuries under court judgments be made **"exclusively in the chronological order of presentation of the precatórios"**, and forbids earmarking budget appropriations for specific cases or persons.

The queue is long, opaque, and run by each court's internal systems. Three simple questions have no answer a creditor can verify by herself today:

1. **What is my real position in the queue?** (She depends on the court's published list — a snapshot, not a proof.)
2. **Was the order respected?** (A wrongful payment ahead of her is found late, by audit or denunciation.)
3. **Is today's list the same as yesterday's?** (PDFs and web pages can be republished with retroactive changes nobody notices.)

The legal system already treats violation seriously: art. 100, §6 authorizes **seizure (sequestro)** of the amount when a creditor's right of precedence is bypassed (*preterimento*), and §7 makes a court president who delays or frustrates regular payment liable for a crime of responsibility. But those remedies are **ex post and depend on someone noticing**. This proposal attacks the earlier point: **make bypassing technically evident, immediately, to anyone** — without trusting the list operator.

Queue-jumping takes three concrete forms: **retroactive insertion** (an entry appears as if presented earlier), **silent reordering** (positions swapped with no public act), and **preteriting payment** (a later creditor is paid while an earlier, legally preferred one is left unpaid with no recorded justification).

## 2. The queue is not FIFO: the legal order the system must implement

| Class | Who | Basis |
|---|---|---|
| 0 — Super-preference | Alimentary credits whose holders (original or by inheritance) are 60+, seriously ill, or persons with disability — **up to 3×** the statutory small-value (RPV) limit, fractioning allowed; the remainder returns to chronological order in its class | CF art. 100, §2 (EC 94/2016) |
| 1 — Alimentary | Alimentary debts (wages, salaries, pensions, social-security benefits, death/disability indemnities under civil liability, etc.), preferred over all others except class 0 | CF art. 100, §1 |
| 2 — Common | All other precatórios, in chronological order of presentation | CF art. 100, head |

Side rules respected by the design:

- **RPVs are off-queue.** Small-value obligations (art. 100, §3) do not go through the precatório regime; they are a separate track, not modelled here.
- **Moment of presentation.** Under CNJ Resolution 303/2019 (updated by CNJ Resolutions 448/2022 and 482/2022), presentation is the **receipt of the precatório writ by the court** linked to the executing judge. That instant — not the judgment date — orders entries within a class.
- **Partial super-preferential payment does not move the creditor.** CNJ Resolution 303/2019 records that entries partially settled via the super-preference parcel **keep their original position**.
- **Assignment changes the holder, never the position.** Creditors may assign credits in whole or in part without the debtor's consent (art. 100, §13); assignment only takes effect after communication, by filed petition, to the court of origin and the debtor entity (§14, as amended by EC 113/2021). The assignee does not inherit the super-preference.
- **One list per debtor entity.** CNJ Resolution 303/2019 (art. 53) assigns the chronological list of each entity to the State Court of Justice, covering state, labour, federal and military jurisdictions — hence this model's queue unit: **(debtor entity, budget year)**.

### 2.1 Context that changes the pace, not the order

- **EC 113/2021** — Selic as the single adjustment index for judgments against the Treasury; new assignment and set-off rules.
- **EC 114/2021** — an annual cap for the Union (art. 107-A ADCT) and a payment order for the backlog (§8: RPVs; super-preferred; alimentary up to 3× RPV; other alimentary; all others).
- **STF, ADIs 7047 and 7064 (30 Nov 2023, rapporteur Justice Luiz Fux)** — the EC 114 cap was confined to fiscal year 2022 and its extensions struck down; extraordinary credits were authorized to clear the backlog.
- **EC 136/2025 (9 Sep 2025, from PEC 66/2023)** — annual payment limits of **1%–5% of net current revenue** for states, the Federal District and municipalities, scaled by the overdue stock (art. 100, §§23 ff.); budget cut-off moved to **1 February** (§5); adjustment by **IPCA + 2% p.a. simple interest, capped at Selic**; the special regime's 2029 deadline abolished. EC 136 is challenged in **ADI 7873**, pending before the STF as of this paper's collection date — the rules are in force.
- **EC 143/2026 (11 Dec 2026, in force since publication — art. 9 of the amendment)** — without touching the chronological order, it created **pace** filters for precatórios, focused on federal ones: the **conformity incident** before a specific CNJ collegiate body with Executive participation (art. 100, §5-A) — opened by 31 December, it bars submission of the precatório to the Executive until concluded (§5-B); opened between 31 December and 1 February, it suspends payment of one already submitted (§5-C); a prior **conciliation chamber** for high-value Union precatórios, with uniform conditions and a minimum discount per bracket (§§5-D and 5-E); and **set-off** of precatórios held by states, the Federal District and municipalities with overdue debts to the Union, before budget inclusion (§5-F). In the transition (art. 3 of the amendment), the Union has 30 days from publication to open the incident over precatórios already submitted, with payment stayed, and the Judiciary re-submits the list within 60 days, without those under review. **CNJ Resolution No. 716 of 18 December 2026** created the Precatório Conformity Chamber and regulated the incident — and recorded the point that matters to this model: a suspended precatório **stays on the chronological list, keeping its position** (art. 5, II). It is institutional confirmation of this paper's thesis: the pace may be halted by a public act; the order does not move in silence.

The lesson: **the pace of payment is a recurring political decision** (caps, deadlines and indices change by amendment). **The order is not** — it is the stable core since 1988. That core is exactly what can be sealed technically.

## 3. Alternatives assessed

Criteria: (i) verifiable immutability of the order; (ii) permissionless public auditability; (iii) privacy/LGPD; (iv) cost and operational complexity; (v) governance (who writes, who validates); (vi) fit with legal classes, assignments and partial payments.

### (a) Public permissionless blockchain as the queue registry
- **For:** censorship resistance, public timestamping, no single controller.
- **Against:** creditor data cannot live on an immutable public chain (LGPD — and even careless hashes leak by correlation); fee volatility; probabilistic finality; and the decisive point: **the authority to say who entered the queue belongs to the court** — a public chain does not solve who writes the truth, it only freezes whatever was written. Tokenizing the credit (which the Brazilian market already does for secondary trading) is a different thing: it addresses creditor liquidity, not the integrity of the official queue, and a tokenized assignment still needs communication to the court to take effect (art. 100, §14).
- **Verdict:** rejected as the registry. Retained only as **one possible anchor channel** (publishing a 32-byte hash carries no personal data).

### (b) Permissioned blockchain (consortium of courts and entities)
- **For:** identified writers, formal governance, better privacy than (a).
- **Against:** consensus among dozens of courts and thousands of entities is an enormous political-institutional project to obtain a property a signed log already provides: **a total order of events**. Consortium chains solve distrust *among concurrent writers*; here there is **one natural writer per queue** (the court managing the list) and everyone else is an auditor. It adds cost, vendors and failure surface without adding any guarantee to the citizen, who would end up trusting the published root anyway.
- **Verdict:** rejected — too much machinery for the actual problem.

### (c) Append-only registry with Merkle commitments and periodic public anchors ✅
- Each queue (entity, year) is an **append-only event log** (presentation, recognized preference, assignment, partial/full payment), hash-chained and signed by the court.
- Over the parcelas sorted by the legal key, a **Merkle tree** is built; its root, plus the log head, is **published and anchored outside the court** at short intervals (e.g. daily) — official gazette, CNJ repository, independent mirrors, and optionally a timestamp on a public blockchain.
- Anyone holding yesterday's anchored root detects any rewrite today: inserting, removing, reordering or changing a value changes the root; rewriting the log breaks the hash chain.
- **For:** full auditability with commodity technology (SHA-256), near-zero cost, privacy by design (pseudonymous leaves), simple governance (the court writes and signs; everyone verifies).
- **Against:** it cannot stop a court from *publishing a wrong queue from the start* — it stops it from **changing it unnoticed** (see limits, §6).

### (d) Reinforced active transparency, no cryptographic commitment
- More frequent lists, open formats, version history.
- **Decisive flaw:** without a cryptographic commitment, the "previous version" can be replaced at the same address; a history hosted by the interested party is not evidence against it. This is the status quo with better makeup.
- **Verdict:** insufficient alone; absorbed as the presentation layer of model (c).

## 4. The chosen model: the Verifiable Single Queue (hybrid c + governance from b, without b's chain)

### 4.1 Unit and ordering key
- **Queue unit:** (debtor entity, budget year), mirroring the single list of CNJ Resolution 303/2019.
- **Legal ordering key** of each parcela: `(class, presentation_seq, part)`, with class ∈ {0 super-preference, 1 alimentary, 2 common}, `presentation_seq` the sequential number of receipt of the writ at the court (monotonic; the write API cannot backdate), and `part` distinguishing the super-preference parcel (capped at 3× the RPV limit) from the main parcel, which keeps the original `seq`.
- Ordering is a **public, deterministic function of the leaf data**: any verifier re-sorts and checks, without trusting court software.

### 4.2 Signed append-only event log
Events: `PRESENTATION`, `PREFERENCE_RECOGNIZED` (with legal basis), `ASSIGNMENT` (from/to pseudonyms, position unchanged), `PARTIAL_PAYMENT`, `PAYMENT`, `RECTIFICATION` (never edits the past: appends a correcting event referencing the corrected one, with grounds). Each event carries the previous event's hash — rewriting any event invalidates all that follow.

### 4.3 Commitment and anchor
- At each closing (suggested: daily, and always before any payment batch), the court publishes the **snapshot**: Merkle root of the parcelas in legal order + log head + counts, **signed** with the court's institutional key.
- The anchor is replicated beyond the writer's reach: official gazette, CNJ repository, third-party mirrors (universities, bar association, press, this project) and, optionally, a hash transaction on a public blockchain — where blockchain serves **as a notary of one hash**, not as the system.
- In this design, a payment is only valid if it references an anchored snapshot: **payments are made against a public root**, and the payment batch becomes a log event.

### 4.4 What the creditor gets: a position proof
At presentation, the creditor receives a **receipt** (outside the public tree) linking her identity to the leaf's pseudonymous identifier. With it, at any time, she can obtain: her **position** in the legal order and that of her parcelas; a **Merkle inclusion proof** verifiable in the browser against the anchored root, with no one's permission; and the event history of her leaf (preferences, assignments, partial payments).

### 4.5 Queue-jumping detection (the core property)
An independent verifier, using only anchored snapshots and the public log, proves or refutes each payment:
- **Preterition:** if a payment goes to parcela *P* while an earlier parcela *A* in the legal order is open, with no public event justifying it (e.g. a formal direct settlement, a separate registered track), the verifier flags the preterition — the same fact that today grounds seizure under art. 100, §6, but **detectable by anyone, on the day**, not months later by audit.
- **Retroactive insertion / reordering:** any difference between the current queue and the queue rebuilt from the previous anchored snapshot plus later events breaks verification.
- **Double assignment:** the leaf has a single current holder in the log; a second assignment of the same credit appears as a public conflicting event, not as a hidden fact discovered at payment time.

### 4.6 Privacy (LGPD)
The public tree holds only: pseudonymous requisition identifier, entity, year, class, sequence, amount and status. **Names, taxpayer IDs and health data never enter a leaf** — super-preference status is attested by the court in the `PREFERENCE_RECOGNIZED` event without publishing the medical reason. The identity↔leaf link lives in the creditor's receipt and the court's internal systems, under the LGPD.

### 4.7 Governance
- **Writes:** the court managing the list (who writes today).
- **Signs:** the court's precatório office/presidency, with an institutional key and a published rotation policy.
- **Anchors and mirrors:** the CNJ and any interested third party — anchoring is copying a hash; the more mirrors, the more useless rewriting becomes.
- **Verifies:** anyone, with open software (this repository's prototype is the minimal reference).

## 5. Prototype (demonstration)

`src/fila_unica/` implements the core in pure Python (stdlib `hashlib`/`json` only): legal classes with super-preference fractioning at 3× the RPV limit (including the exact 3× boundary), assignment without position change with double-assignment rejection and detection, append-only rectification that never edits past events, hash-chained log, Merkle tree ordered by the legal key, position proof, and detection of queue-jumping (including partial preterition) and tampering (retroactive insertion, reordering and value change all break verification against the snapshot). Suite: `tests/test_queue.py` (27 tests). **It is a demonstration** with fictitious values — not an official system, containing no real data, and no substitute for court systems.

## 6. Honest limits — what this does NOT do

1. **It creates no money.** Caps (EC 136/2025), deadlines and indices are political and legislative decisions; the queue may lawfully move slowly. The model protects the **order**, not the pace.
2. **It does not prevent default or a new amendment.** Congress can change the rule tomorrow; what the model guarantees is that the change must be **public and prospective** to pass verification — the past cannot be rewritten in silence.
3. **It does not prove the queue was born right.** If a precatório is omitted **before** the first snapshot that should contain it, the proof covers what was registered. Mitigations: a presentation receipt with sequence and hash handed to the creditor at filing (whoever is omitted holds her own proof to demand inclusion), and reconciliation with the executing judges' writs.
4. **It does not replace the Judiciary.** Preferences, assignments and settlements remain legal acts decided by people and judges; the system records and makes them verifiable — it does not decide.
5. **Key compromise is a real risk.** Snapshot signing demands serious key management (HSM, rotation, public revocation); without it, the anchor loses force.

## 7. Adoption roadmap (proposal)

1. **Pilot with one court and one entity** (one queue, one year): daily snapshots anchored in the official gazette and an external mirror, in parallel with the current list — no change to registry systems in the first cycle.
2. **Presentation receipt** to the creditor with sequence + hash, and a public position-verification page.
3. **Open verifier** maintained by a third party (CNJ/universities/civil society) rebuilding the queue from the anchors.
4. **CNJ regulation** (updating Resolution 303/2019): snapshot format, anchor periodicity, key policy.
5. **Entity-by-entity expansion**, with legacy lists sealed by an initial public snapshot open to challenge for a fixed period.

## Sources verified (collected 31 Dec 2026; update 1 Jan 2027)

- Federal Constitution, art. 100, head and §§1, 2, 3, 5, 5-A to 5-F, 6, 7, 9, 13, 14 and 23 ff. (compiled text, incl. EC 62/2009, EC 94/2016, EC 113/2021, EC 136/2025 and EC 143/2026).
- EC 113/2021 (Selic; assignment) and EC 114/2021 (cap — art. 107-A ADCT; §8 order).
- STF, ADIs 7047 and 7064, judgment of 30 Nov 2023 (cap confined to 2022; derivative unconstitutionality; extraordinary credits).
- EC 136/2025, promulgated 9 Sep 2025 (1%–5% of net current revenue limits; 1 February cut-off; IPCA + 2% capped at Selic; end of the 2029 deadline); ADI 7873 pending.
- EC 143/2026, promulgated 11 Dec 2026 and in force since publication (official text at the Presidency's Legislation Portal, checked 1 Jan 2027): art. 100, §§5-A to 5-F (CNJ conformity incident; conciliation chamber for high-value federal precatórios; set-off) and art. 3 of the amendment (30/60-day transition).
- CNJ Resolution No. 716 of 18 Dec 2026 (official text at the CNJ portal, checked 1 Jan 2027): creates, *ad referendum* of the Plenary, the Precatório Conformity Chamber; art. 5, II — a suspended precatório stays on the chronological list, keeping its position.
- CNJ Resolution 303/2019, updated by CNJ Resolutions 448/2022 and 482/2022 (precatório management; moment of presentation; chronological list, art. 53; super-preference parcel keeps position).
- Existing Brazilian secondary market and tokenization of precatórios (court-credit trading platforms): the existence and nature of the practice (liquidity/assignment) verified, with no endorsement of any company; discount percentages from commercial material are **not** adopted in this paper as verified data.

*One Queue for Precatórios — an open proposal. Any court, body, institution or person may apply and implement it, without authorization.*
