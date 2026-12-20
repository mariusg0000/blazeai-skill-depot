# Document crop, deskew, transcription

## Output rules

- Never modify original scans. Write processed copies into new `docs/` folder in source folder (or folder user names).
- Number outputs in reading order, ASCII names: `01_<slug>.pdf`, `02_<slug>.pdf`, ... Transcription = same basename, `.md`. One document = exactly one PDF + one `.md`, even if spanning several source pages — extract all pages, process each, assemble in order into single PDF (one `.md` with page separators). Processed page JPEGs = intermediates: keep under source folder `work/` tree, not in `docs/`.
- Previous batch left JPEG documents in `docs/`: retro-convert each to same-basename PDF (`img2pdf`, dpi 300); keep JPEG unless user says remove.
- Count documents, not source files (one scan may hold two; multi-page document counts once). State chain in final report — sources → processed pages → documents — whenever numbers differ. Keep slugs safe: never put uncertain year/name in filename.
- Before overwriting already-processed image: back up under `{APP_HOME}/backups/<name>_<YYYYMMDD>/`.
- Run Python only via `{APP_HOME}/scripts/venv/bin/python` (Pillow + numpy sufficient); numpy missing: install into that venv only, never system Python. Save reusable scripts under `{APP_HOME}/scripts/tasks/<task-slug>/`.

## 1. Inventory and source extraction

- List source files + image sizes first. Note scans containing several documents stacked vertically/side by side. For every source PDF: record page count (`pdfinfo`), images per page (`pdfimages -list`). Decide document boundaries across pages before cropping: consecutive pages may = one multi-page document (keep together), or panels/bands of two interleaved documents (e.g. top bands pages 1–2 = one booklet, bottom bands = another) — regroup by document, not source page; name grouping in report.
- PDF: prefer lossless embedded JPEG extraction (`pdfimages -j in.pdf out`) over rendering page image; render (~300 dpi) only if no usable embedded image.
- Note scan anomalies during inventory: upside-down card (180°), entirely mirrored carbon text, ghost/overprinted form with heavy show-through. No extraction change; later handling changes (rotation fix before assembly; mirrored transcription noted in `.md`; illegible fill-ins).

## 2. Find the sheet boundaries

- Build paper mask with numpy, tuned to scan: aged/pink paper on grey scanner background: `R - B > 18` separates well; white paper: high brightness / low saturation. Plain darkness threshold usually fails (grey background, dark edge artifacts) — verify against sampled corner/background pixels.
- Always also run "not-white" mask (mean RGB < 248); choose per sheet. On pure-white scanner background: finds white/greenish paper missed/truncated by pink mask (greenish paper may be only ~83% below 248 — use row/column fraction threshold ~0.35, not 0.5).
- Near-white paper (mean RGB ~252, barely below scanner white): even not-white mask speckled; column profile can collapse catastrophically (one real case: retightened crop ~60 px wide). Diagnose: print each candidate mask coverage over sheet area. On near-white paper: keep all columns from loose box, retighten rows only, low threshold (~0.03), wide padding (~25 px).
- Reduce mask to row/column profiles; take contiguous paper bands = candidate sheet extents. Print run coordinates; work from numbers first. View source image only if masks ambiguous (white-on-white, merged bands); then verify finished crops visually.
- Sheets fill frame, bands merge: split at dip in row profile. Between stacked sheets paper fraction drops sharply across narrow bright strip/fold (e.g. 0.83 → 0.28) — cut at strip midpoint, not trusting either mask band edges. Check profile at several x positions (fold often diagonal); boundary slope also = first deskew estimate.

## 3. Crop

- Crop exact visible extent per sheet, small margin; never cut printed text, stamps, signatures. First box wrong: redo from measured corners; do not nudge blindly.

## 4. Deskew

- Measure skew by text-row projection: rotate downscaled crop over sweep (e.g. -3° to +3°, refine 0.05–0.1°) with `expand=True`; score normalized concentration, `sum(rowsum²) / sum(rowsum)²`. Unnormalized variance with `expand=False` loses ink at corners, produces false maximum at sweep edge (one real case: +4.2° measured, +0.7° true). Best angle at sweep boundary: widen sweep or reject measurement; never fine-tune around boundary hit. Gradient-orientation histograms unreliable (stick near 90°). After rotating: check text lines actually horizontal; if not, re-measure with normalized score.
- Cross-check outer-edge slopes only for rigid flat sheets; curved booklet pages: inconsistent edge fits — trust projection there.
- Loose handwritten sheets: two scoring variants can disagree several degrees (real batch-20 case: +3.45° full-crop, +1.60° inner-text crop, +2.40° different loose box). Full-crop scoring (paper edges included) aligns sheet; inner-crop scoring aligns letter clusters. Default: sheet alignment. Peak near edge: widen sweep (try ±9°), view once, accept residual baseline slope from writer's hand — handwriting baselines need not parallel sheet edges; chasing perfect text-row score loops forever. Redo from source crop; never re-rotate final.
- Check orientation at first finished-page view: ±9° sweep cannot fix upside-down card (180°). Inverted: rotate final 180° (`transpose(Image.ROTATE_180)`) before assembly; note in transcription.
- Apply Pillow: `rotate(angle, resample=Image.BICUBIC, expand=True, fillcolor=white)`. Pillow angles positive counter-clockwise — flip sign if measurement convention differs.
- After rotating: re-tighten. Recompute paper-mask bounding box (rows/columns paper fraction > ~0.35); crop to box + 16–40 px margin; removes white triangles added by `expand=True`. Verify no content cut — specifically first printed/handwritten line, last lines/signatures (sparse rows; clipped twice batch 20 by 0.15 thresholds, ~12 px padding). Anything looks cropped: redo lower threshold (~0.03–0.05), wider padding. Sheet touching frame edge: cannot gain margin there — note original truncation in transcription; do not invent content.
- Save processed page as intermediate JPEG, quality ~92. Typical typed/printed corrections: under ~2°. Larger angle on loose handwritten sheet may be genuine (paper placed rotated in scanner) — confirm visually against sheet edges; do not reject measurement outright.
- Assemble document PDF from processed page JPEGs with `img2pdf` (in venv; embeds JPEGs losslessly, unlike Pillow PDF save re-encoding): `img2pdf.convert(pages_in_order, dpi=300)`. Before writing any PDF: assert every page file + sibling `.md` exists (fail fast on missing file; do not leave half-assembled batch). Verify via `pdfinfo`: page count matches document pages.

## 5. Verify, then transcribe

- Open each finished page image; confirm: correct sheet, straight enough, nothing cut off. Fix crop/deskew before transcribing.
- Read each finished page image whole, individually, one pass. Do not enlarge; do not read in pieces (no zoom crops), unless user explicitly asks.
- Write one sibling `.md` per document (multi-page: page separators): faithful transcription preserving original language + layout cues; notes on stamps, seals, signatures.
- Mark: uncertain handwriting `[?]`; illegible signatures as illegible; text already truncated in original scan as truncated. Never invent missing words.
- Two transcription traps: (a) document entirely mirror writing (carbon/copy show-through): keep image faithful as scanned; transcribe reading through mirror; note mirroring in `.md`. (b) form heavily overprinted ghost text/overwritten entries: transcribe printed skeleton + legible fill-ins; mark name/date fields covered by overwriting illegible `[?]`; never infer person identity from context (other dates on form, family knowledge), even if seemingly obvious. Filenames: certain elements only.
- Final verification: whole `docs/`, not only new batch: `pdfinfo` page count every PDF; same-basename `.md` each; no stray unnumbered files left.
