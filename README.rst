lemon
=====

A toga app to draw images onto toga.Canvas

.. _`Briefcase`: https://briefcase.readthedocs.io/
.. _`The BeeWare Project`: https://beeware.org/
.. _`becoming a financial member of BeeWare`: https://beeware.org/contributing/membership

Image Draw Funtion
==================
* The func is called render_image and it is async
    * self -- The main app of the toga application and must have a self.current_file for the image to render
    * canvas -- the canvas to draw the image on, if one is not provided make sure you have self.canvas 
    * x -- the x position you want the image
    * y -- the y Position you want the image
    * _w -- the width you want the image to take (if it is too big the app will freeze)
    * _h -- the height you want the image to take (if it is too big the app will freeze)
    * Example function call -- ``render_image(self, canvas=None, x=0, y=0, _w:int=220,_h=200)``

Get Draw List
=============
* The function is called get_draw_lst
    * self -- the main app of the toga application
    * data -- a numpy.asarray with the image data
    * Example function call -- ``get_draw_lst(self, data)``

Draw Chunks
=========
* the funtion is called draw_chunks
    * self -- the main app of the toga application
    * chunk -- A list of shapes to draw onto the screen
    * Example function call -- ``draw_chunks(self, chunk)``
    
Resize Image
============
* The function is called resize_img
    * self -- the main toga app
    * img -- It is the image you want to display
    * draw_lst -- It is the return of the get_draw_lst func (a list of pixels with colors to display)
    * _w -- the th width of the image
    * _h -- the height of the image
    * Example function call -- ``resize_img(self, img, draw_lst, _w, _h)``