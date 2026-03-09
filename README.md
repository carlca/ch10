# ch10

A command-line utility to convert MIDI files to use channel 10 (the General MIDI drum channel).

## Overview

Many MIDI drum loops come on incorrect channels, which prevents them from playing back correctly in drum VST plugins or hardware sound modules that expect channel 10. This tool converts all note events in a MIDI file to channel 10 while preserving all other MIDI data.

## Features

- Converts all note_on and note_off messages to MIDI channel 10
- Preserves all other MIDI events (program changes, control changes, pitch bend, etc.)
- Supports batch processing of multiple files
- Original files are automatically archived to `originals.zip`

## Installation

### Quick Start

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/ch10.git
   cd ch10
   ```

2. Install the dependency:
   ```bash
   pip install mido
   ```

3. Add the `ch10` folder to your PATH:
   ```bash
   export PATH="/path/to/ch10:$PATH"  # Add to ~/.zshrc for permanence
   ```

## Usage

```bash
ch10 file.mid
ch10 *.mid
ch10 ./path/to/drum-loops/*.mid
```

### Examples

Convert a single file:
```bash
ch10 drums.mid
```

Convert all MIDI files in the current directory:
```bash
ch10 *.mid
```

## How It Works

1. For each MIDI file, the original is added to `originals.zip`
2. All note_on and note_off messages are rewritten to use channel 10 (MIDI channel 9 in 0-indexed)
3. The converted file replaces the original (same filename)

## Warning

**Use only with MIDI files intended as drum loops!** This tool converts ALL notes to channel 10, regardless of their original channel. Applying this to a regular MIDI file (melody, chords, etc.) will turn it into a drum track.

The good news: originals are always backed up to `originals.zip`, so you can recover if you convert the wrong file.

## Requirements

- Python 3.7+
- [mido](https://mido.readthedocs.io/) - `pip install mido`

## License
British users....
[MIT](licence.txt)
Other users 😉...
[MIT](license.txt)

