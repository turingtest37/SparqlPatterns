# ?var gets turned into :_Thing_#, the URI for a :SparqlVariable of an unknown object.

`
:_Thing_# a owl:Thing, spat:SparqlVariable ;
    spat:variableText "?var" ;
    spat:iriTemplate ":_Thing_{thing_id}" ;
.
`
# We can also write Sparql queries as Patterns

:_SparqlConstructQuery_# a spat:SparqlConstructQuery, spat:SparqlVariable ;

.


=========

+ Patterns as the data contract of an API. Decisions - e.g. to what fixed categories an object always belongs - and assumptions about data shape are made explicit in rules that are 100% RDF.

+ Patterns - Patterns as identified by the named graph IRI that encloses it - should be documented as business objects. Does it make sense to create a catalog of Patterns? If we keep them in a catalog we can't call them <something>_L or <laateedaa>_R.

+ As a 4th dimension of the data landscape : ontology ("definitions of terms and connections"), taxonomy ("terms"), patterns ("connections"), data ("data values conforming to o.t.p.)



