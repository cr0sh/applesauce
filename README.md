# applesauce

The [Metal Shading Language Specification](https://developer.apple.com/metal/Metal-Shading-Language-Specification.pdf)
(version 4.1, 2026-06-04) converted to a hierarchy of Markdown files.

- [`spec/`](spec/README.md): the converted specification, with one folder per chapter and one file per section.
- [`convert.py`](convert.py): the converter (pdfplumber/pypdf), which rebuilds headings, code blocks, tables and figures from page layout.

The PDF-only navigation (cover, table of contents, lists of tables and figures, page headers and footers) is left out.

## Regenerating

```bash
pip install pdfplumber
curl -LO https://developer.apple.com/metal/Metal-Shading-Language-Specification.pdf
python3 convert.py Metal-Shading-Language-Specification.pdf spec
```
