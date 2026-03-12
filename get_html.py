import requests
from bs4 import BeautifulSoup

# To prettify the JSON output
import json
import re

# Form Link
request = requests.get("https://forms.gle/EsYoyrf5tfvh2X2EA/")
soup = BeautifulSoup(request.content, "html.parser")

# Extract the script tag
script_tags = soup.find_all("script")
form_data = None

# Declaring variables to store
question_dict = {}
ans_list = []
survey = []

# Scripts is in array format, i.e [[[[]][]]]
# We loop through the array
for script in script_tags:

    # The script tag containing the form data has a specific variable assignment
    # Check if the script tag is not empty and contains the expected variable name
    if script.string and "FB_PUBLIC_LOAD_DATA_" in script.string:

        # Use regex to extract the data
        # The pattern is an multi-dimensional array
        match = re.search(r'var FB_PUBLIC_LOAD_DATA_ = (\[.*?\]);', script.string, re.DOTALL)
        if match:
            json_str = match.group(1)
            form_data = json.loads(json_str)
            break

# IF the form data exists
if form_data:

    # We extract the questions array from the form data.
    questions_array = form_data[1][1]  
    
    # We extract info from the questions array
    for question_data in questions_array:
        question_id = question_data[0]
        question_text = question_data[1]
        question_type = question_data[3]
        
        # Check if the question has options
        if len(question_data) > 4 and question_data[4]:
            options_container = question_data[4][0][1] 

            # We loop through the options and store them in a list
            for option in options_container:
                ans_list.append(option[0])
            
            # We create a dictionary for the question and its options, and append it to the survey list
            ans_dict = {}
            ans_dict["Options"] = ans_list
            question_dict[question_text] = ans_dict
            survey.append(question_dict)
            ans_list = []

            question_dict = {} 
