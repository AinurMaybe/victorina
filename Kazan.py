# внешний вид приложения описывается в том (единственном) экземпляре класса App,
# у которого вызывается run().
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.textinput import TextInput
from kivy.properties import ObjectProperty
from const import *






# Создадим класс-наследник App. В нём будет дописываться функционал приложения.
class MenuEkran(Screen):
    def __init__(self,name='MenuEkran'):
        super().__init__(name=name)
        self.user=ObjectProperty()
        self.btn = Button(text='back',background_color=DEF)
        self.btn.on_press=self.back
        self.btn2 = Button(text='Start test')
        self.btn2.on_press=self.next
        self.text1 = Label(text='Main')
        self.text2 = Label(text=f'User: ')
        self.text3 = Label(text=f'Statistics: 0/0,0s')
        line = BoxLayout(size_hint=(0.5,0.2),pos_hint={'center_x': 0.5, 'center_y': 0.5})
        line.add_widget(self.btn)
        line.add_widget(self.btn2)
        main_line = BoxLayout(orientation='vertical')
        main_line.add_widget(self.text1)
        main_line.add_widget(self.text2)
        main_line.add_widget(self.text3)
        main_line.add_widget(line)
        self.add_widget(main_line)
    def next(self):
        self.manager.get_screen('EkranVoprosov').user=self.user
        self.manager.transition.direction='right'
        self.manager.current='EkranVoprosov'    
    def back(self):
        self.manager.transition.direction='left'
        self.manager.current='EkranLogina'
    def on_enter(self):
        self.text2.text='user: '+self.user.login
        self.text3.text=f'Statistics: {self.user.best_result}/{self.user.total} | {self.user.best_time}s'
        