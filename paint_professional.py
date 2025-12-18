import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox, font, ttk, Menu, simpledialog
from PIL import Image, ImageDraw, ImageTk, ImageGrab, ImageOps, ImageFilter, ImageEnhance
import json
import os
import math
import webbrowser
import threading
import time
from datetime import datetime
import sys
import traceback
import pickle
from collections import deque

class LanguageManager:
    """مدیریت زبان‌های برنامه"""
    def __init__(self):
        self.current_language = "en"
        self.languages = {
            "en": {
                # Application
                "app_title": "Paint Windows 11 - Professional Edition",
                "version": "Version 3.0",
                "copyright": f"© 2024 - Developed by @hessamedien",
                "developer": "Hessam Edien",
                "instagram": "Instagram: @hessamedien",
                
                # Menus
                "file": "File",
                "new": "New",
                "open": "Open...",
                "save": "Save",
                "save_as": "Save As...",
                "export": "Export...",
                "print": "Print",
                "print_preview": "Print Preview",
                "page_setup": "Page Setup",
                "exit": "Exit",
                "edit": "Edit",
                "undo": "Undo",
                "redo": "Redo",
                "cut": "Cut",
                "copy": "Copy",
                "paste": "Paste",
                "paste_from": "Paste From...",
                "select_all": "Select All",
                "deselect": "Deselect",
                "clear_selection": "Clear Selection",
                "delete": "Delete",
                "view": "View",
                "zoom": "Zoom",
                "zoom_in": "Zoom In",
                "zoom_out": "Zoom Out",
                "zoom_100": "Zoom 100%",
                "zoom_fit": "Zoom to Fit",
                "show_hide": "Show/Hide",
                "rulers": "Rulers",
                "gridlines": "Gridlines",
                "status_bar": "Status Bar",
                "full_screen": "Full Screen",
                "dark_mode": "Dark Mode",
                "tools": "Tools",
                "selection_tools": "Selection Tools",
                "brush_tools": "Brush Tools",
                "shape_tools": "Shape Tools",
                "text_tool": "Text",
                "fill_tool": "Fill",
                "color_picker": "Color Picker",
                "magnifier": "Magnifier",
                "image": "Image",
                "adjust": "Adjust",
                "rotate": "Rotate",
                "resize": "Resize",
                "crop": "Crop",
                "filters": "Filters",
                "effects": "Effects",
                "layers": "Layers",
                "settings": "Settings",
                "preferences": "Preferences",
                "language": "Language",
                "theme": "Theme",
                "help": "Help",
                "help_contents": "Help Contents",
                "tutorial": "Tutorial",
                "check_updates": "Check for Updates",
                "about": "About",
                
                # Tools
                "pencil": "Pencil",
                "brush": "Brush",
                "airbrush": "Airbrush",
                "eraser": "Eraser",
                "color_eraser": "Color Eraser",
                "text": "Text",
                "fill": "Fill",
                "picker": "Color Picker",
                "magnifier": "Magnifier",
                "rectangle_select": "Rectangular Selection",
                "freeform_select": "Free-form Selection",
                "line": "Line",
                "rectangle": "Rectangle",
                "rounded_rectangle": "Rounded Rectangle",
                "ellipse": "Ellipse",
                "polygon": "Polygon",
                "triangle": "Triangle",
                "star": "Star",
                "arrow": "Arrow",
                "curve": "Curve",
                "callout": "Callout",
                "spray": "Spray Can",
                
                # Status Bar
                "coordinates": "Coordinates",
                "size": "Size",
                "zoom_level": "Zoom",
                "image_size": "Image Size",
                "selected_area": "Selected Area",
                "color": "Color",
                "opacity": "Opacity",
                "tool": "Tool",
                
                # Dialogs
                "new_image": "New Image",
                "width": "Width",
                "height": "Height",
                "pixels": "pixels",
                "transparent": "Transparent",
                "color_mode": "Color Mode",
                "rgb": "RGB Color",
                "grayscale": "Grayscale",
                "black_white": "Black & White",
                "resize_image": "Resize Image",
                "percentage": "Percentage",
                "pixel": "Pixel",
                "maintain_aspect": "Maintain aspect ratio",
                "rotate_image": "Rotate Image",
                "degrees": "degrees",
                "flip_horizontal": "Flip Horizontal",
                "flip_vertical": "Flip Vertical",
                "skew": "Skew",
                "crop_to_selection": "Crop to Selection",
                "adjust_colors": "Adjust Colors",
                "brightness": "Brightness",
                "contrast": "Contrast",
                "saturation": "Saturation",
                "hue": "Hue",
                "gamma": "Gamma",
                "invert": "Invert Colors",
                "color_balance": "Color Balance",
                "levels": "Levels",
                "auto_adjust": "Auto Adjust",
                "filters": "Filters",
                "blur": "Blur",
                "gaussian_blur": "Gaussian Blur",
                "motion_blur": "Motion Blur",
                "sharpen": "Sharpen",
                "emboss": "Emboss",
                "edge_enhance": "Edge Enhance",
                "find_edges": "Find Edges",
                "smooth": "Smooth",
                "noise": "Noise",
                "oil_paint": "Oil Paint",
                "watercolor": "Watercolor",
                "posterize": "Posterize",
                "sepia": "Sepia",
                "solarize": "Solarize",
                "effects": "Effects",
                "shadow": "Shadow",
                "glow": "Glow",
                "bevel": "Bevel",
                "texture": "Texture",
                "transparency": "Transparency",
                "gradient": "Gradient",
                "pattern": "Pattern",
                
                # Messages
                "confirm_exit": "Save changes before exiting?",
                "confirm_new": "Save current image?",
                "file_saved": "File saved successfully.",
                "error_saving": "Error saving file.",
                "error_opening": "Error opening file.",
                "print_error": "Print error.",
                "unsaved_changes": "You have unsaved changes. Save now?",
                "memory_error": "Not enough memory to complete operation.",
                "invalid_file": "Invalid file format.",
                "operation_cancelled": "Operation cancelled.",
                
                # Settings
                "general": "General",
                "interface": "Interface",
                "performance": "Performance",
                "canvas": "Canvas",
                "units": "Units",
                "pixels_short": "px",
                "inches": "inches",
                "centimeters": "cm",
                "millimeters": "mm",
                "default_size": "Default Size",
                "background": "Background",
                "white": "White",
                "transparent_bg": "Transparent",
                "custom_color": "Custom Color",
                "grid_settings": "Grid Settings",
                "grid_size": "Grid Size",
                "grid_color": "Grid Color",
                "snap_to_grid": "Snap to Grid",
                "brush_settings": "Brush Settings",
                "brush_presets": "Brush Presets",
                "brush_opacity": "Brush Opacity",
                "brush_flow": "Brush Flow",
                "brush_spacing": "Brush Spacing",
                "text_settings": "Text Settings",
                "font": "Font",
                "font_size": "Font Size",
                "bold": "Bold",
                "italic": "Italic",
                "underline": "Underline",
                "strikethrough": "Strikethrough",
                "text_align": "Text Alignment",
                "left": "Left",
                "center": "Center",
                "right": "Right",
                "justify": "Justify",
                "undo_history": "Undo History",
                "undo_levels": "Undo Levels",
                "memory_usage": "Memory Usage",
                "cache_size": "Cache Size",
                "clear_cache": "Clear Cache",
                "reset_settings": "Reset Settings",
                
                # About
                "about_text": """Paint Windows 11 - Professional Edition

A complete professional recreation of Windows 11 Paint
application using Python, Tkinter and PIL.

Developer: Hessam Edien (@hessamedien)
Instagram: https://instagram.com/hessamedien
GitHub: https://github.com/hessamedien

Features:
• All drawing tools from original Paint
• Advanced selection tools
• Multiple layers support
• Professional color management
• Advanced filters and effects
• Custom brush engine
• Text with formatting options
• Grid and rulers
• Zoom up to 1600%
• Dark/Light theme
• Multi-language support
• Advanced undo/redo system
• Image adjustments and corrections
• Export to multiple formats
• Print with preview
• Auto-save and recovery

System Requirements:
• Python 3.8+
• PIL (Pillow) library
• 4GB RAM recommended
• 100MB free disk space

Version: 3.0 Professional
© 2024 All rights reserved.""",
                
                "help_text": """Paint Windows 11 - Professional Edition Help

Getting Started:
1. Create a new image or open existing one
2. Select a tool from the toolbar
3. Choose colors from the color palette
4. Draw on the canvas
5. Save your work

Tools Overview:

Selection Tools:
• Rectangular Selection: Select rectangular areas
• Free-form Selection: Select free-form areas
• Magic Wand: Select similar colored areas

Brush Tools:
• Pencil: Draw with hard edges
• Brush: Draw with soft edges
• Airbrush: Spray paint effect
• Eraser: Erase parts of image
• Color Eraser: Erase specific color

Shape Tools:
• Line: Draw straight lines
• Rectangle: Draw rectangles
• Rounded Rectangle: Draw rectangles with rounded corners
• Ellipse: Draw circles and ellipses
• Polygon: Draw multi-sided shapes
• Star: Draw star shapes
• Arrow: Draw arrows
• Curve: Draw curved lines

Other Tools:
• Text: Add text with formatting
• Fill: Fill areas with color
• Color Picker: Pick colors from image
• Magnifier: Zoom in for detailed work

Advanced Features:

Layers:
• Create multiple layers for complex artwork
• Adjust layer opacity and blending modes
• Reorder layers by dragging

Filters and Effects:
• Apply artistic filters
• Adjust colors and brightness
• Add shadows and glows

Color Management:
• RGB and HSL color models
• Color swatches and palettes
• Color history

Shortcuts:
Ctrl+N: New image
Ctrl+O: Open image
Ctrl+S: Save
Ctrl+Shift+S: Save As
Ctrl+P: Print
Ctrl+Z: Undo
Ctrl+Y: Redo
Ctrl+X: Cut
Ctrl+C: Copy
Ctrl+V: Paste
Ctrl+A: Select All
Ctrl+D: Deselect
Ctrl+E: Resize
Ctrl+R: Rotate
Ctrl+G: Toggle Grid
Ctrl+L: Toggle Rulers
F1: Help
F11: Full Screen
+ / -: Zoom In/Out
Space: Pan tool
[ / ]: Decrease/Increase brush size

Tips:
• Right-click for color picker
• Hold Shift for straight lines
• Hold Alt for color sampling
• Use mouse wheel to zoom
• Double-click tools for options""",
            },
            "fa": {
                # Application
                "app_title": "نرم‌افزار نقاشی ویندوز ۱۱ - نسخه حرفه‌ای",
                "version": "نسخه ۳.۰",
                "copyright": f"© ۱۴۰۳ - توسعه‌دهنده: @hessamedien",
                "developer": "حسام الدین",
                "instagram": "اینستاگرام: @hessamedien",
                
                # Menus
                "file": "فایل",
                "new": "جدید",
                "open": "باز کردن...",
                "save": "ذخیره",
                "save_as": "ذخیره با نام...",
                "export": "صدور...",
                "print": "چاپ",
                "print_preview": "پیش‌نمایش چاپ",
                "page_setup": "تنظیم صفحه",
                "exit": "خروج",
                "edit": "ویرایش",
                "undo": "بازگردانی",
                "redo": "انجام مجدد",
                "cut": "برش",
                "copy": "کپی",
                "paste": "چسباندن",
                "paste_from": "چسباندن از...",
                "select_all": "انتخاب همه",
                "deselect": "لغو انتخاب",
                "clear_selection": "پاک کردن انتخاب",
                "delete": "حذف",
                "view": "نمایش",
                "zoom": "بزرگنمایی",
                "zoom_in": "بزرگنمایی",
                "zoom_out": "کوچک‌نمایی",
                "zoom_100": "بزرگنمایی ۱۰۰٪",
                "zoom_fit": "تطبیق با صفحه",
                "show_hide": "نمایش/مخفی",
                "rulers": "خط‌کش‌ها",
                "gridlines": "خطوط شبکه",
                "status_bar": "نوار وضعیت",
                "full_screen": "تمام صفحه",
                "dark_mode": "حالت تاریک",
                "tools": "ابزارها",
                "selection_tools": "ابزارهای انتخاب",
                "brush_tools": "ابزارهای قلم‌مو",
                "shape_tools": "ابزارهای شکل",
                "text_tool": "متن",
                "fill_tool": "پر کردن",
                "color_picker": "انتخاب رنگ",
                "magnifier": "ذره‌بین",
                "image": "تصویر",
                "adjust": "تنظیم",
                "rotate": "چرخش",
                "resize": "تغییر اندازه",
                "crop": "برش",
                "filters": "فیلترها",
                "effects": "افکت‌ها",
                "layers": "لایه‌ها",
                "settings": "تنظیمات",
                "preferences": "ترجیحات",
                "language": "زبان",
                "theme": "تم",
                "help": "راهنما",
                "help_contents": "محتویات راهنما",
                "tutorial": "آموزش",
                "check_updates": "بررسی به‌روزرسانی‌ها",
                "about": "درباره",
                
                # Tools
                "pencil": "مداد",
                "brush": "قلم‌مو",
                "airbrush": "اسپری",
                "eraser": "پاک‌کن",
                "color_eraser": "پاک‌کن رنگی",
                "text": "متن",
                "fill": "پر کردن",
                "picker": "انتخاب رنگ",
                "magnifier": "ذره‌بین",
                "rectangle_select": "انتخاب مستطیلی",
                "freeform_select": "انتخاب آزاد",
                "line": "خط",
                "rectangle": "مستطیل",
                "rounded_rectangle": "مستطیل گرد",
                "ellipse": "بیضی",
                "polygon": "چندضلعی",
                "triangle": "مثلث",
                "star": "ستاره",
                "arrow": "فلش",
                "curve": "منحنی",
                "callout": "کال‌اوت",
                "spray": "اسپری",
                
                # Status Bar
                "coordinates": "مختصات",
                "size": "اندازه",
                "zoom_level": "بزرگنمایی",
                "image_size": "اندازه تصویر",
                "selected_area": "ناحیه انتخاب شده",
                "color": "رنگ",
                "opacity": "شفافیت",
                "tool": "ابزار",
                
                # Dialogs
                "new_image": "تصویر جدید",
                "width": "عرض",
                "height": "ارتفاع",
                "pixels": "پیکسل",
                "transparent": "شفاف",
                "color_mode": "حالت رنگ",
                "rgb": "رنگ RGB",
                "grayscale": "مقیاس خاکستری",
                "black_white": "سیاه و سفید",
                "resize_image": "تغییر اندازه تصویر",
                "percentage": "درصد",
                "pixel": "پیکسل",
                "maintain_aspect": "حفظ نسبت ابعاد",
                "rotate_image": "چرخش تصویر",
                "degrees": "درجه",
                "flip_horizontal": "برگرداندن افقی",
                "flip_vertical": "برگرداندن عمودی",
                "skew": "کج کردن",
                "crop_to_selection": "برش به انتخاب",
                "adjust_colors": "تنظیم رنگ‌ها",
                "brightness": "روشنایی",
                "contrast": "کنتراست",
                "saturation": "اشباع",
                "hue": "رنگ‌آمیزی",
                "gamma": "گاما",
                "invert": "معکوس رنگ‌ها",
                "color_balance": "تعادل رنگ",
                "levels": "سطوح",
                "auto_adjust": "تنظیم خودکار",
                "filters": "فیلترها",
                "blur": "تاری",
                "gaussian_blur": "تاری گاوسی",
                "motion_blur": "تاری حرکتی",
                "sharpen": "شارپ",
                "emboss": "برجسته",
                "edge_enhance": "تقویت لبه",
                "find_edges": "یافتن لبه‌ها",
                "smooth": "نرم",
                "noise": "نویز",
                "oil_paint": "رنگ روغن",
                "watercolor": "آبرنگ",
                "posterize": "پوستریزه",
                "sepia": "سپیا",
                "solarize": "سولاریزه",
                "effects": "افکت‌ها",
                "shadow": "سایه",
                "glow": "درخشش",
                "bevel": "شیب",
                "texture": "بافت",
                "transparency": "شفافیت",
                "gradient": "گرادیان",
                "pattern": "الگو",
                
                # Messages
                "confirm_exit": "ذخیره تغییرات قبل از خروج؟",
                "confirm_new": "ذخیره تصویر فعلی؟",
                "file_saved": "فایل با موفقیت ذخیره شد.",
                "error_saving": "خطا در ذخیره فایل.",
                "error_opening": "خطا در باز کردن فایل.",
                "print_error": "خطای چاپ.",
                "unsaved_changes": "شما تغییرات ذخیره نشده دارید. ذخیره شود؟",
                "memory_error": "حافظه کافی برای انجام عملیات وجود ندارد.",
                "invalid_file": "فرمت فایل نامعتبر است.",
                "operation_cancelled": "عملیات لغو شد.",
                
                # Settings
                "general": "عمومی",
                "interface": "رابط کاربری",
                "performance": "کارایی",
                "canvas": "بوم",
                "units": "واحدها",
                "pixels_short": "پیکسل",
                "inches": "اینچ",
                "centimeters": "سانتی‌متر",
                "millimeters": "میلی‌متر",
                "default_size": "اندازه پیش‌فرض",
                "background": "پس‌زمینه",
                "white": "سفید",
                "transparent_bg": "شفاف",
                "custom_color": "رنگ سفارشی",
                "grid_settings": "تنظیمات شبکه",
                "grid_size": "اندازه شبکه",
                "grid_color": "رنگ شبکه",
                "snap_to_grid": "چسبیدن به شبکه",
                "brush_settings": "تنظیمات قلم‌مو",
                "brush_presets": "پیش‌تنظیم‌های قلم‌مو",
                "brush_opacity": "شفافیت قلم‌مو",
                "brush_flow": "جریان قلم‌مو",
                "brush_spacing": "فاصله قلم‌مو",
                "text_settings": "تنظیمات متن",
                "font": "فونت",
                "font_size": "اندازه فونت",
                "bold": "درشت",
                "italic": "ایتالیک",
                "underline": "زیرخط",
                "strikethrough": "خط زده",
                "text_align": "تراز متن",
                "left": "چپ",
                "center": "وسط",
                "right": "راست",
                "justify": "هم‌تراز",
                "undo_history": "تاریخچه بازگردانی",
                "undo_levels": "سطح‌های بازگردانی",
                "memory_usage": "مصرف حافظه",
                "cache_size": "اندازه کش",
                "clear_cache": "پاک کردن کش",
                "reset_settings": "بازنشانی تنظیمات",
                
                # About
                "about_text": """نرم‌افزار نقاشی ویندوز ۱۱ - نسخه حرفه‌ای

بازسازی حرفه‌ای کامل نرم‌افزار Paint ویندوز ۱۱
با استفاده از پایتون، Tkinter و PIL.

توسعه‌دهنده: حسام الدین (@hessamedien)
اینستاگرام: https://instagram.com/hessamedien
گیت‌هاب: https://github.com/hessamedien

ویژگی‌ها:
• تمامی ابزارهای طراحی از Paint اصلی
• ابزارهای انتخاب پیشرفته
• پشتیبانی از چندین لایه
• مدیریت رنگ حرفه‌ای
• فیلترها و افکت‌های پیشرفته
• موتور قلم‌مو سفارشی
• متن با گزینه‌های قالب‌بندی
• شبکه و خط‌کش
• بزرگنمایی تا ۱۶۰۰٪
• تم تاریک/روشن
• پشتیبانی از چند زبان
• سیستم بازگردانی/انجام مجدد پیشرفته
• تنظیمات و تصحیح تصویر
• صدور به فرمت‌های متعدد
• چاپ با پیش‌نمایش
• ذخیره خودکار و بازیابی

نیازمندی‌های سیستم:
• پایتون ۳.۸+
• کتابخانه PIL (Pillow)
• ۴ گیگابایت رم توصیه می‌شود
• ۱۰۰ مگابایت فضای دیسک آزاد

نسخه: ۳.۰ حرفه‌ای
© ۱۴۰۳ کلیه حقوق محفوظ است.""",
                
                "help_text": """راهنمای نرم‌افزار نقاشی ویندوز ۱۱ - نسخه حرفه‌ای

شروع کار:
۱. ایجاد تصویر جدید یا باز کردن تصویر موجود
۲. انتخاب ابزار از نوار ابزار
۳. انتخاب رنگ از پالت رنگ
۴. طراحی روی بوم
۵. ذخیره کار شما

نمای کلی ابزارها:

ابزارهای انتخاب:
• انتخاب مستطیلی: انتخاب نواحی مستطیلی
• انتخاب آزاد: انتخاب نواحی آزاد
• عصای جادویی: انتخاب نواحی با رنگ مشابه

ابزارهای قلم‌مو:
• مداد: طراحی با لبه‌های سخت
• قلم‌مو: طراحی با لبه‌های نرم
• اسپری: افکت اسپری رنگ
• پاک‌کن: پاک کردن بخش‌هایی از تصویر
• پاک‌کن رنگی: پاک کردن رنگ خاص

ابزارهای شکل:
• خط: رسم خطوط مستقیم
• مستطیل: رسم مستطیل‌ها
• مستطیل گرد: رسم مستطیل با گوشه‌های گرد
• بیضی: رسم دایره و بیضی
• چندضلعی: رسم اشکال چندضلعی
• ستاره: رسم شکل ستاره
• فلش: رسم فلش‌ها
• منحنی: رسم خطوط منحنی

ابزارهای دیگر:
• متن: افزودن متن با قالب‌بندی
• پر کردن: پر کردن نواحی با رنگ
• انتخاب رنگ: انتخاب رنگ از تصویر
• ذره‌بین: بزرگنمایی برای کار جزئی

ویژگی‌های پیشرفته:

لایه‌ها:
• ایجاد چندین لایه برای آثار هنری پیچیده
• تنظیم شفافیت و حالت‌های ترکیب لایه
• تغییر ترتیب لایه‌ها با کشیدن

فیلترها و افکت‌ها:
• اعمال فیلترهای هنری
• تنظیم رنگ‌ها و روشنایی
• افزودن سایه و درخشش

مدیریت رنگ:
• مدل‌های رنگ RGB و HSL
• نمونه رنگ‌ها و پالت‌ها
• تاریخچه رنگ

میانبرها:
Ctrl+N: تصویر جدید
Ctrl+O: باز کردن تصویر
Ctrl+S: ذخیره
Ctrl+Shift+S: ذخیره با نام
Ctrl+P: چاپ
Ctrl+Z: بازگردانی
Ctrl+Y: انجام مجدد
Ctrl+X: برش
Ctrl+C: کپی
Ctrl+V: چسباندن
Ctrl+A: انتخاب همه
Ctrl+D: لغو انتخاب
Ctrl+E: تغییر اندازه
Ctrl+R: چرخش
Ctrl+G: تغییر وضعیت شبکه
Ctrl+L: تغییر وضعیت خط‌کش
F1: راهنما
F11: تمام صفحه
+ / -: بزرگنمایی/کوچک‌نمایی
Space: ابزار جابه‌جایی
[ / ]: کاهش/افزایش اندازه قلم‌مو

نکات:
• کلیک راست برای انتخاب رنگ
• نگه داشتن Shift برای خطوط مستقیم
• نگه داشتن Alt برای نمونه‌برداری رنگ
• استفاده از چرخ ماوس برای بزرگنمایی
• دوبار کلیک روی ابزارها برای گزینه‌ها""",
            }
        }
    
    def set_language(self, lang):
        """تغییر زبان برنامه"""
        if lang in self.languages:
            self.current_language = lang
            return True
        return False
    
    def get_text(self, key):
        """دریافت متن بر اساس کلید و زبان فعلی"""
        return self.languages.get(self.current_language, {}).get(key, key)

class BrushPreset:
    """پیش‌تنظیم قلم‌مو"""
    def __init__(self, name, size, shape="circle", opacity=100, flow=100, spacing=25):
        self.name = name
        self.size = size
        self.shape = shape  # circle, square, texture
        self.opacity = opacity
        self.flow = flow
        self.spacing = spacing
    
    def to_dict(self):
        return self.__dict__
    
    @classmethod
    def from_dict(cls, data):
        return cls(**data)

class ProfessionalPaint:
    def __init__(self):
        self.root = tk.Tk()
        
        # مدیر زبان
        self.lang = LanguageManager()
        
        # تنظیم پنجره اصلی
        self.root.title(self.lang.get_text("app_title"))
        self.root.geometry("1400x900")
        self.root.minsize(1200, 700)
        
        # تنظیم آیکون
        self.set_window_icon()
        
        # متغیرهای اصلی برنامه
        self.current_tool = "pencil"
        self.current_color = "#000000"
        self.secondary_color = "#ffffff"
        self.brush_size = 5
        self.brush_opacity = 100
        self.brush_flow = 100
        self.brush_shape = "circle"
        self.eraser_size = 20
        self.fill_tolerance = 10
        self.text_font = font.Font(family="Segoe UI", size=12)
        self.text_bold = False
        self.text_italic = False
        self.text_underline = False
        
        # حالت‌های برنامه
        self.dark_mode = False
        self.zoom_level = 1.0
        self.show_rulers = True
        self.show_grid = False
        self.snap_to_grid = False
        self.grid_size = 20
        self.grid_color = "#e0e0e0"
        self.fullscreen = False
        self.show_statusbar = True
        
        # تاریخچه undo/redo
        self.undo_stack = deque(maxlen=100)
        self.redo_stack = deque()
        self.max_history = 100
        
        # لایه‌ها
        self.layers = []
        self.active_layer_index = 0
        self.layer_opacity = 100
        
        # انتخاب
        self.selection_active = False
        self.selection_start = None
        self.selection_end = None
        self.selection_rect = None
        self.selected_area = None
        
        # پیش‌تنظیم‌ها
        self.brush_presets = self.load_default_presets()
        self.color_history = []
        self.max_color_history = 20
        
        # تصویر و بوم
        self.canvas_width = 1200
        self.canvas_height = 700
        self.image = None
        self.draw = None
        self.original_image = None
        self.tk_image = None
        
        # ویجت‌های متنی
        self.text_widgets = []
        
        # نقاط برای ابزارهای خاص
        self.curve_points = []
        self.polygon_points = []
        
        # فایل‌های اخیر
        self.recent_files = []
        self.max_recent_files = 15
        self.load_recent_files()
        
        # تنظیمات برنامه
        self.settings = self.load_settings()
        
        # خودکارسازی ذخیره
        self.autosave_enabled = True
        self.autosave_interval = 300  # 5 minutes
        self.autosave_thread = None
        self.autosave_running = False
        
        # ایجاد رابط کاربری
        self.setup_ui()
        
        # راه‌اندازی رویدادها
        self.setup_events()
        
        # راه‌اندازی تصویر
        self.init_image()
        
        # اعمال تم
        self.apply_theme()
        
        # شروع ذخیره خودکار
        self.start_autosave()
    
    def set_window_icon(self):
        """تنظیم آیکون پنجره"""
        try:
            self.root.iconbitmap("paint_icon.ico")
        except:
            try:
                # ایجاد آیکون موقت
                img = Image.new('RGB', (64, 64), color='#0078d4')
                draw = ImageDraw.Draw(img)
                draw.rectangle([16, 16, 48, 48], fill='#ffffff')
                draw.ellipse([20, 20, 44, 44], fill='#0078d4')
                img.save('temp_icon.ico')
                self.root.iconbitmap('temp_icon.ico')
                os.remove('temp_icon.ico')
            except:
                pass
    
    def load_default_presets(self):
        """بارگیری پیش‌تنظیم‌های پیش‌فرض قلم‌مو"""
        presets = [
            BrushPreset("Pencil", 2, "circle", 100, 100, 1),
            BrushPreset("Brush Small", 5, "circle", 100, 100, 25),
            BrushPreset("Brush Medium", 10, "circle", 100, 100, 25),
            BrushPreset("Brush Large", 20, "circle", 100, 100, 25),
            BrushPreset("Airbrush", 15, "circle", 50, 30, 10),
            BrushPreset("Marker", 8, "square", 80, 100, 15),
            BrushPreset("Watercolor", 25, "circle", 70, 60, 20),
        ]
        return presets
    
    def load_recent_files(self):
        """بارگیری فایل‌های اخیر"""
        try:
            if os.path.exists("recent_files.json"):
                with open("recent_files.json", "r", encoding="utf-8") as f:
                    self.recent_files = json.load(f)
        except:
            self.recent_files = []
    
    def save_recent_files(self):
        """ذخیره فایل‌های اخیر"""
        try:
            with open("recent_files.json", "w", encoding="utf-8") as f:
                json.dump(self.recent_files, f, ensure_ascii=False)
        except:
            pass
    
    def load_settings(self):
        """بارگیری تنظیمات برنامه"""
        default_settings = {
            "language": "en",
            "theme": "light",
            "undo_levels": 100,
            "autosave": True,
            "autosave_interval": 300,
            "default_size": {"width": 1200, "height": 700},
            "grid_size": 20,
            "grid_color": "#e0e0e0",
            "snap_to_grid": False,
            "brush_presets": [preset.to_dict() for preset in self.brush_presets]
        }
        
        try:
            if os.path.exists("settings.json"):
                with open("settings.json", "r", encoding="utf-8") as f:
                    loaded_settings = json.load(f)
                    # به‌روزرسانی تنظیمات پیش‌فرض با تنظیمات بارگیری شده
                    for key in loaded_settings:
                        if key in default_settings:
                            default_settings[key] = loaded_settings[key]
        except:
            pass
        
        return default_settings
    
    def save_settings(self):
        """ذخیره تنظیمات برنامه"""
        try:
            with open("settings.json", "w", encoding="utf-8") as f:
                json.dump(self.settings, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    def setup_ui(self):
        """ایجاد رابط کاربری"""
        # منوهای اصلی
        self.create_main_menu()
        
        # نوار ابزار اصلی
        self.create_main_toolbar()
        
        # نوار ابزار ابزارها
        self.create_tools_toolbar()
        
        # پالت رنگ
        self.create_color_palette()
        
        # پنل لایه‌ها
        self.create_layers_panel()
        
        # پنل خصوصیات
        self.create_properties_panel()
        
        # ناحیه طراحی
        self.create_canvas_area()
        
        # نوار وضعیت
        self.create_status_bar()
        
        # تنظیم وزن برای گسترش
        self.root.grid_rowconfigure(4, weight=1)
        self.root.grid_columnconfigure(2, weight=1)
    
    def create_main_menu(self):
        """ایجاد منوهای اصلی"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # منوی File
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("file"), menu=file_menu)
        file_menu.add_command(label=self.lang.get_text("new"), command=self.new_image_dialog, accelerator="Ctrl+N")
        file_menu.add_command(label=self.lang.get_text("open"), command=self.open_file_dialog, accelerator="Ctrl+O")
        
        # زیرمنوی فایل‌های اخیر
        if self.recent_files:
            recent_menu = tk.Menu(file_menu, tearoff=0)
            file_menu.add_cascade(label=self.lang.get_text("open") + " Recent", menu=recent_menu)
            for i, file_path in enumerate(self.recent_files[:10]):
                recent_menu.add_command(
                    label=f"{i+1}. {os.path.basename(file_path)}",
                    command=lambda f=file_path: self.open_file(f)
                )
        
        file_menu.add_separator()
        file_menu.add_command(label=self.lang.get_text("save"), command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label=self.lang.get_text("save_as"), command=self.save_as_file, accelerator="Ctrl+Shift+S")
        file_menu.add_command(label=self.lang.get_text("export"), command=self.export_image)
        file_menu.add_separator()
        file_menu.add_command(label=self.lang.get_text("print_preview"), command=self.print_preview)
        file_menu.add_command(label=self.lang.get_text("print"), command=self.print_file, accelerator="Ctrl+P")
        file_menu.add_command(label=self.lang.get_text("page_setup"), command=self.page_setup)
        file_menu.add_separator()
        file_menu.add_command(label=self.lang.get_text("exit"), command=self.exit_app, accelerator="Alt+F4")
        
        # منوی Edit
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("edit"), menu=edit_menu)
        edit_menu.add_command(label=self.lang.get_text("undo"), command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label=self.lang.get_text("redo"), command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label=self.lang.get_text("cut"), command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label=self.lang.get_text("copy"), command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label=self.lang.get_text("paste"), command=self.paste, accelerator="Ctrl+V")
        edit_menu.add_command(label=self.lang.get_text("paste_from"), command=self.paste_from)
        edit_menu.add_separator()
        edit_menu.add_command(label=self.lang.get_text("select_all"), command=self.select_all, accelerator="Ctrl+A")
        edit_menu.add_command(label=self.lang.get_text("deselect"), command=self.deselect, accelerator="Ctrl+D")
        edit_menu.add_command(label=self.lang.get_text("clear_selection"), command=self.clear_selection)
        edit_menu.add_command(label=self.lang.get_text("delete"), command=self.delete_selection, accelerator="Del")
        edit_menu.add_separator()
        edit_menu.add_command(label=self.lang.get_text("crop_to_selection"), command=self.crop_to_selection)
        
        # منوی View
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("view"), menu=view_menu)
        
        # زیرمنوی Zoom
        zoom_menu = tk.Menu(view_menu, tearoff=0)
        view_menu.add_cascade(label=self.lang.get_text("zoom"), menu=zoom_menu)
        zoom_menu.add_command(label=self.lang.get_text("zoom_in"), command=self.zoom_in, accelerator="Ctrl++")
        zoom_menu.add_command(label=self.lang.get_text("zoom_out"), command=self.zoom_out, accelerator="Ctrl+-")
        zoom_menu.add_command(label=self.lang.get_text("zoom_100"), command=self.zoom_100, accelerator="Ctrl+0")
        zoom_menu.add_command(label=self.lang.get_text("zoom_fit"), command=self.zoom_fit)
        
        view_menu.add_separator()
        view_menu.add_checkbutton(label=self.lang.get_text("rulers"), command=self.toggle_rulers, variable=tk.BooleanVar(value=self.show_rulers))
        view_menu.add_checkbutton(label=self.lang.get_text("gridlines"), command=self.toggle_gridlines, variable=tk.BooleanVar(value=self.show_grid))
        view_menu.add_checkbutton(label=self.lang.get_text("status_bar"), command=self.toggle_statusbar, variable=tk.BooleanVar(value=self.show_statusbar))
        view_menu.add_separator()
        view_menu.add_checkbutton(label=self.lang.get_text("full_screen"), command=self.toggle_fullscreen, accelerator="F11")
        view_menu.add_checkbutton(label=self.lang.get_text("dark_mode"), command=self.toggle_dark_mode, accelerator="Ctrl+Shift+D")
        
        # منوی Tools
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("tools"), menu=tools_menu)
        
        # زیرمنوی Selection Tools
        selection_menu = tk.Menu(tools_menu, tearoff=0)
        tools_menu.add_cascade(label=self.lang.get_text("selection_tools"), menu=selection_menu)
        selection_menu.add_command(label=self.lang.get_text("rectangle_select"), command=lambda: self.set_tool("rectangle_select"))
        selection_menu.add_command(label=self.lang.get_text("freeform_select"), command=lambda: self.set_tool("freeform_select"))
        
        # زیرمنوی Brush Tools
        brush_menu = tk.Menu(tools_menu, tearoff=0)
        tools_menu.add_cascade(label=self.lang.get_text("brush_tools"), menu=brush_menu)
        brush_menu.add_command(label=self.lang.get_text("pencil"), command=lambda: self.set_tool("pencil"))
        brush_menu.add_command(label=self.lang.get_text("brush"), command=lambda: self.set_tool("brush"))
        brush_menu.add_command(label=self.lang.get_text("airbrush"), command=lambda: self.set_tool("airbrush"))
        brush_menu.add_command(label=self.lang.get_text("eraser"), command=lambda: self.set_tool("eraser"))
        brush_menu.add_command(label=self.lang.get_text("color_eraser"), command=lambda: self.set_tool("color_eraser"))
        brush_menu.add_command(label=self.lang.get_text("spray"), command=lambda: self.set_tool("spray"))
        
        # زیرمنوی Shape Tools
        shape_menu = tk.Menu(tools_menu, tearoff=0)
        tools_menu.add_cascade(label=self.lang.get_text("shape_tools"), menu=shape_menu)
        shape_menu.add_command(label=self.lang.get_text("line"), command=lambda: self.set_tool("line"))
        shape_menu.add_command(label=self.lang.get_text("rectangle"), command=lambda: self.set_tool("rectangle"))
        shape_menu.add_command(label=self.lang.get_text("rounded_rectangle"), command=lambda: self.set_tool("rounded_rectangle"))
        shape_menu.add_command(label=self.lang.get_text("ellipse"), command=lambda: self.set_tool("ellipse"))
        shape_menu.add_command(label=self.lang.get_text("polygon"), command=lambda: self.set_tool("polygon"))
        shape_menu.add_command(label=self.lang.get_text("triangle"), command=lambda: self.set_tool("triangle"))
        shape_menu.add_command(label=self.lang.get_text("star"), command=lambda: self.set_tool("star"))
        shape_menu.add_command(label=self.lang.get_text("arrow"), command=lambda: self.set_tool("arrow"))
        shape_menu.add_command(label=self.lang.get_text("curve"), command=lambda: self.set_tool("curve"))
        shape_menu.add_command(label=self.lang.get_text("callout"), command=lambda: self.set_tool("callout"))
        
        tools_menu.add_separator()
        tools_menu.add_command(label=self.lang.get_text("text_tool"), command=lambda: self.set_tool("text"), accelerator="T")
        tools_menu.add_command(label=self.lang.get_text("fill_tool"), command=lambda: self.set_tool("fill"), accelerator="F")
        tools_menu.add_command(label=self.lang.get_text("color_picker"), command=lambda: self.set_tool("picker"), accelerator="I")
        tools_menu.add_command(label=self.lang.get_text("magnifier"), command=lambda: self.set_tool("magnifier"), accelerator="M")
        
        # منوی Image
        image_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("image"), menu=image_menu)
        
        image_menu.add_command(label=self.lang.get_text("adjust"), command=self.adjust_colors_dialog)
        image_menu.add_separator()
        image_menu.add_command(label=self.lang.get_text("resize"), command=self.resize_image_dialog, accelerator="Ctrl+E")
        image_menu.add_command(label=self.lang.get_text("rotate"), command=self.rotate_image_dialog, accelerator="Ctrl+R")
        image_menu.add_command(label=self.lang.get_text("crop"), command=self.crop_image_dialog)
        image_menu.add_separator()
        
        # زیرمنوی Filters
        filters_menu = tk.Menu(image_menu, tearoff=0)
        image_menu.add_cascade(label=self.lang.get_text("filters"), menu=filters_menu)
        filters_menu.add_command(label=self.lang.get_text("blur"), command=lambda: self.apply_filter(ImageFilter.BLUR))
        filters_menu.add_command(label=self.lang.get_text("gaussian_blur"), command=lambda: self.apply_gaussian_blur())
        filters_menu.add_command(label=self.lang.get_text("sharpen"), command=lambda: self.apply_filter(ImageFilter.SHARPEN))
        filters_menu.add_command(label=self.lang.get_text("emboss"), command=lambda: self.apply_filter(ImageFilter.EMBOSS))
        filters_menu.add_command(label=self.lang.get_text("edge_enhance"), command=lambda: self.apply_filter(ImageFilter.EDGE_ENHANCE))
        filters_menu.add_command(label=self.lang.get_text("find_edges"), command=lambda: self.apply_filter(ImageFilter.FIND_EDGES))
        filters_menu.add_command(label=self.lang.get_text("smooth"), command=lambda: self.apply_filter(ImageFilter.SMOOTH))
        filters_menu.add_command(label=self.lang.get_text("oil_paint"), command=self.apply_oil_paint)
        filters_menu.add_command(label=self.lang.get_text("watercolor"), command=self.apply_watercolor)
        
        # زیرمنوی Effects
        effects_menu = tk.Menu(image_menu, tearoff=0)
        image_menu.add_cascade(label=self.lang.get_text("effects"), menu=effects_menu)
        effects_menu.add_command(label=self.lang.get_text("shadow"), command=self.add_shadow_effect)
        effects_menu.add_command(label=self.lang.get_text("glow"), command=self.add_glow_effect)
        effects_menu.add_command(label=self.lang.get_text("sepia"), command=self.apply_sepia)
        effects_menu.add_command(label=self.lang.get_text("posterize"), command=self.apply_posterize)
        effects_menu.add_command(label=self.lang.get_text("solarize"), command=self.apply_solarize)
        
        image_menu.add_separator()
        image_menu.add_command(label=self.lang.get_text("invert"), command=self.invert_colors, accelerator="Ctrl+I")
        image_menu.add_command(label=self.lang.get_text("grayscale"), command=self.convert_grayscale)
        
        # منوی Layers
        layers_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("layers"), menu=layers_menu)
        layers_menu.add_command(label="New Layer", command=self.add_new_layer)
        layers_menu.add_command(label="Duplicate Layer", command=self.duplicate_layer)
        layers_menu.add_command(label="Delete Layer", command=self.delete_layer)
        layers_menu.add_separator()
        layers_menu.add_command(label="Merge Down", command=self.merge_down)
        layers_menu.add_command(label="Merge Visible", command=self.merge_visible)
        layers_menu.add_command(label="Flatten Image", command=self.flatten_image)
        
        # منوی Settings
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("settings"), menu=settings_menu)
        settings_menu.add_command(label=self.lang.get_text("preferences"), command=self.show_preferences)
        
        # زیرمنوی Language
        lang_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label=self.lang.get_text("language"), menu=lang_menu)
        lang_menu.add_radiobutton(label="English", command=lambda: self.change_language("en"))
        lang_menu.add_radiobutton(label="فارسی (Persian)", command=lambda: self.change_language("fa"))
        
        # زیرمنوی Theme
        theme_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label=self.lang.get_text("theme"), menu=theme_menu)
        theme_menu.add_radiobutton(label=self.lang.get_text("light"), command=lambda: self.set_theme("light"))
        theme_menu.add_radiobutton(label=self.lang.get_text("dark"), command=lambda: self.set_theme("dark"))
        
        settings_menu.add_separator()
        settings_menu.add_command(label=self.lang.get_text("brush_settings"), command=self.show_brush_settings)
        settings_menu.add_command(label=self.lang.get_text("grid_settings"), command=self.show_grid_settings)
        settings_menu.add_command(label=self.lang.get_text("text_settings"), command=self.show_text_settings)
        settings_menu.add_separator()
        settings_menu.add_command(label=self.lang.get_text("reset_settings"), command=self.reset_settings)
        
        # منوی Help
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("help"), menu=help_menu)
        help_menu.add_command(label=self.lang.get_text("help_contents"), command=self.show_help, accelerator="F1")
        help_menu.add_command(label=self.lang.get_text("tutorial"), command=self.show_tutorial)
        help_menu.add_separator()
        help_menu.add_command(label=self.lang.get_text("check_updates"), command=self.check_for_updates)
        help_menu.add_command(label=self.lang.get_text("about"), command=self.show_about)
    
    def create_main_toolbar(self):
        """ایجاد نوار ابزار اصلی"""
        toolbar_frame = tk.Frame(self.root, height=50)
        toolbar_frame.grid(row=0, column=0, columnspan=5, sticky="ew", padx=2, pady=2)
        self.toolbar_frame = toolbar_frame
        
        # دکمه‌های اصلی
        buttons = [
            ("📄", self.lang.get_text("new"), self.new_image_dialog),
            ("📂", self.lang.get_text("open"), self.open_file_dialog),
            ("💾", self.lang.get_text("save"), self.save_file),
            ("🖨️", self.lang.get_text("print"), self.print_preview),
            ("", "", None),  # جداکننده
            ("↶", self.lang.get_text("undo"), self.undo),
            ("↷", self.lang.get_text("redo"), self.redo),
            ("", "", None),  # جداکننده
            ("✂️", self.lang.get_text("cut"), self.cut),
            ("📋", self.lang.get_text("copy"), self.copy),
            ("📝", self.lang.get_text("paste"), self.paste),
        ]
        
        for icon, text, command in buttons:
            if command is None:
                # جداکننده
                sep = tk.Frame(toolbar_frame, width=10, height=30)
                sep.pack(side=tk.LEFT, padx=2)
            else:
                btn = tk.Button(
                    toolbar_frame,
                    text=f"{icon} {text}" if text else icon,
                    command=command,
                    padx=10,
                    pady=5,
                    font=("Segoe UI", 10)
                )
                btn.pack(side=tk.LEFT, padx=2)
    
    def create_tools_toolbar(self):
        """ایجاد نوار ابزار ابزارها"""
        tools_frame = tk.Frame(self.root, width=200)
        tools_frame.grid(row=1, column=0, rowspan=4, sticky="ns", padx=2, pady=2)
        
        # برچسب بخش
        tk.Label(tools_frame, text=self.lang.get_text("tools"), font=("Segoe UI", 11, "bold")).pack(pady=10)
        
        # ابزارهای انتخاب
        tk.Label(tools_frame, text=self.lang.get_text("selection_tools"), font=("Segoe UI", 9)).pack(anchor="w", padx=5, pady=5)
        
        select_frame = tk.Frame(tools_frame)
        select_frame.pack(fill=tk.X, padx=5, pady=2)
        
        select_buttons = [
            ("⬜", "rectangle_select", self.lang.get_text("rectangle_select")),
            ("✏️", "freeform_select", self.lang.get_text("freeform_select")),
        ]
        
        for icon, tool, tip in select_buttons:
            btn = tk.Button(
                select_frame,
                text=icon,
                command=lambda t=tool: self.set_tool(t),
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.pack(side=tk.LEFT, padx=2)
            self.create_tooltip(btn, tip)
        
        # ابزارهای قلم‌مو
        tk.Label(tools_frame, text=self.lang.get_text("brush_tools"), font=("Segoe UI", 9)).pack(anchor="w", padx=5, pady=10)
        
        brush_frame = tk.Frame(tools_frame)
        brush_frame.pack(fill=tk.X, padx=5, pady=2)
        
        brush_buttons = [
            ("✏️", "pencil", self.lang.get_text("pencil")),
            ("🖌️", "brush", self.lang.get_text("brush")),
            ("💨", "airbrush", self.lang.get_text("airbrush")),
            ("🧽", "eraser", self.lang.get_text("eraser")),
            ("🎨", "color_eraser", self.lang.get_text("color_eraser")),
            ("🌀", "spray", self.lang.get_text("spray")),
        ]
        
        for i, (icon, tool, tip) in enumerate(brush_buttons):
            if i % 3 == 0 and i != 0:
                brush_frame = tk.Frame(tools_frame)
                brush_frame.pack(fill=tk.X, padx=5, pady=2)
            
            btn = tk.Button(
                brush_frame,
                text=icon,
                command=lambda t=tool: self.set_tool(t),
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.pack(side=tk.LEFT, padx=2)
            self.create_tooltip(btn, tip)
        
        # ابزارهای شکل
        tk.Label(tools_frame, text=self.lang.get_text("shape_tools"), font=("Segoe UI", 9)).pack(anchor="w", padx=5, pady=10)
        
        shape_buttons = [
            ("─", "line", self.lang.get_text("line")),
            ("□", "rectangle", self.lang.get_text("rectangle")),
            ("▢", "rounded_rectangle", self.lang.get_text("rounded_rectangle")),
            ("○", "ellipse", self.lang.get_text("ellipse")),
            ("⬢", "polygon", self.lang.get_text("polygon")),
            ("△", "triangle", self.lang.get_text("triangle")),
            ("★", "star", self.lang.get_text("star")),
            ("→", "arrow", self.lang.get_text("arrow")),
            ("~", "curve", self.lang.get_text("curve")),
            ("💬", "callout", self.lang.get_text("callout")),
        ]
        
        for i, (icon, tool, tip) in enumerate(shape_buttons):
            if i % 3 == 0:
                shape_frame = tk.Frame(tools_frame)
                shape_frame.pack(fill=tk.X, padx=5, pady=2)
            
            btn = tk.Button(
                shape_frame,
                text=icon,
                command=lambda t=tool: self.set_tool(t),
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.pack(side=tk.LEFT, padx=2)
            self.create_tooltip(btn, tip)
        
        # ابزارهای دیگر
        tk.Label(tools_frame, text="Other Tools", font=("Segoe UI", 9)).pack(anchor="w", padx=5, pady=10)
        
        other_frame = tk.Frame(tools_frame)
        other_frame.pack(fill=tk.X, padx=5, pady=2)
        
        other_buttons = [
            ("A", "text", self.lang.get_text("text_tool")),
            ("🎨", "fill", self.lang.get_text("fill_tool")),
            ("🔍", "picker", self.lang.get_text("color_picker")),
            ("🔎", "magnifier", self.lang.get_text("magnifier")),
        ]
        
        for icon, tool, tip in other_buttons:
            btn = tk.Button(
                other_frame,
                text=icon,
                command=lambda t=tool: self.set_tool(t),
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.pack(side=tk.LEFT, padx=2)
            self.create_tooltip(btn, tip)
    
    def create_color_palette(self):
        """ایجاد پالت رنگ"""
        palette_frame = tk.Frame(self.root, height=120)
        palette_frame.grid(row=1, column=1, columnspan=3, sticky="ew", padx=2, pady=2)
        self.palette_frame = palette_frame
        
        # رنگ فعلی و پس‌زمینه
        color_top_frame = tk.Frame(palette_frame)
        color_top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # رنگ پیش‌زمینه
        fg_frame = tk.Frame(color_top_frame)
        fg_frame.pack(side=tk.LEFT, padx=10)
        
        tk.Label(fg_frame, text="Foreground:").pack(anchor="w")
        self.fg_color_btn = tk.Button(
            fg_frame,
            bg=self.current_color,
            width=8,
            height=2,
            command=self.choose_foreground_color
        )
        self.fg_color_btn.pack(pady=2)
        
        # رنگ پس‌زمینه
        bg_frame = tk.Frame(color_top_frame)
        bg_frame.pack(side=tk.LEFT, padx=10)
        
        tk.Label(bg_frame, text="Background:").pack(anchor="w")
        self.bg_color_btn = tk.Button(
            bg_frame,
            bg=self.secondary_color,
            width=8,
            height=2,
            command=self.choose_background_color
        )
        self.bg_color_btn.pack(pady=2)
        
        # دکمه‌های رنگ
        color_btns_frame = tk.Frame(color_top_frame)
        color_btns_frame.pack(side=tk.LEFT, padx=20)
        
        tk.Button(color_btns_frame, text="↔", command=self.swap_colors, width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(color_btns_frame, text="⚫", command=self.set_default_colors, width=3).pack(side=tk.LEFT, padx=2)
        
        # پالت رنگ‌ها
        colors_frame = tk.Frame(palette_frame)
        colors_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # رنگ‌های اصلی
        colors = [
            "#000000", "#7f7f7f", "#880015", "#ed1c24", "#ff7f27", "#fff200",
            "#22b14c", "#00a2e8", "#3f48cc", "#a349a4", "#ffffff", "#c3c3c3",
            "#b97a57", "#ffaec9", "#ffc90e", "#efe4b0", "#b5e61d", "#99d9ea",
            "#7092be", "#c8bfe7"
        ]
        
        for i, color in enumerate(colors):
            if i % 10 == 0:
                row_frame = tk.Frame(colors_frame)
                row_frame.pack()
            
            btn = tk.Button(
                row_frame,
                bg=color,
                width=2,
                height=1,
                command=lambda c=color: self.set_foreground_color(c),
                relief=tk.RAISED
            )
            btn.pack(side=tk.LEFT, padx=1)
        
        # دکمه رنگ‌های بیشتر
        more_frame = tk.Frame(palette_frame)
        more_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(
            more_frame,
            text=self.lang.get_text("custom_color"),
            command=self.choose_custom_color,
            width=20
        ).pack()
    
    def create_layers_panel(self):
        """ایجاد پنل لایه‌ها"""
        layers_frame = tk.LabelFrame(self.root, text=self.lang.get_text("layers"), width=250)
        layers_frame.grid(row=1, column=4, rowspan=4, sticky="ns", padx=2, pady=2)
        layers_frame.grid_propagate(False)
        
        # دکمه‌های مدیریت لایه‌ها
        layer_controls = tk.Frame(layers_frame)
        layer_controls.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(layer_controls, text="+", command=self.add_new_layer, width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(layer_controls, text="✎", command=self.duplicate_layer, width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(layer_controls, text="−", command=self.delete_layer, width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(layer_controls, text="☰", command=self.merge_down, width=3).pack(side=tk.LEFT, padx=2)
        
        # لیست لایه‌ها
        self.layers_listbox = tk.Listbox(layers_frame, height=15)
        self.layers_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # اطلاعات لایه
        layer_info = tk.Frame(layers_frame)
        layer_info.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(layer_info, text="Opacity:").pack(side=tk.LEFT)
        self.opacity_scale = tk.Scale(
            layer_info,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=150,
            command=self.update_layer_opacity
        )
        self.opacity_scale.set(100)
        self.opacity_scale.pack(side=tk.LEFT, padx=5)
    
    def create_properties_panel(self):
        """ایجاد پنل خصوصیات"""
        props_frame = tk.LabelFrame(self.root, text="Properties", width=250)
        props_frame.grid(row=2, column=0, rowspan=3, sticky="ns", padx=2, pady=2)
        props_frame.grid_propagate(False)
        
        # برچسب ابزار فعلی
        self.tool_label = tk.Label(props_frame, text=f"Tool: {self.current_tool}", font=("Segoe UI", 10, "bold"))
        self.tool_label.pack(pady=10)
        
        # تنظیمات اندازه
        size_frame = tk.LabelFrame(props_frame, text=self.lang.get_text("size"))
        size_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(size_frame, text="Brush Size:").pack(anchor="w", padx=5)
        self.size_var = tk.IntVar(value=self.brush_size)
        size_slider = tk.Scale(
            size_frame,
            from_=1,
            to=100,
            orient=tk.HORIZONTAL,
            variable=self.size_var,
            command=self.update_brush_size,
            length=200
        )
        size_slider.pack(padx=5, pady=5)
        
        # تنظیمات شفافیت
        opacity_frame = tk.LabelFrame(props_frame, text=self.lang.get_text("opacity"))
        opacity_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.opacity_var = tk.IntVar(value=self.brush_opacity)
        opacity_slider = tk.Scale(
            opacity_frame,
            from_=1,
            to=100,
            orient=tk.HORIZONTAL,
            variable=self.opacity_var,
            command=self.update_brush_opacity,
            length=200
        )
        opacity_slider.pack(padx=5, pady=5)
        
        # پیش‌تنظیم‌های قلم‌مو
        preset_frame = tk.LabelFrame(props_frame, text="Brush Presets")
        preset_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.preset_var = tk.StringVar()
        preset_combo = ttk.Combobox(preset_frame, textvariable=self.preset_var, state="readonly")
        preset_combo['values'] = [preset.name for preset in self.brush_presets]
        preset_combo.current(1)
        preset_combo.pack(fill=tk.X, padx=5, pady=5)
        preset_combo.bind("<<ComboboxSelected>>", self.select_brush_preset)
        
        # تنظیمات متن
        self.text_frame = tk.LabelFrame(props_frame, text=self.lang.get_text("text_settings"))
        
        self.font_var = tk.StringVar(value="Segoe UI")
        self.font_size_var = tk.IntVar(value=12)
        self.bold_var = tk.BooleanVar(value=False)
        self.italic_var = tk.BooleanVar(value=False)
        self.underline_var = tk.BooleanVar(value=False)
        
        font_frame = tk.Frame(self.text_frame)
        font_frame.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Label(font_frame, text="Font:").pack(side=tk.LEFT)
        font_combo = ttk.Combobox(font_frame, textvariable=self.font_var, width=15)
        font_combo['values'] = ["Segoe UI", "Arial", "Times New Roman", "Calibri", "Verdana", "Tahoma"]
        font_combo.pack(side=tk.LEFT, padx=5)
        
        tk.Label(font_frame, text="Size:").pack(side=tk.LEFT, padx=(10, 0))
        font_size_spin = tk.Spinbox(font_frame, from_=6, to=72, textvariable=self.font_size_var, width=5)
        font_size_spin.pack(side=tk.LEFT, padx=5)
        
        style_frame = tk.Frame(self.text_frame)
        style_frame.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Checkbutton(style_frame, text="B", variable=self.bold_var, font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=2)
        tk.Checkbutton(style_frame, text="I", variable=self.italic_var, font=("Arial", 10, "italic")).pack(side=tk.LEFT, padx=2)
        tk.Checkbutton(style_frame, text="U", variable=self.underline_var).pack(side=tk.LEFT, padx=2)
        
        align_frame = tk.Frame(self.text_frame)
        align_frame.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Radiobutton(align_frame, text="L", variable=tk.StringVar(value="left"), value="left").pack(side=tk.LEFT, padx=2)
        tk.Radiobutton(align_frame, text="C", variable=tk.StringVar(value="center"), value="center").pack(side=tk.LEFT, padx=2)
        tk.Radiobutton(align_frame, text="R", variable=tk.StringVar(value="right"), value="right").pack(side=tk.LEFT, padx=2)
    
    def create_canvas_area(self):
        """ایجاد ناحیه طراحی"""
        canvas_container = tk.Frame(self.root)
        canvas_container.grid(row=3, column=1, columnspan=3, sticky="nsew", padx=2, pady=2)
        
        # نوارهای پیمایش
        v_scrollbar = tk.Scrollbar(canvas_container, orient=tk.VERTICAL)
        h_scrollbar = tk.Scrollbar(canvas_container, orient=tk.HORIZONTAL)
        
        # بوم طراحی
        self.canvas = tk.Canvas(
            canvas_container,
            width=self.canvas_width,
            height=self.canvas_height,
            bg="white",
            scrollregion=(0, 0, self.canvas_width, self.canvas_height),
            yscrollcommand=v_scrollbar.set,
            xscrollcommand=h_scrollbar.set
        )
        
        v_scrollbar.config(command=self.canvas.yview)
        h_scrollbar.config(command=self.canvas.xview)
        
        self.canvas.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        canvas_container.grid_rowconfigure(0, weight=1)
        canvas_container.grid_columnconfigure(0, weight=1)
        
        # خط‌کش‌ها
        self.create_rulers()
    
    def create_rulers(self):
        """ایجاد خط‌کش‌ها"""
        if not self.show_rulers:
            return
        
        # خط‌کش افقی
        self.horizontal_ruler = tk.Canvas(self.root, height=30, bg="white", highlightthickness=0)
        self.horizontal_ruler.grid(row=2, column=1, columnspan=3, sticky="ew", padx=(21, 0))
        
        # خط‌کش عمودی
        self.vertical_ruler = tk.Canvas(self.root, width=30, bg="white", highlightthickness=0)
        self.vertical_ruler.grid(row=3, column=0, sticky="ns", pady=(0, 17))
        
        # گوشه
        self.corner_canvas = tk.Canvas(self.root, width=30, height=30, bg="white", highlightthickness=0)
        self.corner_canvas.grid(row=2, column=0)
        
        self.update_rulers()
    
    def create_status_bar(self):
        """ایجاد نوار وضعیت"""
        self.status_bar = tk.Frame(self.root, height=25)
        self.status_bar.grid(row=4, column=0, columnspan=5, sticky="ew", padx=2, pady=2)
        
        # مختصات
        self.coords_label = tk.Label(self.status_bar, text="X: 0, Y: 0", width=15)
        self.coords_label.pack(side=tk.LEFT, padx=10)
        
        # اندازه تصویر
        self.image_size_label = tk.Label(self.status_bar, text=f"{self.canvas_width} × {self.canvas_height} px")
        self.image_size_label.pack(side=tk.LEFT, padx=10)
        
        # سطح بزرگنمایی
        self.zoom_label = tk.Label(self.status_bar, text=f"Zoom: {int(self.zoom_level*100)}%")
        self.zoom_label.pack(side=tk.LEFT, padx=10)
        
        # رنگ فعلی
        self.color_label = tk.Label(self.status_bar, text=f"Color: {self.current_color}")
        self.color_label.pack(side=tk.LEFT, padx=10)
        
        # ابزار فعلی
        self.tool_status_label = tk.Label(self.status_bar, text=f"Tool: {self.current_tool}")
        self.tool_status_label.pack(side=tk.LEFT, padx=10)
    
    def create_tooltip(self, widget, text):
        """ایجاد راهنمای ابزار"""
        tooltip = None
        
        def show_tooltip(event):
            nonlocal tooltip
            x = event.widget.winfo_rootx() + 20
            y = event.widget.winfo_rooty() + event.widget.winfo_height() + 10
            
            tooltip = tk.Toplevel(event.widget)
            tooltip.wm_overrideredirect(True)
            tooltip.wm_geometry(f"+{x}+{y}")
            
            label = tk.Label(tooltip, text=text, background="#ffffe0", relief="solid", borderwidth=1, padx=5, pady=2)
            label.pack()
        
        def hide_tooltip(event):
            nonlocal tooltip
            if tooltip:
                tooltip.destroy()
                tooltip = None
        
        widget.bind("<Enter>", show_tooltip)
        widget.bind("<Leave>", hide_tooltip)
    
    def setup_events(self):
        """راه‌اندازی رویدادها"""
        # رویدادهای ماوس
        self.canvas.bind("<Button-1>", self.start_drawing)
        self.canvas.bind("<B1-Motion>", self.drawing_motion)
        self.canvas.bind("<ButtonRelease-1>", self.stop_drawing)
        self.canvas.bind("<Motion>", self.update_cursor_position)
        self.canvas.bind("<MouseWheel>", self.mouse_wheel_zoom)
        self.canvas.bind("<Button-3>", self.right_click_menu)
        
        # رویدادهای صفحه کلید
        self.root.bind("<Key>", self.key_press)
        self.root.bind("<Control-n>", lambda e: self.new_image_dialog())
        self.root.bind("<Control-o>", lambda e: self.open_file_dialog())
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-Shift-S>", lambda e: self.save_as_file())
        self.root.bind("<Control-p>", lambda e: self.print_preview())
        self.root.bind("<Control-z>", lambda e: self.undo())
        self.root.bind("<Control-y>", lambda e: self.redo())
        self.root.bind("<Control-x>", lambda e: self.cut())
        self.root.bind("<Control-c>", lambda e: self.copy())
        self.root.bind("<Control-v>", lambda e: self.paste())
        self.root.bind("<Control-a>", lambda e: self.select_all())
        self.root.bind("<Control-d>", lambda e: self.deselect())
        self.root.bind("<Control-i>", lambda e: self.invert_colors())
        self.root.bind("<Control-e>", lambda e: self.resize_image_dialog())
        self.root.bind("<Control-r>", lambda e: self.rotate_image_dialog())
        self.root.bind("<Control-g>", lambda e: self.toggle_gridlines())
        self.root.bind("<Control-l>", lambda e: self.toggle_rulers())
        self.root.bind("<F1>", lambda e: self.show_help())
        self.root.bind("<F11>", lambda e: self.toggle_fullscreen())
        self.root.bind("<Escape>", lambda e: self.exit_fullscreen() if self.fullscreen else None)
        
        # میانبرهای تغییر اندازه قلم
        self.root.bind("<bracketleft>", lambda e: self.decrease_brush_size())
        self.root.bind("<bracketright>", lambda e: self.increase_brush_size())
        
        # رویدادهای پنجره
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)
    
    def init_image(self):
        """راه‌اندازی تصویر اولیه"""
        self.image = Image.new("RGB", (self.canvas_width, self.canvas_height), "white")
        self.original_image = self.image.copy()
        self.draw = ImageDraw.Draw(self.image)
        self.save_state()
        
        # ایجاد لایه اول
        self.layers = [{
            "name": "Background",
            "image": self.image.copy(),
            "visible": True,
            "opacity": 100,
            "locked": False
        }]
        self.active_layer_index = 0
        
        # به‌روزرسانی نمایش
        self.update_canvas_display()
    
    def set_tool(self, tool):
        """تنظیم ابزار فعلی"""
        self.current_tool = tool
        self.tool_label.config(text=f"Tool: {tool}")
        self.tool_status_label.config(text=f"Tool: {tool}")
        
        # پنهان کردن پنل متن اگر ابزار متن نیست
        if tool != "text":
            self.text_frame.pack_forget()
        else:
            self.text_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # پاک کردن نقاط موقت
        if tool not in ["curve", "polygon"]:
            self.curve_points = []
            self.polygon_points = []
        
        # پاک کردن انتخاب
        if tool not in ["rectangle_select", "freeform_select"]:
            self.clear_selection()
    
    def set_foreground_color(self, color):
        """تنظیم رنگ پیش‌زمینه"""
        self.current_color = color
        self.fg_color_btn.config(bg=color)
        self.color_label.config(text=f"Color: {color}")
        self.add_to_color_history(color)
    
    def set_background_color(self, color):
        """تنظیم رنگ پس‌زمینه"""
        self.secondary_color = color
        self.bg_color_btn.config(bg=color)
    
    def choose_foreground_color(self):
        """انتخاب رنگ پیش‌زمینه"""
        color = colorchooser.askcolor(title="Choose Foreground Color", initialcolor=self.current_color)
        if color[1]:
            self.set_foreground_color(color[1])
    
    def choose_background_color(self):
        """انتخاب رنگ پس‌زمینه"""
        color = colorchooser.askcolor(title="Choose Background Color", initialcolor=self.secondary_color)
        if color[1]:
            self.set_background_color(color[1])
    
    def choose_custom_color(self):
        """انتخاب رنگ سفارشی"""
        color = colorchooser.askcolor(title="Choose Custom Color")
        if color[1]:
            self.set_foreground_color(color[1])
    
    def swap_colors(self):
        """تبدیل رنگ‌ها"""
        temp = self.current_color
        self.set_foreground_color(self.secondary_color)
        self.set_background_color(temp)
    
    def set_default_colors(self):
        """تنظیم رنگ‌های پیش‌فرض"""
        self.set_foreground_color("#000000")
        self.set_background_color("#ffffff")
    
    def add_to_color_history(self, color):
        """افزودن رنگ به تاریخچه"""
        if color in self.color_history:
            self.color_history.remove(color)
        self.color_history.insert(0, color)
        if len(self.color_history) > self.max_color_history:
            self.color_history.pop()
    
    def update_brush_size(self, value):
        """به‌روزرسانی اندازه قلم"""
        self.brush_size = int(value)
    
    def update_brush_opacity(self, value):
        """به‌روزرسانی شفافیت قلم"""
        self.brush_opacity = int(value)
    
    def update_layer_opacity(self, value):
        """به‌روزرسانی شفافیت لایه"""
        self.layer_opacity = int(value)
        if 0 <= self.active_layer_index < len(self.layers):
            self.layers[self.active_layer_index]["opacity"] = self.layer_opacity
            self.update_canvas_display()
    
    def select_brush_preset(self, event):
        """انتخاب پیش‌تنظیم قلم"""
        preset_name = self.preset_var.get()
        for preset in self.brush_presets:
            if preset.name == preset_name:
                self.brush_size = preset.size
                self.brush_opacity = preset.opacity
                self.size_var.set(preset.size)
                self.opacity_var.set(preset.opacity)
                break
    
    def decrease_brush_size(self):
        """کاهش اندازه قلم"""
        if self.brush_size > 1:
            self.brush_size -= 1
            self.size_var.set(self.brush_size)
    
    def increase_brush_size(self):
        """افزایش اندازه قلم"""
        if self.brush_size < 100:
            self.brush_size += 1
            self.size_var.set(self.brush_size)
    
    def start_drawing(self, event):
        """شروع طراحی"""
        x, y = self.canvas.canvasx(event.x), self.canvas.canvasy(event.y)
        
        if self.current_tool == "text":
            self.start_text(x, y)
        elif self.current_tool == "fill":
            self.fill_area(x, y)
        elif self.current_tool == "picker":
            self.pick_color(x, y)
        elif self.current_tool in ["rectangle_select", "freeform_select"]:
            self.start_selection(x, y)
        elif self.current_tool == "curve":
            self.start_curve(x, y)
        elif self.current_tool == "polygon":
            self.start_polygon(x, y)
        else:
            self.start_freehand(x, y)
    
    def drawing_motion(self, event):
        """حرکت در حین طراحی"""
        if not hasattr(self, 'drawing') or not self.drawing:
            return
        
        x, y = self.canvas.canvasx(event.x), self.canvas.canvasy(event.y)
        
        if self.current_tool in ["rectangle_select", "freeform_select"]:
            self.update_selection(x, y)
        elif self.current_tool in ["pencil", "brush", "airbrush", "eraser", "color_eraser", "spray"]:
            self.continue_freehand(x, y)
        elif self.current_tool in ["line", "rectangle", "rounded_rectangle", "ellipse", "triangle", "star", "arrow", "callout"]:
            self.preview_shape(x, y)
    
    def stop_drawing(self, event):
        """پایان طراحی"""
        if not hasattr(self, 'drawing') or not self.drawing:
            return
        
        x, y = self.canvas.canvasx(event.x), self.canvas.canvasy(event.y)
        
        if self.current_tool in ["rectangle_select", "freeform_select"]:
            self.finalize_selection(x, y)
        elif self.current_tool in ["line", "rectangle", "rounded_rectangle", "ellipse", "triangle", "star", "arrow", "callout"]:
            self.finalize_shape(x, y)
        elif self.current_tool == "curve":
            self.add_curve_point(x, y)
        elif self.current_tool == "polygon":
            self.add_polygon_point(x, y)
        else:
            self.finalize_freehand()
        
        self.drawing = False
        self.save_state()
    
    def start_freehand(self, x, y):
        """شروع طراحی آزاد"""
        self.drawing = True
        self.last_x, self.last_y = x, y
        
        if self.current_tool in ["pencil", "brush"]:
            self.draw_point(x, y)
        elif self.current_tool == "airbrush":
            self.spray_point(x, y)
        elif self.current_tool == "eraser":
            self.erase_point(x, y)
        elif self.current_tool == "color_eraser":
            self.erase_color_point(x, y)
        elif self.current_tool == "spray":
            self.spray_can_point(x, y)
    
    def continue_freehand(self, x, y):
        """ادامه طراحی آزاد"""
        if self.current_tool in ["pencil", "brush"]:
            self.draw_line(self.last_x, self.last_y, x, y)
        elif self.current_tool == "airbrush":
            self.spray_line(self.last_x, self.last_y, x, y)
        elif self.current_tool == "eraser":
            self.erase_line(self.last_x, self.last_y, x, y)
        elif self.current_tool == "color_eraser":
            self.erase_color_line(self.last_x, self.last_y, x, y)
        elif self.current_tool == "spray":
            self.spray_can_line(self.last_x, self.last_y, x, y)
        
        self.last_x, self.last_y = x, y
    
    def finalize_freehand(self):
        """پایان طراحی آزاد"""
        pass
    
    def draw_point(self, x, y):
        """رسم نقطه"""
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        if self.current_tool == "pencil":
            draw.point([(x, y)], fill=self.current_color)
        else:  # brush
            radius = self.brush_size // 2
            draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill=self.current_color)
        
        self.update_canvas_display()
    
    def draw_line(self, x1, y1, x2, y2):
        """رسم خط"""
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        if self.current_tool == "pencil":
            draw.line([(x1, y1), (x2, y2)], fill=self.current_color, width=self.brush_size)
        else:  # brush
            # برای قلم‌مو نرم، چندین نقطه می‌کشیم
            steps = max(abs(x2 - x1), abs(y2 - y1))
            if steps > 0:
                for i in range(steps + 1):
                    t = i / steps
                    x = int(x1 + (x2 - x1) * t)
                    y = int(y1 + (y2 - y1) * t)
                    radius = self.brush_size // 2
                    draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill=self.current_color)
        
        self.update_canvas_display()
    
    def spray_point(self, x, y):
        """اسپری نقطه"""
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        radius = self.brush_size
        for _ in range(self.brush_size * 2):
            angle = random.random() * 2 * math.pi
            distance = random.random() * radius
            px = int(x + distance * math.cos(angle))
            py = int(y + distance * math.sin(angle))
            if 0 <= px < self.canvas_width and 0 <= py < self.canvas_height:
                layer["image"].putpixel((px, py), self.current_color)
        
        self.update_canvas_display()
    
    def spray_line(self, x1, y1, x2, y2):
        """اسپری خط"""
        steps = max(abs(x2 - x1), abs(y2 - y1))
        if steps > 0:
            for i in range(steps + 1):
                t = i / steps
                x = int(x1 + (x2 - x1) * t)
                y = int(y1 + (y2 - y1) * t)
                self.spray_point(x, y)
    
    def erase_point(self, x, y):
        """پاک کردن نقطه"""
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        radius = self.brush_size // 2
        draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill="#ffffff")
        
        self.update_canvas_display()
    
    def erase_line(self, x1, y1, x2, y2):
        """پاک کردن خط"""
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        draw.line([(x1, y1), (x2, y2)], fill="#ffffff", width=self.brush_size)
        
        self.update_canvas_display()
    
    def erase_color_point(self, x, y):
        """پاک کردن رنگ نقطه"""
        layer = self.layers[self.active_layer_index]
        
        try:
            target_color = layer["image"].getpixel((int(x), int(y)))
            if target_color == self.current_color:
                radius = self.brush_size // 2
                for px in range(int(x) - radius, int(x) + radius + 1):
                    for py in range(int(y) - radius, int(y) + radius + 1):
                        if 0 <= px < self.canvas_width and 0 <= py < self.canvas_height:
                            if layer["image"].getpixel((px, py)) == target_color:
                                layer["image"].putpixel((px, py), "#ffffff")
                
                self.update_canvas_display()
        except:
            pass
    
    def erase_color_line(self, x1, y1, x2, y2):
        """پاک کردن رنگ خط"""
        steps = max(abs(x2 - x1), abs(y2 - y1))
        if steps > 0:
            for i in range(steps + 1):
                t = i / steps
                x = int(x1 + (x2 - x1) * t)
                y = int(y1 + (y2 - y1) * t)
                self.erase_color_point(x, y)
    
    def spray_can_point(self, x, y):
        """اسپری قوطی"""
        layer = self.layers[self.active_layer_index]
        
        radius = self.brush_size
        density = self.brush_size // 3
        
        for _ in range(density):
            angle = random.random() * 2 * math.pi
            distance = random.random() * radius
            px = int(x + distance * math.cos(angle))
            py = int(y + distance * math.sin(angle))
            if 0 <= px < self.canvas_width and 0 <= py < self.canvas_height:
                layer["image"].putpixel((px, py), self.current_color)
        
        self.update_canvas_display()
    
    def spray_can_line(self, x1, y1, x2, y2):
        """اسپری قوطی خط"""
        steps = max(abs(x2 - x1), abs(y2 - y1))
        if steps > 0:
            for i in range(steps + 1):
                t = i / steps
                x = int(x1 + (x2 - x1) * t)
                y = int(y1 + (y2 - y1) * t)
                self.spray_can_point(x, y)
    
    def start_selection(self, x, y):
        """شروع انتخاب"""
        self.drawing = True
        self.selection_start = (x, y)
        self.selection_end = (x, y)
        
        # پاک کردن انتخاب قبلی
        self.canvas.delete("selection")
        
        if self.current_tool == "rectangle_select":
            self.selection_rect = self.canvas.create_rectangle(
                x, y, x, y,
                outline="blue",
                width=2,
                dash=(5, 5),
                tags="selection"
            )
        elif self.current_tool == "freeform_select":
            self.selection_points = [(x, y)]
            self.selection_rect = self.canvas.create_polygon(
                x, y, x, y,
                outline="blue",
                width=2,
                dash=(5, 5),
                fill="",
                tags="selection"
            )
    
    def update_selection(self, x, y):
        """به‌روزرسانی انتخاب"""
        if not self.drawing:
            return
        
        self.selection_end = (x, y)
        
        if self.current_tool == "rectangle_select":
            self.canvas.coords(
                self.selection_rect,
                self.selection_start[0], self.selection_start[1],
                x, y
            )
        elif self.current_tool == "freeform_select":
            self.selection_points.append((x, y))
            flat_points = [coord for point in self.selection_points for coord in point]
            self.canvas.coords(self.selection_rect, *flat_points)
    
    def finalize_selection(self, x, y):
        """پایان انتخاب"""
        if not self.drawing:
            return
        
        self.selection_end = (x, y)
        self.selection_active = True
        
        # محاسبه ناحیه انتخاب شده
        x1 = min(self.selection_start[0], x)
        y1 = min(self.selection_start[1], y)
        x2 = max(self.selection_start[0], x)
        y2 = max(self.selection_start[1], y)
        
        self.selected_area = {
            "x1": int(x1),
            "y1": int(y1),
            "x2": int(x2),
            "y2": int(y2),
            "image": None
        }
        
        # ذخیره تصویر ناحیه انتخاب شده
        if 0 <= self.active_layer_index < len(self.layers):
            layer = self.layers[self.active_layer_index]
            self.selected_area["image"] = layer["image"].crop((x1, y1, x2, y2))
    
    def clear_selection(self):
        """پاک کردن انتخاب"""
        self.selection_active = False
        self.selected_area = None
        self.canvas.delete("selection")
    
    def start_curve(self, x, y):
        """شروع منحنی"""
        self.curve_points = [(x, y)]
        self.drawing = True
        
        # نمایش نقطه اول
        self.canvas.create_oval(x-2, y-2, x+2, y+2, fill=self.current_color, tags="curve")
    
    def add_curve_point(self, x, y):
        """افزودن نقطه به منحنی"""
        self.curve_points.append((x, y))
        
        # نمایش نقطه
        self.canvas.create_oval(x-2, y-2, x+2, y+2, fill=self.current_color, tags="curve")
        
        # اگر ۳ نقطه داریم، منحنی را رسم کن
        if len(self.curve_points) >= 3:
            self.draw_curve()
            self.curve_points = []
            self.canvas.delete("curve")
            self.drawing = False
    
    def draw_curve(self):
        """رسم منحنی"""
        if len(self.curve_points) < 3:
            return
        
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        # رسم منحنی بزیه درجه ۲
        for i in range(100):
            t = i / 100
            # فرمول منحنی بزیه
            x = (1-t)**2 * self.curve_points[0][0] + 2*(1-t)*t * self.curve_points[1][0] + t**2 * self.curve_points[2][0]
            y = (1-t)**2 * self.curve_points[0][1] + 2*(1-t)*t * self.curve_points[1][1] + t**2 * self.curve_points[2][1]
            
            if i > 0:
                draw.line([(last_x, last_y), (x, y)], fill=self.current_color, width=self.brush_size)
            
            last_x, last_y = x, y
        
        self.update_canvas_display()
    
    def start_polygon(self, x, y):
        """شروع چندضلعی"""
        self.polygon_points = [(x, y)]
        self.drawing = True
        
        # نمایش نقطه اول
        self.canvas.create_oval(x-3, y-3, x+3, y+3, fill=self.current_color, outline=self.current_color, tags="polygon")
    
    def add_polygon_point(self, x, y):
        """افزودن نقطه به چندضلعی"""
        last_point = self.polygon_points[-1]
        self.polygon_points.append((x, y))
        
        # نمایش خط و نقطه
        self.canvas.create_line(last_point[0], last_point[1], x, y, fill=self.current_color, width=self.brush_size, tags="polygon")
        self.canvas.create_oval(x-3, y-3, x+3, y+3, fill=self.current_color, outline=self.current_color, tags="polygon")
        
        # اگر نزدیک نقطه اول هستیم، چندضلعی را ببند
        if len(self.polygon_points) >= 3:
            first_point = self.polygon_points[0]
            distance = math.sqrt((x - first_point[0])**2 + (y - first_point[1])**2)
            if distance < 10:
                self.draw_polygon()
                self.polygon_points = []
                self.canvas.delete("polygon")
                self.drawing = False
    
    def draw_polygon(self):
        """رسم چندضلعی"""
        if len(self.polygon_points) < 3:
            return
        
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        draw.polygon(self.polygon_points, outline=self.current_color, width=self.brush_size)
        
        self.update_canvas_display()
    
    def preview_shape(self, x, y):
        """پیش‌نمایش شکل"""
        if not self.drawing:
            return
        
        # پاک کردن پیش‌نمایش قبلی
        self.canvas.delete("preview")
        
        x1, y1 = self.selection_start
        x2, y2 = x, y
        
        if self.current_tool == "line":
            self.canvas.create_line(x1, y1, x2, y2, fill=self.current_color, width=self.brush_size, tags="preview")
        elif self.current_tool == "rectangle":
            self.canvas.create_rectangle(x1, y1, x2, y2, outline=self.current_color, width=self.brush_size, tags="preview")
        elif self.current_tool == "rounded_rectangle":
            radius = min(abs(x2-x1), abs(y2-y1)) // 4
            self.canvas.create_round_rectangle(x1, y1, x2, y2, radius=radius, outline=self.current_color, width=self.brush_size, tags="preview")
        elif self.current_tool == "ellipse":
            self.canvas.create_oval(x1, y1, x2, y2, outline=self.current_color, width=self.brush_size, tags="preview")
        elif self.current_tool == "triangle":
            points = [x1, y2, (x1+x2)//2, y1, x2, y2]
            self.canvas.create_polygon(points, outline=self.current_color, width=self.brush_size, tags="preview")
        elif self.current_tool == "star":
            points = self.calculate_star_points(x1, y1, x2, y2)
            self.canvas.create_polygon(points, outline=self.current_color, width=self.brush_size, tags="preview")
        elif self.current_tool == "arrow":
            self.canvas.create_line(x1, y1, x2, y2, fill=self.current_color, width=self.brush_size, arrow=tk.LAST, tags="preview")
        elif self.current_tool == "callout":
            # ایجاد کال‌اوت ساده
            self.canvas.create_rectangle(x1, y1, x2, y2, outline=self.current_color, width=self.brush_size, tags="preview")
            # اضافه کردن دم کال‌اوت
            mid_x = (x1 + x2) // 2
            self.canvas.create_polygon([mid_x, y2, mid_x-10, y2+20, mid_x+10, y2+20], fill=self.current_color, outline=self.current_color, tags="preview")
    
    def finalize_shape(self, x, y):
        """پایان رسم شکل"""
        if not self.drawing:
            return
        
        # پاک کردن پیش‌نمایش
        self.canvas.delete("preview")
        
        x1, y1 = self.selection_start
        x2, y2 = x, y
        
        layer = self.layers[self.active_layer_index]
        draw = ImageDraw.Draw(layer["image"])
        
        if self.current_tool == "line":
            draw.line([(x1, y1), (x2, y2)], fill=self.current_color, width=self.brush_size)
        elif self.current_tool == "rectangle":
            draw.rectangle([x1, y1, x2, y2], outline=self.current_color, width=self.brush_size)
        elif self.current_tool == "rounded_rectangle":
            radius = min(abs(x2-x1), abs(y2-y1)) // 4
            # PIL مستقیماً از مستطیل گرد پشتیبانی نمی‌کند، بنابراین از راه‌حل جایگزین استفاده می‌کنیم
            draw.rectangle([x1, y1, x2, y2], outline=self.current_color, width=self.brush_size)
        elif self.current_tool == "ellipse":
            draw.ellipse([x1, y1, x2, y2], outline=self.current_color, width=self.brush_size)
        elif self.current_tool == "triangle":
            points = [(x1, y2), ((x1+x2)//2, y1), (x2, y2)]
            draw.polygon(points, outline=self.current_color, width=self.brush_size)
        elif self.current_tool == "star":
            points = self.calculate_star_points(x1, y1, x2, y2)
            draw.polygon(points, outline=self.current_color, width=self.brush_size)
        elif self.current_tool == "arrow":
            draw.line([(x1, y1), (x2, y2)], fill=self.current_color, width=self.brush_size)
            # اضافه کردن سر فلش (ساده)
            angle = math.atan2(y2-y1, x2-x1)
            arrow_size = self.brush_size * 3
            arrow_points = [
                (x2, y2),
                (x2 - arrow_size * math.cos(angle - math.pi/6), y2 - arrow_size * math.sin(angle - math.pi/6)),
                (x2 - arrow_size * math.cos(angle + math.pi/6), y2 - arrow_size * math.sin(angle + math.pi/6))
            ]
            draw.polygon(arrow_points, fill=self.current_color)
        elif self.current_tool == "callout":
            draw.rectangle([x1, y1, x2, y2], outline=self.current_color, width=self.brush_size)
            # اضافه کردن دم کال‌اوت
            mid_x = (x1 + x2) // 2
            draw.polygon([(mid_x, y2), (mid_x-10, y2+20), (mid_x+10, y2+20)], fill=self.current_color, outline=self.current_color)
        
        self.update_canvas_display()
    
    def calculate_star_points(self, x1, y1, x2, y2):
        """محاسبه نقاط ستاره"""
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2
        outer_radius = min(abs(x2 - x1), abs(y2 - y1)) // 2
        inner_radius = outer_radius // 2
        
        points = []
        for i in range(10):
            angle = i * math.pi / 5
            radius = outer_radius if i % 2 == 0 else inner_radius
            points.append(cx + radius * math.cos(angle))
            points.append(cy + radius * math.sin(angle))
        
        return points
    
    def start_text(self, x, y):
        """شروع متن"""
        # ایجاد ویجت متن
        text_widget = tk.Text(
            self.canvas,
            height=1,
            width=20,
            font=(self.font_var.get(), self.font_size_var.get()),
            bg="white",
            fg=self.current_color,
            relief=tk.FLAT,
            wrap=tk.WORD
        )
        
        # اعمال سبک‌ها
        if self.bold_var.get():
            text_widget.config(font=(self.font_var.get(), self.font_size_var.get(), "bold"))
        if self.italic_var.get():
            current_font = text_widget.cget("font")
            text_widget.config(font=(current_font[0], current_font[1], "italic"))
        if self.underline_var.get():
            # در Tkinter متن، زیرخط به صورت جداگانه کنترل می‌شود
            pass
        
        # ایجاد پنجره روی بوم
        text_window = self.canvas.create_window(x, y, window=text_widget, anchor="nw", tags="text_widget")
        
        # ذخیره ویجت
        self.text_widgets.append({
            "widget": text_widget,
            "window": text_window,
            "x": x,
            "y": y,
            "font": self.font_var.get(),
            "size": self.font_size_var.get(),
            "bold": self.bold_var.get(),
            "italic": self.italic_var.get(),
            "underline": self.underline_var.get(),
            "color": self.current_color
        })
        
        text_widget.focus_set()
        text_widget.bind("<FocusOut>", lambda e, tw=text_widget: self.finalize_text(tw))
        text_widget.bind("<Return>", lambda e, tw=text_widget: self.finalize_text(tw))
    
    def finalize_text(self, text_widget):
        """پایان متن"""
        for text_data in self.text_widgets:
            if text_data["widget"] == text_widget:
                text = text_widget.get("1.0", tk.END).strip()
                if text:
                    # رسم متن روی لایه
                    layer = self.layers[self.active_layer_index]
                    draw = ImageDraw.Draw(layer["image"])
                    
                    # ایجاد فونت
                    font_style = ""
                    if text_data["bold"]:
                        font_style += "bold "
                    if text_data["italic"]:
                        font_style += "italic "
                    
                    try:
                        font_obj = ImageFont.truetype("arial.ttf", text_data["size"])
                    except:
                        font_obj = ImageFont.load_default()
                    
                    draw.text((text_data["x"], text_data["y"]), text, fill=text_data["color"], font=font_obj)
                
                # حذف ویجت
                self.canvas.delete(text_data["window"])
                text_widget.destroy()
                self.text_widgets.remove(text_data)
                self.update_canvas_display()
                self.save_state()
                break
    
    def fill_area(self, x, y):
        """پر کردن ناحیه"""
        try:
            layer = self.layers[self.active_layer_index]
            target_color = layer["image"].getpixel((int(x), int(y)))
            
            if target_color != self.current_color:
                ImageDraw.floodfill(
                    layer["image"],
                    (int(x), int(y)),
                    self.current_color,
                    thresh=self.fill_tolerance
                )
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            print(f"Error filling area: {e}")
    
    def pick_color(self, x, y):
        """انتخاب رنگ از تصویر"""
        try:
            layer = self.layers[self.active_layer_index]
            color = layer["image"].getpixel((int(x), int(y)))
            if isinstance(color, tuple):
                if len(color) == 3:
                    color_str = f"#{color[0]:02x}{color[1]:02x}{color[2]:02x}"
                elif len(color) == 4:
                    color_str = f"#{color[0]:02x}{color[1]:02x}{color[2]:02x}"
                else:
                    color_str = "#000000"
            else:
                color_str = f"#{color:02x}{color:02x}{color:02x}"
            
            self.set_foreground_color(color_str)
        except:
            pass
    
    def update_canvas_display(self):
        """به‌روزرسانی نمایش بوم"""
        self.canvas.delete("image")
        
        if not self.layers:
            return
        
        # ترکیب لایه‌های قابل مشاهده
        combined_image = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
        
        for layer in self.layers:
            if layer["visible"]:
                # اعمال شفافیت
                if layer["opacity"] < 100:
                    alpha = layer["opacity"] / 100.0
                    layer_copy = layer["image"].copy().convert("RGBA")
                    alpha_data = [(int(r), int(g), int(b), int(a * alpha)) for r, g, b, a in layer_copy.getdata()]
                    layer_copy.putdata(alpha_data)
                    combined_image = Image.alpha_composite(combined_image, layer_copy)
                else:
                    combined_image = Image.alpha_composite(combined_image, layer["image"].convert("RGBA"))
        
        # تبدیل به PhotoImage
        self.tk_image = ImageTk.PhotoImage(combined_image.convert("RGB"))
        self.canvas.create_image(0, 0, anchor="nw", image=self.tk_image, tags="image")
        
        # نمایش شبکه اگر فعال باشد
        if self.show_grid:
            self.draw_grid()
    
    def draw_grid(self):
        """رسم شبکه"""
        self.canvas.delete("grid")
        
        grid_color = self.grid_color
        size = self.grid_size
        
        # خطوط عمودی
        for x in range(0, self.canvas_width, size):
            self.canvas.create_line(x, 0, x, self.canvas_height, fill=grid_color, width=1, tags="grid")
        
        # خطوط افقی
        for y in range(0, self.canvas_height, size):
            self.canvas.create_line(0, y, self.canvas_width, y, fill=grid_color, width=1, tags="grid")
    
    def update_rulers(self):
        """به‌روزرسانی خط‌کش‌ها"""
        if not hasattr(self, 'horizontal_ruler') or not self.show_rulers:
            return
        
        # خط‌کش افقی
        self.horizontal_ruler.delete("all")
        self.horizontal_ruler.config(width=self.canvas_width)
        
        for x in range(0, self.canvas_width, 50):
            self.horizontal_ruler.create_line(x, 20, x, 30, fill="black", width=1)
            if x % 100 == 0:
                self.horizontal_ruler.create_text(x+5, 10, text=str(x), font=("Arial", 8), anchor="nw")
        
        # خط‌کش عمودی
        self.vertical_ruler.delete("all")
        self.vertical_ruler.config(height=self.canvas_height)
        
        for y in range(0, self.canvas_height, 50):
            self.vertical_ruler.create_line(20, y, 30, y, fill="black", width=1)
            if y % 100 == 0:
                self.vertical_ruler.create_text(5, y+5, text=str(y), font=("Arial", 8), anchor="nw")
    
    def update_cursor_position(self, event):
        """به‌روزرسانی موقعیت مکان‌نما"""
        x = int(self.canvas.canvasx(event.x))
        y = int(self.canvas.canvasy(event.y))
        
        if 0 <= x < self.canvas_width and 0 <= y < self.canvas_height:
            self.coords_label.config(text=f"X: {x}, Y: {y}")
            
            # نمایش رنگ پیکسل
            try:
                layer = self.layers[self.active_layer_index]
                color = layer["image"].getpixel((x, y))
                if isinstance(color, tuple):
                    if len(color) >= 3:
                        self.color_label.config(text=f"RGB: {color[0]},{color[1]},{color[2]}")
                else:
                    self.color_label.config(text=f"Gray: {color}")
            except:
                pass
    
    def mouse_wheel_zoom(self, event):
        """بزرگنمایی با چرخ ماوس"""
        if event.delta > 0:
            self.zoom_in()
        else:
            self.zoom_out()
    
    def right_click_menu(self, event):
        """منوی کلیک راست"""
        menu = tk.Menu(self.root, tearoff=0)
        
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        
        if self.selection_active and self.point_in_selection(x, y):
            menu.add_command(label="Cut", command=self.cut)
            menu.add_command(label="Copy", command=self.copy)
            menu.add_command(label="Delete", command=self.delete_selection)
            menu.add_separator()
            menu.add_command(label="Crop to Selection", command=self.crop_to_selection)
            menu.add_separator()
        
        menu.add_command(label="Paste", command=self.paste)
        menu.add_separator()
        menu.add_command(label="Select All", command=self.select_all)
        menu.add_command(label="Deselect", command=self.deselect)
        menu.add_separator()
        menu.add_command(label="Pick Color", command=lambda: self.pick_color(x, y))
        
        menu.tk_popup(event.x_root, event.y_root)
    
    def point_in_selection(self, x, y):
        """بررسی آیا نقطه در ناحیه انتخاب شده است"""
        if not self.selected_area:
            return False
        
        return (self.selected_area["x1"] <= x <= self.selected_area["x2"] and
                self.selected_area["y1"] <= y <= self.selected_area["y2"])
    
    def key_press(self, event):
        """کنترل رویدادهای صفحه کلید"""
        # کنترل تغییر اندازه قلم با [ و ]
        if event.keysym == "bracketleft":
            self.decrease_brush_size()
        elif event.keysym == "bracketright":
            self.increase_brush_size()
        
        # کنترل حرکت در حالت انتخاب
        if self.selection_active and event.keysym in ["Up", "Down", "Left", "Right"]:
            self.move_selection(event.keysym)
    
    def move_selection(self, direction):
        """جابه‌جایی ناحیه انتخاب شده"""
        if not self.selected_area:
            return
        
        dx, dy = 0, 0
        if direction == "Up":
            dy = -1
        elif direction == "Down":
            dy = 1
        elif direction == "Left":
            dx = -1
        elif direction == "Right":
            dx = 1
        
        # به‌روزرسانی مختصات
        self.selected_area["x1"] += dx
        self.selected_area["y1"] += dy
        self.selected_area["x2"] += dx
        self.selected_area["y2"] += dy
        
        # به‌روزرسانی نمایش
        self.canvas.coords(
            self.selection_rect,
            self.selected_area["x1"], self.selected_area["y1"],
            self.selected_area["x2"], self.selected_area["y2"]
        )
    
    def save_state(self):
        """ذخیره حالت فعلی برای undo"""
        # ذخیره کپی از تمام لایه‌ها
        state = []
        for layer in self.layers:
            state.append({
                "name": layer["name"],
                "image": layer["image"].copy(),
                "visible": layer["visible"],
                "opacity": layer["opacity"],
                "locked": layer["locked"]
            })
        
        self.undo_stack.append(state)
        
        # پاک کردن redo stack
        self.redo_stack.clear()
    
    def undo(self):
        """بازگردانی"""
        if len(self.undo_stack) > 1:
            # ذخیره حالت فعلی در redo
            self.redo_stack.append(self.undo_stack.pop())
            
            # بازیابی حالت قبلی
            prev_state = self.undo_stack[-1]
            self.layers = []
            for layer_state in prev_state:
                self.layers.append({
                    "name": layer_state["name"],
                    "image": layer_state["image"].copy(),
                    "visible": layer_state["visible"],
                    "opacity": layer_state["opacity"],
                    "locked": layer_state["locked"]
                })
            
            self.update_canvas_display()
    
    def redo(self):
        """انجام مجدد"""
        if self.redo_stack:
            # بازیابی حالت بعدی
            next_state = self.redo_stack.pop()
            self.undo_stack.append(next_state)
            
            self.layers = []
            for layer_state in next_state:
                self.layers.append({
                    "name": layer_state["name"],
                    "image": layer_state["image"].copy(),
                    "visible": layer_state["visible"],
                    "opacity": layer_state["opacity"],
                    "locked": layer_state["locked"]
                })
            
            self.update_canvas_display()
    
    def new_image_dialog(self):
        """ایجاد تصویر جدید"""
        if self.check_unsaved_changes():
            dialog = tk.Toplevel(self.root)
            dialog.title(self.lang.get_text("new_image"))
            dialog.geometry("400x300")
            dialog.transient(self.root)
            dialog.grab_set()
            
            # عرض
            tk.Label(dialog, text=self.lang.get_text("width")).pack(pady=10)
            width_var = tk.IntVar(value=1200)
            width_spin = tk.Spinbox(dialog, from_=1, to=10000, textvariable=width_var, width=10)
            width_spin.pack()
            
            # ارتفاع
            tk.Label(dialog, text=self.lang.get_text("height")).pack(pady=10)
            height_var = tk.IntVar(value=700)
            height_spin = tk.Spinbox(dialog, from_=1, to=10000, textvariable=height_var, width=10)
            height_spin.pack()
            
            # رنگ پس‌زمینه
            tk.Label(dialog, text=self.lang.get_text("background")).pack(pady=10)
            bg_var = tk.StringVar(value="white")
            bg_frame = tk.Frame(dialog)
            bg_frame.pack()
            
            tk.Radiobutton(bg_frame, text=self.lang.get_text("white"), variable=bg_var, value="white").pack(side=tk.LEFT, padx=5)
            tk.Radiobutton(bg_frame, text=self.lang.get_text("transparent_bg"), variable=bg_var, value="transparent").pack(side=tk.LEFT, padx=5)
            tk.Radiobutton(bg_frame, text=self.lang.get_text("custom_color"), variable=bg_var, value="custom").pack(side=tk.LEFT, padx=5)
            
            def create_image():
                width = width_var.get()
                height = height_var.get()
                bg = bg_var.get()
                
                if bg == "white":
                    bg_color = "white"
                elif bg == "transparent":
                    bg_color = (255, 255, 255, 0)
                else:  # custom
                    color = colorchooser.askcolor(title="Choose Background Color")
                    if color[1]:
                        bg_color = color[1]
                    else:
                        bg_color = "white"
                
                # ایجاد تصویر جدید
                self.canvas_width = width
                self.canvas_height = height
                self.canvas.config(width=width, height=height, scrollregion=(0, 0, width, height))
                
                self.image = Image.new("RGBA" if bg == "transparent" else "RGB", (width, height), bg_color)
                self.original_image = self.image.copy()
                
                # بازنشانی لایه‌ها
                self.layers = [{
                    "name": "Background",
                    "image": self.image.copy(),
                    "visible": True,
                    "opacity": 100,
                    "locked": False
                }]
                self.active_layer_index = 0
                
                # بازنشانی تاریخچه
                self.undo_stack.clear()
                self.redo_stack.clear()
                self.save_state()
                
                # به‌روزرسانی نمایش
                self.update_canvas_display()
                self.image_size_label.config(text=f"{width} × {height} px")
                
                dialog.destroy()
            
            tk.Button(dialog, text="Create", command=create_image, width=10).pack(pady=20)
            tk.Button(dialog, text="Cancel", command=dialog.destroy, width=10).pack()
    
    def open_file_dialog(self):
        """باز کردن فایل"""
        if self.check_unsaved_changes():
            file_path = filedialog.askopenfilename(
                title=self.lang.get_text("open"),
                filetypes=[
                    ("All Image Files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff *.webp"),
                    ("PNG Files", "*.png"),
                    ("JPEG Files", "*.jpg *.jpeg"),
                    ("Bitmap Files", "*.bmp"),
                    ("GIF Files", "*.gif"),
                    ("TIFF Files", "*.tiff"),
                    ("WebP Files", "*.webp"),
                    ("All Files", "*.*")
                ]
            )
            
            if file_path:
                self.open_file(file_path)
    
    def open_file(self, file_path):
        """باز کردن فایل"""
        try:
            image = Image.open(file_path)
            
            # تبدیل به RGB اگر لازم باشد
            if image.mode not in ["RGB", "RGBA"]:
                image = image.convert("RGB")
            
            self.canvas_width, self.canvas_height = image.size
            self.canvas.config(width=self.canvas_width, height=self.canvas_height, scrollregion=(0, 0, self.canvas_width, self.canvas_height))
            
            self.image = image
            self.original_image = image.copy()
            
            # بازنشانی لایه‌ها
            self.layers = [{
                "name": "Background",
                "image": self.image.copy(),
                "visible": True,
                "opacity": 100,
                "locked": False
            }]
            self.active_layer_index = 0
            
            # بازنشانی تاریخچه
            self.undo_stack.clear()
            self.redo_stack.clear()
            self.save_state()
            
            # به‌روزرسانی نمایش
            self.update_canvas_display()
            self.image_size_label.config(text=f"{self.canvas_width} × {self.canvas_height} px")
            
            # اضافه کردن به فایل‌های اخیر
            if file_path not in self.recent_files:
                self.recent_files.insert(0, file_path)
                if len(self.recent_files) > self.max_recent_files:
                    self.recent_files.pop()
                self.save_recent_files()
            
        except Exception as e:
            messagebox.showerror(self.lang.get_text("error_opening"), str(e))
    
    def check_unsaved_changes(self):
        """بررسی تغییرات ذخیره نشده"""
        # این یک بررسی ساده است
        # در نسخه واقعی، باید تغییرات واقعی را بررسی کنید
        return True
    
    def save_file(self):
        """ذخیره فایل"""
        if hasattr(self, 'current_file') and self.current_file:
            try:
                # ترکیب لایه‌ها
                if len(self.layers) == 1:
                    image_to_save = self.layers[0]["image"]
                else:
                    image_to_save = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
                    for layer in self.layers:
                        if layer["visible"]:
                            image_to_save = Image.alpha_composite(image_to_save, layer["image"].convert("RGBA"))
                
                image_to_save.save(self.current_file)
                messagebox.showinfo(self.lang.get_text("save"), self.lang.get_text("file_saved"))
            except Exception as e:
                messagebox.showerror(self.lang.get_text("error_saving"), str(e))
        else:
            self.save_as_file()
    
    def save_as_file(self):
        """ذخیره با نام جدید"""
        file_path = filedialog.asksaveasfilename(
            title=self.lang.get_text("save_as"),
            defaultextension=".png",
            filetypes=[
                ("PNG Files", "*.png"),
                ("JPEG Files", "*.jpg"),
                ("Bitmap Files", "*.bmp"),
                ("GIF Files", "*.gif"),
                ("TIFF Files", "*.tiff"),
                ("WebP Files", "*.webp"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            self.current_file = file_path
            self.save_file()
    
    def export_image(self):
        """صدور تصویر"""
        file_path = filedialog.asksaveasfilename(
            title=self.lang.get_text("export"),
            defaultextension=".png",
            filetypes=[
                ("PNG Files", "*.png"),
                ("JPEG Files", "*.jpg"),
                ("PDF Files", "*.pdf"),
                ("SVG Files", "*.svg"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            try:
                # ترکیب لایه‌ها
                if len(self.layers) == 1:
                    image_to_save = self.layers[0]["image"]
                else:
                    image_to_save = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
                    for layer in self.layers:
                        if layer["visible"]:
                            image_to_save = Image.alpha_composite(image_to_save, layer["image"].convert("RGBA"))
                
                image_to_save.save(file_path)
                messagebox.showinfo("Export", "Image exported successfully")
            except Exception as e:
                messagebox.showerror("Export Error", str(e))
    
    def print_preview(self):
        """پیش‌نمایش چاپ"""
        # ایجاد پنجره پیش‌نمایش چاپ
        preview_window = tk.Toplevel(self.root)
        preview_window.title(self.lang.get_text("print_preview"))
        preview_window.geometry("800x600")
        
        # ترکیب لایه‌ها برای چاپ
        if len(self.layers) == 1:
            print_image = self.layers[0]["image"]
        else:
            print_image = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
            for layer in self.layers:
                if layer["visible"]:
                    print_image = Image.alpha_composite(print_image, layer["image"].convert("RGBA"))
        
        # تبدیل به PhotoImage برای نمایش
        preview_image = ImageTk.PhotoImage(print_image.resize((600, 400), Image.Resampling.LANCZOS))
        
        # نمایش تصویر
        preview_label = tk.Label(preview_window, image=preview_image)
        preview_label.image = preview_image  # ذخیره مرجع
        preview_label.pack(pady=20)
        
        # اطلاعات چاپ
        info_frame = tk.Frame(preview_window)
        info_frame.pack(pady=10)
        
        tk.Label(info_frame, text=f"Size: {self.canvas_width} × {self.canvas_height} pixels").pack()
        tk.Label(info_frame, text="Paper: A4").pack()
        tk.Label(info_frame, text="Orientation: Portrait").pack()
        
        # دکمه‌ها
        button_frame = tk.Frame(preview_window)
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Print", command=self.print_file, width=10).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Page Setup", command=self.page_setup, width=10).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Close", command=preview_window.destroy, width=10).pack(side=tk.LEFT, padx=10)
    
    def print_file(self):
        """چاپ فایل"""
        try:
            # ترکیب لایه‌ها
            if len(self.layers) == 1:
                print_image = self.layers[0]["image"]
            else:
                print_image = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
                for layer in self.layers:
                    if layer["visible"]:
                        print_image = Image.alpha_composite(print_image, layer["image"].convert("RGBA"))
            
            # ذخیره موقت و چاپ
            temp_file = "temp_print.png"
            print_image.save(temp_file)
            os.startfile(temp_file, "print")
            
        except Exception as e:
            messagebox.showerror(self.lang.get_text("print_error"), str(e))
    
    def page_setup(self):
        """تنظیمات صفحه"""
        messagebox.showinfo(self.lang.get_text("page_setup"), "Page setup dialog would open here")
    
    def cut(self):
        """برش"""
        if self.selection_active and self.selected_area:
            self.copy()
            self.delete_selection()
    
    def copy(self):
        """کپی"""
        if self.selection_active and self.selected_area:
            try:
                # کپی ناحیه انتخاب شده به کلیپ‌بورد
                if self.selected_area["image"]:
                    self.clipboard_image = self.selected_area["image"]
                    self.root.clipboard_clear()
                    # در اینجا باید تصویر را به کلیپ‌بورد سیستم اضافه کنیم
                    # اما این کار در پایتون ساده نیست
                    messagebox.showinfo("Copy", "Selection copied to clipboard")
            except:
                pass
    
    def paste(self):
        """چسباندن"""
        try:
            if hasattr(self, 'clipboard_image'):
                # ایجاد لایه جدید برای تصویر چسبانده شده
                new_layer = {
                    "name": "Pasted Layer",
                    "image": self.clipboard_image.copy(),
                    "visible": True,
                    "opacity": 100,
                    "locked": False
                }
                self.layers.append(new_layer)
                self.active_layer_index = len(self.layers) - 1
                self.update_canvas_display()
                self.save_state()
        except:
            # تلاش برای چسباندن از کلیپ‌بورد سیستم
            try:
                clipboard_image = ImageGrab.grabclipboard()
                if clipboard_image:
                    new_layer = {
                        "name": "Pasted Layer",
                        "image": clipboard_image.copy(),
                        "visible": True,
                        "opacity": 100,
                        "locked": False
                    }
                    self.layers.append(new_layer)
                    self.active_layer_index = len(self.layers) - 1
                    self.update_canvas_display()
                    self.save_state()
            except Exception as e:
                print(f"Paste error: {e}")
    
    def paste_from(self):
        """چسباندن از فایل"""
        file_path = filedialog.askopenfilename(
            title="Paste From",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            try:
                image = Image.open(file_path)
                new_layer = {
                    "name": os.path.basename(file_path),
                    "image": image.copy(),
                    "visible": True,
                    "opacity": 100,
                    "locked": False
                }
                self.layers.append(new_layer)
                self.active_layer_index = len(self.layers) - 1
                self.update_canvas_display()
                self.save_state()
            except Exception as e:
                messagebox.showerror("Paste Error", str(e))
    
    def select_all(self):
        """انتخاب همه"""
        self.start_selection(0, 0)
        self.selection_end = (self.canvas_width, self.canvas_height)
        self.finalize_selection(self.canvas_width, self.canvas_height)
    
    def deselect(self):
        """لغو انتخاب"""
        self.clear_selection()
    
    def delete_selection(self):
        """حذف ناحیه انتخاب شده"""
        if self.selection_active and self.selected_area and 0 <= self.active_layer_index < len(self.layers):
            layer = self.layers[self.active_layer_index]
            draw = ImageDraw.Draw(layer["image"])
            
            # پاک کردن ناحیه
            draw.rectangle([
                self.selected_area["x1"], self.selected_area["y1"],
                self.selected_area["x2"], self.selected_area["y2"]
            ], fill="#ffffff")
            
            self.update_canvas_display()
            self.save_state()
            self.clear_selection()
    
    def crop_to_selection(self):
        """برش به انتخاب"""
        if self.selection_active and self.selected_area:
            x1, y1 = self.selected_area["x1"], self.selected_area["y1"]
            x2, y2 = self.selected_area["x2"], self.selected_area["y2"]
            
            # برش تمام لایه‌ها
            for i, layer in enumerate(self.layers):
                self.layers[i]["image"] = layer["image"].crop((x1, y1, x2, y2))
            
            # به‌روزرسانی اندازه بوم
            self.canvas_width = x2 - x1
            self.canvas_height = y2 - y1
            self.canvas.config(width=self.canvas_width, height=self.canvas_height, scrollregion=(0, 0, self.canvas_width, self.canvas_height))
            
            self.update_canvas_display()
            self.save_state()
            self.clear_selection()
            self.image_size_label.config(text=f"{self.canvas_width} × {self.canvas_height} px")
    
    def zoom_in(self):
        """بزرگنمایی"""
        if self.zoom_level < 16.0:  # حداکثر 1600%
            self.zoom_level *= 1.2
            self.update_zoom_display()
    
    def zoom_out(self):
        """کوچک‌نمایی"""
        if self.zoom_level > 0.1:  # حداقل 10%
            self.zoom_level /= 1.2
            self.update_zoom_display()
    
    def zoom_100(self):
        """بزرگنمایی 100%"""
        self.zoom_level = 1.0
        self.update_zoom_display()
    
    def zoom_fit(self):
        """تطبیق با صفحه"""
        # محاسبه بزرگنمایی مناسب برای نمایش کامل تصویر
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width > 0 and canvas_height > 0:
            scale_x = canvas_width / self.canvas_width
            scale_y = canvas_height / self.canvas_height
            self.zoom_level = min(scale_x, scale_y)
            self.update_zoom_display()
    
    def update_zoom_display(self):
        """به‌روزرسانی نمایش بزرگنمایی"""
        self.zoom_label.config(text=f"Zoom: {int(self.zoom_level*100)}%")
        # در اینجا می‌توانید منطق واقعی بزرگنمایی را پیاده‌سازی کنید
    
    def toggle_rulers(self):
        """تغییر وضعیت خط‌کش‌ها"""
        self.show_rulers = not self.show_rulers
        if self.show_rulers:
            self.create_rulers()
        else:
            if hasattr(self, 'horizontal_ruler'):
                self.horizontal_ruler.grid_remove()
                self.vertical_ruler.grid_remove()
                self.corner_canvas.grid_remove()
    
    def toggle_gridlines(self):
        """تغییر وضعیت خطوط شبکه"""
        self.show_grid = not self.show_grid
        self.update_canvas_display()
    
    def toggle_statusbar(self):
        """تغییر وضعیت نوار وضعیت"""
        self.show_statusbar = not self.show_statusbar
        if self.show_statusbar:
            self.status_bar.grid()
        else:
            self.status_bar.grid_remove()
    
    def toggle_fullscreen(self):
        """تغییر وضعیت تمام صفحه"""
        self.fullscreen = not self.fullscreen
        self.root.attributes("-fullscreen", self.fullscreen)
        
        if not self.fullscreen:
            self.root.geometry("1400x900")
    
    def exit_fullscreen(self):
        """خروج از حالت تمام صفحه"""
        if self.fullscreen:
            self.fullscreen = False
            self.root.attributes("-fullscreen", False)
            self.root.geometry("1400x900")
    
    def toggle_dark_mode(self):
        """تغییر وضعیت حالت تاریک"""
        self.dark_mode = not self.dark_mode
        self.apply_theme()
    
    def apply_theme(self):
        """اعمال تم"""
        if self.dark_mode:
            bg_color = "#2d2d2d"
            fg_color = "#ffffff"
            widget_bg = "#3d3d3d"
            widget_fg = "#ffffff"
            entry_bg = "#4d4d4d"
            entry_fg = "#ffffff"
        else:
            bg_color = "#f3f3f3"
            fg_color = "#000000"
            widget_bg = "#ffffff"
            widget_fg = "#000000"
            entry_bg = "#ffffff"
            entry_fg = "#000000"
        
        # اعمال رنگ به پنجره اصلی
        self.root.configure(bg=bg_color)
        
        # اعمال رنگ به ویجت‌ها
        for widget in [self.toolbar_frame, self.palette_frame, self.status_bar]:
            if widget:
                widget.configure(bg=bg_color)
        
        # اعمال رنگ به برچسب‌ها
        for label in [self.coords_label, self.image_size_label, self.zoom_label, self.color_label, self.tool_status_label]:
            if label:
                label.configure(bg=bg_color, fg=fg_color)
    
    def change_language(self, lang):
        """تغییر زبان"""
        if self.lang.set_language(lang):
            self.root.title(self.lang.get_text("app_title"))
            # در اینجا باید تمام متون رابط کاربری به‌روزرسانی شوند
            # برای سادگی، فقط عنوان پنجره به‌روزرسانی می‌شود
    
    def set_theme(self, theme):
        """تنظیم تم"""
        self.dark_mode = (theme == "dark")
        self.apply_theme()
    
    def show_preferences(self):
        """نمایش تنظیمات"""
        messagebox.showinfo(self.lang.get_text("preferences"), "Preferences dialog would open here")
    
    def show_brush_settings(self):
        """نمایش تنظیمات قلم‌مو"""
        messagebox.showinfo(self.lang.get_text("brush_settings"), "Brush settings dialog would open here")
    
    def show_grid_settings(self):
        """نمایش تنظیمات شبکه"""
        messagebox.showinfo(self.lang.get_text("grid_settings"), "Grid settings dialog would open here")
    
    def show_text_settings(self):
        """نمایش تنظیمات متن"""
        messagebox.showinfo(self.lang.get_text("text_settings"), "Text settings dialog would open here")
    
    def reset_settings(self):
        """بازنشانی تنظیمات"""
        if messagebox.askyesno("Reset Settings", "Are you sure you want to reset all settings to default?"):
            self.settings = self.load_settings()
            self.save_settings()
            messagebox.showinfo("Settings Reset", "Settings have been reset to default")
    
    def adjust_colors_dialog(self):
        """تنظیم رنگ‌ها"""
        dialog = tk.Toplevel(self.root)
        dialog.title(self.lang.get_text("adjust_colors"))
        dialog.geometry("400x500")
        
        # روشنایی
        tk.Label(dialog, text=self.lang.get_text("brightness")).pack(pady=5)
        brightness_var = tk.DoubleVar(value=1.0)
        brightness_scale = tk.Scale(dialog, from_=0.1, to=3.0, resolution=0.1, 
                                   orient=tk.HORIZONTAL, variable=brightness_var, length=300)
        brightness_scale.pack(pady=5)
        
        # کنتراست
        tk.Label(dialog, text=self.lang.get_text("contrast")).pack(pady=5)
        contrast_var = tk.DoubleVar(value=1.0)
        contrast_scale = tk.Scale(dialog, from_=0.1, to=3.0, resolution=0.1,
                                 orient=tk.HORIZONTAL, variable=contrast_var, length=300)
        contrast_scale.pack(pady=5)
        
        # اشباع
        tk.Label(dialog, text=self.lang.get_text("saturation")).pack(pady=5)
        saturation_var = tk.DoubleVar(value=1.0)
        saturation_scale = tk.Scale(dialog, from_=0.0, to=3.0, resolution=0.1,
                                   orient=tk.HORIZONTAL, variable=saturation_var, length=300)
        saturation_scale.pack(pady=5)
        
        def apply_adjustments():
            try:
                # اعمال تنظیمات روی لایه فعال
                if 0 <= self.active_layer_index < len(self.layers):
                    layer = self.layers[self.active_layer_index]
                    image = layer["image"]
                    
                    # روشنایی
                    enhancer = ImageEnhance.Brightness(image)
                    image = enhancer.enhance(brightness_var.get())
                    
                    # کنتراست
                    enhancer = ImageEnhance.Contrast(image)
                    image = enhancer.enhance(contrast_var.get())
                    
                    # اشباع (برای تصاویر رنگی)
                    if image.mode == "RGB":
                        enhancer = ImageEnhance.Color(image)
                        image = enhancer.enhance(saturation_var.get())
                    
                    # ذخیره تصویر اصلاح شده
                    layer["image"] = image
                    self.update_canvas_display()
                    self.save_state()
                
                dialog.destroy()
                messagebox.showinfo("Success", "Color adjustments applied")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to apply adjustments: {e}")
        
        tk.Button(dialog, text="Apply", command=apply_adjustments, width=15).pack(pady=20)
        tk.Button(dialog, text="Cancel", command=dialog.destroy, width=15).pack()
    
    def resize_image_dialog(self):
        """تغییر اندازه تصویر"""
        dialog = tk.Toplevel(self.root)
        dialog.title(self.lang.get_text("resize_image"))
        dialog.geometry("400x300")
        
        # واحد
        tk.Label(dialog, text="Units:").pack(pady=5)
        unit_var = tk.StringVar(value="pixels")
        unit_frame = tk.Frame(dialog)
        unit_frame.pack()
        
        tk.Radiobutton(unit_frame, text=self.lang.get_text("pixels_short"), variable=unit_var, value="pixels").pack(side=tk.LEFT, padx=5)
        tk.Radiobutton(unit_frame, text=self.lang.get_text("percentage"), variable=unit_var, value="percentage").pack(side=tk.LEFT, padx=5)
        
        # عرض
        tk.Label(dialog, text=self.lang.get_text("width")).pack(pady=5)
        width_var = tk.IntVar(value=self.canvas_width)
        width_spin = tk.Spinbox(dialog, from_=1, to=10000, textvariable=width_var, width=10)
        width_spin.pack()
        
        # ارتفاع
        tk.Label(dialog, text=self.lang.get_text("height")).pack(pady=10)
        height_var = tk.IntVar(value=self.canvas_height)
        height_spin = tk.Spinbox(dialog, from_=1, to=10000, textvariable=height_var, width=10)
        height_spin.pack()
        
        # حفظ نسبت ابعاد
        maintain_var = tk.BooleanVar(value=True)
        tk.Checkbutton(dialog, text=self.lang.get_text("maintain_aspect"), variable=maintain_var).pack(pady=10)
        
        def apply_resize():
            try:
                width = width_var.get()
                height = height_var.get()
                
                if unit_var.get() == "percentage":
                    width = int(self.canvas_width * width / 100)
                    height = int(self.canvas_height * height / 100)
                
                if maintain_var.get():
                    # محاسبه اندازه با حفظ نسبت
                    ratio = self.canvas_width / self.canvas_height
                    if width / height > ratio:
                        height = int(width / ratio)
                    else:
                        width = int(height * ratio)
                
                # تغییر اندازه تمام لایه‌ها
                for i, layer in enumerate(self.layers):
                    self.layers[i]["image"] = layer["image"].resize((width, height), Image.Resampling.LANCZOS)
                
                # به‌روزرسانی اندازه بوم
                self.canvas_width = width
                self.canvas_height = height
                self.canvas.config(width=width, height=height, scrollregion=(0, 0, width, height))
                
                self.update_canvas_display()
                self.save_state()
                self.image_size_label.config(text=f"{width} × {height} px")
                
                dialog.destroy()
                messagebox.showinfo("Success", "Image resized successfully")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to resize image: {e}")
        
        tk.Button(dialog, text="Apply", command=apply_resize, width=15).pack(pady=20)
        tk.Button(dialog, text="Cancel", command=dialog.destroy, width=15).pack()
    
    def rotate_image_dialog(self):
        """چرخش تصویر"""
        dialog = tk.Toplevel(self.root)
        dialog.title(self.lang.get_text("rotate_image"))
        dialog.geometry("300x200")
        
        # زاویه
        tk.Label(dialog, text=f"{self.lang.get_text('degrees')}:").pack(pady=10)
        angle_var = tk.IntVar(value=90)
        angle_spin = tk.Spinbox(dialog, from_=-360, to=360, textvariable=angle_var, width=10)
        angle_spin.pack()
        
        def apply_rotation():
            try:
                angle = angle_var.get()
                
                # چرخش تمام لایه‌ها
                for i, layer in enumerate(self.layers):
                    self.layers[i]["image"] = layer["image"].rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
                
                # به‌روزرسانی اندازه بوم
                self.canvas_width, self.canvas_height = self.layers[0]["image"].size
                self.canvas.config(width=self.canvas_width, height=self.canvas_height, 
                                 scrollregion=(0, 0, self.canvas_width, self.canvas_height))
                
                self.update_canvas_display()
                self.save_state()
                self.image_size_label.config(text=f"{self.canvas_width} × {self.canvas_height} px")
                
                dialog.destroy()
                messagebox.showinfo("Success", "Image rotated successfully")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to rotate image: {e}")
        
        button_frame = tk.Frame(dialog)
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="90° Left", command=lambda: [angle_var.set(-90), apply_rotation()]).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="90° Right", command=lambda: [angle_var.set(90), apply_rotation()]).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="180°", command=lambda: [angle_var.set(180), apply_rotation()]).pack(side=tk.LEFT, padx=5)
        
        tk.Button(dialog, text="Apply", command=apply_rotation, width=15).pack(pady=10)
        tk.Button(dialog, text="Cancel", command=dialog.destroy, width=15).pack()
    
    def crop_image_dialog(self):
        """برش تصویر"""
        messagebox.showinfo(self.lang.get_text("crop"), "Use selection tools to select area, then choose Crop to Selection from menu")
    
    def apply_filter(self, filter_type):
        """اعمال فیلتر"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                layer["image"] = layer["image"].filter(filter_type)
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply filter: {e}")
    
    def apply_gaussian_blur(self):
        """اعمال تاری گاوسی"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                layer["image"] = layer["image"].filter(ImageFilter.GaussianBlur(radius=2))
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply blur: {e}")
    
    def apply_oil_paint(self):
        """اعمال افکت رنگ روغن"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                # این یک افکت ساده است
                layer["image"] = layer["image"].filter(ImageFilter.SMOOTH_MORE)
                layer["image"] = layer["image"].filter(ImageFilter.EDGE_ENHANCE_MORE)
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply oil paint effect: {e}")
    
    def apply_watercolor(self):
        """اعمال افکت آبرنگ"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                # این یک افکت ساده است
                layer["image"] = layer["image"].filter(ImageFilter.SMOOTH_MORE)
                layer["image"] = layer["image"].filter(ImageFilter.CONTOUR)
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply watercolor effect: {e}")
    
    def add_shadow_effect(self):
        """افزودن سایه"""
        messagebox.showinfo(self.lang.get_text("shadow"), "Shadow effect dialog would open here")
    
    def add_glow_effect(self):
        """افزودن درخشش"""
        messagebox.showinfo(self.lang.get_text("glow"), "Glow effect dialog would open here")
    
    def apply_sepia(self):
        """اعمال افکت سپیا"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                image = layer["image"].convert("RGB")
                
                # تبدیل به سپیا
                width, height = image.size
                pixels = image.load()
                
                for py in range(height):
                    for px in range(width):
                        r, g, b = pixels[px, py]
                        
                        tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                        tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                        tb = int(0.272 * r + 0.534 * g + 0.131 * b)
                        
                        pixels[px, py] = (min(255, tr), min(255, tg), min(255, tb))
                
                layer["image"] = image
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply sepia effect: {e}")
    
    def apply_posterize(self):
        """اعمال پوستریزه"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                layer["image"] = ImageOps.posterize(layer["image"], 4)
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply posterize: {e}")
    
    def apply_solarize(self):
        """اعمال سولاریزه"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                layer["image"] = ImageOps.solarize(layer["image"], threshold=128)
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply solarize: {e}")
    
    def invert_colors(self):
        """معکوس کردن رنگ‌ها"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                if layer["image"].mode == "RGBA":
                    # برای تصاویر با شفافیت
                    r, g, b, a = layer["image"].split()
                    rgb_image = Image.merge("RGB", (r, g, b))
                    inverted_image = ImageOps.invert(rgb_image)
                    r2, g2, b2 = inverted_image.split()
                    layer["image"] = Image.merge("RGBA", (r2, g2, b2, a))
                else:
                    layer["image"] = ImageOps.invert(layer["image"])
                
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to invert colors: {e}")
    
    def convert_grayscale(self):
        """تبدیل به خاکستری"""
        try:
            if 0 <= self.active_layer_index < len(self.layers):
                layer = self.layers[self.active_layer_index]
                if layer["image"].mode == "RGBA":
                    # برای تصاویر با شفافیت
                    r, g, b, a = layer["image"].split()
                    rgb_image = Image.merge("RGB", (r, g, b))
                    gray_image = ImageOps.grayscale(rgb_image)
                    layer["image"] = Image.merge("RGBA", (gray_image, gray_image, gray_image, a))
                else:
                    layer["image"] = ImageOps.grayscale(layer["image"])
                
                self.update_canvas_display()
                self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to convert to grayscale: {e}")
    
    def add_new_layer(self):
        """افزودن لایه جدید"""
        new_layer = {
            "name": f"Layer {len(self.layers) + 1}",
            "image": Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 0)),
            "visible": True,
            "opacity": 100,
            "locked": False
        }
        self.layers.append(new_layer)
        self.active_layer_index = len(self.layers) - 1
        self.update_canvas_display()
    
    def duplicate_layer(self):
        """تکثیر لایه"""
        if 0 <= self.active_layer_index < len(self.layers):
            layer = self.layers[self.active_layer_index]
            new_layer = {
                "name": f"{layer['name']} Copy",
                "image": layer["image"].copy(),
                "visible": True,
                "opacity": layer["opacity"],
                "locked": False
            }
            self.layers.insert(self.active_layer_index + 1, new_layer)
            self.active_layer_index += 1
            self.update_canvas_display()
    
    def delete_layer(self):
        """حذف لایه"""
        if len(self.layers) > 1 and 0 <= self.active_layer_index < len(self.layers):
            if messagebox.askyesno("Delete Layer", f"Delete layer '{self.layers[self.active_layer_index]['name']}'?"):
                del self.layers[self.active_layer_index]
                self.active_layer_index = min(self.active_layer_index, len(self.layers) - 1)
                self.update_canvas_display()
    
    def merge_down(self):
        """ادغام با لایه زیرین"""
        if self.active_layer_index > 0 and self.active_layer_index < len(self.layers):
            upper_layer = self.layers[self.active_layer_index]
            lower_layer = self.layers[self.active_layer_index - 1]
            
            # ترکیب دو لایه
            combined = Image.alpha_composite(lower_layer["image"].convert("RGBA"), upper_layer["image"].convert("RGBA"))
            lower_layer["image"] = combined
            
            # حذف لایه بالایی
            del self.layers[self.active_layer_index]
            self.active_layer_index -= 1
            
            self.update_canvas_display()
            self.save_state()
    
    def merge_visible(self):
        """ادغام لایه‌های قابل مشاهده"""
        visible_layers = [layer for layer in self.layers if layer["visible"]]
        
        if len(visible_layers) <= 1:
            return
        
        # ایجاد تصویر پایه
        base_image = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
        
        # ترکیب تمام لایه‌های قابل مشاهده
        for layer in visible_layers:
            base_image = Image.alpha_composite(base_image, layer["image"].convert("RGBA"))
        
        # جایگزینی لایه‌های قابل مشاهده با لایه ترکیبی
        new_layer = {
            "name": "Merged Layer",
            "image": base_image,
            "visible": True,
            "opacity": 100,
            "locked": False
        }
        
        # حذف لایه‌های قابل مشاهده
        self.layers = [layer for layer in self.layers if not layer["visible"]]
        
        # افزودن لایه ترکیبی
        self.layers.append(new_layer)
        self.active_layer_index = len(self.layers) - 1
        
        self.update_canvas_display()
        self.save_state()
    
    def flatten_image(self):
        """تخت کردن تصویر (ادغام تمام لایه‌ها)"""
        if len(self.layers) <= 1:
            return
        
        if messagebox.askyesno("Flatten Image", "Flatten all layers? This cannot be undone."):
            self.merge_visible()
            
            # اگر لایه‌های غیرقابل مشاهده باقی مانده‌اند
            if len(self.layers) > 1:
                base_image = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
                
                for layer in self.layers:
                    if layer["visible"]:
                        base_image = Image.alpha_composite(base_image, layer["image"].convert("RGBA"))
                
                # جایگزینی تمام لایه‌ها
                self.layers = [{
                    "name": "Background",
                    "image": base_image.convert("RGB"),
                    "visible": True,
                    "opacity": 100,
                    "locked": False
                }]
                self.active_layer_index = 0
                
                self.update_canvas_display()
                self.save_state()
    
    def show_help(self):
        """نمایش راهنما"""
        help_window = tk.Toplevel(self.root)
        help_window.title(f"{self.lang.get_text('help_contents')} - Paint Professional")
        help_window.geometry("800x600")
        
        # نوار ابزار راهنما
        help_toolbar = tk.Frame(help_window)
        help_toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(help_toolbar, text="Contents").pack(side=tk.LEFT, padx=2)
        tk.Button(help_toolbar, text="Index").pack(side=tk.LEFT, padx=2)
        tk.Button(help_toolbar, text="Search").pack(side=tk.LEFT, padx=2)
        
        # محتوای راهنما
        help_text = tk.Text(help_window, wrap=tk.WORD, padx=10, pady=10)
        help_text.insert("1.0", self.lang.get_text("help_text"))
        help_text.config(state=tk.DISABLED)
        
        scrollbar = tk.Scrollbar(help_window, command=help_text.yview)
        help_text.config(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        help_text.pack(fill=tk.BOTH, expand=True)
        
        # دکمه‌های پایین
        button_frame = tk.Frame(help_window)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(button_frame, text="Close", command=help_window.destroy).pack(side=tk.RIGHT)
    
    def show_tutorial(self):
        """نمایش آموزش"""
        tutorial_window = tk.Toplevel(self.root)
        tutorial_window.title(self.lang.get_text("tutorial"))
        tutorial_window.geometry("600x400")
        
        content = """Paint Professional Tutorial

Welcome to Paint Professional!

This tutorial will help you get started:

1. Basic Drawing:
   • Select a tool from the toolbar
   • Choose colors from the palette
   • Click and drag to draw

2. Working with Layers:
   • Create new layers for complex artwork
   • Adjust layer opacity for transparency effects
   • Reorder layers by dragging

3. Advanced Features:
   • Use selection tools to edit specific areas
   • Apply filters and effects from the Image menu
   • Adjust colors and brightness

4. Tips and Tricks:
   • Use Ctrl+Z to undo mistakes
   • Right-click for quick access to tools
   • Use the grid for precise alignment

For more detailed help, see the Help Contents."""
        
        text_widget = tk.Text(tutorial_window, wrap=tk.WORD, padx=20, pady=20)
        text_widget.insert("1.0", content)
        text_widget.config(state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        tk.Button(tutorial_window, text="Close", command=tutorial_window.destroy, width=10).pack(pady=10)
    
    def check_for_updates(self):
        """بررسی به‌روزرسانی‌ها"""
        messagebox.showinfo(self.lang.get_text("check_updates"), "Checking for updates...\n\nYou have the latest version.")
    
    def show_about(self):
        """نمایش اطلاعات برنامه"""
        about_window = tk.Toplevel(self.root)
        about_window.title(self.lang.get_text("about"))
        about_window.geometry("500x500")
        about_window.resizable(False, False)
        
        # قاب اصلی
        main_frame = tk.Frame(about_window, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # لوگو/آیکون
        logo_frame = tk.Frame(main_frame)
        logo_frame.pack(pady=10)
        
        # ایجاد یک آیکون ساده
        try:
            logo_img = Image.new('RGB', (64, 64), color='#0078d4')
            logo_draw = ImageDraw.Draw(logo_img)
            logo_draw.rectangle([16, 16, 48, 48], fill='#ffffff')
            logo_draw.ellipse([20, 20, 44, 44], fill='#0078d4')
            logo_photo = ImageTk.PhotoImage(logo_img)
            
            logo_label = tk.Label(logo_frame, image=logo_photo)
            logo_label.image = logo_photo
            logo_label.pack()
        except:
            pass
        
        # عنوان
        title_label = tk.Label(
            main_frame,
            text="Paint Windows 11 - Professional Edition",
            font=("Segoe UI", 16, "bold")
        )
        title_label.pack(pady=10)
        
        # نسخه
        version_label = tk.Label(
            main_frame,
            text=self.lang.get_text("version"),
            font=("Segoe UI", 10)
        )
        version_label.pack()
        
        # کپی‌رایت
        copyright_label = tk.Label(
            main_frame,
            text=self.lang.get_text("copyright"),
            font=("Segoe UI", 9)
        )
        copyright_label.pack(pady=5)
        
        # جداکننده
        tk.Frame(main_frame, height=2, bg="#cccccc").pack(fill=tk.X, pady=10)
        
        # متن درباره
        about_text = tk.Text(
            main_frame,
            wrap=tk.WORD,
            height=12,
            padx=10,
            pady=10,
            font=("Segoe UI", 9)
        )
        about_text.insert("1.0", self.lang.get_text("about_text"))
        about_text.config(state=tk.DISABLED)
        about_text.pack(fill=tk.BOTH, expand=True)
        
        # جداکننده
        tk.Frame(main_frame, height=2, bg="#cccccc").pack(fill=tk.X, pady=10)
        
        # لینک‌ها
        links_frame = tk.Frame(main_frame)
        links_frame.pack(pady=10)
        
        def open_instagram():
            webbrowser.open("https://instagram.com/hessamedien")
        
        def open_github():
            webbrowser.open("https://github.com/hessamedien")
        
        instagram_btn = tk.Button(
            links_frame,
            text="📷 " + self.lang.get_text("instagram"),
            command=open_instagram,
            fg="blue",
            cursor="hand2",
            relief=tk.FLAT,
            font=("Segoe UI", 9)
        )
        instagram_btn.pack(side=tk.LEFT, padx=10)
        
        github_btn = tk.Button(
            links_frame,
            text="🐙 GitHub",
            command=open_github,
            fg="blue",
            cursor="hand2",
            relief=tk.FLAT,
            font=("Segoe UI", 9)
        )
        github_btn.pack(side=tk.LEFT, padx=10)
        
        # دکمه بستن
        tk.Button(
            main_frame,
            text="Close",
            command=about_window.destroy,
            width=10
        ).pack(pady=10)
    
    def start_autosave(self):
        """شروع ذخیره خودکار"""
        if self.autosave_enabled and self.autosave_interval > 0:
            self.autosave_running = True
            self.autosave_thread = threading.Thread(target=self.autosave_worker, daemon=True)
            self.autosave_thread.start()
    
    def autosave_worker(self):
        """کارگر ذخیره خودکار"""
        while self.autosave_running:
            time.sleep(self.autosave_interval)
            self.perform_autosave()
    
    def perform_autosave(self):
        """انجام ذخیره خودکار"""
        try:
            autosave_dir = "autosave"
            if not os.path.exists(autosave_dir):
                os.makedirs(autosave_dir)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            autosave_file = os.path.join(autosave_dir, f"autosave_{timestamp}.png")
            
            # ترکیب لایه‌ها
            if len(self.layers) == 1:
                image_to_save = self.layers[0]["image"]
            else:
                image_to_save = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
                for layer in self.layers:
                    if layer["visible"]:
                        image_to_save = Image.alpha_composite(image_to_save, layer["image"].convert("RGBA"))
            
            image_to_save.save(autosave_file)
            
            # حفظ فقط آخرین ۵ ذخیره خودکار
            autosave_files = sorted([f for f in os.listdir(autosave_dir) if f.startswith("autosave_")])
            if len(autosave_files) > 5:
                for old_file in autosave_files[:-5]:
                    os.remove(os.path.join(autosave_dir, old_file))
                    
        except Exception as e:
            print(f"Autosave error: {e}")
    
    def exit_app(self):
        """خروج از برنامه"""
        if messagebox.askyesno(self.lang.get_text("exit"), self.lang.get_text("confirm_exit")):
            self.save_file()
        
        # توقف ذخیره خودکار
        self.autosave_running = False
        
        # ذخیره تنظیمات
        self.save_settings()
        
        self.root.quit()
    
    def run(self):
        """اجرای برنامه"""
        self.root.mainloop()

# وارد کردن ماژول‌های لازم
import random

if __name__ == "__main__":
    try:
        app = ProfessionalPaint()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        traceback.print_exc()
        messagebox.showerror("Startup Error", f"Failed to start application:\n{str(e)}")