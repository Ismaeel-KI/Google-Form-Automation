from get_html import survey
import random

def assign_weights_and_select(question_list, weights_map, multi_select_questions=None):
    
    responses = {}

    for item in question_list:
        question = list(item.keys())[0]
        options = item[question]["Options"]

        options = [opt for opt in options if opt.strip() != ""]
        n = len(options)

        if question in weights_map:
            weights = weights_map[question]
            if len(weights) != n:
                raise ValueError(f"Weight length mismatch for: {question}")

            total = sum(weights)
            if total <= 0:
                raise ValueError(f"Weights must be positive for: {question}")

            weights = [w / total for w in weights]
        else:
            weights = [1 / n] * n

        if multi_select_questions and question in multi_select_questions:
            selected = []
            for opt, p in zip(options, weights):
                if random.random() < p:
                    selected.append(opt)

            if not selected:
                selected.append(random.choice(options))

        else:
            selected = random.choices(options, weights=weights, k=1)[0]

        responses[question] = selected

    return responses

# Manually assigned weights for each options
weights_map = {

    "How often do you attend online meetings in a typical week?":
        [0.3, 0.5, 0.15, 0.05],  

    "How often do you leave a meeting without being fully clear about your assigned tasks?":
        [0.128, 0.436, 0.179, 0.051, 0.185],  

    "Have you ever missed a task or deadline because you forgot what was discussed in a meeting?":
        [0.7, 0.3],  

    "How do you usually capture meeting notes or action items?":
        [0.52, 0.25, 0.12, 0.1],  

    "How difficult is it to focus on meetings while simultaneously taking notes?":
        [0.103, 0.154, 0.436, 0.282, 0.026],  

    "Have you experienced misunderstandings about who is responsible for a task after a meeting?":
        [0.487, 0.205, 0.308],  

    "How much time do you spend after meetings clarifying tasks or decisions with teammates?":
        [0.077, 0.256, 0.538, 0.128],  

    "Do you feel that important points from meetings are sometimes forgotten or lost?":
        [0.513, 0.128, 0.387],  

    "How would you rate the overall effectiveness of your online meetings?":
        [0.05, 0.154, 0.436, 0.231, 0.128],  

    "Which challenge do you face most often after online meetings?":
        [0.385, 0.231, 0.359, 0.333, 0.308, 0.103]}

# Questions that allow multiple options to be selected
multi_select_questions = {
    "Which challenge do you face most often after online meetings?"
}