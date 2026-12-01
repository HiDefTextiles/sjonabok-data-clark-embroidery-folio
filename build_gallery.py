"""Build this gallery with the shared HI palette and Clark's sixth ink."""
import argparse
import csv
import importlib.util
from pathlib import Path

from PIL import ImageColor

DATASET = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--toolkit', type=Path, default=DATASET / 'sjonabok')
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location(
        'dataset_gallery', args.toolkit / 'dataset-gallery/build.py'
    )
    gallery = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gallery)
    with (DATASET / 'books/palette.csv').open() as file:
        for row in csv.DictReader(file):
            if int(row['digit']) >= len(gallery.COLOR_PALETTE):
                gallery.COLOR_PALETTE.append((*ImageColor.getrgb(row['hex']), 255))
    count = gallery.build(
        DATASET,
        args.output,
        'https://github.com/HiDefTextiles/sjonabok-data-clark-embroidery-folio',
    )
    print(f'Built {count} previews')


if __name__ == '__main__':
    main()
