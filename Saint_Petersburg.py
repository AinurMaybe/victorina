# внешний вид приложения описывается в том (единственном) экземпляре класса App,
# у которого вызывается run().
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.textinput import TextInput
from Samara import *





# Создадим класс-наследник App. В нём будет дописываться функционал приложения.
class EkranLogina(Screen):
    def __init__(self,name='EkranLogina'):
        super().__init__(name=name)
        self.btn = Button(text='Ета просто тiкст')
        self.btn.on_press=self.next
        self.text1 = Label(text='Велкам!')
        self.text2 = Label(text='Твой логiн')
        self.textinp = TextInput(hint_text='логiн')
        text_line = BoxLayout(size_hint=(0.8,0.2))
        text_line.add_widget(self.text1)
        text_line.add_widget(self.textinp)
        main_line = BoxLayout(orientation='vertical')
        main_line.add_widget(self.text2)
        main_line.add_widget(text_line)
        main_line.add_widget(self.btn)
        self.add_widget(main_line)
    def next(self):
        # self.btn.background_color=BLUE
        text=self.textinp.text.strip().lower()
        if text:
            user = User(text)
            self.manager.get_screen('MenuEkran').user=user
            self.manager.transition.direction='right'
            self.manager.current='MenuEkran'
        else:
            self.text2.text='Введи логин Дура'

    def on_enter(self):
        self.text2.text='Велкам!'
        self.textinp.text=''