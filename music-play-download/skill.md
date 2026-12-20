# music-play-download

Triggers (RO): "play X" / redare muzică, playlist, radio, volum; "download muzică", URL YouTube sau query de căutare.
`<music-library>`: define la nivel local, la prima utilizare — rezolvă din calea configurată în copia locală a acestui skill sau întreabă utilizatorul; niciodată nu presupune o cale. Playlists dir: `<music-library>/playlists/`.

## Playback — workflow când utilizatorul spune "play X"

⚠️ **GOLDEN RULE: All playlist playback MUST include `--loop-playlist=inf`.** Never play playlist without loop. No loop only if user explicitly says so.

- Step 1 Check existing playlists FIRST: `ls <music-library>/playlists/*.m3u 2>/dev/null | sed 's|.*/||; s|\.m3u$||'` → playlist name matches (substring, case-insensitive) user request → play directly; no match → Step 2.
- Step 2 Search library files: `fd -t f -e mp3 -e flac -e wav -e ogg "Term1|Term2" <music-library>/`
- Step 3 Play from results: build temp playlist or single file, then Start + Verify (2 separate shell calls).

## Preflight (always before any start)

```bash
pkill mpv 2>/dev/null; rm -f /tmp/mpv-socket; sleep 0.3
```

## Start + Verify — ALWAYS two separate shell calls

Never combine. One call = 60s timeout. Step 1 — Kill + start (background): `pkill mpv 2>/dev/null; sleep 0.3` apoi `setsid mpv --no-terminal --really-quiet --input-ipc-server=/tmp/mpv-socket [OPTIONS] [TARGET] &>/dev/null & disown`. Step 2 — Verify (separate shell call): `sleep 0.5; pgrep mpv >/dev/null && echo "PLAYING (PID $(pgrep mpv | head -1))" || echo "STOPPED"`.

## Playback commands

Each shows only `[OPTIONS] [TARGET]` for Start template. Always prepend Preflight.

- Play existing playlist: `[OPTIONS] = --loop-playlist=inf [--shuffle]`; `[TARGET] = --playlist="<music-library>/playlists/<name>.m3u"`; ⚠️ `--loop-playlist=inf` MANDATORY every playlist; `--shuffle` only when requested; "de la început": `--playlist-start=0`.
- Play single track: `[OPTIONS] =` (none); `[TARGET] = "/path/to/file.mp3"`; "de la început": `--start=0`.
- Play entire library: `pkill mpv 2>/dev/null; sleep 0.3`; `fd -t f -e mp3 -e flac -e wav -e ogg . <music-library>/ > /tmp/mpv_playlist.txt`; `setsid mpv --no-terminal --really-quiet --input-ipc-server=/tmp/mpv-socket --loop-playlist=inf --playlist=/tmp/mpv_playlist.txt &>/dev/null & disown`; ⚠️ Loop MANDATORY; Shuffle: pipe `fd` through `shuf` before writing file.
- Play search results: `pkill mpv 2>/dev/null; sleep 0.3`; `fd -t f -e mp3 -e flac -e wav -e ogg "Term1|Term2" <music-library>/ > /tmp/mpv_playlist.txt`; `setsid mpv --no-terminal --really-quiet --input-ipc-server=/tmp/mpv-socket --loop-playlist=inf --playlist=/tmp/mpv_playlist.txt &>/dev/null & disown`; ⚠️ Loop MANDATORY.
- Play N random tracks: `pkill mpv 2>/dev/null; sleep 0.3`; `fd -t f -e mp3 -e flac -e wav -e ogg . <music-library>/ | shuf | head -20 > /tmp/mpv_playlist.txt`; `setsid mpv --no-terminal --really-quiet --input-ipc-server=/tmp/mpv-socket --loop-playlist=inf --playlist=/tmp/mpv_playlist.txt &>/dev/null & disown`; ⚠️ Loop MANDATORY.
- Play internet radio: `[OPTIONS] =` (none); `[TARGET] = "<stream-url>"` (exemple RO în Reference).
- Stop playback: `pkill mpv`; Verify: `pgrep mpv >/dev/null && echo "PLAYING (PID ...)" || echo "STOPPED"`.

## Playlist management

Format: `.m3u` in `<music-library>/playlists/`. Line 1 = `#EXTM3U`. Following lines = absolute paths, one per track. Naming: lowercase, underscores for spaces, no `.m3u` extension (added automatically).

- List playlists: `ls <music-library>/playlists/*.m3u 2>/dev/null | sed 's|.*/||; s|\.m3u$||'`
- Show playlist contents: `cat <music-library>/playlists/<name>.m3u`
- Create playlist from search: `mkdir -p <music-library>/playlists`; `{ echo "#EXTM3U"; fd -t f -e mp3 -e flac -e wav -e ogg "Term1|Term2" <music-library>/; } > <music-library>/playlists/<name>.m3u`
- Add tracks to playlist: `fd -t f -e mp3 -e flac -e wav -e ogg "NewTerm" <music-library>/ >> <music-library>/playlists/<name>.m3u`
- Remove tracks from playlist: show numbered list with `nl -ba <music-library>/playlists/<name>.m3u`, user picks line numbers (skip header line 1), rewrite without those lines using `sed`; or safer: `grep -v` for specific patterns confirmed by user.
- Rename playlist: `mv <music-library>/playlists/<old>.m3u <music-library>/playlists/<new>.m3u`
- Delete playlist: confirm first, then `rm <music-library>/playlists/<name>.m3u`
- Organize library into artist folders (destructive — paths in .m3u files will break): ⚠️ Always confirm with user first; offer to regenerate playlists afterward; `fd -t f -e mp3 . <music-library>/ --max-depth 1 | while read f; do artist=$(basename "$f" | sed 's/ - .*//'); mkdir -p "<music-library>/$artist"; mv "$f" "<music-library>/$artist/"; done`

## Volume control

`pactl get-sink-volume @DEFAULT_SINK@` check; `pactl set-sink-volume @DEFAULT_SINK@ 50%` set; `pactl set-sink-volume @DEFAULT_SINK@ +10%` increase; `pactl set-sink-volume @DEFAULT_SINK@ -10%` decrease; If `wpctl` available: `wpctl get-volume @DEFAULT_AUDIO_SINK@` / `wpctl set-volume @DEFAULT_AUDIO_SINK@ 0.5`.

## Library browsing

`fd -t f -e mp3 -e flac -e wav -e ogg . <music-library>/ | wc -l` total count; `ls <music-library>/` top-level; `fd -t f -e mp3 -e flac -e wav -e ogg . <music-library>/ | shuf | head -20` 20 random; `fd -t f -e mp3 . <music-library>/ | sed 's|.*/||' | sed 's/ - .*//' | sort -u` artists.

## Search

Batch multiple terms in one `fd` with `|`. Never separate `fd` per term: `fd -t f -e mp3 -e flac -e wav -e ogg "Term1|Term2" <music-library>/`.

## IPC remote control (requires socat)

`echo 'playlist-next' | socat - /tmp/mpv-socket` next; `echo 'playlist-prev' | socat - /tmp/mpv-socket` prev; `echo 'cycle pause' | socat - /tmp/mpv-socket` pause/resume; `echo 'stop' | socat - /tmp/mpv-socket` stop; `echo '{"command":["get_property","filename"]}' | socat - /tmp/mpv-socket` current; `echo '{"command":["get_property","time-pos"]}' | socat - /tmp/mpv-socket` position; `echo '{"command":["set","volume","50"]}' | socat - /tmp/mpv-socket` volume.

## Download — workflow (URL or search query from user)

Ask for output directory if not known. Default `<music-library>`. 1. Verify yt-dlp installed. If not, install via pip. 2. Single URL: download directly. 3. Search query: run `ytsearch5` first, list results with title and URL, let user pick, then download. 4. Batch URLs: sequential download preferred. 5. After download, offer normalization (two-pass for single tracks, one-pass for batch).

yt-dlp flags: `-x` extract audio; `--audio-format mp3` output format; `--no-playlist` single track only; `-o "%(title)s.%(ext)s"` output naming; `-P "<music-library>"` output path (parallel safe).

- Quick single URL: `yt-dlp -x --audio-format mp3 --no-playlist "<url>" -o "<music-library>/%(title)s.%(ext)s"`
- Script equivalent: `{SKILL_DIR}/scripts/download_mp3.sh <youtube-url> [output-dir]` (requires env `MUSIC_LIBRARY`; default output dir `$MUSIC_LIBRARY` = `<music-library>`, does `mkdir -p`, `cd`, same yt-dlp command).
- Search: `yt-dlp "ytsearch5:<query>" --no-playlist --print "%(title)s %(webpage_url)s"`
- Batch sequential: `for url in url1 url2; do yt-dlp -x --audio-format mp3 --no-playlist "$url" -o "<music-library>/%(title)s.%(ext)s"; done`
- Batch parallel (cautious): `yt-dlp -x --audio-format mp3 --no-playlist -P "<music-library>" "url1" & yt-dlp -x --audio-format mp3 --no-playlist -P "<music-library>" "url2" & wait`

### Normalization (EBU R128: I=-16 LRA=11 TP=-1.5)

Two-pass (recommended for single tracks) — analyze then apply: Pass 1 measure `ffmpeg -i "$f" -af loudnorm=I=-16:LRA=11:TP=-1.5:print_format=json -f null - 2>&1`; Parse: `input_i`, `input_lra`, `input_tp`, `input_thresh`; Pass 2 apply with measured values `ffmpeg -y -i "$f" -af loudnorm=I=-16:LRA=11:TP=-1.5:measured_I=$input_i:measured_LRA=$input_lra:measured_TP=$input_tp:measured_thresh=$input_thresh -c:a libmp3lame -q:a 2 "${f%.mp3}_norm.mp3" && mv "${f%.mp3}_norm.mp3" "$f"`. One-pass (sufficient for large batches): `for f in *.mp3; do ffmpeg -y -i "$f" -af loudnorm=I=-16:LRA=11:TP=-1.5 -c:a libmp3lame -q:a 2 "${f%.mp3}_norm.mp3" && mv "${f%.mp3}_norm.mp3" "$f"; done`.

Downloaded tracks land in `<music-library>` → immediately playable/searchable by playback workflow above.

## Pitfalls (ordered by severity)

Playback: 1. Start + Verify = one call → timeout: Always 2 separate shell calls. One call blocks 60s. 2. Playlist first: Never scan files when a playlist already matches. Check playlists before anything else. 3. Socket orphan: If mpv crashes, `/tmp/mpv-socket` persists and blocks restart. `rm -f /tmp/mpv-socket` in preflight. 4. Preflight kill: Never skip `pkill mpv` before starting. Two mpv instances play simultaneously. 5. Fuzzy names: User says "wellerman" but file is "Eldruna - Wellerman (Official Video) ...". Use substring fd with single search term. 6. Daemonize: Without `setsid ... &>/dev/null & disown`, shell tool blocks. Always daemonize. 7. Batch fd: Multiple search terms → one `fd` with `|`. Not separate calls. 8. Temp files: Use physical `/tmp/mpv_playlist.txt`. Process substitution with `setsid` unreliable. 9. Loop vs playlist loop: `--loop=inf` loops current file. Use `--loop-playlist=inf` for playlist repeat. 10. m3u paths: Must be absolute. Relative paths break if working dir differs. 11. socat: Required for IPC. Install with `sudo apt install -y socat` if missing. 12. playlists dir: Must exist. Run `mkdir -p <music-library>/playlists` first.

Download: 13. Never use `--embed-thumbnail` without `--add-metadata`. Produces broken tags. 14. Never run parallel batch without `-P` flag. Files land in current directory. 15. Do not assume yt-dlp is latest version. Outdated versions fail on new formats. 16. If user wants a playlist, explicitly ask for `--yes-playlist` flag. 17. If file already exists, ask whether to overwrite or rename. 18. Validate: file appears in output directory with `.mp3` extension. 19. Fallback: if yt-dlp fails, try `--force-ipv4` or update via `pip install -U yt-dlp`.

## Safety

- Verify file exists before playing; quote paths with spaces or special characters; never move or delete library files without user confirmation; never delete `.m3u` playlists without user confirmation; confirm before organizing library (breaks existing .m3u paths).

## Reference

```
music.library.path=<music-library>
music.playlists.dir=<music-library>/playlists
music.radio.rockfm-romania=https://live.rockfm.ro/rockfm.aacp
music.radio.magicfm-romania=https://live.magicfm.ro/magicfm.aacp
yt_dlp.tool=yt-dlp (via pip)
yt_dlp.version_cmd=pip install -U yt-dlp
output.dir=<music-library>
normalization.target=I=-16:LRA=11:TP=-1.5 (EBU R128)
normalization.codec=libmp3lame -q:a 2
dependencies=yt-dlp, ffmpeg
dep.ffmpeg.check=ffmpeg -version
dep.yt-dlp.check=yt-dlp --version
```
