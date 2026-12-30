# Sparql Patterns

## Introduction
Sparql Patterns are a pure RDF representation of a graph's shape. They are similar to Datalog and SPIN notation, but come with the extra advantage of being SHACL-enforceable (as they are pure RDF) and easy to read by both humans and AI agents. I like to think of Patterns as sitting at the interface of Neural and Symbolic computing. Neural means humans and AI; Symbolic means traditional, determinstic software. A Sparql Pattern helps both sides by describing what is possible, not just what is.

## Uses
Patterns help solve several common use cases:

### Documentation of the graph shape
At its simplest (i.e. without detailed minting instructions and assigned only to the default graph), a Sparql Pattern described how RDF resources are linked together in the database as triples. Here the typical case is to use instances of `spat:SparqlVariable` in the subject or object place and `spat:var` as a datatype for pattern literals. OWL annotation properties may be added to provide additional usage context or recommended restrictions.
### Parsing of unstructured data by AI
With some basic minting vocabulary defined (`spat:iriTemplate`) the Pattern can serve to an AI agent to guide its creation of RDF from unstructured data. This was the first real-world usage of Patterns at Semantic Arts: some 350 different Patterns were constructed to describe the ICH M11 standard model for a pharmaceutical clinical trial. With these patterns, a single 100-page PDF document could be turned into more than 20,000 graph-ready triples containing all the essential elements of the trial as queryable facts.
### Creation of mapping scripts (e.g. tarql, Sparql.Anything, python)
By adding a few more minting instructions (`spat:SourceMap`, `spat:TabularDataSource`, etc.) a Pattern can be used to build a fixed mapping script to convert a structured data source -- such as a CSV file -- into ontology-conforming RDF. This technique has the been successfully used to quickly build a demo knowledge graph based on sample data files while retaining full control over the data shape.

Here's one pattern, adapted from a real-world example, and the accompanying application-specific triples that support its IRI minting.

(The prefix `spat:` refers to terms in SparqlPatternDefinitions; `ex:` is the application's own namespace.)

```
:_Author_1 a gist:Person, spat:SparqlVariable ;
    spat:variableText "?_Author_1" ;
    gist:idText "?authorOfPubId"^^spat:var ;
    spat:isMintedBy ex:_MintingFunction_Author ;
    spat:hasSlot [ rdf:type spat:TemplateSlot ;
        spat:slotName "authorid" ; 
        spat:hasSlotValue ex:_LiteralVariable_authorOfPubId ] ;
.

ex:_MintingFunction_Author a spat:MintingFunction ;
    gist:conformsTo ex:_IriMintingPolicy_Library ;
    spat:namespace "https://example.org/ns/data/library/"^^xsd:anyURI ;
    spat:localTemplate "_Person:{authorid}" ;   # <== matches a spat:slotName
.

ex:_LiteralVariable_authorOfPubId a spat:LiteralVariable ;
    spat:variableText "?authorOfPubId" ;
    spat:requiresDatatype xsd:string ;

.
```

Translated, this is a template to create instances of gist:Person, minted according to  defined rules, such that a final IRI might look like:

`<https://example.org/ns/data/library/_Person:654123>` for the author whose ID is 654123.



A few things to notice here:
* The subject is a regular IRI typed both as the target class (gist:Person) and as a variable. This is somewhat akin to declaring an OWL class as also being its own SHACL NodeShape, a common practice that is nonetheless semantically weak. See below for further discussion on possible remedies.
* Regular predicates are preserved, most often with some kind of variable as object. `gist:idText` points to a real literal, but one that is labeled with the spat:var datatype. This signals to an LLM or other outside application (see [SparqlRules](https://github.com/turingtest37/SparqlRules) ...again more on that later) that it will be bound later.
* The minting function provides the IRI shape and namespace, while the policy references reusable rules such as midfix separators, whitespace policy, etc. This part could be vastly improved.
* The `spat:localTemplate` is an RFC-6570 compliant string whose "slots" are bound by a `spat:TemplateSlot` object. The value of the slot itself is a variable, but for a Literal value that will get bound to a data source by an unspecified (here) mechanism.


## Patterns become Rules

The declarative nature of a Pattern - a subject of some kind, a predicate, an object of some kind - lends itself to both the matching *and constructing* of RDF data. By combining one or more match patterns, which may share variables, with one or more construct patterns - again, possibly sharing variables from the match side - it becomes possible to create graph rewrite Rules.

Graph rewriting is a rich subject, grounded in mathematics, that has its own wide domain of application. Rules are the subject of a separate project, [SparqlRules](https://github.com/turingtest37/SparqlRules) (prefix `srul:`). SparqlRules depends on SparqlPatterns for its pattern vocabulary, which adds additional terms for the definition of rule structure and runtime performance.

## Future Directions
The structured data extract features in the ontology `ontologies/SparqlPatternDefinitions.ttl` define a small set of terms that assert basic data cleansing and filtering. These work well for the limited datasets that have been mapped with the pattern technique (a public catalogue of publications), but will need expansion to handle more complex cases in a deterministic fashion. Of course, it is always possible to simply give the LLM more "soft" instructions on data cleaning. That will work until it doesn't.

## Semantic Dissonance

It has been noted that declaring an instance IRI as both a member of a real-world class, such as gist:Person, and as a spat:SparqlVariable makes little sense semantically.

`:_Person_1 a gist:Person, spat:SparqlVariable .`

A real person cannot also be a "variable" (at least not in the non-artistic sense).

The solution for this might be to separate the SparqlVariable from the Person and declare elsewhere that the pattern merely refers to the real world class, much as a SHACL NodeShape is associated to a class through targetClass.

`:_NodeShape_person a sh:NodeShape ; sh:targetClass gist:Person .`

On the other hand, the 

## Repository layout

| Path | What it holds |
|---|---|
| `ontologies/SparqlPatternDefinitions.ttl` | the pattern vocabulary (`spat:`): variables, IRI minting, data-source mapping |
| `ontologies/SparqlPatternsShapes.ttl` | SHACL shapes for that vocabulary |
| `ontologies/catalog-v001.xml` | resolves the imports locally for Protégé |
| `examples/example_variable.ttl` | a worked variable and minting declaration |
| `queries/convert_to_sparql.rq` | reads a SparqlVariable's bindings out as subject/predicate/object |
| `validation/verify.py` | parses everything and checks the vocabulary; `python3 validation/verify.py` (needs rdflib) |
| `documentation/` | the slide deck (SVG and PNG), speaker notes, design notes, ideas, and the reference papers |
| `tools/` | serializer for RDF files to maintain consistent diffs across versions, github commit hook stuff |
| `releases/` | official releases of the ontology files |

## License

Copyright 2026 Doug Beeson and Semantic Arts, Inc. SparqlPatterns is licensed under the
[Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
(CC BY 4.0), the license of [gist](https://github.com/semanticarts/gist), which it builds on. The full text is in
[`LICENSE`](LICENSE); see also [`NOTICE`](NOTICE).
