#!/usr/bin/env python3
"""
Extract per-clip transcripts from highlights.json + VTT file.
Saves each clip's transcript as a separate .txt file.
"""
import argparse
import json
import os
import sys

from vtt_parser import parse_vtt, find_segments_in_range


def extract_transcripts(highlights_path: str, vtt_path: str, output_dir: str) -> list[str]:
    """Extract transcript text for each highlight and save to files.

    Returns list of output file paths.
    """
    with open(highlights_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    highlights = data.get('highlights', [])
    if not highlights:
        print("No highlights found in file.")
        return []

    segments = parse_vtt(vtt_path)
    os.makedirs(output_dir, exist_ok=True)

    output_files = []
    for i, h in enumerate(highlights, 1):
        title = h['title']
        start_time = h['start_time']
        end_time = h['end_time']

        clip_segments = find_segments_in_range(segments, start_time, end_time)
        transcript_text = '\n'.join(seg.text for seg in clip_segments)

        # Build safe filename
        safe_title = "".join(c if c.isalnum() or c in ' -_' else '' for c in title)
        safe_title = safe_title.replace(' ', '_')[:50]
        filename = f"clip_{i:02d}_{safe_title}.txt"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"Clip {i}: {title}\n")
            f.write(f"Time: {start_time} - {end_time}\n")
            f.write(f"{'=' * 40}\n\n")
            f.write(transcript_text)

        output_files.append(filepath)
        print(f"  [{i}/{len(highlights)}] {filename} ({len(clip_segments)} segments)")

    return output_files


def main():
    parser = argparse.ArgumentParser(description='Extract per-clip transcripts from highlights + VTT')
    parser.add_argument('highlights', help='Path to highlights JSON file')
    parser.add_argument('vtt', help='Path to VTT transcript file')
    parser.add_argument('--output', '-o', default='transcripts', help='Output directory (default: transcripts)')
    args = parser.parse_args()

    if not os.path.exists(args.highlights):
        print(f"Error: highlights file not found: {args.highlights}")
        return 1
    if not os.path.exists(args.vtt):
        print(f"Error: VTT file not found: {args.vtt}")
        return 1

    print(f"Extracting clip transcripts...")
    files = extract_transcripts(args.highlights, args.vtt, args.output)
    print(f"\nDone: {len(files)} transcripts saved to {args.output}/")
    return 0


if __name__ == '__main__':
    sys.exit(main())
