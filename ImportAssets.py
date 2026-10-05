from customtkinter import CTkImage
from PIL import Image
import ImportFont

bg = '#FEFEFE'
font_family = "Kaisei HarunoUmi" if ImportFont.FONT_AVAILABLE else "Arial"
black_color = '#1D1B20'
#--- Importing  ---
search_icon_import = Image.open('assets/search_icon.png')
search_icon_image = CTkImage(search_icon_import, size=(30, 30))

delete_light_icon_import = Image.open('assets/delete_light.png')
delete_dark_icon_import = Image.open('assets/delete_dark.png')
delete_light_icon_image = CTkImage(delete_light_icon_import, size=(17,18))
delete_dark_icon_image = CTkImage(delete_dark_icon_import, size=(17,18))

edit_light_icon_import = Image.open('assets/edit_light.png') # Maybe I'll use it in the next version :)
edit_dark_icon_import = Image.open('assets/edit_dark.png')
edit_light_icon_image = CTkImage(edit_light_icon_import, size=(18,18)) # I'll use it in the next version :) *Maybe...*
edit_dark_icon_image = CTkImage(edit_dark_icon_import, size=(18,18))

