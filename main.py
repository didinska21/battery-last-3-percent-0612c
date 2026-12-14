from pathlib import Path


# The battery kept count. Write its verdict as exact bytes, no trailing newline.
entry = b"last 3%. you ignored 41 messages from your mum to watch a man restore a rusty axe. he finished. you didn't."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
