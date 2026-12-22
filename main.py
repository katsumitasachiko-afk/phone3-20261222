#!/usr/bin/env python3
"""
Entry for "Your Phone at 3%: A One-Line Comedy Contest"
Writes one original funny sentence spoken by a phone at 3% battery to /output/entry.txt
"""

import os
import sys

def main():
    # The chosen line: 113 chars + LF = 114 total, within 105-137 target
    line = "At 3% my vibration motor seizes mid-alarm — 6:00 AM arrives regardless, cold and utterly unmoved by my death.\n"
    
    # Verify length constraints
    assert 1 <= len(line) <= 140, f"Length {len(line)} not in 1-140 range"
    assert not line.isspace(), "Line must not be only whitespace"
    assert line.count('\n') == 1 and line.endswith('\n'), "Must be exactly one line ending with LF"
    assert 105 <= len(line) <= 137, f"Length {len(line)} not in 105-137 target range"
    
    # Output directory from env or default
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'entry.txt')
    
    # Write deterministically
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(line)
    
    # Verify written
    with open(output_path, 'r', encoding='utf-8') as f:
        written = f.read()
    assert written == line, "Written content mismatch"
    
    print(f"Written {len(line)} chars to {output_path}")
    return 0

if __name__ == '__main__':
    sys.exit(main())