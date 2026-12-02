#!/bin/bash
# Word frequency counter - example solution for the oral exam simulator.
# Usage: ./wordfreq.sh [-n N] [-i] <file>

TOP=10
IGNORE_CASE=0

usage() {
    echo "Usage: $0 [-n N] [-i] <file>" >&2
    exit 1
}

while getopts "n:i" opt; do
    case "$opt" in
        n) TOP="$OPTARG" ;;
        i) IGNORE_CASE=1 ;;
        *) usage ;;
    esac
done
shift $((OPTIND - 1))

[ $# -eq 1 ] || usage
FILE="$1"

if ! [[ "$TOP" =~ ^[0-9]+$ ]] || [ "$TOP" -eq 0 ]; then
    echo "Error: N must be a positive integer" >&2
    exit 1
fi

if [ ! -f "$FILE" ] || [ ! -r "$FILE" ]; then
    echo "Error: cannot read file '$FILE'" >&2
    exit 1
fi

WORDS="$(mktemp)"
trap 'rm -f "$WORDS"' EXIT

# one word per line; -s squeezes runs of separators so no empty lines appear
tr -cs 'A-Za-z' '\n' < "$FILE" | grep -v '^$' > "$WORDS"

if [ "$IGNORE_CASE" -eq 1 ]; then
    tr 'A-Z' 'a-z' < "$WORDS" > "$WORDS.tmp" && mv "$WORDS.tmp" "$WORDS"
fi

total=$(wc -l < "$WORDS")
if [ "$total" -eq 0 ]; then
    echo "No words found."
    exit 0
fi

sort "$WORDS" | uniq -c | sort -k1,1nr -k2,2 | head -n "$TOP" | while read -r count word; do
    echo "$count $word"
done

unique=$(sort -u "$WORDS" | wc -l)
echo "Total: $total words, $unique unique"
