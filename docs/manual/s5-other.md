# ClamShack - Other Goodies

[ [home](index.md)
| [introduction](s1-introduction.md)
| [assets](s2-assets.md)
| [workflows](s3-workflows.md)
| [evaluation](s4-evaluation.md)
| [**other**](s5-other.md)
]

--

### Viewing the state of the Shack

To get the current state of the Shack can use the `show` command. Below is an example of the output for a Shack with short fragments from a few files of the AAPB collections:

```
🐚 (aapb-public-fragments) show
╭────────────────────────────────────────────────────────────────────────╮
│ Shack settings and information                                         │
╰────────────────────────────────────────────────────────────────────────╯
┌────────────┬───────────────────────────────────────────────────────────┐
│ shack      │ shacks/aapb-public-fragments                              │
│ assets     │ 10                                                        │
│ sources    │ 10                                                        │
│ jobs       │ 4                                                         │
│ path       │ swt-detection/v8.6/d41d8cd98f00b204e9800998ecf8427e       │
│ clams_app  │ http://apps.clams.ai/spacy-wrapper/v2.2                   │
│ parameters │ {'pretty': True, 'threshold': 3}                          │
└────────────┴───────────────────────────────────────────────────────────┘
```

<!--
<img src="images/show.png" width=600>
-->

You can view the directory tree rooted at the current directory in the MMIF storage of the Shack with the `tree` command. Below is a screenshot of the tree for the aapb-public-fragments Shack of which the status was shown above:

<img src="images/tree.png" width=600>

To fully understand this image you need to know a few things about how the MMIF stroage is set up. MMIF files are put in a directory that reflects what processing has applied to them. if three processing steps were done then they will all be part of the file path. ANd for each app there are three parts:

1. The name of the application.
2. The version of the application.
3. The parameters used when you ran the application.

The properties are stored in a JSON file where the name is the hashvalue of the parameters written out as a normalized string (normalized in the sense that the order of the parameters is alphabetized). The MMIF files created by running the app with those parameters will be in a directory with that name.

So in the example above, one thing we see is that version v2.2 of the spacy tool was applied twice, each with different parameters.


### Inspecting files

If the `files` command returns a list of MMIF files than you can get a description of the MMIF file with `describe <int>`, where `<int>` is the index of the file in the list.

You can also type invoke `tree -p` to get the app parameters used to generate those files, that command will of course also print the tree.


### Inspecting the selected CLAMS app

You can view the metadata of a selected app by peeking into the ClamShack object in `shack`:

```
🐚 (aapb-public-fragments) shack.app.metadata()
```

If you have some familiarity with Python and the ClamShack code you can also access other instance variables on the shack, use `shack.__dir__()` to see what is available.


### Searching

Taking up again the previous shack example, here is a command that finds directories with processing results for assets with identifiers that match a term:

```
🐚 (aapb-public-fragments) search mmif f5
╭───────────────────────────────────────────────────────────────────────────────────────────╮
│ MMIF files matching "f5" and the directories where they occur                             │
╰───────────────────────────────────────────────────────────────────────────────────────────╯
 cpb-aacip-f551104e446-clip2
     swt-detection/v8.6/d41d8cd9/
     swt-detection/v8.6/d41d8cd9/smolvlm2-captioner/v1.0/d41d8cd9/
 cpb-aacip-f551104e446-clip3
     swt-detection/v8.6/d41d8cd9/
     swt-detection/v8.6/d41d8cd9/smolvlm2-captioner/v1.0/d41d8cd9/
     swt-detection/v8.6/d41d8cd9/smolvlm2-captioner/v1.0/d41d8cd9/spacy-wrapper/v2.2/aba40173/
 cpb-aacip-f551104e446-clip1
     swt-detection/v8.6/d41d8cd9/
     swt-detection/v8.6/d41d8cd9/smolvlm2-captioner/v1.0/d41d8cd9/
     swt-detection/v8.6/d41d8cd9/smolvlm2-captioner/v1.0/d41d8cd9/spacy-wrapper/v2.2/aba40173/
``` 

For readability purposes only the first 8 of the 32 characters in the hash value are displayed. You can also search for MMIF sources, directories created by a particular app, and directories create by apps with particular parameter settings. Here are some examples:

```
🐚 (aapb-public-fragments) search assets f5 
🐚 (aapb-public-fragments) search app spacy
🐚 (aapb-public-fragments) search params pretty=True threshold=3
```

For the `params` option, you can only search for atomic values.


### History and using scripts

There is a `history` command that shows all commands used in the shell since the ClamShack was created, and a `history reset` command that resets the history.

There is also a `source <script_file>` command that takes a file with the same syntax as the history file and then executes all commands in it. For example, assume you have a file named `example-script.txt` with the following content:

```
cd 0
cd 0
cd 0
params pretty True
show
```

If this file is in the directory from where you started the shack, then you can run the following and all commands in the script will be executed:

```
🐚 (aapb-public-fragments) script example-script.txt
```

This is meant to help set up jobs, which can be a tedious task especially when you have a bunch of jobs that are quite similar and just differ in what parameters are set or what the input is.

Empty lines and lines starting with a `#` are ignored.

> These scripts are not saved in the shack. In a future version there may be some utilities to manage scripts.


### Errors and logs

Under the hood, the ClamShell and the ClamShack keep some logs and store errors. When you get a warning that an unexpected error occured you can use "show error" to see the error or "show errors" for all errors that occurred during a session.

This kind of error is the kind of error that you may want to report. In your shack there are two files `.errors` and `.history` that would be very helpfull for debugging. 

--

[ [top](index.md) | [previous](s4-evaluation.md) ]