from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.metrics import dp

GREEN = (0, 0.65, 0, 1)

class TagoApp(App):
    def build(self):
        Window.clearcolor = (0.04, 0.04, 0.04, 1)
        self.sm = ScreenManager()

        page = Screen(name="home")
        box = BoxLayout(orientation="vertical",
                        padding=dp(25), spacing=dp(18))

        box.add_widget(Label(
            text="[b]TAGO PREMIUM[/b]",
            markup=True, color=(0,1,0,1),
            font_size=dp(30)))

        for name in ["ESP TEST", "AIMBOT TEST", "SETTINGS"]:
            btn = Button(text=name,
                         background_normal="",
                         background_color=GREEN)
            box.add_widget(btn)

        page.add_widget(box)
        self.sm.add_widget(page)
        return self.sm

TagoApp().run()
