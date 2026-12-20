# Document crop, deskew, transcription

Trigger (user's words): "extragere documente cu crop, deskiew, citire dintr-o singura trecere, salvare markdown" — extract each document from a multi-document scan, crop it tight, deskew it, read the finished image whole in one pass, and save it as a single PDF per document plus a sibling Markdown transcription. All documents are PDF, even when the source is JPEG.

## Output rules

- Never modify the original scans. Write processed copies into a new `docs/` folder in the source folder (or the folder the user names).
- Number outputs in reading order with ASCII names: `01_<slug>.pdf`, `02_<slug>.pdf`, ...; the transcription is the same basename with `.md`. One document = exactly one PDF and one `.md`, even when the document spans several source pages — extract all its pages, process each, and assemble them in order into the single PDF (one `.md` with page separators). Processed page JPEGs are intermediates: keep them under the source folder's `work/` tree, not in `docs/`.
- When a previous batch left JPEG documents in `docs/`, retro-convert each to a same-basename PDF (`img2pdf`, dpi 300) and keep the JPEG unless the user says to remove it.
- Count documents, not source files (one scan may hold two; a multi-page document still counts once), and state the chain in the final report — sources → processed pages → documents — whenever the numbers differ. Keep slugs safe: never put an uncertain year or name in a filename.
- Before overwriting any already-processed image, back it up under `{APP_HOME}/backups/<name>_<YYYYMMDD>/`.
- Run Python only via `{APP_HOME}/scripts/venv/bin/python` (Pillow + numpy enough); if numpy is missing, install it into that venv only, never system Python. Save reusable scripts under `{APP_HOME}/scripts/tasks/<task-slug>/`.

## 1. Inventory and source extraction

- List the source files and image sizes first; note which scans contain several documents stacked vertically or side by side. For every source PDF, record its page count (`pdfinfo`) and images per page (`pdfimages -list`) — decide document boundaries across pages before cropping: consecutive pages may be one multi-page document (keep together), or panels/bands of two interleaved documents (e.g. the top bands of pages 1–2 forming one booklet and the bottom bands another) — regroup by document, not by source page, and name the grouping in the report.
- For a PDF, prefer extracting the embedded JPEG losslessly (`pdfimages -j in.pdf out`) over rendering a page image; render (about 300 dpi) only when there is no usable embedded image.
- Note scan anomalies during inventory — upside-down card (180°), entirely mirrored carbon text, ghost/overprinted form with heavy show-through. They don't change extraction, but they change later handling (rotation fix before assembly; mirrored transcription noted in the `.md`; illegible fill-ins).

## 2. Find the sheet boundaries

- Build a paper mask with numpy, tuned to the scan: aged/pink paper on a grey scanner background separates well with `R - B > 18`; white paper separates by high brightness / low saturation. A plain darkness threshold usually fails (grey background, dark edge artifacts), so verify against sampled corner/background pixels.
- Also always run a "not-white" mask (mean RGB < 248) and choose per sheet: on a pure-white scanner background it finds white and greenish paper that the pink mask misses or truncates (greenish paper may be only ~83% below 248, so use a row/column fraction threshold of ~0.35, not 0.5).
- Watch for near-white paper (mean RGB ~252, barely below scanner white): even the not-white mask is speckled there and its column profile can collapse catastrophically (one real case: the retightened crop came out ~60 px wide). Diagnose by printing each candidate mask's coverage over the sheet area; on near-white paper keep all columns from the loose box and retighten rows only, with a low threshold (~0.03) and wide padding (~25 px).
- Reduce the mask to row/column profiles and take the contiguous paper bands as candidate sheet extents. Print the run coordinates and work from these numbers first; view the source image only when the masks are ambiguous (white-on-white, merged bands), then verify the finished crops visually.
- When sheets fill the frame and bands merge, split at the dip in the row profile: between stacked sheets the paper fraction drops sharply across a narrow bright strip/fold (e.g. 0.83 → 0.28) — cut at the strip's midpoint rather than trusting either mask's band edges. Check the profile at several x positions, since the fold is often diagonal; the boundary slope is also a first deskew estimate.

## 3. Crop

- Crop the exact visible extent of each sheet, with a small margin; never cut printed text, stamps, or signatures. If the first box is wrong, redo it from the measured corners rather than nudging blindly.

## 4. Deskew

- Measure the skew by text-row projection: rotate a downscaled crop over a sweep (e.g. -3° to +3°, refine to 0.05–0.1°) with `expand=True` and score a _normalized_ concentration, `sum(rowsum²) / sum(rowsum)²` — unnormalized variance with `expand=False` loses ink at the corners and produces a false maximum at the sweep edge (one real case: +4.2° measured, +0.7° true). If the best angle sits at the sweep boundary, widen the sweep or reject the measurement; never fine-tune around a boundary hit. Gradient-orientation histograms are also unreliable (they stick near 90°). After rotating, check the text lines are actually horizontal; if not, re-measure with the normalized score.
- Cross-check with outer-edge slopes only for rigid flat sheets; curved booklet pages give inconsistent edge fits, so trust the projection there.
- On loose handwritten sheets the two scoring variants can disagree by several degrees (real batch-20 case: +3.45° full-crop, +1.60° inner-text crop, +2.40° on a different loose box): full-crop scoring, paper edges included, aligns the _sheet_; inner-crop scoring aligns letter clusters. Default to sheet alignment, widen the sweep (try ±9°) if the peak is near an edge, view once, and accept the residual baseline slope the writer's hand itself has — handwriting baselines need not be parallel to the sheet edges, so chasing a perfect text-row score loops forever. Redo from the source crop, never re-rotate a final.
- Check orientation at the first finished-page view: a sweep of ±9° cannot fix a card scanned upside down (180°). If inverted, rotate the final 180° (`transpose(Image.ROTATE_180)`) before assembly and note it in the transcription.
- Apply with Pillow: `rotate(angle, resample=Image.BICUBIC, expand=True, fillcolor=white)` — Pillow angles are positive counter-clockwise, so flip the sign if your measurement convention differs.
- After rotating, re-tighten: recompute the paper-mask bounding box (rows/columns with paper fraction > ~0.35) and crop to it plus a 16–40 px margin, removing the white triangles `expand=True` adds. Verify no content was cut — specifically the first printed/handwritten line and the last lines or signatures, which sit in sparse rows and were clipped twice in batch 20 by thresholds of 0.15 with only ~12 px padding; if anything looks cropped, redo with a lower threshold (~0.03–0.05) and wider padding. A sheet that already touches the frame edge cannot gain margin there — note the original truncation in the transcription instead of inventing content.
- Save the processed page as an intermediate JPEG quality ~92. Typical corrections on typed/printed sheets are under ~2°; a larger angle on a loose handwritten sheet can be genuine (paper placed rotated in the scanner) — confirm against the sheet edges visually instead of rejecting the measurement outright.
- Assemble the document PDF from its processed page JPEGs with `img2pdf` (in the venv; embeds JPEGs losslessly, unlike Pillow's PDF save which re-encodes): `img2pdf.convert(pages_in_order, dpi=300)`. Before writing any PDF, assert every page file and every sibling `.md` exists (fail fast on a missing file instead of leaving a half-assembled batch). Verify with `pdfinfo` that the page count matches the document's pages.

## 5. Verify, then transcribe

- Open each finished page image and confirm: correct sheet, straight enough, nothing cut off. Fix crop/deskew before transcribing.
- Read each finished page image whole, individually, in one pass. Do not enlarge it and do not read it in pieces (no zoom crops), unless the user explicitly asks.
- Write one sibling `.md` per document (multi-page documents: use page separators): faithful transcription preserving the original language and layout cues, plus notes on stamps, seals, and signatures.
- Mark uncertain handwriting `[?]`, illegible signatures as illegible, and text already truncated in the original scan as truncated — never invent missing words.
- Two transcription traps: (a) a document scanned entirely in mirror writing (carbon/copy show-through) — keep the image faithful as scanned, transcribe reading through the mirror, and note the mirroring in the `.md`; (b) a form heavily overprinted with ghost text or overwritten entries — transcribe the printed skeleton plus the legible fill-ins, mark name/date fields covered by overwriting as illegible `[?]`, and never infer the person's identity from context (other dates on the form, family knowledge) even when it seems obvious; filenames likewise use only certain elements.
- Final verification over the whole `docs/` folder, not just the new batch: `pdfinfo` page count for every PDF, a same-basename `.md` for each, and no stray unnumbered files left behind.
