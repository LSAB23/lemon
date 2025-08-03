"""
A toga app to draw images onto toga.Canvas
"""

import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW


class lemon(toga.App):
    def startup(self):
        main_box = toga.Box()

        self.current_file = None

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()

        self.choose_file = toga.Button(text='Choose file', on_press=self.on_click_choose_file, style=Pack(flex=1, margin=2))
        self.file_name = toga.Label(text='No current file', style=Pack(flex=1, margin=10))

        main_box.add(self.choose_file)
        main_box.add(self.file_name)

    async def on_click_choose_file(self, widget):
        image_extensions = ['jpg','jpeg','png', 'gif', 'bmp', 'tiff', 'webp', 'svg', 'heif', 'raw']

        html_file = await toga.OpenFileDialog(title='Choose An Html File', file_types=image_extensions)._show(self.main_window)
        if html_file:
            self.current_file = html_file
            self.file_name.text = f'{html_file.name},{html_file}'
            self.render_image()
        else:
            self.main_window.app.beep()
            self.file_name.text = 'NO FILE CHOSEN'
    def render_image(self):
        print(self.current_file)


def main():
    return lemon()
