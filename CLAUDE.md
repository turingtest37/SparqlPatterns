# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

The pattern language (prefix `spat:`): RDF that describes the shape of a graph, with variables, IRI minting and data-source mapping. There is no build. The rule vocabulary (`srul:`) and the Python compiler that runs rules over these patterns live in a separate repo, SparqlRules (https://github.com/turingtest37/SparqlRules). Terms about when a pattern fires and what it does go there, not here.

## Validate

```bash
python3 validation/verify.py      # needs rdflib and pyshacl (SparqlRules' .venv has both); run from the repo root
```

It parses the ontology, shapes and example; checks that the vocabulary declares no instances of its own terms and that the `spat:var` facet and its SHACL pattern agree; validates the example against the shapes; and checks tables of templates and `oneOf`/`requiresDatatype` declarations that the shapes must accept or refuse. SparqlRules' `tests/test_reference_and_vocab.py` runs the same tables through the compiler, so a change to a shape here that the compiler does not match fails there. It resolves files by name across `ontologies/`, `examples/` and `queries/`.

## Layout

- `ontologies/`: `SparqlPatternsDefinitions.ttl` (the vocabulary), `SparqlPatternsShapes.ttl` (SHACL), `catalog-v001.xml` (local import resolution for Protégé).
- `examples/`, `queries/`: a worked variable declaration, and a query that reads a variable's bindings.
- `documentation/`: the slide deck (`slides/` SVG is the source; `png/` is rendered at 3×, e.g. `rsvg-convert -z 3 in.svg -o out.png`), speaker notes, design notes and reference papers.

## Constraints

- SparqlRules expects this repo checked out beside it (`../SparqlPatterns`) and reads `ontologies/SparqlPatternsDefinitions.ttl` and `ontologies/SparqlPatternsShapes.ttl` by those names. Don't rename or move them without updating SparqlRules.
- Don't change the IRIs (`https://w3id.org/sparqlpatterns/ns/`, `https://w3id.org/sparqlpatterns/ontology/SparqlPatternsDefinitions`, `.../SparqlPatternsShapes`). Rules in SparqlRules and in applications depend on them.
- Keep patterns as RDF, never SPARQL strings, and keep `spat:SparqlPattern` a pure BGP; `documentation/design-notes.md` explains why.

## Branching

The main branch is `develop`.
