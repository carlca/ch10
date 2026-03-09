#!/usr/bin/env python3
"""
Convert MIDI files to use channel 10 (GM drum channel).

Usage: python convert_to_channel_10.py input.mid [input2.mid ...]
"""

import argparse
import os
import sys
import zipfile
import shutil
from mido import MidiFile, MidiTrack, Message


def convert_to_channel_10(midi_file: MidiFile) -> MidiFile:
    """
    Convert all note messages in a MIDI file to channel 10.
    
    In MIDI, channel 10 (1-indexed) is the standard General MIDI drum channel.
    In mido, channels are 0-indexed (0-15), so channel 10 is index 9.
    """
    new_midi = MidiFile(ticks_per_beat=midi_file.ticks_per_beat)
    
    for track in midi_file.tracks:
        new_track = MidiTrack()
        for msg in track:
            if msg.type == 'note_on' or msg.type == 'note_off':
                # Create a new message with channel set to 9 (channel 10 in 0-indexed)
                new_msg = Message(
                    msg.type,
                    channel=9,  # Channel 10 in 0-indexed (MIDI channels 0-15)
                    note=msg.note,
                    velocity=msg.velocity,
                    time=msg.time
                )
                new_track.append(new_msg)
            else:
                # Pass through all other messages unchanged
                new_track.append(msg)
        
        new_midi.tracks.append(new_track)
    
    return new_midi


def get_zip_path(input_path: str) -> str:
    """
    Get the path to the zip file for a given input file.
    The zip file is created in the same directory as the input file.
    """
    directory = os.path.dirname(input_path)
    return os.path.join(directory, "originals.zip")


def add_to_zip(zip_path: str, file_path: str) -> None:
    """
    Add a file to the zip archive.
    """
    filename = os.path.basename(file_path)
    with zipfile.ZipFile(zip_path, 'a', zipfile.ZIP_DEFLATED) as zf:
        zf.write(file_path, filename)


def init_zip(zip_path: str) -> None:
    """
    Delete existing zip file to start fresh.
    """
    if os.path.exists(zip_path):
        os.remove(zip_path)


def process_file(input_path: str, output_path: str = None) -> None:
    """
    Process a single MIDI file.
    """
    if not os.path.exists(input_path):
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        return

    # Output has the same name as input (or use provided output_path)
    if output_path is None:
        output_path = input_path

    try:
        # Add original to zip before converting
        zip_path = get_zip_path(input_path)
        add_to_zip(zip_path, input_path)

        midi = MidiFile(input_path)
        converted_midi = convert_to_channel_10(midi)
        converted_midi.save(output_path)
        print(f"Converted: {input_path} -> {output_path}")
        print(f"  Original saved to: {zip_path}")
    except Exception as e:
        print(f"Error processing {input_path}: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="Convert MIDI files to use channel 10 (GM drum channel)."
    )
    parser.add_argument(
        'input_files',
        nargs='+',
        help="One or more .mid files to convert"
    )

    args = parser.parse_args()

    # Initialize zip once before processing any files
    if args.input_files:
        zip_path = get_zip_path(args.input_files[0])
        init_zip(zip_path)

    for input_file in args.input_files:
        process_file(input_file)


if __name__ == '__main__':
    main()
