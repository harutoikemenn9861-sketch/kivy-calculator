from kivymd.app import MDApp
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, NumericProperty
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.animation import Animation
import re

# ウィンドウのサイズを設定
Window.size = (350, 600)

class CalculatorLayout(BoxLayout):
    display_text = StringProperty('0')

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # display_textプロパティが変更されるたびに、update_font_sizeメソッドを呼び出すように設定
        self.bind(display_text=self.update_font_size)

    def update_font_size(self, instance, new_text):
        """テキストの長さに応じてフォントサイズを動的に変更する"""
        display = self.ids.display
        max_font_size = dp(64)
        min_font_size = dp(28)
        # この文字数を超えたらフォントを小さくし始める
        threshold_length = 8

        text_len = len(new_text)
        if text_len <= threshold_length:
            new_size = max_font_size
        else:
            # 文字数が増えるほど、段階的にフォントを小さくする
            reduction = (text_len - threshold_length) * dp(3.5)
            new_size = max(min_font_size, max_font_size - reduction)
        
        display.font_size = new_size

    def animate_button(self, button):
        """ボタンのクリックアニメーション"""
        anim = Animation(scale_value=0.9, duration=0.05) + Animation(scale_value=1.0, duration=0.05)
        anim.start(button)

    def on_backspace(self, button):
        """Backspaceボタンの処理"""
        self.animate_button(button)
        current_text = self.display_text
        if current_text != '0' and current_text != 'Error' and len(current_text) > 0:
            new_text = current_text[:-1] # 最後の1文字を削除
            if not new_text: # もし空になったら'0'に戻す
                self.display_text = '0'
            else:
                self.display_text = new_text

    def on_button_press(self, button):
        self.animate_button(button)
        current_text = self.display_text
        button_text = button.text

        if current_text == 'Error' or (current_text == '0' and button_text not in ['.', '+', '-', '*', '/']):
            current_text = ''
        
        if button_text == 'C':
            self.display_text = '0'
        elif button_text == '+/-':
            if current_text and current_text != '0':
                parts = re.split(r'([+\-*/])', current_text)
                if parts[-1]:
                    try:
                        parts[-1] = str(float(parts[-1]) * -1)
                        self.display_text = "".join(parts)
                    except ValueError:
                        pass
        else:
            self.display_text += button_text

    def calculate(self, button):
        self.animate_button(button)
        try:
            expression = self.display_text.replace(' ', '')
            safe_chars = "0123456789.+-*/()"
            if all(char in safe_chars for char in expression):
                result = str(eval(expression))
                self.display_text = result
            else:
                self.display_text = 'Error'
        except:
            self.display_text = 'Error'


class MainApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Orange"
        return CalculatorLayout()

from kivy.lang import Builder

Builder.load_string('''
<CalcButton@MDFillRoundFlatButton>:
    font_size: dp(32)
    canvas.before:
        PushMatrix
        Scale:
            origin: self.center
            x: self.scale_value
            y: self.scale_value
    canvas.after:
        PopMatrix
    scale_value: 1.0


<CalculatorLayout>:
    orientation: 'vertical'
    padding: dp(15)
    spacing: dp(15)

    MDLabel:
        id: display
        text: root.display_text
        halign: 'right'
        # font_sizeはPythonコード側で動的に設定
        size_hint_y: None
        height: self.texture_size[1]
        padding_y: dp(20)
        adaptive_height: True

    GridLayout:
        cols: 4
        spacing: dp(10)
        
        CalcButton:
            text: 'C'
            on_press: root.on_button_press(self)
            md_bg_color: app.theme_cls.accent_color
        CalcButton:
            text: '+/-'
            on_press: root.on_button_press(self)
            md_bg_color: app.theme_cls.accent_color
        CalcButton:
            # Backspaceボタン (unicode文字を使用)
            text: "BS"
            on_press: root.on_backspace(self)
            md_bg_color: app.theme_cls.accent_color
        CalcButton:
            text: '/'
            on_press: root.on_button_press(self)
            md_bg_color: app.theme_cls.primary_color

        CalcButton:
            text: '7'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '8'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '9'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '*'
            on_press: root.on_button_press(self)
            md_bg_color: app.theme_cls.primary_color

        CalcButton:
            text: '4'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '5'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '6'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '-'
            on_press: root.on_button_press(self)
            md_bg_color: app.theme_cls.primary_color
        
        CalcButton:
            text: '1'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '2'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '3'
            on_press: root.on_button_press(self)
        CalcButton:
            text: '+'
            on_press: root.on_button_press(self)
            md_bg_color: app.theme_cls.primary_color
            
    BoxLayout:
        spacing: dp(10)
        size_hint_y: None
        height: dp(70)

        CalcButton:
            text: '0'
            size_hint_x: 2
            on_press: root.on_button_press(self)
        CalcButton:
            text: '.'
            size_hint_x: 1
            on_press: root.on_button_press(self)
        CalcButton:
            text: '='
            size_hint_x: 1
            on_press: root.calculate(self)
            md_bg_color: app.theme_cls.primary_color
''')

if __name__ == '__main__':
    MainApp().run()