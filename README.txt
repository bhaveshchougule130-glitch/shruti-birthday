SHRUTI'S BIRTHDAY WEBSITE

1. Keep index.html, capture_lily_trace.py, and the assets folder together.
2. Open index.html in Chrome or Edge. The exact exported lily video plays in a loop.
3. The birthday wish appears after 12 seconds. Select View Memories to browse the five photos.
4. The code panel displays the original Python source and replays captured execution-line events.

TO CAPTURE THE REAL PYTHON TRACE (one-time setup):
- Keep your original lily_bouquet_live_execution.py file.
- Open a terminal in this website folder.
- Run: py capture_lily_trace.py "assets\lily_bouquet_live_execution.py" -- --export social
- The script exports the video and writes assets/execution_trace.js. Replace assets/original-lily-animation.mp4 with the newly exported MP4 if it differs.
- Open index.html again. The code panel now follows recorded Python line events mapped to the animation's export frames.

The website does not execute Python on Shruti's device. It replays real source-line events captured during the Python export, synchronized to the resulting video.
