# Validation

`verify.py` checks the pattern vocabulary. Run it from the repository root:

```bash
python3 validation/verify.py      # needs rdflib and pyshacl (SparqlRules' .venv has both)
```

It checks, in order:

1. every file parses;
2. the vocabulary declares no instances of its own terms, and the `spat:var` facet and its SHACL pattern accept the same names;
3. the example conforms to the shapes in `ontologies/SparqlPatternsShapes.ttl`;
4. the template shapes accept and refuse a table of templates: absolute IRIs, and between two slots a character that `ENCODE_FOR_URI` always escapes;
5. the `spat:oneOf` and `spat:requiresDatatype` shapes accept and refuse a table of declarations.

The tables in sections 4 and 5 are also in SparqlRules' `tests/test_reference_and_vocab.py`, which runs them through both these shapes and the `sparqlrules` compiler. If a shape here changes and the compiler does not, that test fails.
