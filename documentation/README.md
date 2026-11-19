# Slide figures

Twenty-three figures for the SparqlPatterns deck, generated from a single source document
and exported here in two formats.

| directory | format | use it when |
|---|---|---|
| `slides/` | SVG, one file per slide | you want vector — scales to any projector, and PowerPoint can convert it to editable shapes |
| `png/` | PNG at 3× (2880 px wide) | you want it to look identical everywhere, with no font dependency |

`speaker-notes.md` carries the title, the claim, the figure caption and the notes for each
slide, in slide order.

> **Vocabulary moved since these were drawn.** The rule layer shown on slides 11–19 and 23 --
> `Rule`, `RuleSet`, `rewriteMode`, `strategy`, `maxIterations`, `hasNegativeCondition`,
> `inGraph` and the rest -- now lives in
> [SparqlRules](https://github.com/turingtest37/SparqlRules) under the
> `srul:` prefix, and the modes are `srul:_RewriteMode_construct`, `_assert` and `_rewrite`
> rather than `spat:Construct`, `Assert` and `Rewrite`. A template slot's value is now
> `spat:hasSlotValue`, not `spat:slotValue` (slides 07, 09, 19 and 20). The figures still
> show the spellings they were presented with; the meaning is unchanged.

## Putting them in PowerPoint

**SVG** — *Insert ▸ Pictures ▸ This Device*, choose the `.svg`. PowerPoint 2016 and later
import SVG natively. Right-click ▸ *Convert to Shape* makes every box, line and label an
editable PowerPoint object, at which point you can restyle it with the house theme.

**PNG** — insert the same way. Nothing to convert, nothing to install, and the render is
byte-identical to what was approved.

Slide canvas is 13.33 × 7.5 in (16:9). The figures are 960 units wide, so dropping one in
at 100 % and scaling to the content area leaves a comfortable margin.

## Fonts

The figures are set in **IBM Plex Sans**, **IBM Plex Mono** and **Instrument Serif** — all
free, all on Google Fonts. The PNGs already have them baked in.

The SVGs reference them by name, so **install the three fonts before importing an SVG**, or
PowerPoint will substitute and the spacing will shift. Every `font-family` carries a generic
fallback, so nothing disappears if they are missing — it just stops looking like the deck.
If you would rather not install anything, use the PNGs.

## Colours

Taken from the gist mark: `#005c7d` is the brand, and the tints come from its own ramp
toward white. Four semantic roles run through every figure —

| | | |
|---|---|---|
| `#005c7d` | brand | structure, arrows, compiled output |
| `#8d5a0c` | pattern | the recurring artifact |
| `#0d6b57` | derived | computed result |
| `#9c3a26` | flag | the problem |

All four clear WCAG AA body contrast (4.5:1) on white and on their own tint fills.

The figures are locked to a light ground and do not follow a dark theme, because slides are
projected and printed on light grounds and an export has to match what was approved.

## Regenerating

These are exported from the working document, not authored here. Re-export after any change
to it rather than editing an SVG in place — hand edits will be overwritten.
