# applesauce

Apple's Metal reference PDFs, mechanically converted to hierarchies of Markdown files.

| Document | Source PDF | Version |
|---|---|---|
| [Metal Shading Language Specification](metal-shading-language/README.md) | [PDF](https://developer.apple.com/metal/Metal-Shading-Language-Specification.pdf) | 4.1, 2026-06-04 |
| [Metal Feature Set Tables](metal-feature-set-tables/README.md) | [PDF](https://developer.apple.com/metal/Metal-Feature-Set-Tables.pdf) | 2026-10-23 |
| [Metal Performance Primitives (MPP) Programming Guide](metal-performance-primitives-guide/README.md) | [PDF](https://developer.apple.com/download/files/Metal-Performance-Primitives-Programming-Guide.pdf) | 1, 2026-03-16 |

The specification and the guide use one folder per chapter and one file per section. The feature set
tables use one file per table, split into subsections at the tables' group rows. Headings, code blocks,
tables, links and figures are rebuilt from the page layout. PDF-only navigation (cover, table of contents,
lists of tables and figures, page headers and footers) is left out. Apple's legal notice from the end of
each PDF is kept in that document's `NOTICE.md`.

## Regenerating

The converters live in [`scripts/`](scripts) and need [pdfplumber](https://github.com/jsvine/pdfplumber):

```bash
pip install pdfplumber
```

`scripts/convert.py` handles documents with numbered headings and a dotted table of contents:

```bash
python3 scripts/convert.py Metal-Shading-Language-Specification.pdf metal-shading-language \
  --source 'Metal-Shading-Language-Specification.pdf, version 4.1, 2026-06-04'
```

```bash
python3 scripts/convert.py Metal-Performance-Primitives-Programming-Guide.pdf metal-performance-primitives-guide \
  --title 'Metal Performance Primitives (MPP) Programming Guide' \
  --source 'Metal-Performance-Primitives-Programming-Guide.pdf, version 1, 2026-03-16' \
  --code-fonts Mono,Courier,Calibri
```

`scripts/convert_fst.py` handles the table-only Feature Set Tables:

```bash
python3 scripts/convert_fst.py Metal-Feature-Set-Tables.pdf metal-feature-set-tables \
  --source 'Metal-Feature-Set-Tables.pdf, 2026-10-23'
```
