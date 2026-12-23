
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.metrics import dp

BG = "#080D12"
GREEN = "#21E879"
PANEL = "#14221D"
WHITE = "#FFFFFF"
GRAY = "#9AA9A1"


class TYZAN(App):

    def build(self):
        Window.clearcolor = get_color_from_hex(BG)

        root = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(12)
        )

        header = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(100)
        )

        header.add_widget(Label(
            text="[b]TYZAN[/b]",
            markup=True,
            font_size="32sp",
            color=get_color_from_hex(GREEN)
        ))

        header.add_widget(Label(
            text="FREE FIRE TRAINING ACADEMY",
            font_size="12sp",
            color=get_color_from_hex(GRAY)
        ))

        root.add_widget(header)

        root.add_widget(Label(
            text="WELCOME TO TYZAN",
            font_size="18sp",
            color=get_color_from_hex(WHITE),
            size_hint_y=None,
            height=dp(45)
        ))

        grid = GridLayout(
            cols=2,
            spacing=dp(10),
            size_hint_y=None,
            row_default_height=dp(100),
            row_force_default=True
        )

        grid.bind(minimum_height=grid.setter("height"))

        lessons = [
            "AIM TRAINING",
            "HEADSHOT LESSON",
            "ESP VISUAL LAB",
            "SENSITIVITY GUIDE",
            "FAKE HACK DEMO",
            "ABOUT TYZAN"
        ]

        for item in lessons:
            btn = Button(
                text=item,
                font_size="13sp",
                bold=True,
                background_normal="",
                background_color=get_color_from_hex(PANEL),
                color=get_color_from_hex(GREEN)
            )

            btn.bind(
                on_release=lambda instance, name=item:
                self.show_lesson(name)
            )

            grid.add_widget(btn)

        root.add_widget(grid)

        root.add_widget(Label(
            text="EDUCATIONAL SIMULATOR • VERSION 1.0",
            font_size="10sp",
            color=get_color_from_hex(GREEN),
            size_hint_y=None,
            height=dp(35)
        ))

        return root

    def show_lesson(self, name):

        content = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(15)
        )

        descriptions = {
            "AIM TRAINING":
                "Learn aiming and crosshair placement.",

            "HEADSHOT LESSON":
                "Learn accuracy and aim control concepts.",

            "ESP VISUAL LAB":
                "Explore a fictional visual overlay demo.",

            "SENSITIVITY GUIDE":
                "Learn sensitivity and control settings.",

            "FAKE HACK DEMO":
                "This is a visual-only simulation. "
                "No game files are accessed.",

            "ABOUT TYZAN":
                "TYZAN is an educational training project."
        }

        content.add_widget(Label(
            text=name,
            font_size="20sp",
            color=get_color_from_hex(GREEN)
        ))

        content.add_widget(Label(
            text=descriptions[name],
            font_size="15sp",
            color=get_color_from_hex(WHITE)
        ))

        close = Button(
            text="CLOSE",
            size_hint_y=None,
            height=dp(45),
            background_normal="",
            background_color=get_color_from_hex(PANEL)
        )

        popup = Popup(
            title="TYZAN ACADEMY",
            content=content,
            size_hint=(0.9, 0.55)
        )

        close.bind(on_release=popup.dismiss)
        content.add_widget(close)

        popup.open()


if __name__ == "__main__":
    TYZAN().run()

