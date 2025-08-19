from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class MyCalculator(App):
    def build(self):
        self.signs = ['+', '-', '*', '/']
        self.prev_sign = False

        self.input_box = TextInput(readonly=True, halign='right', font_size=40)
        main_box = BoxLayout(orientation='vertical')
        main_box.add_widget(self.input_box)

        keys = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '=', '+']
        ]

        for line in keys:
            row = BoxLayout()
            for key in line:
                btn = Button(text=key)
                btn.bind(on_press=self.button_click)
                row.add_widget(btn)
            main_box.add_widget(row)

        eq_btn  = Button(text='=')
        eq_btn.bind(on_press=self.show_result)
        main_box.add_widget(eq_btn)

        return main_box
    
    def button_click(self, btn):
        txt = self.input_box.text
        value = btn.text

        if value == 'C':
            self.input_box.text = ''
        else:
            if txt and (self.prev_sign and value in self.signs):
                return
            elif txt == '' and value in self.signs:
                return
            else:
                self.input_box.text = txt + value
        self.prev_sign = value in self.signs

    def show_result(self, btn):
        txt = self.input_box.text
        if txt:
            try:
                self.input_box.text = str(eval(txt))
            except:
                self.input_box.text = 'Error'

MyCalculator().run()