# Couch.AI
*A command-line prototype for transcribing and summarising videos, built before Couch.Tools.*

## Context
Built in class in 2023 as my own Python attempt at the idea, and it is what led me to pay someone to build Couch.Tools properly. It is a simple script rather than a web app, and covers the core transcription and summarisation loop.

## What it does
- Accepts a YouTube link or a local video file
- Downloads the video and extracts the audio
- Transcribes the audio using Whisper via the OpenAI API
- Summarises the transcript
- Saves a Markdown note with the date and hashtags to a notes folder

## Built with
Python, openai, pytube, moviepy, validators.

## Running it
1. Install the required packages: `pip install openai pytube moviepy validators`
2. Configure the required environment variables
3. Run the script: `python couch.py`

## Status
Archived prototype.
