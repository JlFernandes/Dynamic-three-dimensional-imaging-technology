"""Run from any directory. Only generated previews are overwritten."""
from pathlib import Path
import base64
import json
import numpy as np
from scipy.io import loadmat
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

def read(name, key):
    return loadmat(ROOT / 'data' / (name + '.mat'))[key]

def verify():
    code = read('Color_Code', 'Code').ravel()
    lookup = {triple: i for i, triple in enumerate(zip(code, code[1:], code[2:]), 3)}
    assert len(code) == 148 and len(lookup) == 146 and np.all(np.diff(code))
    columns = []
    for height in (20, 30, 40):
        decoded = read(str(height), f'N{height}')
        rows, cols = np.where(decoded == 50)
        columns.append(float(np.median(cols + 1)))
    assert columns == [328, 338, 347]
    print('Stripe 50, MATLAB columns:', columns)
    print('Linear midpoint estimate (mm):', np.interp(columns[1], columns[::2], [20, 40]))

def cloud():
    xyz = np.column_stack([read(axis, axis).ravel() for axis in 'XYZ'])
    assert xyz.shape == (531, 3) and np.isfinite(xyz).all()
    return xyz.round(4).tolist()

def replay():
    frames = []
    for index in range(100, 1000, 10):
        with Image.open(ROOT / 'image' / '结果展示' / 'gif1' / f'{index}.jpg') as im:
            frames.append(im.resize((520,390),
                          Image.Resampling.LANCZOS).convert('L').point(lambda x: round(x/17)*17))
    output = HERE / 'motion.gif'
    frames[0].save(output, save_all=True, append_images=frames[1:], duration=80, loop=0)
    return base64.b64encode(output.read_bytes()).decode()

if __name__ == '__main__':
    verify()
    template = (HERE / 'viewer.template').read_text(encoding='utf8')
    page = template.replace('@POINTS@', json.dumps(cloud())).replace('@GIF@', replay())
    (HERE / 'viewer.html').write_text(page, encoding='utf8')
