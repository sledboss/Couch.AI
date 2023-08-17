import os
import openai
from datetime import date
openai.api_key = os.getenv("OPENAI_API_KEY")  # supply your API key however you choose
content = input("Input some content to be saved to a note: ")

def createNote(title, summary, tags):
	file = open(f'notes/{title}.md', 'w')
	file.write("#### Date made: "+str(date.today())+"\n#### Hashtags: "+tags+"\n### Content summary:\n"+summary+"\n### Content:\n"+content)


contentTitle = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=[{"role": "user", "content": f"Give me a title for a file with the following content. Ensure it is not too long (consise title): {content}"}])
contentSummary = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=[{"role": "user", "content": f"Summarise the following content: {content}"}])
contentTags = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=[{"role": "user", "content": f"Give me an amount of generic hashtags to appropriately and sufficiently summarise the following content, identifying and considering the themes of the content, as an example productivity, philosophy, fact, statement, etc. (Max 3 tags) And ensure to include the # symbol at the start of each: {content}"}])

createNote(contentTitle.choices[0].message.content, contentSummary.choices[0].message.content, contentTags.choices[0].message.content)

print("The title for the inputted content is: ",contentTitle.choices[0].message.content)
print("The summary for the inputted content is: ",contentSummary.choices[0].message.content)
print("Hashtags are: ",contentTags.choices[0].message.content)

# to-do
# 1. Input sanitisng
# 2. Format date to better format
# 3. Allow for default tags to be included on all notes
# 4. Input obsidian note links?