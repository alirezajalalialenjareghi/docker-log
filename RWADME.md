# Docker Log Processing Project

## Description

This project contains two Docker containers:

- Producer: Generates log messages periodically.
- Consumer: Reads new log entries and stores WARNING/ERROR logs separately.

## Technologies

- Python 3
- Docker
- Docker Compose

## Project Structure

```text
producer/
consumer/
shared/
docker-compose.yml
```

## Run

```bash
docker compose up --build
```

## Stop

```bash
docker compose down
```

## Features

- Shared Docker Volume
- Environment Variables
- Producer/Consumer Architecture
- Log Monitoring
