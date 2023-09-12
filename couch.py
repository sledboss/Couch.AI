#!/urs/bin/python
import os
import openai # openAI API to utilise whisper model for transcription
import validators # Validate if a supplied YouTube link is valid
from datetime import date # Inputting date into saved notes
from pytube import YouTube # Downloading YouTube videos for transcription (temp files)
from moviepy.editor import * # Used for extracting the audio (mp3) from local mp4 files to be transcribed

# Interview
# 1. Local file: /Users/elliotferguson/Desktop/y2mate.is - 1.21 might have just been leaked.-nMX7vkgwGuE-720p-1694051870.mp4
# 2. YouTube video: https://youtu.be/nMX7vkgwGuE?si=jCJYvmdK76YDHLJd

openai.api_key = os.getenv("OPENAI_API_KEY")  # supply your API but must be handled securely

print(r""" 
   __________.
  /_/-----/_/|   __
  ( ( ' ' ( (| /'--'\
  (_( ' ' (_(|/.    .\
  / /=====/ /|  '||'
 /_//____/_/ |   ||
(o|:.....|o) |   ||
|_|:_____|_|/'  _||_
 '        '    /____\
 
 ----------COUCH.AI---------
 """) # Terminal ASCII art

def _createNote(content, title, summary, tags, defaulttag): # Create note function for both video and manual note saving
	file = open(f'notes/{title}.md', 'w')
	file.write("#### Date made: "+str(date.today())+f"\n#### Hashtags: {str(defaulttag)} "+str(tags)+"\n### Content summary:\n"+str(summary)+"\n### Content/transcription:\n"+str(content))

def _videoConfirm(location): # Determines if input is a valid local file path or YouTube link
		if validators.url(str(location)) == True:
			print("Link confirmed.")
			return 1
		elif location.endswith('.mp3') == True: # Checks if input ends with .mp3 (local file)
			if os.path.exists(location) == False: # Checks if it is valid path
				print("Error in in file link or local path.")
				return 3
			else:
				print("Local file path found.")
				return 2
		elif location.endswith('.mp4') == True: # Checks if input ends with .mp4 (local file)
			if os.path.exists(location) == False: # Checks if it is valid path
				print("Error in in file link or local path.")
				return 3
			else:
				print("Local file path found.")
				return 2
		else: # If none of the statements are true (invalid input)
			print("Error in in link or local path.")
			return 3

def VideoTranscribe(): # Video transcription module
	while True:
		_location = input("\nInput a YouTube link or local file video path to transcribe: ")
		_d = _videoConfirm(_location) # Determines type of video (local or YouTube)
		if _d == 3: # Invalid
			continue
		if _d == 2: # Local video
			title = input("Input the title for the saved note containing the summary of the video: ")

			print("\nStarting video transcription...")

			# This block gets the local path and transforms it into .mp3, moving/downloading to Download_Temp
			l = VideoFileClip(str(_location))
			l.audio.write_audiofile('Download_Temp/temp.mp3')

			# Transcribing via Whisper-1 model
			with open('Download_Temp/temp.mp3', "rb") as audio_file:
				transcript = openai.Audio.transcribe(
					file = audio_file,
					model = "whisper-1",
					response_format="text",
					language="en"
				)

			os.remove('Download_Temp/temp.mp3') # Removes temp file

			# Generates the relevant prompts based on transcription
			contentSummary = openai.ChatCompletion.create(model="gpt-3.5-turbo",
			messages=[{"role": "user", "content": f"Summarise the video based off the script. Address the key points, clearly define them, and format it into an orderly format that can be easily read. Utilise markdown formatting, namely for lists (include a space after each point if utilising dot points in response to format for markdown): {transcript}"}])
			contentTags = openai.ChatCompletion.create(model="gpt-3.5-turbo",
			messages=[{"role": "user", "content": f"Give me an amount of generic hashtags to appropriately and sufficiently summarise the following youtube video based off the script, identifying and considering the themes of the content, as an example productivity, philosophy, fact, statement, etc. (Max 3 tags) And ensure to include the # symbol at the start of each. If none really are applicable, do not provide any: {transcript}"}])

			savedTitle = "VIDEO - "+title

			# Allows for user saved tags
			_defaulttags = input("Enter a default classification tag for your saved note, without the # at the start (press enter to continue without any): ")
			defaulttags = ''
			if _defaulttags != '': # If no tags are supplied
				dt = _defaulttags.strip(' ').strip('#') # Strips '#' and any spaces to avoid issues within a note-taking app that may be piped into
				defaulttags = f'#{dt}'

			_createNote(transcript, savedTitle, contentSummary.choices[0].message.content, contentTags.choices[0].message.content, defaulttags)
			print("Video transcribed and saved successfully!\n")
			print("\n"+"-"*50+"\n")

			return # Returns back to while True loop at the bottom, being the entry into the program

		if _d == 1: # YouTube

			# Locates video and downloads
			location = _location
			data = YouTube(location)
			audio = data.streams.first()
			audio.download(output_path='Download_Temp', filename=f'Temp.mp3')

			print("Downloading... Please wait.\n")

			# Transcribing via Whisper-1 model
			with open(f"Download_Temp/Temp.mp3", "rb") as audio_file:
				transcript = openai.Audio.transcribe(
					file = audio_file,
					model = "whisper-1",
					response_format="text",
					language="en"
				)

			os.remove(f"Download_Temp/Temp.mp3") # Removes temp file

			# Generates the relevant prompts based on transcription
			contentSummary = openai.ChatCompletion.create(model="gpt-3.5-turbo",
			messages=[{"role": "user", "content": f"Summarise the video based off the script. Address the key points, clearly define them, and format it into an orderly format that can be easily read: {transcript}"}])
			contentTags = openai.ChatCompletion.create(model="gpt-3.5-turbo",
			messages=[{"role": "user", "content": f"Give me an amount of generic hashtags to appropriately and sufficiently summarise the following youtube video based off the script, identifying and considering the themes of the content, as an example productivity, philosophy, fact, statement, etc. (Max 3 tags) And ensure to include the # symbol at the start of each: {transcript}"}])

			# Allows for user to choose title. If nothing is supplied, YouTube video title will be used
			title = input("Input the title for the saved note containing the summary of the video (press enter to use origianl title): ")
			if title == "":
				title = data.title
			savedTitle = "VIDEO - "+title

			# Allows for user saved tags
			_defaulttags = input("Enter a default classification tag for your saved note, without the # at the start (press enter to continue without any): ")
			defaulttags = ''
			if _defaulttags != '': # If no tags are supplied
				dt = _defaulttags.strip(' ').strip('#') # Strips '#' and any spaces to avoid issues within a note-taking app that may be piped into
				defaulttags = f'#{dt}'

			_createNote(transcript, savedTitle, contentSummary.choices[0].message.content, contentTags.choices[0].message.content, defaulttags)
			print("Video transcribed and saved successfully!\n")
			print("\n"+"-"*50+"\n")

			return # Returns back to while True loop at the bottom, being the entry into the program

def inputNote():
	content = input("Enter content to save to a note: ")
	_defaulttags = input("Enter a default classification tag for your saved note, without the # at the start (press enter to continue without any): ")
	defaulttags = _defaulttags.strip(' ').strip('#')

	contentTitle = openai.ChatCompletion.create(model="gpt-3.5-turbo",
	messages=[{"role": "user", "content": f"Give me a title for a file with the following content. Ensure it is not too long (consise title): {content}"}])
	contentSummary = openai.ChatCompletion.create(model="gpt-3.5-turbo",
	messages=[{"role": "user", "content": f"Summarise the following content: {content}"}])
	contentTags = openai.ChatCompletion.create(model="gpt-3.5-turbo",
	messages=[{"role": "user", "content": f"Give me an amount of generic hashtags to appropriately and sufficiently summarise the following content, identifying and considering the themes of the content, as an example productivity, philosophy, fact, statement, etc. (Max 3 tags) And ensure to include the # symbol at the start of each: {content}"}])
	_createNote(content, f"Text note - {contentTitle.choices[0].message.content}", contentSummary.choices[0].message.content, contentTags.choices[0].message.content, defaulttags)

	print('Note created successfully!\n')
	print("\n"+"-"*50+"\n")
	return

while True:
		de = input("Input 'Y' to transcribe a YouTube or local video, or input 'T' to input text to save: ")
		if de.lower() == 'y':
			VideoTranscribe()
			continue
		elif de.lower() == 't':
			inputNote()
			continue
		else:
			print("Input error.")
			continue
