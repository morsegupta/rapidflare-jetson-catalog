# Project context

I'm Moksh Gupta. I'm doing a take-home assignment for Rapidflare (rapidflare.ai), as a Forward Deployed Engineer (FDE) candidate.

What Rapidflare does: it builds AI agents for electronics and industrial companies. The agent answers engineers' and customers' questions from the company's own product datasheets and catalog.

The scenario: Sales wants a pre-sales demo for a prospect called "NVIDIA Marketplace". It sells NVIDIA Jetson modules and partner systems built on them.
- Their applications engineers spend all day answering the same questions: which product fits a spec, how two products compare, where a value is in the datasheet.
- Customers find it hard to pick the right product on the website.
- A generic chatbot vendor is competing for the deal, so our demo must show deep understanding of their products.

What I must deliver:
1. **Ingestion pipeline (Python).** It turns ~20 datasheet PDFs (fde-datasheets.zip) into ONE Excel catalog, in a single run.
   - HARD RULE: no LLM or AI model calls inside the pipeline. PDFs in, Excel out, deterministic code only.
   - Every extracted value must record its source: the datasheet file name and page number.
   - The PDFs cover several product lines (Jetson modules vs partner systems), and some specs apply only to some products.
   - The Excel may have multiple sheets. I design the columns.
2. **README** covering:
   - how to run it
   - an end-to-end workflow diagram
   - the catalog format and why I chose it
   - where extraction fell short, and what would break with a different datasheet layout
   - where an LLM would have helped
   - what I noticed reviewing my own catalog
3. **Demo agent (later, outside this repo).** A Claude Project agent that uses the catalog, plus 5 demo queries of different types.
4. **Demo Pack and two Looms (outside this repo).**

The repo must include the generated Excel catalog but NOT the datasheet PDFs.

# Repo rules

- Commits are authored by Moksh Gupta only. No AI attribution anywhere: no "Co-Authored-By" trailers, no "Generated with" lines, in commits, README or any file.
- Datasheet PDFs live in `data/raw/` locally and are gitignored. `output/*.xlsx` is committed.
