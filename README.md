# SparqlPatterns

## Introduction
Sparql Patterns are a pure RDF representation of a graph's shape. They are similar to Datalog and SPIN notation, but come with the extra advantage of being SHACL-enforceable (as they are pure RDF) and pretty easy to read and understand by a human. How far rules over these patterns are Datalog, and where they go beyond it, is set out in SparqlRules' [Where the Datalog fragment ends](https://github.com/turingtest37/SparqlRules/blob/develop/documentation/datalog-fragment.md). Here's one pattern, adapted from a real-world example, and the accompanying application-specific triples that support its IRI minting.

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


## Patterns as food for a compiler

One idea that has emerged from research into Patterns is that they can serve as a template for a compiler. The original compiler for Patterns was - perhaps surprisingly - not an LLM but deterministic code written in the Julia language. More recently, the killer app for Patterns has been to use LLMs as a compiler that can produce various outputs. For unstructured data, the output can be triples directly, with the probabilistic aspects of the LLM being more tightly controlled by asserted RDF rules.

For structured data such as CSV and JSON, the compiler can produce deterministic scripts such as Sparql.Anything CONSTRUCTS. I used that technique to produce demo data from a public catalogue of publications. First I built patterns, then worked with Claude to develop the `spat:DataSource` and `spat:SourceMap` classes (as well as some new predicates) to determinstically link source data columns to the Sparql Variables.

A more advanced application of the compiler idea is to use traditional, deterministic software to parse the patterns and create SPARQL queries to execute against a Knowledge Graph. The idea here is only half-baked so far, but it involves some pretty deep mathematics on graph rewriting. See the slides in `documentation/slides` and the PDF papers in `documentation/reference` for some context. [SparqlRules](https://github.com/turingtest37/SparqlRules) is that software: its Python compiler turns rules over these patterns into SPARQL 1.1 and runs them on pyoxigraph or rdflib, as highly deterministic graph transformations on a KG. My longterm goal is to explore patterns as the basis for a KG-based application architecture, similar to Spark.

## Real-world Experience
Since early 2026, patterns have supplied the rules for an LLM-based parser of long PDF documents.

## Future Directions
The structured data extract features in the ontology `ontologies/SparqlPatternDefinitions.ttl` define a small set of terms that assert basic data cleansing and filtering. These work well for the limited datasets that have been mapped with the pattern technique (a public catalogue of publications), but will need expansion to handle more complex cases in a deterministic fashion. Of course, it is always possible to simply give the LLM more "soft" instructions on data cleaning. That will work until it doesn't.

The more advanced IRI minting features, such as TemplateSlot and LiteralVariable, are next to be tried on the PDF parser.

## A note on scope

The Rule / RuleSet / RewriteMode vocabulary -- everything about *when* a pattern fires and what happens when it does -- has moved to a separate project, [SparqlRules](https://github.com/turingtest37/SparqlRules) (prefix `srul:`), which also holds the compiler that runs those rules. SparqlRules depends on SparqlPatterns for its pattern vocabulary, adding additional terms for the definition of rules.

## Semantic Dissonance

It has been noted that declaring an instance IRI as both a member of a real-world class, such as gist:Person, and as a spat:SparqlVariable makes little sense semantically.

`:_Person_1 a gist:Person, spat:SparqlVariable .`

A real person cannot also be a "variable" (at least not in the non-artistic sense).

The solution for this would be to separate the SparqlVariable from the Person and declare elsewhere that the pattern merely refers to the real world class, much as a SHACL NodeShape is associated to a class through targetClass.

`:_NodeShape_person a sh:NodeShape ; sh:targetClass gist:Person .`

The SparqlRules vocabulary offers a straightforward way to associate a real-world class to a SparqlVariable in the context of a declared SparqlPattern. For bare SparqlVariables declared in the default graph (i.e. no named graph IRI specified) the association variable <-> class needs to happen elsewhere, but I haven't figured out yet where that is.

### This might work

```turtle
:_D_1 a spat:SparqlVariable ;
    gist:idText "?idText"^^spat:var ;
.

:_DEFAULT a spat:SparqlPattern ;
    skos:prefLabel "default graph" ;
    spat:hasVariableBinding [
        spat:bindsToVariable :_D_1 ;
        spat:bindsInstancesOf gist:Person ;
    ] ;
.
```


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

## License

Copyright 2026 Doug Beeson and Semantic Arts, Inc. SparqlPatterns is licensed under the
[Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/)
(CC BY 4.0), the license of [gist](https://github.com/semanticarts/gist), which it builds on. The full text is in
[`LICENSE`](LICENSE); see also [`NOTICE`](NOTICE).
