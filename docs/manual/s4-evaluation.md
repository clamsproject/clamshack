# ClamShack - Evaluation

[ [home](index.md)
| [introduction](s1-introduction.md)
| [assets](s2-assets.md)
| [workflows](s3-workflows.md)
| [**evaluation**](s4-evaluation.md)
| [other](s5-other.md)
]

--

The [clams-evaluations](https://github.com/clamsproject/aapb-evaluations) repository can be used to evaluate CLAMS processing results using six kinds of evaluations: automatic speech recognition, forced alignment, named entity grounding, named entity recognition, text recognition, time frame labeling and time point labeling. The ClamShack embeds the evaluation code and streamlines the evaluation process.

> NOTE: at the moment, only time frame labeling and time point labeling are fully integrated into the Shack.

To run an evaluation, several things need to happen:

1. Load the annotation and evaluation repositories
2. Select processing results to evaluate.
3. Select a task.
4. Select an annotation project that fits the task.
5. Select an annotation batch.
6. Determine the label mappings.
7. Run the evaluation.


### Step 1: Repository setup

To run evaluations from the ClamShack you will need local copies of the CLAMS annotations and evaluations repositories. A simple git clone suffices:

```bash
git clone https://github.com/clamsproject/aapb-annotations
git clone https://github.com/clamsproject/aapb-evaluations
```

You can install these anywhere you want. And once you have the local repositories you can tell the Shack to load them (here we are assuming that you installed the clones in a sister directory of the directory from where you started the test Shack):

```
(🐚 test) load ../aapb-annotations
 ... loading the repository in "../aapb/aapb-annotations".
 ... loading the annotation projects.
 ... loading the annotation batches.
(🐚 test) load ../aapb-annotations
 ... loading the repository in "../aapb/aapb-evaluations".
 ... loading the evaluation tasks.
```

Loading the evaluation repository may take a while when you do it the very first time after having installed the clamshack package, but it should not be more than a minue or so and after the first time it should not be longer than a few seconds.

In some cases the annotations or evaluations you need may be in a branch different from the main branch, you would have to tell the Shack that, for example:

```bash
(🐚 test) branch annotations 130-lid
```

One thing to note here is that it is currently the responsibiliy of the user to do the occasional git-pull from the local repositories. This is not satisfactory and at some point the shack code will be altered to do a pull when a repository is loaded.


### Step 2: Evaluation input selection

This is very similar to step 5 in running a workflow where you navigated through the Shack's MMIF storage to select input for CLAMS processing (see the [workflows section](s3-workflows.md)). Use the `search`, `tree`, `dirs` and `cd` commands to find the the data you want to evaluate and navigate to them.

Note that when selecting input you need to have some confidence that there are gold standard files for the files in your shack.


### Step 3: Task selection

For an evaluation to run we need to select a task, a project and a batch. You can get listings for all task, projects and bat[](ches by typing `tasks`, `projects` and `batches` respectively. As of December 2026 you will see 6 tasks, 10 projects and 26 batches. Here is the list of tasks:

```
(🐚 test) tasks
╭────────────────────────────────────────────────────╮
│ Annotation tasks                                   │
╰────────────────────────────────────────────────────╯
  0: AutomaticSpeechRecognition
  1: ForcedAlignment
  2: NamedEntityRecognition
  3: TextRecognition
  4: TimeFrameLabeling
  5: TimePointLabeling
```

We can select the timeframe labeling task by entering the number.

```
(🐚 test) tasks 4
 Selected task "TimeFrameLabeling"
```

At any time you can type `show` to see what the current state of the Shack is, where the state includes selected storage path, loaded repositories and selected task, project and batch.


### Step 4: Annotation project selection

With the task selected we can list all annotation projects elevant for that task:

```
(🐚 test) projects
┏━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━┳━━━━━━━━━┓
┃ id ┃ project         ┃ format ┃ fields ┃ golds ┃ batches ┃
┡━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━╇━━━━━━━━━┩
│  0 │ january-slates  │ csv    │      7 │   887 │       1 │
│  1 │ newshour-chyron │ csv    │      4 │    24 │       1 │
│  8 │ spoken-lid      │ csv    │      3 │    55 │       1 │
└────┴─────────────────┴────────┴────────┴───────┴─────────┘
```

Recall that there is a total of 10 projects of which only 3 are shown here. That is because the Shack knows that these are the only projects that are relevant to the task. 

To see this illustrated try typing `show task` and note that *start*, *end* and *scene-label* are listed as fields under the gold specifications. And when you type `show project 0` or `show project 8` you will notice that those 3 fields are all included in the project data.

Let's go ahead and select the spoken-lid project:

```
(🐚 test) projects 8
 Selected project "spoken-lid"
``` 


### Step 5: Annotation batch selection

Now we are ready to inspect the batches and we will see that there is only one batch under this project (again, this is as of early December 2026):

```
(🐚 test) batches
╭──────────────────────────────────────────────────────╮
│ Annotation batches                                   │
╰──────────────────────────────────────────────────────╯
 List of annotation batches for this project, with number
 of annotated files per batch.
┌────┬───────────────┬────┬───┐
│ 26 │ mellon-slid-a │ 55 │ 5 │
└────┴───────────────┴────┴───┘
```

So we go ahead and select the single batch:

```
(🐚 test) batches 26
 Selected batch "mellon-slid-a.txt"
```


### Step 6: Label Mappings

Labels generated by CLAMS apps may not be the same labels as theones in the gold data. For example, the gold data in the spoken-lid project contain labels like *English* and *Spanish*, while the app predictions use *en* and *es*. Running an evaluation on these mismatched labels gives poor results. Enter the label mappings where we define mappings from labels in the predictions to labels in the gold data. The Shack includes the `labelmap` command that let's you load a JSON file with label mappings:

```
(🐚 lid-experiments-5) labelmap @data/example-labelmap.json
{'en': 'English', 'es': 'Spanish', 'English': 'English', 'Spanish': 'Spanish'}
```

This assumes a file `data/example-labelmap.json` (located relative to where the shack command was issued) with the following content:

```json
{
	"en": "English",
	"es": "Spanish",
	"English": "English",
	"Spanish": "Spanish"
}
```

And and this point we are completely set up to run an evaluation, which can be confirmed with the `show` command (only printing the settings that are relevant for evaluation):

```
(🐚 lid-experiments) show
╭──────────────────────────────────────────────────────╮
│ Shack settings and information                       │
╰──────────────────────────────────────────────────────╯
 labelmap          - {'en': 'English', 'es': 'Spanish', 'English': 'English', 'Spanish': 'Spanish'}
 annotations       - <AnnotationRepository "../aapb/aapb-annotations" branch="main" projects=11>
 evaluations       - <EvaluationRepository "../aapb/aapb-evaluations" branch="main" tasks=6>
 selected task     - <Task "TimeFrameLabeling">
 selected project  - <Project "spoken-lid" golds=55 datadrops=1>
 selected batch    - <BatchFile "mellon-slid-a.txt" files=55>
```


### Step 7: Evaluation

To evaluate on a storage directory with MMIF data (the one listed under "path" above), simply use the `evaluate` command:

```
(🐚 lid-experiments) evaluate
╭──────────────────────────────────────────────────────╮
│ Evaluation report                                    │
╰──────────────────────────────────────────────────────╯
 predictions  -  "firered-spoken-lid/v0.2/09e586db8199b0ffe13ed82db17db383"
 task         -  "TimeFrameLabeling"
 project      -  "spoken-lid"
 batch        -  "mellon-slid-a.txt"
┏━━━━━━━━━┳━━━━━━┳━━━━━━┳━━━━━━┓
┃ label   ┃    P ┃    R ┃   F1 ┃
┡━━━━━━━━━╇━━━━━━╇━━━━━━╇━━━━━━┩
│ MAC_AVG │ 0.87 │ 0.75 │ 0.77 │
│ -       │ 0.77 │ 0.99 │ 0.87 │
│ English │ 0.98 │ 0.51 │ 0.67 │
└─────────┴──────┴──────┴──────┘
```

It will save various reports to the Shack and write the evaluation results to the terminal. If you run the evaluation again you get a warning that you already ran the evaluation followed by the results. You can revisit these results by using the `eshow` and `eshow -v` commands.

#### Recursive evaluation

You can use the `evaluate -r` command to recursively evaluate all directories with MMIF files under the current path in the MMIF storage. So if we are at the path used we can go up one level and then run all evaluations:

```
(🐚 lid-experiments) up
firered-spoken-lid/v0.2
(🐚 lid-experiments) evaluate -r
Already evaluated "firered-spoken-lid/v0.2/09e586db8199b0ffe13ed82db17db383".
Evaluating "firered-spoken-lid/v0.2/8301b19f2fba34cc2df59c814ba4660d".
Evaluating "firered-spoken-lid/v0.2/82748019280710d2f6a65e80759caa40".
Evaluating "firered-spoken-lid/v0.2/9719054d94d9d69743758fc74d4cfd44".
```

Note that results are not printed. Use `eshow` to show all results. When there are too many results you can select the evaluations you are interested in with `elist` and `ecart` and the run `eshow` again:

```

(🐚 lid-experiments) elist
╭──────────────────────────────────────────────────────╮
│ List of evaluations at the current path              │
╰──────────────────────────────────────────────────────╯
  0: "firered-spoken-lid/v0.2/09e586db8199b0ffe13ed82db17db383/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt"
  1: "firered-spoken-lid/v0.2/8301b19f2fba34cc2df59c814ba4660d/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt"
  2: "firered-spoken-lid/v0.2/82748019280710d2f6a65e80759caa40/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt"
  3: "firered-spoken-lid/v0.2/9719054d94d9d69743758fc74d4cfd44/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt"

(🐚 lid-experiments) ecart 0 1
╭──────────────────────────────────────────────────────╮
│ List of evaluations in the cart                      │
╰──────────────────────────────────────────────────────╯
 "evaluation/results/firered-spoken-lid/v0.2/09e586db8199b0ffe13ed82db17db383/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt"
 "evaluation/results/firered-spoken-lid/v0.2/8301b19f2fba34cc2df59c814ba4660d/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt"

(🐚 lid-experiments) eshow
╭──────────────────────────────────────────────────────╮
│ Evaluation results                                   │
╰──────────────────────────────────────────────────────╯ 
┏━━━━━━┳━━━━━━┳━━━━━━┳━━━━━━┓
┃ path ┃    P ┃    R ┃   F1 ┃
┡━━━━━━╇━━━━━━╇━━━━━━╇━━━━━━┩
│ 0    │ 0.87 │ 0.75 │ 0.77 │
│ 1    │ 0.86 │ 0.74 │ 0.76 │
└──────┴──────┴──────┴──────┘
 0: firered-spoken-lid/v0.2/09e586db8199b0ffe13ed82db17db383/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt
 1: firered-spoken-lid/v0.2/8301b19f2fba34cc2df59c814ba4660d/TimeFrameLabeling/spoken-lid/mellon-slid-a.txt
```



--

[ [top](index.md) | [previous](s3-workflows.md) | [next](s5-other.md) ]