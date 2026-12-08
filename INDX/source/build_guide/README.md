# Build guide sources

`../../INDX_Build_Guide.pdf` is built from these files. The text is Markdown; the pictures are SolidCraft renders of
`assembly/Rat Rig Vcore 4.1 INDX Core XY.solidcraft` and of the part STEP files.

| File | What it is |
|---|---|
| `gantry.md` | How to use the guide, and Part 1: building the gantry (steps 1 to 13, from INSTALL.md and BOM.md) |
| `indx.md` | Part 2: INDX setup on this machine, written for this conversion and checked against Bondtech's INDX docs |
| `appendix.md` | The bill of materials (from BOM.md) |
| `mdpdf.py` | The small Markdown-to-reportlab renderer: headings, lists, tables, code, callouts, `[FIG: key \| caption]`, `[PARTS: ...]` and `[PAGEBREAK]` |
| `build_pdf.py` | Lays out the cover, contents, the three text files and the running header and footer |
| `render_mcp.py`, `mcp_client.py`, `fig_specs.py` | Render the step figures through one headless SolidCraft session |
| `finish_figs.py` | Joins the left/right figure pairs, converts the figures to JPEG and writes `figures.json` |
| `figures.json` | Figure key to image file |

The figure images are in `../../images/guide/` (JPEG) and the part pictures in `../../images/guide/parts/`.

## Rebuilding

Needs Python 3 with reportlab, Pillow and pypdf, and SolidCraft 0.54 or later (`solidcraft-cli`).

1. Save the assembly once in the current format (opening the `.solidcraft` file takes about 70 minutes on an
   M-series Mac; it holds 3,154 bodies): `solidcraft-cli run <empty script.json> --in "<assembly>.solidcraft"
   --save work/indx_asm.sc`.
2. Start one headless session on it and leave it running (it loads for about 70 minutes before it writes the info
   file): `solidcraft-cli mcp --headless --in work/indx_asm.sc --http 127.0.0.1:0 --http-info-file work/mcp_info.json
   --allow-path work`.
3. Copy this folder's files into `work`, then run `python3 render_mcp.py work`. It fetches every body's box into
   `work/bbox.json` and renders each figure in `fig_specs.py` to `work/img/steps/`. Each figure hides later steps, greys earlier printed parts,
   colours its subject, renders, then undoes all of it.
4. `python3 finish_figs.py work`, then `python3 build_pdf.py work INDX_Build_Guide.pdf` with the Markdown files and
   `img/` in `work`.

SolidCraft's orthographic view shows 0.8 × the camera distance in mm from top to bottom of the picture;
`render_mcp.camera()` frames each figure on its bodies' boxes with that.
