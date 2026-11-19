# SparqlPatterns Definitions — Design Notes & Improvement Backlog

Scope: this file is about the **pattern language itself** (`SparqlPatternsDefinitions.ttl`).
For how the language is *used* to write and run rules (compilation, execution), see
[SparqlRules](https://github.com/turingtest37/SparqlRules).

**Split (2026-09-23):** the Rule / RuleSet / RewriteMode vocabulary -- `srul:Rule`,
`hasMatchPattern`, `hasConstructPattern`, `rewriteMode`, the three mode individuals,
`ApplicationStrategy`, `FilterCondition` and the rest of the rule-execution machinery
this doc describes below -- now lives in the
[SparqlRules](https://github.com/turingtest37/SparqlRules)
project (`ontologies/SparqlRulesDefinitions.ttl`, prefix `srul:`), together with the Python
compiler that runs those rules, so that any engine that executes rewrite rules can use it.
`SparqlPatternsDefinitions.ttl` keeps the pattern vocabulary itself (`SparqlPattern`,
`SparqlVariable`, IRI minting) and the data-source/`SourceMap` mapping vocabulary. The
design rationale below still applies to `Rule` conceptually; only its IRI namespace and
home file changed.

## What the pattern language is

A way to express an RDF **graph pattern as data** — a pattern that can serve as the CONSTRUCT
part of a SPARQL query and, combined with further SPARQL, as a general-purpose filter. The
larger goal it feeds: a pattern can play the role of **I, L, or R** in a graph-rewrite span
(L ← I → R), so patterns become the building blocks of graph-to-graph functions.

Built on gist, Semantic Arts' upper ontology. Imports gistCore. Namespaces:
- gist upper ontology: `https://w3id.org/semanticarts/ns/ontology/gist/`
- patterns: `https://w3id.org/sparqlpatterns/ns/` (prefix `spat:`)

## How it works (current design, as reviewed)

- **Resource-position variable** = an individual typed as BOTH its real domain type and
  `spat:SparqlVariable` (e.g. `:_IDType_1 a gist:IDType, spat:SparqlVariable`). The pattern
  graph is therefore *simultaneously* valid domain data and a variable placeholder.
- **Literal-position variable** = a literal typed `^^spat:var` — a datatype restricting
  strings to `[?$][A-Za-z_][A-Za-z0-9_]*` — sitting exactly where an ordinary literal value would.
- `spat:variableText` — the `?name` string to emit for a variable.
- `spat:iriTemplate` — RFC 6570 Level 1 template for minting IRIs (Level 2 is not supported).
- `spat:SparqlPattern` — a pure Basic Graph Pattern. No FILTER/OPTIONAL/UNION in the core.
- `spat:oneOf` — a closed list of allowable values for a variable (like SPARQL VALUES).
- `spat:instructionText` — free-text escape hatch for whatever doesn't fit the vocabulary.

## Design rationale worth preserving

**Why the "individual typed as both domain-type and variable" trick matters.** Because a
pattern *is* real RDF using the real domain classes/properties, a reasoner or SHACL processor
can validate it like any other instance data (e.g. is `:_IDType_1`'s use legal for its
domain type?). Opaque SPIN/SHACL-Rule SPARQL-text blobs cannot be checked this way. Don't
regress to storing patterns as SPARQL strings.

**Why `SparqlPattern` is deliberately just a BGP.** A pure BGP is the *intersection* of what
the two rewrite roles need: as L it's a conjunctive query (= graph-homomorphism match), as R
it's a flat graph template. Adding FILTER/OPTIONAL/UNION to the core class would break safe
dual-use, because none of those have meaning on the construct (R) side. Keep richer query
constructs out of the core; push them into surrounding SPARQL or `instructionText`.

**`oneOf` is also a generator.** On the match side it constrains. On the construct side, a
variable bound to `oneOf (v1 v2 v3)` naturally expands to one instantiated copy of the
pattern per value — a disjoint union / coproduct. This is a cheap route to parameterized
graph generation; worth documenting explicitly in the ontology as an intended use.

## Status

Backlog items 1 and 2 below are **done**; the vocabulary carries `srul:Rule`,
`hasMatchPattern`, `hasConstructPattern`, `rewriteMode` and the three mode individuals
(now in SparqlRules -- see the Split note above), and
`SparqlRulesShapes.ttl` enforces the constraints. Item 3 remains the standing contract.

Files in this repo:

| file | what it is |
|---|---|
| `ontologies/SparqlPatternsDefinitions.ttl` | the pattern/variable/minting/data-source vocabulary |
| `ontologies/SparqlPatternsShapes.ttl` | SHACL constraints on variables, minting and data sources |
| `examples/example_variable.ttl` | a worked variable/minting declaration |
| `queries/convert_to_sparql.rq` | reads a SparqlVariable's bindings out as subject/predicate/object |
| `validation/verify.py` | runs all of the above; `python3 validation/verify.py` |

Rule/RuleSet/RewriteMode, their SHACL shapes, the rewrite-rule examples, and the
derived-interface (I) queries and checks now live in
[SparqlRules](https://github.com/turingtest37/SparqlRules).

**Pattern membership is by named graph**: a pattern's IRI is also the IRI of the graph
holding its triples, so pattern instances are TriG rather than Turtle. Variable descriptions
(`variableText`, `iriTemplate`, `oneOf`, `instructionText`, the `SparqlVariable` type
assertion) stay in the default graph, which is what lets a compiler emit
`GRAPH <pattern> { ?s ?p ?o }` straight out as a BGP with nothing to filter.

### A toolchain limit found while proving this out

**pySHACL cannot express the empty-I check.** It flattens the dataset before validating, so
`GRAPH` clauses inside `sh:sparql` raise *"requiring a dataset ... but operating currently on
a single graph"* — verified against rdflib `Graph`, `ConjunctiveGraph` and `Dataset` alike, so
it is not a loading problem. The check lives in SparqlRules' `queries/empty_interface.rq` instead. Written with
`FILTER NOT EXISTS`, because rdflib also raises `NotBoundError` from inside
`COUNT`/`GROUP_CONCAT`/`SAMPLE` when the aggregated variable is unbound in a group — which is
precisely the case being looked for.

## Improvement backlog

### 1. Add a first-class `Rule` class (highest priority) — DONE
Nothing currently binds a match pattern (L) to its construct pattern (R); that pairing lives
only in convention. Add:
```turtle
spat:Rule a owl:Class ; rdfs:subClassOf gist:SchemaMetaData ;
    skos:definition "Binds a matching SparqlPattern to a construct SparqlPattern, forming a rewrite rule." .
spat:hasMatchPattern a owl:ObjectProperty ;
    rdfs:domain spat:Rule ; rdfs:range spat:SparqlPattern .
spat:hasConstructPattern a owl:ObjectProperty ;
    rdfs:domain spat:Rule ; rdfs:range spat:SparqlPattern .
```
Because variables are persistent typed individuals (not SPARQL name-strings), the interface
**I** — "variables shared between L and R" — is literal RDF identity and is type-checkable.
Once `Rule` exists, the rule base becomes self-queryable with ordinary SPARQL, e.g.:
- which rules construct instances of a given class,
- which patterns are reused across multiple rules,
- which rules share zero variables between L and R (a likely modeling bug).

Consider also modeling the rewrite **mode** explicitly on `Rule` (CONSTRUCT-only vs
DELETE/INSERT) rather than leaving it implied, because the two modes mean different things: one derives
new triples, the other edits the graph in place.

### 2. Constrain `instructionText` vs usability-as-R — DONE
A pattern carrying free-text instructions (e.g. an embedded FILTER) must never be reused in
the R role — a filter is meaningless in a construct template. Add a SHACL constraint (in the
ontology's own validation shapes) that flags any pattern used as `hasConstructPattern` while
carrying `instructionText`. Treat "has instructionText" and "usable as R" as disjoint.

### 3. Document the two-part compiler contract
The ttl notes that minting/BGP-conversion is "typically performed by AI." Keep that for
*authoring/interpretation* (vague intent → the right `SparqlVariable` individuals +
`iriTemplate` strings), but the *mechanical* pattern→BGP-text step is deterministic and
should be real code. This is an implementation concern (it lives in the SparqlRules compiler), but the ontology
should be written so the mechanical half needs no judgement: every construct that the
deterministic compiler must read should be explicit in the vocabulary, not buried in
`instructionText`.

## Cross-reference
The rule vocabulary and the deterministic compiler: see [SparqlRules](https://github.com/turingtest37/SparqlRules).
