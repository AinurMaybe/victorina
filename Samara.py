from const import *
from random import *


class User():
    def __init__(self,login,questions=QS):
        self.login = login
        self.best_result = 0 
        self.best_time = 0 
        self.start_test(questions)
    def next_question(self):
        if len(self.questions) == 1:
            self.answered = -1
        else:
            self.questions.remove(self.now)
            self.now = choice(self.questions)
            self.answered + 1
            
    def start_test(self,questions=QS):
        self.questions = questions
        self.total = len(questions)
        self.now = choice(self.questions)
        self.answered = 1
        self.right = 0
        self.time = 0
        
    def check_best(self):
        if self.right > self.best_result:
            self.best_result = self.right
            
            
            
            
            
            
