#!/usr/bin/env python3
"""Capture actual Python line events from the lily animation while exporting it.

Usage:
  py capture_lily_trace.py "C:\\path\\lily_bouquet_live_execution.py" -- --export social

Writes assets/execution_trace.js next to this script. The website replays those
recorded source-line events against the exported 30-fps video.
"""
import json, runpy, sys, time
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit('Usage: py capture_lily_trace.py PATH_TO_SCRIPT -- [SCRIPT_ARGS]')
script = Path(sys.argv[1]).resolve()
rest = sys.argv[2:]
if rest and rest[0] == '--': rest = rest[1:]
if not script.is_file(): raise SystemExit(f'Script not found: {script}')
target = str(script)
events=[]
last=None

def tracer(frame, event, arg):
    global last
    if event != 'line' or str(Path(frame.f_code.co_filename).resolve()) != target:
        return tracer
    # Find the active Exporter.step() frame so each source line is tied to
    # the actual video frame currently being rendered/encoded.
    parent=frame
    frame_no=None
    while parent:
        obj=parent.f_locals.get('self')
        if obj is not None and obj.__class__.__name__ == 'Exporter':
            frame_no=int(getattr(obj,'index',0))
            break
        parent=parent.f_back
    if frame_no is not None and 0 <= frame_no < 100000:
        item=(frame_no, frame.f_lineno)
        if item != last:
            events.append(item); last=item
    return tracer

sys.argv=[str(script), *rest]
started=time.perf_counter()
sys.settrace(tracer)
try:
    runpy.run_path(str(script), run_name='__main__')
finally:
    sys.settrace(None)
# Remove duplicate adjacent entries and preserve chronological trace order.
compact=[]
for item in events:
    if not compact or compact[-1] != item: compact.append(item)
out=Path(__file__).resolve().parent/'assets'/'execution_trace.js'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text('window.LILY_EXECUTION_TRACE='+json.dumps(compact,separators=(',',':'))+';\n',encoding='utf-8')
# The original exporter writes to ../video/<script-stem>.mp4; copy that exact
# freshly exported file into the website's assets so trace and video match.
video=script.parents[1]/'video'/f'{script.stem}.mp4'
if video.is_file():
    import shutil
    shutil.copy2(video, Path(__file__).resolve().parent/'assets'/'original-lily-animation.mp4')
print(f'Captured {len(compact)} source-line events in {time.perf_counter()-started:.1f}s')
print(f'Trace saved to: {out}')
