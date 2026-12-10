# ClamShack - Running Workflows

[ [home](index.md)
| [introduction](s1-introduction.md)
| [assets](s2-assets.md)
| [**workflows**](s3-workflows.md)
| [evaluation](s4-evaluation.md)
| [other](s5-other.md)
]

--

The Shack can access CLAMS Apps that are running on ports, typically as Docker or Podman containers. Those apps can be registered by providing the host name and the port for the app and then be used to run jobs.

At the moment, a Shack only allows one-app workflows, for a multi-app workflow you should first run the first app as a workflow and later run the second app as a workflow on the output of the first app. In that case it is the responsibility of the user to make sure that the first workflow has finished succesfully. Adding multi-app workflows is on the whish list.

Running an app requires several things:

1. Make sure the required CLAMS App is running in containers.
2. Register the app.
3. Select one of the available apps to form a one-app workflow.
4. Set run-time parameters that will be handed to the app.
5. Select the input by navigating through the MMIF storage.
6. Create a unique name for the job and then start the job, which will run in the background as a separate process. This latter step will probably only work on Linux-like systems.

We will go through these steps in details one-by-one.


### Step 1: CLAMS Containers

As mentioned above, running containers are needed for the Shack. As an example we show how to run the spaCy container. First get the image:

```bash
docker pull ghcr.io/clamsproject/app-spacy-wrapper:v2.3
```

As usual the tricky part is to mount the container correctly so it can find the assets. We mount the `/data` directory on the container to the local directory where the assets live, using the asset list example from the [assets section](s2-assets.md) had `/Users/Shared/aapb/assets` as a top-level directory and we use this when defining the mount point:
:

```bash
docker run --rm -d -p 5001:5000 -v /Users/Shared/aapb/assets:/data --name spacy ghcr.io/clamsproject/app-spacy-wrapper:v2.3
```

Basically, the `/data` directory maps to the highest path that governs all assets. 

Now we can access the metadata of the app or run it from a terminal:

```
curl http://127.0.0.1:5001
cat <mmif_file> | curl -X POST 127.0.0.1:5001 -d@-
```

The output will be the sam eas the input MMIF file, but with one or more views added from the spaCy results.
 
 
### Step 2: Registration

From the Shack you can now register the app:

```
🐚 (test) register http://127.0.0.1:5001
Registered http://apps.clams.ai/spacy-wrapper/v2.1
```

Registration involves the ClamShack retrieving the applications identifier from the metadata of the app and storing the identifier and the URL in a dictionary. You can get this dictionary by typing `apps` or `shack.apps` in the ClamShell, in the latter case you get the following (and in the former case you can a pretty print, which you will see in the next section):

```python
{'http://apps.clams.ai/spacy-wrapper/v2.3': 'http://127.0.0.1:5001'}
```

Instead of using a full URL like `http://127.0.0.1:5001` you can also use `127.0.0.1:5001`.


### Step 3: CLAMS App selection

This is simple now that we only do a one-app pipeline, simply select the one registered application:

```
🐚 (test) apps
╭─────────────────────────────────────────────────────────────────────────────────╮
│ Registered CLAMS Apps                                                           │
╰─────────────────────────────────────────────────────────────────────────────────╯
 0: http://apps.clams.ai/spacy-wrapper/v2.3

🐚 (test) apps 0
Selected http://apps.clams.ai/spacy-wrapper/v2.3
```

The first commands list the registered apps and the second selects one using the index in the dictionary (you could also use the full app identifier).


### Step 4: Set parameters

In case the app defaults are not appropriate you can set parameters one by one with the `params <param>=<value>` command.

```
🐚 (test) params pretty=True
{'pretty': 'True'}

🐚 (test) params threshold=3
{'pretty': 'True', 'threshold': '3'}
```

The parameter name should not have an equal sign in it and parameters and values should not have whitespace in them. Use `params reset` to reset the parameters to an empty dictionary. Setting parameters by hand breaks down when you have too many parameters or when parameters are too verbose. For those cases you can create a JSON file with parameters, put it in the Shack and then load them. For example, suppose we have a file named params.json with the following content:

```json
{
	"pretty": true,
	"logging": "on",
	"threshold": 3,
	"choices": ["yes", "no", "maybe"]
}
```

You then load the file to set the parameters (note the @ symbol before the file name):

```
🐚 (test) params @params.json
{'pretty': True, 'logging': 'on', 'threshold': 3, 'choices': ['yes', 'no', 'maybe']}
```

Loading parameters from a file will start from a clean slate, that is, previously set parameters will be removed. However, after loading parameters from a file subsequently setting additonal parameters manually will not remove existing parameters and manually changing a parameter will only effect that parameter.


### Step 5: Input selection

Select the input by navigating through the Shack's MMIF storage, which is kept in the `mmif` directory. By default the cursor in the MMIF storage directory is at the top level, which means that the input is going to be the MMIF base source files that were created for the assets. To select the output of previous processing you update the path in the MMIF storage by using the following commands. 

| command | description                                                          |
| ------- | -------------------------------------------------------------------- |
| pwd     | List the current directory, can also be done with the `show` command |
| dirs    | Show all sub directories of the current directory                    |
| files   | Show all files in the current directory                              |
| cd      | Change the directory using the index or the name of the directory    |
| up INT? | Go up one level or the number of levels in the argument              |
| home    | Go to the home directory                                             |


### Step 6: Run the job

We now have registered and selected an app, set the parameters and selected the input. At this point we can run a job. For this, use the `run <jobname>` command, which spins off a separate process and immediately hands control back to the ClamShell. You can see the status of all jobs with `jobs` and the particulars of a job with `jobs <jobname>`. After a job is completed it is a good idea to run the `index` command which will update the search index of the MMIF storage.

> The index is created each time you start a shell, but isn't updated after a job finishes. There is currently no easy way to change the code so the re-indexing is done automatically, but in the future the index may be put in a database.

--

[ [top](index.md) | [previous](s2-assets.md) | [next](s4-evaluation.md) ]