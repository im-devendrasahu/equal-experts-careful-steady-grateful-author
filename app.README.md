# Assignment Overview

## Directory structure

/app
   ├── app/
   │    ├── __init__.py 
   │    └── main.py             # contains main code of flask server
   ├── tests/                   # test cases for main app
   ├── Dockerfile               # Dockerfile for main application
   ├── Dockerfile.test          # Dockerfile for executing test cases
   ├── README.md
   ├── app.README.md            # README for application
   ├── requirements-dev.txt     # packages require for testing
   ├── requirements.txt         # packages require for application
   └── Taskfile.yml             # similar to make file

## To test locally 
You must have docker installed as we want to be it contaiernized
Test Case: Just run task build-test for running unit test cases
Run:       task run
on running server, it will host api and you can use the api by browser or anny utility by 127.0.0.1:8080/gists/public    
