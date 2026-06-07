SpeedGuard warns the user about speed cameras, tracks speed limits and which road the user is on.

<u><b>Installation</b></u>
- first install the required libraries:
</br><CODE>pip install -r requirements.txt</CODE></br>
- then run the application so the needed data will be downloaded
- (how to run can be seen further down)
- if needed the user should set the python interpreter

<u><b>Running the tests</b></u></br>
- To run the test first navigate into the directory, then activate the virtual environment, install the dependencies and finally run the test.
- <Code>source .venv/bin/activate
</br>pip install -r requirements.txt
</br>pytest -x</Code>

<u><b>Running the application</b></u>
- after the dependencies are installed the user can run the <CODE>Application.py</CODE> file and it will do everything.
- <b>Disclaimer:</b> first startup requires the download of the map itself, and then the parsing of the data. this process can take several minutes.
- the application does everything by itself, the user can turn off the application by pressing the power off button, indicated by the power button icon.