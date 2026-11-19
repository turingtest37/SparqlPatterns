#!/usr/bin/env python3
"""Verify the gist patterning vocabulary, its shapes and its examples.

Two things are checked, and the negative case matters as much as the positive one: a
validation run that can only ever pass proves nothing.

  1. every file parses
  2. the vocabulary declares no instances of its own terms
  3. the example conforms to the shapes
  4. the template shapes accept and refuse what the sparqlrules compiler does
  5. so do the spat:oneOf and spat:requiresDatatype shapes

Sections 3 and 4 need pyshacl (pip install pyshacl, or run with SparqlRules' .venv).

The Rule / RewriteMode / RuleSet vocabulary, its examples, its SHACL shapes, and the
derived-interface (I) checks now live in the SparqlRules project --
see its own validation/verify.py.
"""
import warnings; warnings.filterwarnings("ignore")
import sys, os
import rdflib

# The files under test live in sibling directories of validation/, not beside this script.
# Resolving by name keeps every call site below a bare filename, so a later reorganisation
# is one edit here rather than twenty; and an unknown name raises instead of handing rdflib
# a path that does not exist, which is how the whole suite came to report ten silent FAILs.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEARCH = ("ontologies", "examples", "queries")


def p(f):
    for sub in SEARCH:
        candidate = os.path.join(ROOT, sub, f)
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError(
        f"{f} is not in any of {', '.join(s + '/' for s in SEARCH)} under {ROOT}")


ok = True


short = lambda t: str(t).rsplit("/", 1)[-1]


def check(label, condition, detail=""):
    global ok
    print(f"  {'PASS' if condition else 'FAIL'}  {label}{'  ' + detail if detail else ''}")
    if not condition:
        ok = False


print("\n1. parsing")
for f, fmt, least in (("SparqlPatternsDefinitions.ttl", "turtle", 60),
                      ("SparqlPatternsShapes.ttl", "turtle", 15),
                      ("example_variable.ttl", "turtle", 8)):
    try:
        g = rdflib.Graph()
        g.parse(p(f), format=fmt)
        n = len(g)
        check(f, n >= least, f"{n} triples")
    except Exception as e:
        check(f, False, str(e)[:90])

print("\n1b. the vocabulary declares no instances of its own terms")
# A compiler resolves a variable with `?v a spat:SparqlVariable`. If the vocabulary is
# loaded into the same dataset as a rule -- which it must be, to type-check it -- then any
# SparqlVariable declared *in* the vocabulary is silently picked up as though it belonged to
# whatever is being compiled. spat:_Thing_sample_1 did exactly that; it now lives in
# example_variable.ttl. This guards the regression.
SPAT = rdflib.Namespace("https://w3id.org/sparqlpatterns/ns/")
vocab = rdflib.Graph().parse(p("SparqlPatternsDefinitions.ttl"), format="turtle")
for cls in ("SparqlVariable", "SparqlPattern"):
    stray = list(vocab.subjects(rdflib.RDF.type, SPAT[cls]))
    check(f"no spat:{cls} instances in the vocabulary", not stray,
          "" if not stray else f"found {[short(s) for s in stray]}")

print("\n1c. the spat:var facet and the SHACL pattern agree")
# XSD regexes are implicitly anchored to the whole lexical form, so ^ and $ are ordinary
# characters there; SHACL sh:pattern uses XPath semantics and needs them. The two spellings
# differ on purpose, but must accept the same strings.
import re
facet = str(next(vocab.objects(None, rdflib.XSD.pattern)))
check("facet has no bogus anchors", not facet.startswith("^") and not facet.endswith("$"), facet)
for good in ("?_Person_1", "$dollar", "?idText"):
    check(f"facet accepts {good}", re.fullmatch(facet, good) is not None)
for bad in ("noSigil", "?has space", "?1startsWithDigit"):
    check(f"facet rejects {bad!r}", re.fullmatch(facet, bad) is None)

try:
    import pyshacl
except ImportError:
    pyshacl = None
    check("pyshacl is installed (sections 3 and 4 need it)", False)

if pyshacl is not None:
    shapes = rdflib.Graph().parse(p("SparqlPatternsShapes.ttl"), format="turtle")

    print("\n3. the example conforms to the shapes")
    conforms, _, text = pyshacl.validate(rdflib.Graph().parse(p("example_variable.ttl"), format="turtle"),
                                         shacl_graph=shapes, allow_warnings=True)
    check("example_variable.ttl conforms", conforms, "" if conforms else text[:300])

    print("\n4. templates: the shapes accept and refuse what the compiler does")
    # Kept in step with SparqlRules (tests/test_reference_and_vocab.py runs the same cases
    # through the compiler): an absolute IRI, and between two slots a character that
    # ENCODE_FOR_URI always escapes -- neither RFC 3986 unreserved nor the '%' it writes.
    TEMPLATES = {
        "http://example.org/e/{a}/{b}": True,
        "https://example.org/e/{a}:{b}": True,
        "urn:example:{a}": True,
        "http://example.org/e/{a}_{b}": False,      # '_' also occurs in an encoded value
        "http://example.org/e/{a}%{b}": False,      # so does '%'
        "http://example.org/e/{a}{b}": False,       # nothing between them at all
        "e/{a}/{b}": False,                         # relative: no scheme
    }
    for template, good in TEMPLATES.items():
        slots = re.findall(r"\{([A-Za-z_][A-Za-z0-9_]*)\}", template)
        ttl = ("@prefix spat: <https://w3id.org/sparqlpatterns/ns/> .\n"
               "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
               f'<urn:t:v> a spat:SparqlVariable ; spat:variableText "?v" ; spat:iriTemplate "{template}" ;\n'
               + " ;\n".join(f'  spat:hasSlot [ a spat:TemplateSlot ; spat:slotName "{s}" ; '
                              f'spat:hasSlotValue <urn:t:{s}> ]' for s in slots) + " .\n"
               + "".join(f'<urn:t:{s}> a spat:LiteralVariable , spat:SparqlVariable ; spat:variableText "?{s}" ; '
                         'spat:requiresDatatype xsd:string .\n' for s in slots))
        conforms, _, _ = pyshacl.validate(rdflib.Graph().parse(data=ttl, format="turtle"),
                                          shacl_graph=shapes, allow_warnings=True)
        check(f"{'accepts' if good else 'refuses'} {template}", conforms == good)

    print("\n5. oneOf and requiresDatatype: the shapes accept and refuse what the compiler does")
    # Also kept in step with SparqlRules' tests/test_reference_and_vocab.py.
    DECLARATIONS = {
        'spat:oneOf ( <urn:x:a> "b" 3 )': True,
        "spat:oneOf ()": False,                               # could never match
        "spat:oneOf ( [ a <urn:x:Thing> ] )": False,          # a blank node is not a value
        'spat:oneOf ( "?y"^^spat:var )': False,              # a variable is not a value
        "spat:requiresDatatype xsd:string": False,            # on a resource variable
    }
    for decl, good in DECLARATIONS.items():
        ttl = ("@prefix spat: <https://w3id.org/sparqlpatterns/ns/> .\n"
               "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n"
               f'<urn:t:v> a spat:SparqlVariable ; spat:variableText "?v" ; {decl} .\n')
        conforms, _, _ = pyshacl.validate(rdflib.Graph().parse(data=ttl, format="turtle"),
                                          shacl_graph=shapes, allow_warnings=True)
        check(f"{'accepts' if good else 'refuses'} {decl}", conforms == good)

print("\n" + ("ALL CHECKS PASSED" if ok else "FAILURES ABOVE"))
sys.exit(0 if ok else 1)
