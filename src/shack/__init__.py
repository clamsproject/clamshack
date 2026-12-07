"""

Does some imports for easy access and defines the functionality that is linked
to the shack project script.

"""

import pathlib
import importlib
import shutil
import argparse

import mmif_storage

from shack.core import ClamShack, ShackBuilder, ShackError, AlreadyDoneWarning
from shack.core import History, Assets, MmifIndex, Job
from shack.cli import Shell
from shack.run import ClamsApp


def start_shack():
    args = parse_shack_arguments()
    Shell(ClamShack(args.dir, None)).cmdloop()


def create_shack():
    args = parse_create_shack_arguments()
    if args.dir.exists():
        exit(f'Cannot create a shack because {args.dir} already exists')
    if args.assets:
        if args.assets.is_file():
            ClamShack(args.dir, args.assets)
        else:
            exit(f'Cannot create a shack because {args.assets} is not a file')
    if args.mmif:
        builder = ShackBuilder(args.dir)
        builder.add_mmif_files(args.mmif, args.limit)


def create_shack_example(directory=None):
    """Create a ClamShack at the given directory or the directory specified by the
    command line options. Does not include a good way to include the assets."""
    # TODO. Not dealing with the assets has not been a problem yet because the tests
    # don't require it and I have only used the example for testing processing that
    # does not require the assets themselves, only previous views. May want to look
    # into this more for a fully operational example shack.
    if directory is None:
        args = parse_create_shack_example_arguments()
        directory = pathlib.Path(args.dir)
    else:
        directory = pathlib.Path(directory)
    if directory.exists():
        return f'Directory {args.dir} allready exists, not creating example'
    mmif_storage.create_storage_example(directory / 'mmif')
    for subdir in ('assets', 'jobs', 'sources'):
        (directory / subdir).mkdir()
    spacy_path = (
        directory / 'mmif' /'swt-detection/v8.6/d41d8cd98f00b204e9800998ecf8427e' 
        / 'smolvlm2-captioner/v1.0/d41d8cd98f00b204e9800998ecf8427e' / 'spacy-wrapper')
    shutil.rmtree(spacy_path)
    data_path = importlib.resources.files() / 'data'
    shutil.copyfile(data_path / 'assets.txt', directory / 'assets' / 'list.txt')
    shutil.copy(data_path / 'j1-swt.txt', directory / 'jobs')
    shutil.copy(data_path / 'j2-captioner.txt', directory / 'jobs')
    for n in (1,2):
        # TODO: the location in these files may have to change
        fname = f'cpb-aacip-f551104e446-clip{n}.mmif'
        shutil.copy(data_path / fname, directory / 'sources')


def parse_shack_arguments():
    parser = argparse.ArgumentParser(description="Open a ClamShack.")
    parser.add_argument(
        'dir', metavar='DIRECTORY', default='.',
        help=("open the ClamShack in DIRECTORY"))
    return parser.parse_args()


def parse_create_shack_arguments():
    parser = argparse.ArgumentParser(description="Create a ClamShack.")
    parser.add_argument(
        'dir', type=pathlib.Path, metavar='DIRECTORY',
        help='directory where the Shack is created')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--mmif", type=pathlib.Path, metavar='DIRECTORY',
        help="directory with MMIF files")
    group.add_argument(
        "--assets", type=pathlib.Path,  metavar='FILE',
        help="file with a list of assets")
    parser.add_argument(
        '--limit', type=int, metavar='INT',
        help='maximum number of files per directory')
    return parser.parse_args()


def parse_create_shack_example_arguments():
    parser = argparse.ArgumentParser(description="Create an example ClamShack")
    parser.add_argument(
        'dir', nargs='?', metavar='DIRECTORY', default='example-shack',
        help='directory where the shack is created, default is "example-shack"')
    return parser.parse_args()
