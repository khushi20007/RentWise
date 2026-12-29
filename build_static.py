"""Build the standalone website for a static host."""
from pathlib import Path
from shutil import copyfile

root = Path(__file__).resolve().parent
out = root / 'dist'
(out / 'static').mkdir(parents=True, exist_ok=True)
copyfile(root / 'templates/index.html', out / 'index.html')
for filename in ['styles.css', 'app.js', 'model.json']:
    copyfile(root / 'static' / filename, out / 'static' / filename)
