#!/usr/bin/env python3
"""
Cut-AI - Automatic Video Highlight Extraction

Uses Gemini 3.0 Pro to identify educational highlights from video transcripts,
then clips them into short videos for social media.

Usage:
    # Step 1: Analyze transcript and generate highlights.json
    python cut_ai.py analyze --transcript data/transcript.vtt
    
    # Step 2: Review highlights.json, edit if needed
    
    # Step 3: Clip approved highlights
    python cut_ai.py clip --video data/video.mp4 --highlights highlights.json
"""
import argparse
import json
import logging
import os
import sys
from datetime import datetime

import config
from vtt_parser import parse_vtt, get_full_transcript, get_transcript_duration
from gemini_analyzer import analyze_transcript
from video_clipper import clip_video, clip_video_with_subtitles, validate_ffmpeg, get_video_duration, _time_to_seconds

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def analyze_command(args):
    """Analyze transcript and generate highlights.json for review."""
    transcript_path = args.transcript
    output_path = args.output or config.HIGHLIGHTS_FILE
    target_count = args.count or config.TARGET_HIGHLIGHTS_COUNT
    
    # Validate input
    if not os.path.exists(transcript_path):
        logger.error(f"Transcript file not found: {transcript_path}")
        return 1
    
    print(f"\n🎬 Cut-AI: Analyzing Video Transcript")
    print(f"{'=' * 50}")
    
    # Parse transcript
    print(f"\n📄 Parsing transcript: {transcript_path}")
    segments = parse_vtt(transcript_path)
    duration = get_transcript_duration(segments)
    print(f"   Found {len(segments)} segments ({duration/60:.1f} minutes)")
    
    # Get full transcript with timestamps
    transcript = get_full_transcript(transcript_path, include_timestamps=True)
    print(f"   Transcript length: {len(transcript):,} characters")
    
    # Analyze with Gemini
    print(f"\n🤖 Analyzing with Gemini 3.0 Pro...")
    print(f"   Looking for {target_count} highlights (2-3 min each)")
    
    try:
        highlights = analyze_transcript(transcript, target_count)
    except Exception as e:
        logger.error(f"Analysis failed: {e}")
        return 1
    
    if not highlights:
        print("\n❌ No highlights found. Check the transcript content.")
        return 1
    
    # Prepare output
    output_data = {
        "source": {
            "transcript": transcript_path,
            "segments": len(segments),
            "duration_minutes": round(duration / 60, 1)
        },
        "analysis": {
            "timestamp": datetime.now().isoformat(),
            "model": config.GEMINI_MODEL,
            "target_count": target_count
        },
        "highlights": highlights
    }
    
    # Save highlights
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    # Display summary
    print(f"\n✅ Found {len(highlights)} highlights:\n")
    
    for i, h in enumerate(highlights, 1):
        cat = h['category']
        if cat == 'viral_story':
            category_icon = "📖"
        elif cat == 'viral_insight':
            category_icon = "💡"
        elif cat == 'viral_practical':
            category_icon = "🛠️"
        elif cat == 'technical_tip':
            category_icon = "🛠️"
        else:
            category_icon = "💬"
        score = h.get('viral_score', '')
        score_str = f" [viral: {score}/10]" if score else ""
        print(f"  {i}. {category_icon} {h['title']}{score_str}")
        print(f"     ⏱️  {h['start_time']} → {h['end_time']}")
        if h.get('hook'):
            print(f"     🎣 Hook: \"{h['hook'][:80]}...\"")
        if h.get('key_points'):
            for point in h['key_points'][:2]:
                print(f"     • {point}")
        print()
    
    print(f"{'=' * 50}")
    print(f"📝 Highlights saved to: {output_path}")
    print(f"\n   Review and edit the file, then run:")
    print(f"   python cut_ai.py clip --video <VIDEO_PATH> --highlights {output_path}")
    
    return 0


def clip_command(args):
    """Clip highlights from video based on highlights.json."""
    video_path = args.video
    highlights_path = args.highlights or config.HIGHLIGHTS_FILE
    output_dir = args.output or config.OUTPUT_DIR
    transcript_path = args.subtitles  # Optional: path to VTT for subtitles
    translate_to = args.translate  # Optional: target language for bilingual subtitles
    
    # Validate inputs
    if not os.path.exists(video_path):
        logger.error(f"Video file not found: {video_path}")
        return 1
    
    if not os.path.exists(highlights_path):
        logger.error(f"Highlights file not found: {highlights_path}")
        return 1
    
    if not validate_ffmpeg():
        logger.error("FFmpeg not installed. Run: brew install ffmpeg")
        return 1
    
    print(f"\n🎬 Cut-AI: Clipping Video Highlights")
    print(f"{'=' * 50}")
    
    # Load highlights
    with open(highlights_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    highlights = data.get('highlights', [])
    if not highlights:
        logger.error("No highlights found in file")
        return 1
    
    print(f"\n📹 Video: {video_path}")
    video_duration = get_video_duration(video_path)
    if video_duration:
        print(f"   Duration: {video_duration/60:.1f} minutes")
    
    print(f"\n✂️  Clipping {len(highlights)} highlights...")
    
    # Load transcript segments if subtitles requested
    all_segments = []
    if transcript_path:
        if not os.path.exists(transcript_path):
            logger.error(f"Transcript file not found: {transcript_path}")
            return 1
        print(f"📝 Loading subtitles from: {transcript_path}")
        parsed_segments = parse_vtt(transcript_path)
        # Convert to dict format with seconds
        all_segments = [
            {
                'start_sec': seg.start_seconds(),
                'end_sec': seg.end_seconds(),
                'text': seg.text
            }
            for seg in parsed_segments
        ]
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Clip each highlight
    success_count = 0
    for i, h in enumerate(highlights, 1):
        title = h['title']
        start_time = h['start_time']
        end_time = h['end_time']
        
        # Generate safe filename
        safe_title = "".join(c if c.isalnum() or c in ' -_' else '' for c in title)
        safe_title = safe_title.replace(' ', '_')[:50]
        output_filename = f"clip_{i:02d}_{safe_title}.mp4"
        output_path = os.path.join(output_dir, output_filename)
        
        print(f"\n  [{i}/{len(highlights)}] {title}")
        print(f"      {start_time} → {end_time}")
        
        # Use subtitle burn-in if transcript provided
        if transcript_path and all_segments:
            # Filter segments for this clip's time range
            start_sec = _time_to_seconds(start_time)
            end_sec = _time_to_seconds(end_time)
            clip_segments = [
                seg for seg in all_segments
                if seg['end_sec'] >= start_sec and seg['start_sec'] <= end_sec
            ]
            success = clip_video_with_subtitles(
                video_path, output_path, start_time, end_time, 
                clip_segments, font_size=22, translate_to=translate_to
            )
            if translate_to:
                print(f"      🌐 Bilingual: English + {translate_to} ({len(clip_segments)} segments)")
            else:
                print(f"      📝 With subtitles ({len(clip_segments)} segments)")
        else:
            success = clip_video(video_path, output_path, start_time, end_time)
        
        if success:
            print(f"      ✅ Saved: {output_filename}")
            success_count += 1
        else:
            print(f"      ❌ Failed to clip")
    
    print(f"\n{'=' * 50}")
    print(f"✅ Completed: {success_count}/{len(highlights)} clips")
    print(f"📁 Output directory: {output_dir}")
    
    return 0 if success_count == len(highlights) else 1


def clip_dual_command(args):
    """Generate two sets of clips: English subtitles and Chinese subtitles in separate folders."""
    video_path = args.video
    highlights_path = args.highlights or config.HIGHLIGHTS_FILE
    output_base = args.output or "output"
    transcript_path = args.subtitles

    # Validate inputs
    if not os.path.exists(video_path):
        logger.error(f"Video file not found: {video_path}")
        return 1

    if not os.path.exists(highlights_path):
        logger.error(f"Highlights file not found: {highlights_path}")
        return 1

    if not transcript_path or not os.path.exists(transcript_path):
        logger.error(f"Transcript file required for subtitles: {transcript_path}")
        return 1

    if not validate_ffmpeg():
        logger.error("FFmpeg not installed. Run: brew install ffmpeg")
        return 1

    print(f"\n🎬 Cut-AI: Dual-Language Clip Generation")
    print(f"{'=' * 50}")

    # Load highlights
    with open(highlights_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    highlights = data.get('highlights', [])
    if not highlights:
        logger.error("No highlights found in file")
        return 1

    print(f"\n📹 Video: {video_path}")
    video_duration = get_video_duration(video_path)
    if video_duration:
        print(f"   Duration: {video_duration/60:.1f} minutes")

    # Parse transcript segments
    print(f"📝 Loading subtitles from: {transcript_path}")
    parsed_segments = parse_vtt(transcript_path)
    all_segments = [
        {
            'start_sec': seg.start_seconds(),
            'end_sec': seg.end_seconds(),
            'text': seg.text
        }
        for seg in parsed_segments
    ]

    # Define output directories
    en_dir = os.path.join(output_base, "English")
    zh_dir = os.path.join(output_base, "Chinese")
    os.makedirs(en_dir, exist_ok=True)
    os.makedirs(zh_dir, exist_ok=True)

    total_clips = len(highlights)
    en_success = 0
    zh_success = 0

    # --- Pass 1: English subtitles ---
    print(f"\n{'=' * 50}")
    print(f"🇺🇸 PASS 1: Generating {total_clips} clips with English subtitles...")
    print(f"📁 Output: {en_dir}")
    print(f"{'=' * 50}")

    for i, h in enumerate(highlights, 1):
        title = h['title']
        start_time = h['start_time']
        end_time = h['end_time']

        safe_title = "".join(c if c.isalnum() or c in ' -_' else '' for c in title)
        safe_title = safe_title.replace(' ', '_')[:50]
        output_filename = f"clip_{i:02d}_{safe_title}.mp4"
        output_path = os.path.join(en_dir, output_filename)

        print(f"\n  [{i}/{total_clips}] {title}")
        print(f"      {start_time} → {end_time}")

        start_sec = _time_to_seconds(start_time)
        end_sec = _time_to_seconds(end_time)
        clip_segments = [
            seg for seg in all_segments
            if seg['end_sec'] >= start_sec and seg['start_sec'] <= end_sec
        ]

        success = clip_video_with_subtitles(
            video_path, output_path, start_time, end_time,
            clip_segments, font_size=22, translate_to=None
        )
        if success:
            print(f"      ✅ Saved: {output_filename} ({len(clip_segments)} subtitle segments)")
            en_success += 1
        else:
            print(f"      ❌ Failed to clip")

    # --- Pass 2: Chinese subtitles ---
    print(f"\n{'=' * 50}")
    print(f"🇨🇳 PASS 2: Generating {total_clips} clips with Chinese subtitles...")
    print(f"📁 Output: {zh_dir}")
    print(f"{'=' * 50}")

    for i, h in enumerate(highlights, 1):
        title = h['title']
        start_time = h['start_time']
        end_time = h['end_time']

        safe_title = "".join(c if c.isalnum() or c in ' -_' else '' for c in title)
        safe_title = safe_title.replace(' ', '_')[:50]
        output_filename = f"clip_{i:02d}_{safe_title}_zh.mp4"
        output_path = os.path.join(zh_dir, output_filename)

        print(f"\n  [{i}/{total_clips}] {title}")
        print(f"      {start_time} → {end_time}")

        start_sec = _time_to_seconds(start_time)
        end_sec = _time_to_seconds(end_time)
        clip_segments = [
            seg for seg in all_segments
            if seg['end_sec'] >= start_sec and seg['start_sec'] <= end_sec
        ]

        success = clip_video_with_subtitles(
            video_path, output_path, start_time, end_time,
            clip_segments, font_size=22, translate_to="Chinese"
        )
        if success:
            print(f"      ✅ Saved: {output_filename} ({len(clip_segments)} subtitle segments)")
            zh_success += 1
        else:
            print(f"      ❌ Failed to clip")

    # Summary
    print(f"\n{'=' * 50}")
    print(f"✅ COMPLETE")
    print(f"   🇺🇸 English clips: {en_success}/{total_clips} → {en_dir}")
    print(f"   🇨🇳 Chinese clips: {zh_success}/{total_clips} → {zh_dir}")
    print(f"{'=' * 50}")

    return 0 if (en_success == total_clips and zh_success == total_clips) else 1


def main():
    parser = argparse.ArgumentParser(
        description='Cut-AI: Automatic Video Highlight Extraction',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Analyze command
    analyze_parser = subparsers.add_parser(
        'analyze',
        help='Analyze transcript and generate highlights.json'
    )
    analyze_parser.add_argument(
        '--transcript', '-t',
        required=True,
        help='Path to VTT transcript file'
    )
    analyze_parser.add_argument(
        '--output', '-o',
        help=f'Output JSON file (default: {config.HIGHLIGHTS_FILE})'
    )
    analyze_parser.add_argument(
        '--count', '-c',
        type=int,
        help=f'Number of highlights to find (default: {config.TARGET_HIGHLIGHTS_COUNT})'
    )
    
    # Clip command
    clip_parser = subparsers.add_parser(
        'clip',
        help='Clip highlights from video'
    )
    clip_parser.add_argument(
        '--video', '-v',
        required=True,
        help='Path to video file'
    )
    clip_parser.add_argument(
        '--highlights', '-i',  # -h is reserved for help
        help=f'Path to highlights JSON (default: {config.HIGHLIGHTS_FILE})'
    )
    clip_parser.add_argument(
        '--output', '-o',
        help=f'Output directory (default: {config.OUTPUT_DIR})'
    )
    clip_parser.add_argument(
        '--subtitles', '-s',
        help='Path to VTT transcript file for burned-in subtitles'
    )
    clip_parser.add_argument(
        '--translate', '-t',
        help='Target language for bilingual subtitles (e.g., "Chinese")'
    )

    # Clip dual command - generates English + Chinese sets
    dual_parser = subparsers.add_parser(
        'clip_dual',
        help='Generate two sets of clips: English subtitles + Chinese subtitles'
    )
    dual_parser.add_argument(
        '--video', '-v',
        required=True,
        help='Path to video file'
    )
    dual_parser.add_argument(
        '--highlights', '-i',
        help=f'Path to highlights JSON (default: {config.HIGHLIGHTS_FILE})'
    )
    dual_parser.add_argument(
        '--output', '-o',
        help='Base output directory (default: output)'
    )
    dual_parser.add_argument(
        '--subtitles', '-s',
        required=True,
        help='Path to VTT transcript file for subtitles (required)'
    )

    args = parser.parse_args()

    if args.command == 'analyze':
        return analyze_command(args)
    elif args.command == 'clip':
        return clip_command(args)
    elif args.command == 'clip_dual':
        return clip_dual_command(args)
    else:
        parser.print_help()
        return 0


if __name__ == '__main__':
    sys.exit(main())
