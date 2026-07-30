# внешний вид приложения описывается в том (единственном) экземпляре класса App,
# у которого вызывается run().
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager
from Saint_Petersburg import *
from Kazan import *
from Ekaterinburg import *
from UFA import *




# Создадим класс-наследник App. В нём будет дописываться функционал приложения.
class MyApp(App):
   def build(self):
      self.sm=ScreenManager()
      self.sm.add_widget(EkranLogina())
      self.sm.add_widget(MenuEkran())
      self.sm.add_widget(EkranVoprosov())
      self.sm.add_widget(EkranResults())
      return self.sm
app = MyApp()
app.run()
