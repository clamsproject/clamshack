
messages = { 'bye': 'Bye bye sailor'}


# Names of tasks defined in the aapb-evaluations repository.
# NamedEntityGrounding is commented out because it uses an older evaluation approach
# that does not involve a subclass of ClamsAAPBEvaluationTask for evaluation.
TASKS = {
    'AutomaticSpeechRecognition',
    'ForcedAlignment',
    #'NamedEntityGrounding',
    'NamedEntityRecognition',
    'TextRecognition',
    'TimeFrameLabeling',
    'TimePointLabeling'
}


COMMANDS = {

    # general commands

    'help': (
        'help'
        '\n help COMMAND',
        'Print list of available commands or print help for a command.'),

    'history': (
        'history\n history reset',
        'Print the command history or reset it.'),

    'quit': (
        'quit',
        'Exit the ClamShell.'),

    # navigation

    'cd': (
        "cd '~' | '..' | PATH | INDEX",
        'Change the current path in the MMIF storage, either by spelling out the'
        ' path or by giving an index from the dir command.'),

    'up': (
        'up'
        '\n up N',
        'Go up one directory in the MMIF storage or go up N levels.'),

    'home': (
        'home',
        'Go to the root directory in the MMIF storage.'),

    'goto': (
        'goto INT',
        'Go to a saved directory given the index.'),

    'tree': (
        'tree [-p] [-f] [-v]',
        'Print the MMIF file tree from the current path. Include MMIF files'
        ' if the -f option is added and print the parameters (if relevant) if'
        ' the -p option is added, include both with the -v option.'),

    'pwd': (
        'pwd',
        'Print the current path in the MMIF storage.'),

    'dirs': (
        'dirs [-d] [-s]',
        'Print the directories at the current path. With the -d option three levels'
        ' in the directory strructure are printed. With the -s option perviously'
        ' saved directories are printed.'),

    'files': (
        'files',
        'Print the files at the current path.'),

    # running jobs

    'apps': (
        'apps\n apps (APP_INDEX | APP_NAME)',
        'List available CLAMS apps or select an app by index or name.'),

    'register': (
        'register URL',
        'Register an application with the Shack, the URL should include the scheme.'),

    'run': (
        'run NAME',
        'Run a job under a unique name, assumes you selected an app.'),

    'jobs': (
        'jobs'
        '\n jobs NAME',
        'Print list of jobs or information from one job.'),

    'params': (
        'params'
        '\n params reset'
        '\n params @FILE'
        '\n params PARAM=VALUE',
        'Print all parameters, reset all parameters, load parameters from a JSON file'
        ' or add/change a parameter.'),

    'source': (
        'source FILE',
        'Run the commands in the script file given'),

    # evaluation related help

    'evaluate': (
        'evaluate [-r | --recursive]',
        'Run the evaluation using shack settings, including selected path, selected'
        ' task, selected project and selected batch. With the --recursive option'
        ' run the evaluation starting at the selected path and recursing down the'
        ' MMIF tree.'),

    'evaluate_r': (
        'evaluate_r',
        'Run the evaluation using shack settings, selected task, selected project'
        ' and selected batch, starting at the selected path and recursing down the'
        ' MMIF tree.'),

    'load': (
        'load'
        '\n load DIRECTORY',
        'Load the annotation or evaluation repository from disk. If no directory'
        ' is given it will try to find the repositories in some common locations.'),

    'labelmap': (
        'labelmap FILE',
        'Load the labelmap from the given file.'),

    'branch': (
        'branch "annotations"|"evaluations" BRANCH_NAME',
        'Check out the branch from the annotations or evaluations repository.'),

    'projects': (
        'projects'
        '\n projects INT|STR',
        'List all projects in the annotation repository or select a projects using'
        ' the project name or its index in the project dictionary.'),

    'batches': (
        'batches'
        '\n batches INT|STR',
        'List all batches in the annotation repository or select a batch using'
        ' the batch name or its index in the batch dictionary.'),

    'tasks': (
        'tasks'
        '\n tasks INT|STR',
        'List all tasks in the evaluation repository or select a task using'
        ' the task name or its index in the task dictionary.'),

    'etree': (
        'etree',
        'Show the evaluation tree under the current working directory.'),

    'elist': (
        'elist',
        'Show all evaluations starting at the current working directory.'),

    'ecart': (
        'ecart'
        '\n ecart reset'
        '\n ecart INT+',
        'Show all evaluations in the cart, reset the cart, or add evaluations'
        ' to the cart using indices corresponding to the indices in the elist'
        ' command.'),

    'eshow': (
        'eshow',
        'Show all evaluations starting in the current working directory. If the'
        ' ecart is not empty then show all evaluations in the cart.'),

    # viewing

    'show': (
        'show'
        '\n show (error | errors)'
        '\n show (task | project | batch) INT?',
        'Show current ClamShack settings if there are no arguments. Show the last'
        ' error or all errors with the error and errors arguments. And with the'
        ' task, project and batch argument show the selected task, project or'
        ' batch or the one indicated by the integer.'),

    'describe': (
        'describe INT',
        'describe MMIF file at the given index'),

    'view': (
        'view INT',
        'View a directory given the index.'),

    # other

    'index': (
        'index',
        'Recreate the MMIF Storage index'),

    'prune': (
        'prune',
        'Prune the current directory and everything underneath. This cannot be undone.'),

    'search': (
        'search assets TERM'
        '\n search mmif TERM'
        '\n search app TERM'
        '\n search params (param=value)+',
        'Search for assets or mmif files matching a string, search for'
        ' directories where the pipeline includes and app name, or search'
        ' for directories with files creating where the app was given certain'
        ' parameters.'),

}
