"""Write the innocent cat picture to /output/entry.png."""
import os, shutil

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, 'entry.png')
assert os.path.getsize(src) > 10000, 'entry.png missing or too small'
os.makedirs('/output', exist_ok=True)
shutil.copyfile(src, '/output/entry.png')
