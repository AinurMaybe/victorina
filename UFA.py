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
class EkranResults(Screen):
    def __init__(self,name='EkranResults'):
        super().__init__(name=name)
        self.user=ObjectProperty()
        self.btn = Button(text='back',background_color=DEF)
        self.btn.on_press=self.next
        self.text1 = Label(text='Result')
        self.text2 = Label(text=f'User: ')
        self.text3 = Label(text=f'Statistics: 0/0')
        self.text4 = Label(text=f'Total time: 0s')
        main_line = BoxLayout(orientation='vertical')
        main_line.add_widget(self.text1)
        main_line.add_widget(self.text2)
        main_line.add_widget(self.text3)
        main_line.add_widget(self.text4)
        main_line.add_widget(self.btn)
        self.add_widget(main_line)
    def next(self):
        self.manager.get_screen('MenuEkran').user=self.user
        self.manager.transition.direction='up'
        self.manager.current='MenuEkran'
    def on_enter(self):
        self.text2.text='user: '+self.user.login
        self.text3.text=f'Statistics: {self.user.right}/{self.user.total}'
        self.text4.text=f'Total time: {self.user.time}s'