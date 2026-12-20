#!/bin/bash
# Download YouTube audio as MP3
# Usage: MUSIC_LIBRARY=<music-library> ./download_mp3.sh <youtube-url> [output-dir]
# Default output dir: $MUSIC_LIBRARY
# Playlists live under $MUSIC_LIBRARY/playlists

URL="$1"

if [ -z "${MUSIC_LIBRARY:-}" ]; then
    echo "error: MUSIC_LIBRARY unset; set MUSIC_LIBRARY to the music library path (playlists: \$MUSIC_LIBRARY/playlists) or ask the user for it" >&2
    exit 1
fi

PLAYLISTS_DIR="$MUSIC_LIBRARY/playlists"
OUTDIR="${2:-$MUSIC_LIBRARY}"

if [ -z "$URL" ]; then
    echo "Usage: $0 <youtube-url> [output-dir]"
    exit 1
fi

mkdir -p "$OUTDIR"
cd "$OUTDIR"

yt-dlp -x --audio-format mp3 --no-playlist "$URL" -o "%(title)s.%(ext)s"
