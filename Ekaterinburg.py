# внешний вид приложения описывается в том (единственном) экземпляре класса App,
# у которого вызывается run().
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.textinput import TextInput
from kivy.properties import ObjectProperty
from kivy.animation import Animation
from const import *
from random import *
from Omsk import Timer






# Создадим класс-наследник App. В нём будет дописываться функционал приложения.
class EkranVoprosov(Screen):
    def __init__(self,name='EkranVoprosov'):
        super().__init__(name=name)
        self.user=ObjectProperty()
        self.answer = None
        self.btn = Button(text='1')
        # self.btn.on_press=self.tap
        self.btn2 = Button(text='2',)
        # self.btn2.on_press=self.back
        self.btn3 = Button(text='3')
        self.btn4 = Button(text='4')
        self.btns = [self.btn,self.btn2,self.btn3,self.btn4]
        for btn in self.btns:
            btn.bind(on_press=self.select)
        self.btn5 = Button(text='Next')
        self.btn5.on_press=self.next
        self.timer = Timer(text='0s')
        self.timer.bind(done=self.next)
        self.progress = Label(text=f'0/3')
        self.quest = Label(text=f'Question')
        line = BoxLayout()
        line.add_widget(self.timer)
        line.add_widget(self.progress)
        line1 = BoxLayout(orientation='vertical')
        line1.add_widget(self.btn)
        line1.add_widget(self.btn2)
        line2 = BoxLayout(orientation='vertical')
        line2.add_widget(self.btn3)
        line2.add_widget(self.btn4)
        btns_line = BoxLayout()
        btns_line.add_widget(line1)
        btns_line.add_widget(line2)
        main_line = BoxLayout(orientation='vertical')
        main_line.add_widget(line)
        main_line.add_widget(self.quest)
        main_line.add_widget(btns_line)
        main_line.add_widget(self.btn5)
        self.add_widget(main_line)
    def next(self):
        if self.answer:
            self.check_answer()
            self.answer = None
            self.user.next_question()
            for btn in self.btns:
                btn.background_color=WHITE
            if self.user.answered == -1:
                self.user.check_best()
                self.manager.get_screen('EkranResults').user=self.user
                self.manager.transition.direction='right'
                self.manager.current='EkranResults'
            else:
                self.set_question()
    def on_enter(self):
        self.progress.text=f'{self.user.answered}/{self.user.total}'
        self.set_question()
        self.timer.restart()
        
    
    def set_question(self):
        q = self.user.now
        shuffle(self.btns)
        self.btns[0].text=q[RIGHT]
        self.btns[1].text=q[WRONG][0]
        self.btns[2].text=q[WRONG][1]
        self.btns[3].text=q[WRONG][2]
        self.quest.text=q[TEXT]
        
    def select(self,btn_checked):
        anime = Animation(font_size=20, background_color=BLUE,duration=0.2)
        anime_back = Animation(font_size=16, background_color=WHITE,duration=0.05)
        for btn in self.btns:
            anime_back.start(btn)
            # btn.background_color=WHITE
            # btn.font_size=16
        anime.start(btn_checked)
        # btn_checked.background_color=BLUE
        self.answer = btn_checked.text
    
    def check_answer(self):
        if self.answer == self.btns[0].text:
            self.user.right += 1
            
    
        