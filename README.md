# Design Tokens Forge

> Turn a single brand definition file into developer-ready design tokens — zero dependencies, one command.

**Design Tokens Forge** is a tiny, dependency-free CLI that converts a brand definition (`brand.json`) into the artifacts engineers actually consume: CSS custom properties, a flat token map, and a [Style Dictionary](https://amzn.github.io/style-dictionary/)-compatible file. It exists to close the gap between *design decisions* and *code*, so a brand update propagates to production without manual copy-paste.

Built by a brand/AX designer to automate the design-to-development handoff step in everyday design-ops workflows.

## Why

Brand systems live in design tools, but engineers need them as code. That translation is usually manual, error-prone, and goes stale the moment a color changes. Design Tokens Forge makes the brand file the single source of truth and regenerates every downstream format on demand — a small but real piece of an AI-assisted design workflow.

## Features

- **One input, many outputs** — `brand.json` → CSS variables, flat JSON, and Style Dictionary JSON
- **Zero dependencies** — pure Python 3 standard library, runs anywhere `python3` does
- **Deterministic** — same input always produces the same tokens (safe for CI and diffs)
- **Readable output** — CSS custom properties you can drop straight into a stylesheet

## Usage

```bash
# Generate tokens from the example brand into ./dist
python3 -m design_tokens_forge brand.example.json --out dist

# Output files:
#   dist/tokens.css                     CSS custom properties (:root { --color-... })
#   dist/tokens.json                    flat key -> value map
#   dist/tokens.style-dictionary.json   nested, Style Dictionary compatible
```

### Input format (`brand.json`)

```json
{
  "name": "Acme",
  "color": { "primary": "#2D6CDF", "ink": "#11161D" },
  "typography": { "font-sans": "Inter, system-ui, sans-serif" },
  "spacing": { "sm": "8px", "md": "16px", "lg": "24px" }
}
```

### Example output (`tokens.css`)

```css
:root {
  --color-primary: #2D6CDF;
  --color-ink: #11161D;
  --typography-font-sans: Inter, system-ui, sans-serif;
  --spacing-sm: 8px;
  --spacing-md: 16px;
  --spacing-lg: 24px;
}
```

## Install

No install required. Clone and run:

```bash
git clone https://github.com/<your-username>/design-tokens-forge.git
cd design-tokens-forge
python3 -m design_tokens_forge brand.example.json --out dist
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Roadmap

- [ ] YAML input support (optional, when PyYAML is available)
- [ ] Tailwind config output
- [ ] Watch mode for live regeneration during design handoff

## License

[MIT](LICENSE)
