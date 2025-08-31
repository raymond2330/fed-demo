## Make a virtual environemnt
``` bash
py -m venv venv
```

## Install necessary librarries
``` bash
pip install flwr tensorflow
```

## Set IDs of your device
``` bash
set CLIENT_ID=1 # make it different each local machine
```

### Start the server on the main local machine that will act as a server, and the client for each local machine