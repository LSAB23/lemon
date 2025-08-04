"""
A toga app to draw images onto toga.Canvas
"""

import toga
from toga.style import Pack
from toga.colors import rgb
from toga.style.pack import COLUMN, ROW
import asyncio
from PIL import Image
import numpy as np
from datetime import datetime
from toga.constants import WindowState




class lemon(toga.App):
    def startup(self):
        main_box = toga.Box(style=Pack(direction='column'))

        self.current_file = None
        

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()
        self.canvas = toga.Canvas(style=Pack(height=500, width=500), on_resize=self.on_resize)
        details = toga.Box()
        resize_canvas = toga.Canvas(on_resize=self.on_resize)


        main_box.add(details)
        main_box.add(self.canvas)
        main_box.add(resize_canvas)

        self.choose_file = toga.Button(text='Choose file', on_press=self.on_click_choose_file, style=Pack(margin=2))
        self.file_name = toga.Label(text='No current file', style=Pack(margin=10))

        details.add(self.choose_file)
        details.add(self.file_name)

    async def on_click_choose_file(self, widget):
        image_extensions = ['jpg','jpeg','png', 'gif', 'bmp', 'tiff', 'webp', 'svg', 'heif', 'raw']

        html_file = await toga.OpenFileDialog(title='Choose An Html File', file_types=image_extensions)._show(self.main_window)
        if html_file:
            self.current_file = html_file
            self.file_name.text = f'{html_file.name},{html_file}'
            self.canvas.context.clear()
            await self.render_image()
        else:
            self.file_name.text = 'NO FILE CHOSEN'
    def get_draw_lst(self, data):
            _y = 0
            _x = 0
            
            prev_color = None
            prev_colors = []
            draw_lst = []
            
            for _ in data:
                for n in range(len(_)):

                    r,g,b = _[n]
                    color = [int(r),int(g),int(b)]
                    if not prev_color:
                        prev_color = color
                        
                    if color == prev_color:
                        _x = 1 if 0 ==_x else _x
                        prev_colors.append(_x)
                    else:
                        if prev_colors:
                            draw_lst.append((prev_color, prev_colors[0], _y, len(prev_colors)))
                            prev_color = color
                            prev_colors = []
                            prev_colors.append(_x)
                        else:
                            draw_lst.append((color, _x+1, _y, 1))
                        


                    if _x == len(_):
                        
                        draw_lst.append((prev_color, prev_colors[0], _y, len(prev_colors)))
                        prev_color = color
                        prev_colors = []
                        prev_colors.append(_x)
                    _x+=1
                _x = 0
                prev_colors = []
                _y+=1
            return draw_lst

    def resize_img(self, img, draw_lst, _w, _h):
        if not len(draw_lst) <= 22000:
            _w-=10
            _h-=10
            img = img.resize((_w, _h))
            data = np.asarray(img)
            draw_lst = self.get_draw_lst(data)
            return self.resize_img(img, draw_lst, _w, _h)
        return draw_lst

    async def render_image(self, canvas=None, x=0, y=0, _w:int=220,_h=200):
        
        if not canvas:
            canvas = self.canvas
        
        with Image.open(self.current_file) as img:
            if img.mode != 'RGB':
                img = img.convert('RGB')

            img = img.resize((_w, _h))
            data = np.asarray(img)
            width, height = img.size
            prev_x = x
            prev_y = y
            old_canvas = canvas
            canvas = toga.Canvas()
            
            
            draw_lst = self.resize_img(img, self.get_draw_lst(data), _w, _h)

            print(len(draw_lst))
            for _ in draw_lst:
                color, x_x, y_y, w_w = _
                color = rgb(*color)
                with canvas.Fill(x_x, y_y, color) as d:
                    d.rect(x_x+prev_x, y_y+prev_y, w_w, 10.0)
            
            con = canvas.context
            prev_con = 0
            chunk_size = 4

            if len(con) <= 15000:
                chunk_size = 2

            new_l = []
            lst = canvas.context
            for i in range(chunk_size):
                h = prev_con+len(con)//chunk_size
                new_l.append(lst[prev_con:h])
                prev_con = h
            
            self.canvas = old_canvas
            
            for _ in new_l:
                await self.draw_chunks(_)
            
        await asyncio.sleep(0)

    async def draw_chunks(self, chunk):
        self.canvas.context.drawing_objects.extend(chunk)
        self.canvas.redraw()
        await asyncio.sleep(0)

    def on_resize(self, *args,**kwargs):
        if self.main_window.state == WindowState.MAXIMIZED:
            print(args, kwargs, 'resize', self.in_presentation_mode)
    


def main():
    return lemon('lemon', 'com.example', 'hello')
if __name__ == "__main__":
    main().main_loop()
