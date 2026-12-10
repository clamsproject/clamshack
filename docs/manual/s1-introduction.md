# ClamShack - introduction

Using the ClamShack and its ClamShell command line interface.

[ [home](index.md)
| [**introduction**](s1-introduction.md)
| [assets](s2-assets.md)
| [workflows](s3-workflows.md)
| [evaluation](s4-evaluation.md)
| [other](s5-other.md)
]

--
The ClamShack and the ClamShell together form a tool for running CLAMS applications over relatively small sets of data. It makes it easier for a developer to process data and manage the results, but is definitely not a tool to be used by a lay person. Rather, it is for people with some general knowledge of what CLAMS is as well as the ability to (1) run code in terminals and (2) start a CLAMS application as a Docker or Podman container.


### Requirements and Installation

The basic version requires Python 3.12 or later and the `mmif-storage` and `rich` packages, the full version also requires the `clams-evaluation` package. The easiest way to install is to use one of:

```bash
pip install clamshack
pip install clamshack[evaluation]
```

This release candidate of the ClamShack is awaiting a new release of the clams-utils package. While waiting we need to get that package ourselves and check out a particular branch:

```bash
git clone https://github.com/clamsproject/clams-utils
cd clams-utils
git checkout 5-retriever
```

And do an extra install from the clamshack repository (assuming it is a sister of the clams-utils directory):

```bash
cd ../clamshack
pip install -e ../clams-utils
```

### Using the Shack and the Shell

To **create** a shack you need an assets list or a directory with MMIF files:

```bash
shack-create --assets <ASSETS_FILE> <SHACK_DIRECTORY> 
shack-create --mmif <MMIF_DIRECTORY> <SHACK_DIRECTORY>
```

This creates a new directory and initializes a Shack in it, if the directory already exists then the code will exit with a warning. The assets list contains a list of paths of video and text assets on the local disk, see the [assets section](#assets) for a description of the assets file. The assets list is imported into the shack and for each asset a MIF source file is created, but the assets themselves remain external to the Shack. 

If you create a Shack from a directory of MMIF files then an assets list will be created from the files and imported into the Shack. Use this way of initializing a Shack if you have results of prior CLAMS processing and want to put those results under Shack control.

You can also create an example shack with

```bash
shack-create-exampe <SHACK_DIRECTORY>
```

This creates a small example shack with some minimal processing results from the SWT (scenes with text) and Captioner CLAMS apps.

To **open** an existing Shack:

```bash
shack --dir <DIRECTORY>
```

After opening a shack you end up in the ClamShell terminal where you have access to a bunch of commands as well as to the `shack` variable, which contains the Python ClamShack object. Type "help" or "?" to get a list of available commands and type "help COMMAND" or "? COMMAND" to get command-specific help.

The prompt in the terminal is a shell symbol followed by the name of the Shack:

```bash
🐚 (shack-name)
```

> Unfortunately the shell symbol is not quite a clam shell, that symbol was not available as a unicode character.


### Assumptions and limitations

The Shack is not for all processing, here is a list of assumptions and limitations:

- Relatively small Shack sizes, this is not meant with hundreds or thousand of assets.
- Once a Shack is initialized with a set of assets you cannot add or remove assets later.
- There is some way to get the type (video or text) from the assets path.
- When running a job, existing files in the storage will never be overwritten. However, you should be able to explicitly remove all results from a job (which would also remove any downstream results).
- Assets have unique identifiers. The only exception is when there is the same identifier for a video asset and a text asset, which are then assumed to be different modalities of the same asset.
- MMIF files always end with `.mmif`.
- All asset and MMIF file management happens through the Shack.
- All assets are available on a local or mounted disk.
- CLAMS Apps (at least one) are running and are available on a port, typically via containers.
- A Linux-like system to run this on.

The names used to be CLAMS Shack and CLAMS Shell, but that felt clunky with the two esses. They were changed into ClamShack and ClamShell, which somewhat looses its connection to what the acronym stands for but does on the other hand feel so much better. ClamShack will often be abbreviated to Shack and ClamShell to Shell.

[ [top](index.md) | [next](s2-assets.md) ]