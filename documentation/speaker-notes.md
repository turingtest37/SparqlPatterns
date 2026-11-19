# Speaker notes

One entry per slide: the title, the claim it makes, the caption printed under the figure, and the notes to speak from. Paste the notes into PowerPoint's notes pane, or print this.

Twenty-three slides. Figures are in `slides/` as SVG and `png/` as 3× PNG.

| # | slide | file |
|---|---|---|
| 01 | Where SPARQL Patterns sit | `01-where-sparql-patterns-sit` |
| 02 | Why a model cannot just write the triples | `02-why-a-model-cannot-just-write-the-triples` |
| 03 | The pattern asks; the compiler builds | `03-the-pattern-asks-the-compiler-builds` |
| 04 | Tabular sources — the pipeline | `04-tabular-sources-the-pipeline` |
| 05 | Tabular sources — the join | `05-tabular-sources-the-join` |
| 06 | A row becomes bound variables | `06-a-row-becomes-bound-variables` |
| 07 | Bound variables become an identifier | `07-bound-variables-become-an-identifier` |
| 08 | L ← I → R — the shape of a rule | `08-l-i-r-the-shape-of-a-rule` |
| 09 | Vocabulary I — variables, and where identity comes from | `09-vocabulary-i-variables-and-where-identity-comes-from` |
| 10 | oneOf — one clause, two readings | `10-oneof-one-clause-two-readings` |
| 11 | Vocabulary II — the rule built out of them | `11-vocabulary-ii-the-rule-built-out-of-them` |
| 12 | Vocabulary III — where the bindings come from | `12-vocabulary-iii-where-the-bindings-come-from` |
| 13 | Three modes — transform, derive, correct | `13-three-modes-transform-derive-correct` |
| 14 | Construct, compiled | `14-construct-compiled` |
| 15 | Assert, compiled | `15-assert-compiled` |
| 16 | Rewrite, compiled | `16-rewrite-compiled` |
| 17 | Rule one — the register posts to its code | `17-rule-one-the-register-posts-to-its-code` |
| 18 | Rule two — the contribution climbs | `18-rule-two-the-contribution-climbs` |
| 19 | Rule three — the arithmetic, and what it needs | `19-rule-three-the-arithmetic-and-what-it-needs` |
| 20 | The BIND nobody wrote | `20-the-bind-nobody-wrote` |
| 21 | SparqlRules — patterns as an execution engine | `21-sparqlrules-patterns-as-an-execution-engine` |
| 22 | What it rests on | `22-what-it-rests-on` |
| 23 | The free lunch | `23-the-free-lunch` |

---

## 01 · Where SPARQL Patterns sit

**One artifact reads three ways, and accepts three kinds of source.**

`slides/01-where-sparql-patterns-sit.svg` · `png/01-where-sparql-patterns-sit.png` · 960×400

*Caption under the figure:* The dashed band is the "why not just use X" answer. Ask me to drop it if you would rather not invite the comparison — see the questions below.

### What it shows

- Sources on the left, readings on the right, the pattern as the hinge.
- The pattern is written in the domain ontology, so it is legible to a subject-matter expert, not only to an engineer.

### Decided

- Named alternatives stay. So they have to be complete — OWL added, since it is the first thing this audience will name and omitting it would read as evasion.
- Graph stays as a source. Annotated to say why it is a different kind of input: Document and Table are ingest, Graph is transformation. The claim is that one pattern serves both.


---

## 02 · Why a model cannot just write the triples

**Ask it for RDF and every identifier in your graph is a guess.**

`slides/02-why-a-model-cannot-just-write-the-triples.svg` · `png/02-why-a-model-cannot-just-write-the-triples.png` · 960×430

*Caption under the figure:* Every example is drawn from a working system, not invented for the slide. The _email / _email_address pair is a note in a real prompt, warning the model which of the two exists.

### What it shows

- Four failure modes, all mechanical, none of them visible in the output.
- Sets up the next slide by naming the split: judgement stays, mechanism moves.

### Open questions

- Four boxes or three? "Axioms quietly unmet" is the subtlest and the most expensive.
- Name the domain (clinical protocols) or keep it generic?


---

## 03 · The pattern asks; the compiler builds

**One artifact writes the questions and writes the generator. The model only answers.**

`slides/03-the-pattern-asks-the-compiler-builds.svg` · `png/03-the-pattern-asks-the-compiler-builds.png` · 960×470

*Caption under the figure:* The two arrows out of the pattern are the slide: it writes the questions and it compiles into the answer-processor, so drift between them is not possible.

### What it shows

- σ as a real table — small, tabular, diffable, and gradeable against a human-marked sample.
- oneOf turns a controlled vocabulary into a multiple-choice question, which is the single largest error class removed.

### Open questions

- Is "the question sheet" the right metaphor, or does it undersell what the model is doing?
- Should the σ table carry a confidence or provenance column, since the "FROM" column is already halfway there?


---

## 04 · Tabular sources — the pipeline

**Any file becomes a graph; the pattern says which columns matter and how to clean them.**

`slides/04-tabular-sources-the-pipeline.svg` · `png/04-tabular-sources-the-pipeline.png` · 960×370

*Caption under the figure:* Two steps on one slide because the first is mechanical and the second is where all the modelling lives. If they need separating, the split is at the rule.

### What it shows

- Facade-X is a functor, not a mapping language — it decides nothing.
- The cleaning pipeline is declared, in order, and readable by whoever knows the source.

### Open questions

- mapFrom / mapFirst / mapEach shown by name, or as one row labelled "which column(s)"?


---

## 05 · Tabular sources — the join

**Two files meet in the graph because both compute the same IRI.**

`slides/05-tabular-sources-the-join.svg` · `png/05-tabular-sources-the-join.png` · 960×470

*Caption under the figure:* The "where it does not apply" column is deliberate — the claim is strong and an audience will test it. Better to concede the boundary than be caught at it.

### What it shows

- Deterministic minting replaces entity resolution wherever a shared key already exists.
- Naming the function, rather than repeating the template, is what makes co-identity a statement instead of a coincidence.

### Open questions

- Is the three-column footer too much, or exactly the objection-handling a client slide needs?
- Show the ::virtual:: cleaning here, or leave it to the pipeline slide?


---

## 06 · A row becomes bound variables

**Three columns, three declarations, three values — and every cleaning step visible.**

`slides/06-a-row-becomes-bound-variables.svg` · `png/06-a-row-becomes-bound-variables.png` · 960×480

*Caption under the figure:* Drawn as a sketch on purpose — this and the next slide are the ones an audience should feel they could have drawn on a whiteboard.

### What it shows

- Real data: the doubled spaces in the title and the ::virtual:: tail are what the source actually contains.
- mapEach on the author column yields two values from one cell — the fan-out is visible rather than implied.

### Open questions

- Three columns, or two? The title column exists mainly to show the cleaning.
- Should the hand-drawn treatment spread to the whole deck, or stay on this pair?


---

## 07 · Bound variables become an identifier

**Two slots, one shared function, one node — and a naming policy behind it.**

`slides/07-bound-variables-become-an-identifier.svg` · `png/07-bound-variables-become-an-identifier.png` · 960×470

*Caption under the figure:* Both slots are shown this time — persid and pubid — with each half of the finished IRI circled and traced back to the slot that filled it.

### What it shows

- Slots bind by identity on both halves: the name fills a {slot}, the value names a declared variable.
- The same function is named by the byName variable too — which is what makes the two disjoint sources land in one IRI space.

### Open questions

- Is the separator argument worth its space here, or is it a footnote for the appendix?
- Show the second variable (byName) sharing the function, or is naming it enough?


---

## 08 · L ← I → R — the shape of a rule

**What must be true, what becomes true, and what survives the change.**

`slides/08-l-i-r-the-shape-of-a-rule.svg` · `png/08-l-i-r-the-shape-of-a-rule.png` · 960×430

*Caption under the figure:* Real circles this time. The overlap darkens because both are semi-transparent, so I is literally the intersection rather than a drawn box.

### What it shows

- Three regions, three fates. Everything later in the deck is a choice about the middle one.
- Names the provenance — this is a borrowed construction, not an invented one, which is the credibility argument.

### Open questions

- Is "algebraic graph rewriting" enough, or should it name DPO/SPO here rather than saving them for slide 18?


---

## 09 · Vocabulary I — variables, and where identity comes from

**The foundation: a variable is an individual, so identity is computed rather than matched.**

`slides/09-vocabulary-i-variables-and-where-identity-comes-from.svg` · `png/09-vocabulary-i-variables-and-where-identity-comes-from.png` · 960×250

### What it shows

- A variable is typed as its domain class as well, which is what keeps a pattern valid instance data — checkable by the same SHACL as everything else.
- Two mechanisms, because RDF has two positions: an individual for IRI position, a datatyped literal for literal position.
- MintingFunction plus IriMintingPolicy is where naming conventions stop being a wiki page.

### Open questions

- Does oneOf deserve its own line here, given it does double duty as a constraint and a generator?


---

## 10 · oneOf — one clause, two readings

**Whether a closed list constrains or generates is decided by the rest of the rule, not by a second property.**

`slides/10-oneof-one-clause-two-readings.svg` · `png/10-oneof-one-clause-two-readings.png` · 960×470

*Caption under the figure:* The economy is deliberate: no constrainWith / generateWith pair, because the two readings need no separate vocabulary — the rest of the rule already says which one you meant.

### What it shows

- Same declaration, same compiled clause, opposite effect on cardinality.
- Parameterised generation falls out of existing semantics — no template engine, no loop construct.
- The third role, as a multiple-choice question for a language model, costs nothing extra.

### Open questions

- Are the 90→40 and 30→90 figures worth making real, or is illustrative enough here?
- Does the disjoint-union framing belong here or on the theory slide?


---

## 11 · Vocabulary II — the rule built out of them

**A rule is RDF, so the rule base answers SPARQL like anything else.**

`slides/11-vocabulary-ii-the-rule-built-out-of-them.svg` · `png/11-vocabulary-ii-the-rule-built-out-of-them.png` · 960×175

### What it shows

- The compiler reads the patterns; the driver reads the control block. Two audiences, one file.
- The pattern IS its named graph — no membership vocabulary, and no predicate blacklist to keep in step.
- Governance falls out: which rules delete anything? is a SPARQL query, not an audit.

### Open questions

- Worth showing a real governance query in full, as proof rather than assertion?


---

## 12 · Vocabulary III — where the bindings come from

**Three source kinds, one downstream. That is the whole architectural bet.**

`slides/12-vocabulary-iii-where-the-bindings-come-from.svg` · `png/12-vocabulary-iii-where-the-bindings-come-from.png` · 960×330

### What it shows

- The requested link, drawn: TabularDataSource → SourceMap → LiteralVariable.
- Three source kinds converge on one thing, which is what lets the messy half vary and the rest be one implementation.

### Open questions

- Should DocumentDataSource point at slide 03's σ table explicitly, to close that loop?


---

## 13 · Three modes — transform, derive, correct

**Say which one, and you have said whether your data changes.**

`slides/13-three-modes-transform-derive-correct.svg` · `png/13-three-modes-transform-derive-correct.png` · 960×460

*Caption under the figure:* The three little pictures of G are the slide. Everything else is caption — and if it has to lose a band, lose the right-hand one.

### What it shows

- Answers "does this change my data?" in three pictures, before anyone reads a formula.
- Rewrite is coloured as the risk, which is what earns the safety machinery in sketch 4.
- A trap worth mentioning aloud but not drawing: the same "R repeats all of L" shape means carry forward under Construct, redundant under Assert, and preserve under Rewrite.

### Open questions

- Does the identical-SPARQL fact belong here, or in sketch 4 where the compiler is?
- Is the strategy axis a useful second thought or a distraction on an already-full slide?
- Should this sit before sketch 4 rather than after — modes first, then the engine that runs them?


---

## 14 · Construct, compiled

**f(G) — the result is a new graph, and G is not touched**

`slides/14-construct-compiled.svg` · `png/14-construct-compiled.png` · 960×444


---

## 15 · Assert, compiled

**G ∪ f(G) — identical SPARQL to Construct; only the driver differs**

`slides/15-assert-compiled.svg` · `png/15-assert-compiled.png` · 960×460


---

## 16 · Rewrite, compiled

**DELETE L∖I, INSERT R∖I — the only mode that takes facts away**

`slides/16-rewrite-compiled.svg` · `png/16-rewrite-compiled.png` · 960×492


---

## 17 · Rule one — the register posts to its code

**The whole rule, as authored: a Rule, two patterns, two variables, and two named graphs.**

`slides/17-rule-one-the-register-posts-to-its-code.svg` · `png/17-rule-one-the-register-posts-to-its-code.png` · 960×550

*Caption under the figure:* This is the file, not a summary of it. The two named graphs at the bottom are the match and construct patterns; everything above them describes the rule and its variables and lives in the default graph.

### What it shows

- Open on the shape, not the content. A rule is four things: metadata, two pattern declarations, variable descriptions, and two named graphs holding the actual triples. Point at each in turn before reading any of it.
- The pattern IS its named graph. That is why this is TriG and not Turtle, and it is what removes the need for any membership vocabulary — no spat:hasTriple, no predicate blacklist. "Which triples am I compiling?" is GRAPH { ?s ?p ?o }.
- Why the variables sit outside. variableText and the SparqlVariable type are descriptions of a variable, so they live in the default graph. Only pattern content goes inside the graphs — which is what lets the compiler emit the graph's triples as a BGP with nothing to filter out.
- Each variable is typed twice — as gist:FinancialRegister and as spat:SparqlVariable. So the pattern is simultaneously a placeholder and valid instance data, and SHACL can check it like any other data. An opaque SPARQL string could never allow that.
- Why spat:Once. The rule reads gist:isCategorizedBy and writes gist:contributesTo — different predicates, so its output can never become its own input. A second application would match the same rows and derive the same three edges. Contrast with rule two, which reads what it writes.
- Every term is gist. FinancialRegister and GeneralLedgerAccountCode from gistAcct; isCategorizedBy and contributesTo from gistCore, the latter defined as "the subject helps achieve or fulfill the goals or functions of the object". No new vocabulary — the rules derive facts, not terms.
- The money is not here. It hangs off the journal line items as gist:Magnitude. Two rules go past it before anything adds it up — slide 19.

### If asked

- Why not just post contributesTo with the chart of accounts? You could. It is a rule so that the chart stays the single source of truth and the derived view is always rebuildable from it — and so undo works.
- Is the L pattern really one triple? Yes. Rules are small on purpose; the composition happens between rules, not inside them.
- What if a register has two codes? Two solutions, two contributions. The construct pattern is instantiated once per match, so it needs no special case.


---

## 18 · Rule two — the contribution climbs

**The rule reads what it writes, so the driver runs it until a round adds nothing. That is the third one.**

`slides/18-rule-two-the-contribution-climbs.svg` · `png/18-rule-two-the-contribution-climbs.png` · 960×540

*Caption under the figure:* Counts are worked, not illustrative: three seeded edges close to nine over two productive rounds, and the third application derives nothing.

### What it shows

- ToFixpoint justified rather than asserted — this rule's output is its next input, which rule one's was not.
- Termination is observed, never counted. maxIterations is the backstop for minting rules that could chase forever; it is not what stops this one.
- No negative condition, deliberately — a guard would make the rule non-monotone and the order-independence of slide 23 would go.

### Open questions

- Draw all five derived edges, or keep to R_6110's two for legibility?
- Is the transitivity note better here or on the theory slide?


---

## 19 · Rule three — the arithmetic, and what it needs

**The consolidating rule, complete. One term in it is a proposal; everything else exists today.**

`slides/19-rule-three-the-arithmetic-and-what-it-needs.svg` · `png/19-rule-three-the-arithmetic-and-what-it-needs.png` · 960×614

*Caption under the figure:* The outlined block is the only thing on this slide that does not exist. Everything around it — the rule, the patterns, oneOf, the minting function, the slot — is vocabulary that runs today.

### What it shows

- Set the sequence first. Three rules, not two. Rule one seeds (Once), rule two climbs (ToFixpoint), and this one consolidates (Once again). Phase one is structural and iterative; phase two is arithmetic and runs exactly once.
- Why the sum cannot go in the fixpoint. Add balances as you climb and the first round asserts 6100 = 260, the second asserts 6100 = 400. Assert never retracts, so the graph holds both. That is not a bug — monotone means nothing already true can stop being true, and a running total must retract. So the arithmetic is a separate rule, outside the loop.
- Point at the outlined block. That is the whole proposal: spat:aggregate on the variable that receives the sum. Declared, never written into a pattern — so SparqlPattern stays a pure BGP and the compiler derives the subquery, exactly as it already derives a BIND from a mint (slide 20).
- The distinction it has to carry. A binding is per solution and compiles to a BIND. An aggregation is across solutions and compiles to a grouped subquery. (The proposal now exists in SparqlRules as srul:hasBinding and srul:hasAggregation.) They look alike in RDF and are nothing alike in SPARQL; conflating them would be the mistake.
- The answer is not a number. A bare decimal means nothing in gist. The sum is minted back into a gist:Magnitude carrying its aspect and its unit — house convention, class name as midfix, colon separators. Aggregation and minting compose.
- The oneOf is doing real work. Constraining to one unit is what stops the rule summing dollars and euros into one meaningless total. It is the constraining reading from slide 10, in a case where it matters.

### If asked

- Why bake the unit into the template rather than slot it? A slot naming an IRI-position variable concatenates that node's whole IRI, and you would get a percent-encoded mess. Minting from a controlled term's local name needs a term algebra the vocabulary does not have — which is the honest cost of a multi-currency version.
- What would it refuse? An aggregate variable used in L — it is computed after matching, so it cannot constrain the match. An aggregating rule in Assert mode onto an existing node — the contradiction above. A groupBy the pattern never binds — the same use-before-def check that already guards mint slots.
- Could you group by unit instead of constraining it? Yes, and that is the better multi-currency answer — but then the unit has to reach the IRI, so it needs the same term algebra.
- Is this built? No. Everything else on the slide is.


---

## 20 · The BIND nobody wrote

**The rule never mentions BIND. The compiler derives it from three declarations and puts it in the one place it can go.**

`slides/20-the-bind-nobody-wrote.svg` · `png/20-the-bind-nobody-wrote.png` · 960×520

*Caption under the figure:* This is the answer to "where does ?_Employee_1 come from?" — it is declared as a variable, never as an expression, and the expression is derived. Slide 18 explains why that derivation is a pure function, and why that is what makes an Assert fixpoint converge.

### What it shows

- The gap between what is authored and what executes — and that the gap is closed mechanically, not by judgement.
- Step 4 is the safety story: a slot the match pattern never binds is a refused rule, not a silent UNBOUND.
- CONCAT, ENCODE_FOR_URI and IRI are pure, so re-running mints byte-identical IRIs. That is the termination argument, not an accident.

### Open questions

- Is the ordering band a fifth step in the chain, or a separate slide about the WHERE clause?
- Worth showing the refusal message for an unbound slot, as evidence the check is real?


---

## 21 · SparqlRules — patterns as an execution engine

**A rule is two pictures. The compiler writes the SPARQL, and refuses a rule it cannot run safely.**

`slides/21-sparqlrules-patterns-as-an-execution-engine.svg` · `png/21-sparqlrules-patterns-as-an-execution-engine.png` · 960×440

*Caption under the figure:* Example shown is the minting rule — Person + identifier ⇒ an Employee record. It exercises L, R, I, a mint and a BIND in one screen.

### What it shows

- Three bands: the rule as data, the compile path, the safety story.
- The safety band is the one an enterprise buyer actually reacts to.

### Open questions

- Is the minting rule the right example? Alternatives: classify-a-bond (simplest), read-per-named-graph, or the new read-a-CSV rule.
- Show the three modes here, or give them their own slide?


---

## 22 · What it rests on

**Matching, building and checking are one operation asked three questions.**

`slides/22-what-it-rests-on.svg` · `png/22-what-it-rests-on.png` · 960×420

*Caption under the figure:* Deliberately one spine rather than a survey of four traditions. The claim is that the mode you choose picks the mathematics, and each choice comes with a guarantee you can name.

### What it shows

- Top half: the unification. Bottom half: what it pays for.
- Every row names a theory that predates this work — the point is inheritance, not invention.

### Open questions

- Keep Hom(P, G) and "tgd" as written, or say it in plain language?
- Is the free-lunch strip a footnote here, or its own slide?


---

## 23 · The free lunch

**A set of monotone rules has one answer, whatever order you run them in.**

`slides/23-the-free-lunch.svg` · `png/23-the-free-lunch.png` · 960×420

*Caption under the figure:* Split out of the theory slide because it is the strongest single claim in the deck, and it is a claim about operations rather than about mathematics.

### What it shows

- A guarantee inherited rather than engineered — the citation is ninety years old.
- The check is cheap and complete for the monotone case, unlike the general critical-pair analysis it replaces.

### Open questions

- Name Knaster–Tarski, or is "a standard fixpoint result" enough for the room?
- Worth showing the one non-monotone counterexample, to prove the boundary is real?
