# CI/CD Practical - Dockerize Flask API

This project provides a simple Flask API located in `app/api.py`, featuring CRUD operations for an in-memory items collection.

## Folder Structure

```
cicd-practical/
├── app/
│   └── api.py
├── Dockerfile
└── README.md
```

## Step 1: Write the Dockerfile

## Step 2: Build the Docker Image

## Step 3: Run the Container

## Step 4: Test the API

## Step 5: Write a Github actions file to create docker image and push it

## Notes
- Write Docker Compose to make it easy to build, bring up and bring down the containers
- Write test-cases which must run at the end of each docker image creation
- Use any open source docker registry to store the docker images (if required)
- Deploying on Kubernetes, Just echo the command that you have to run as we don't have a cluster with us for the same.
