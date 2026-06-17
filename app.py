from flask import Flask, request, render_template
from mcq import Question

question_prompts = [
    "what color are Africans?\n(a) Red/Green\n(b) Black\n(c) Orange\n\n",
    "what color are Europeans?\n(a) White\n(b) Magenta\n(c) Yellow\n\n",
    "what color are Asians?\n(a) White\n(b) Red\n(c) Yellow\n\n"
]
questions = [
    Question(question_prompts[0], "b"),
    Question(question_prompts[1], "a"),
    Question(question_prompts[2], "c"),
]
def run_test(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print( "you got "   +  str(score) + "/" + str(len(questions)) +  " Correct")
run_test(questions)
return render_template('index.html', result = result)
