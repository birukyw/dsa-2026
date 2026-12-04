# Music Player

DSA 2026 assignment 02.

## How to run

You need Python 3.

From inside the `02-music-player` folder:

```
python3 demo.py
python3 test_playlist.py
```

The demo runs the example from the assignment on all three playlists and prints the results.
The tests print a "passed" line for each playlist and end with "Tests passed successfully".

## Design

- `playlist.py`: the `Song` class and the three playlists (`SinglyPlaylist`, `DoublyPlaylist`, `CircularPlaylist`) with their node classes.
- `demo.py`: the demonstration script.
- `test_playlist.py`: assertion-based tests for every operation and the edge cases.

Every playlist keeps `head`, `tail`, `current` and `size`. The singly playlist only links forward and ends at `None`. The doubly playlist also links backward, so `previous_song` works. The circular playlist links the tail back to the head, so its loops count `size` steps instead of stopping at `None`.
