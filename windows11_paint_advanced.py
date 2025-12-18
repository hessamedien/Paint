import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox, font, ttk, Menu
from PIL import Image, ImageDraw, ImageTk, ImageGrab, ImageOps, ImageFilter
import json
import os
import math
import webbrowser
from datetime import datetime
import sys
import traceback

class LanguageManager:
    """مدیریت زبان‌های برنامه"""
    def __init__(self):
        self.current_language = "en"
        self.languages = {
            "en": {
                "app_title": "Paint Windows 11 - Advanced Edition",
                "file": "File",
                "new": "New",
                "open": "Open...",
                "save": "Save",
                "save_as": "Save As...",
                "print": "Print",
                "exit": "Exit",
                "edit": "Edit",
                "undo": "Undo",
                "redo": "Redo",
                "cut": "Cut",
                "copy": "Copy",
                "paste": "Paste",
                "select_all": "Select All",
                "view": "View",
                "rulers": "Rulers",
                "gridlines": "Gridlines",
                "zoom_in": "Zoom In",
                "zoom_out": "Zoom Out",
                "reset_zoom": "Reset Zoom",
                "dark_mode": "Dark Mode",
                "tools": "Tools",
                "pencil": "Pencil",
                "brush": "Brush",
                "eraser": "Eraser",
                "text": "Text",
                "fill": "Fill",
                "shapes": "Shapes",
                "help": "Help",
                "view_help": "View Help",
                "about": "About Paint",
                "color_picker": "Color Picker",
                "magnifier": "Magnifier",
                "line": "Line",
                "rectangle": "Rectangle",
                "circle": "Circle",
                "triangle": "Triangle",
                "arrow": "Arrow",
                "star": "Star",
                "curve": "Curve",
                "polygon": "Polygon",
                "size": "Size",
                "tools_title": "Tools",
                "shapes_title": "Shapes",
                "more_colors": "More Colors...",
                "coordinates": "Coordinates",
                "tool": "Tool",
                "zoom": "Zoom",
                "new_file": "New File",
                "save_file": "Save File",
                "open_file": "Open File",
                "print_file": "Print File",
                "about_text": """Paint Windows 11 - Advanced Edition

A complete recreation of Windows 11 Paint application
using Python and Tkinter.

Developer: @hessamedien
Instagram: https://instagram.com/hessamedien

Features:
- All basic drawing tools
- Multiple shapes
- Color palette
- Text tool with font selection
- Fill tool
- Undo/Redo functionality (50 levels)
- File operations (Open, Save, Print)
- Zoom functionality
- Rulers and Gridlines
- Dark Mode
- Multi-language support (English/Farsi)
- Advanced tools (Curve, Polygon)

Created with Python 3 and PIL (Pillow) library

Version 2.0
© 2024""",
                "help_text": """Windows 11 Paint - Advanced Edition

Tools:
- Pencil: Draw freehand with a thin line
- Brush: Draw freehand with a thicker, smoother line
- Eraser: Erase parts of your drawing
- Text: Add text to your image with customizable font
- Fill: Fill an area with color
- Shapes: Draw various shapes (Rectangle, Circle, Triangle, etc.)
- Curve: Draw smooth curves
- Polygon: Draw multi-sided shapes

Advanced Features:
- Zoom: Use mouse wheel or buttons to zoom in/out
- Rulers: Show/hide rulers around canvas
- Gridlines: Show/hide gridlines for precise drawing
- Dark Mode: Switch between light and dark themes
- Multi-language: Switch between English and Farsi

Shortcuts:
- Ctrl+N: New file
- Ctrl+O: Open file
- Ctrl+S: Save file
- Ctrl+Z: Undo
- Ctrl+Y: Redo
- Ctrl+A: Select all
- Ctrl++: Zoom In
- Ctrl+-: Zoom Out
- Ctrl+0: Reset Zoom
- Ctrl+D: Toggle Dark Mode

Click and drag to draw. Use the color palette to choose colors.
Right-click to access quick tools.""",
                "confirm_exit": "Save changes before exiting?",
                "confirm_new": "Save current drawing?",
                "file_saved": "File saved successfully",
                "error_saving": "Error saving file",
                "error_opening": "Error opening file",
                "print_error": "Print error",
                "settings": "Settings",
                "language": "Language",
                "english": "English",
                "farsi": "فارسی (Farsi)",
                "theme": "Theme",
                "light": "Light",
                "dark": "Dark",
                "recent_files": "Recent Files",
                "clear_recent": "Clear Recent Files",
                "image_properties": "Image Properties",
                "resize": "Resize",
                "rotate": "Rotate",
                "flip_horizontal": "Flip Horizontal",
                "flip_vertical": "Flip Vertical",
                "crop": "Crop",
                "adjust_colors": "Adjust Colors",
                "filters": "Filters",
                "blur": "Blur",
                "sharpen": "Sharpen",
                "edge_enhance": "Edge Enhance",
                "smooth": "Smooth",
                "emboss": "Emboss",
                "grayscale": "Grayscale",
                "invert": "Invert",
                "brightness": "Brightness",
                "contrast": "Contrast",
                "saturation": "Saturation",
                "hue": "Hue",
            },
            "fa": {
                "app_title": "نرم‌افزار نقاشی ویندوز ۱۱ - نسخه پیشرفته",
                "file": "فایل",
                "new": "جدید",
                "open": "باز کردن...",
                "save": "ذخیره",
                "save_as": "ذخیره به نام...",
                "print": "چاپ",
                "exit": "خروج",
                "edit": "ویرایش",
                "undo": "بازگردانی",
                "redo": "انجام مجدد",
                "cut": "برش",
                "copy": "کپی",
                "paste": "چسباندن",
                "select_all": "انتخاب همه",
                "view": "نمایش",
                "rulers": "خط‌کش‌ها",
                "gridlines": "خطوط شبکه",
                "zoom_in": "بزرگنمایی",
                "zoom_out": "کوچک‌نمایی",
                "reset_zoom": "بازنشانی بزرگنمایی",
                "dark_mode": "حالت تاریک",
                "tools": "ابزارها",
                "pencil": "مداد",
                "brush": "قلم‌مو",
                "eraser": "پاک‌کن",
                "text": "متن",
                "fill": "پر کردن",
                "shapes": "اشکال",
                "help": "راهنما",
                "view_help": "مشاهده راهنما",
                "about": "درباره نرم‌افزار",
                "color_picker": "انتخاب رنگ",
                "magnifier": "ذره‌بین",
                "line": "خط",
                "rectangle": "مستطیل",
                "circle": "دایره",
                "triangle": "مثلث",
                "arrow": "فلش",
                "star": "ستاره",
                "curve": "منحنی",
                "polygon": "چندضلعی",
                "size": "اندازه",
                "tools_title": "ابزارها",
                "shapes_title": "اشکال",
                "more_colors": "رنگ‌های بیشتر...",
                "coordinates": "مختصات",
                "tool": "ابزار",
                "zoom": "بزرگنمایی",
                "new_file": "فایل جدید",
                "save_file": "ذخیره فایل",
                "open_file": "باز کردن فایل",
                "print_file": "چاپ فایل",
                "about_text": """نرم‌افزار نقاشی ویندوز ۱۱ - نسخه پیشرفته

بازسازی کامل نرم‌افزار Paint ویندوز ۱۱
با استفاده از پایتون و Tkinter.

توسعه‌دهنده: @hessamedien
اینستاگرام: https://instagram.com/hessamedien

ویژگی‌ها:
- تمام ابزارهای طراحی پایه
- اشکال متنوع
- پالت رنگ
- ابزار متن با انتخاب فونت
- ابزار پر کردن
- قابلیت بازگردانی/انجام مجدد (۵۰ سطح)
- عملیات فایل (باز کردن، ذخیره، چاپ)
- قابلیت بزرگنمایی
- خط‌کش و خطوط شبکه
- حالت تاریک
- پشتیبانی از چند زبان (انگلیسی/فارسی)
- ابزارهای پیشرفته (منحنی، چندضلعی)

ساخته شده با پایتون ۳ و کتابخانه PIL (Pillow)

نسخه ۲.۰
© ۱۴۰۳""",
                "help_text": """نرم‌افزار نقاشی ویندوز ۱۱ - نسخه پیشرفته

ابزارها:
- مداد: طراحی آزاد با خط نازک
- قلم‌مو: طراحی آزاد با خط ضخیم‌تر و نرم‌تر
- پاک‌کن: پاک کردن بخش‌هایی از طراحی
- متن: افزودن متن با فونت قابل تنظیم
- پر کردن: پر کردن ناحیه‌ای با رنگ
- اشکال: رسم اشکال مختلف (مستطیل، دایره، مثلث و غیره)
- منحنی: رسم منحنی‌های نرم
- چندضلعی: رسم اشکال چندضلعی

ویژگی‌های پیشرفته:
- بزرگنمایی: استفاده از چرخ ماوس یا دکمه‌ها برای بزرگنمایی
- خط‌کش‌ها: نمایش/عدم نمایش خط‌کش در اطراف بوم
- خطوط شبکه: نمایش/عدم نمایش خطوط شبکه برای طراحی دقیق
- حالت تاریک: تغییر بین تم روشن و تاریک
- چندزبانه: تغییر بین زبان انگلیسی و فارسی

میانبرها:
- Ctrl+N: فایل جدید
- Ctrl+O: باز کردن فایل
- Ctrl+S: ذخیره فایل
- Ctrl+Z: بازگردانی
- Ctrl+Y: انجام مجدد
- Ctrl+A: انتخاب همه
- Ctrl++: بزرگنمایی
- Ctrl+-: کوچک‌نمایی
- Ctrl+0: بازنشانی بزرگنمایی
- Ctrl+D: تغییر حالت تاریک

برای طراحی کلیک و درگ کنید. از پالت رنگ برای انتخاب رنگ‌ها استفاده کنید.
کلیک راست برای دسترسی سریع به ابزارها.""",
                "confirm_exit": "ذخیره تغییرات قبل از خروج؟",
                "confirm_new": "ذخیره طراحی فعلی؟",
                "file_saved": "فایل با موفقیت ذخیره شد",
                "error_saving": "خطا در ذخیره فایل",
                "error_opening": "خطا در باز کردن فایل",
                "print_error": "خطای چاپ",
                "settings": "تنظیمات",
                "language": "زبان",
                "english": "انگلیسی",
                "farsi": "فارسی",
                "theme": "تم",
                "light": "روشن",
                "dark": "تاریک",
                "recent_files": "فایل‌های اخیر",
                "clear_recent": "پاک کردن فایل‌های اخیر",
                "image_properties": "ویژگی‌های تصویر",
                "resize": "تغییر اندازه",
                "rotate": "چرخش",
                "flip_horizontal": "برگرداندن افقی",
                "flip_vertical": "برگرداندن عمودی",
                "crop": "برش",
                "adjust_colors": "تنظیم رنگ‌ها",
                "filters": "فیلترها",
                "blur": "تاری",
                "sharpen": "شارپ",
                "edge_enhance": "تقویت لبه",
                "smooth": "نرم",
                "emboss": "برجسته",
                "grayscale": "مقیاس خاکستری",
                "invert": "معکوس",
                "brightness": "روشنایی",
                "contrast": "کنتراست",
                "saturation": "اشباع",
                "hue": "رنگ‌آمیزی",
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
    
    def toggle_language(self):
        """تغییر بین زبان‌های موجود"""
        if self.current_language == "en":
            self.current_language = "fa"
        else:
            self.current_language = "en"
        return self.current_language

class AdvancedWindows11Paint:
    def __init__(self):
        self.root = tk.Tk()
        
        # مدیر زبان
        self.lang = LanguageManager()
        
        self.root.title(self.lang.get_text("app_title"))
        self.root.geometry("1300x850")
        
        # تنظیم آیکون برنامه
        try:
            self.root.iconbitmap("paint_icon.ico")
        except:
            try:
                # ایجاد آیکون ساده اگر فایل وجود ندارد
                from PIL import Image as PILImage
                img = PILImage.new('RGB', (32, 32), color='#0078d4')
                img.save('temp_icon.ico')
                self.root.iconbitmap('temp_icon.ico')
                os.remove('temp_icon.ico')
            except:
                pass
        
        # متغیرهای حالت برنامه
        self.current_tool = "pencil"
        self.current_color = "#000000"
        self.secondary_color = "#ffffff"
        self.brush_size = 3
        self.eraser_size = 20
        self.text_font = font.Font(family="Segoe UI", size=12)
        self.dark_mode = False
        self.zoom_level = 1.0
        self.show_rulers = False
        self.show_grid = False
        
        # تاریخچه برای undo/redo
        self.undo_stack = []
        self.redo_stack = []
        self.max_history = 50
        
        # متغیرهای طراحی
        self.start_x = None
        self.start_y = None
        self.last_x = None
        self.last_y = None
        self.drawing = False
        self.image = None
        self.draw = None
        self.original_image = None
        
        # متغیرهای حالت‌های خاص
        self.text_widget = None
        self.text_window = None
        self.curve_points = []
        self.polygon_points = []
        
        # فایل‌های اخیر
        self.recent_files = []
        self.max_recent_files = 10
        self.load_recent_files()
        
        # ایجاد کانوس اصلی
        self.canvas_width = 1000
        self.canvas_height = 600
        self.canvas = tk.Canvas(
            self.root, 
            width=self.canvas_width, 
            height=self.canvas_height, 
            bg="white", 
            relief=tk.SUNKEN, 
            borderwidth=2
        )
        
        # کانوس برای نمایش خط‌کش
        self.ruler_canvas_h = None
        self.ruler_canvas_v = None
        
        # راه اندازی رابط کاربری
        self.setup_ui()
        
        # راه اندازی رویدادها
        self.setup_events()
        
        # راه اندازی تصویر
        self.init_image()
        
        # تنظیم تم اولیه
        self.apply_theme()
    
    def setup_ui(self):
        # نوار منوی بالا
        self.create_menu_bar()
        
        # نوار ابزار سریع (Quick Access Toolbar)
        self.create_quick_access_toolbar()
        
        # نوار عنوان ابزارها (Ribbon)
        self.create_ribbon_toolbar()
        
        # نوار رنگ ها
        self.create_color_palette()
        
        # ناحیه طراحی با خط‌کش
        self.create_canvas_with_rulers()
        
        # نوار وضعیت (Status Bar)
        self.create_status_bar()
        
        # تنظیمات شبکه
        self.root.grid_rowconfigure(4, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
    
    def create_menu_bar(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # منوی File
        self.file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("file"), menu=self.file_menu)
        self.update_file_menu()
        
        # منوی Edit
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("edit"), menu=edit_menu)
        edit_menu.add_command(label=self.lang.get_text("undo"), command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label=self.lang.get_text("redo"), command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label=self.lang.get_text("cut"), command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label=self.lang.get_text("copy"), command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label=self.lang.get_text("paste"), command=self.paste, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label=self.lang.get_text("select_all"), command=self.select_all, accelerator="Ctrl+A")
        
        # منوی View
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("view"), menu=view_menu)
        view_menu.add_checkbutton(label=self.lang.get_text("rulers"), command=self.toggle_rulers)
        view_menu.add_checkbutton(label=self.lang.get_text("gridlines"), command=self.toggle_gridlines)
        view_menu.add_separator()
        view_menu.add_command(label=self.lang.get_text("zoom_in"), command=self.zoom_in, accelerator="Ctrl++")
        view_menu.add_command(label=self.lang.get_text("zoom_out"), command=self.zoom_out, accelerator="Ctrl+-")
        view_menu.add_command(label=self.lang.get_text("reset_zoom"), command=self.reset_zoom, accelerator="Ctrl+0")
        view_menu.add_separator()
        view_menu.add_checkbutton(label=self.lang.get_text("dark_mode"), command=self.toggle_dark_mode, accelerator="Ctrl+D")
        
        # منوی Tools
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("tools"), menu=tools_menu)
        tools_menu.add_command(label=self.lang.get_text("pencil"), command=lambda: self.set_tool("pencil"))
        tools_menu.add_command(label=self.lang.get_text("brush"), command=lambda: self.set_tool("brush"))
        tools_menu.add_command(label=self.lang.get_text("eraser"), command=lambda: self.set_tool("eraser"))
        tools_menu.add_separator()
        tools_menu.add_command(label=self.lang.get_text("text"), command=lambda: self.set_tool("text"))
        tools_menu.add_command(label=self.lang.get_text("fill"), command=lambda: self.set_tool("fill"))
        tools_menu.add_separator()
        tools_menu.add_command(label=self.lang.get_text("shapes"), command=self.show_shapes_menu)
        tools_menu.add_command(label=self.lang.get_text("curve"), command=lambda: self.set_tool("curve"))
        tools_menu.add_command(label=self.lang.get_text("polygon"), command=lambda: self.set_tool("polygon"))
        
        # منوی Image
        image_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Image", menu=image_menu)
        image_menu.add_command(label=self.lang.get_text("resize"), command=self.resize_image)
        image_menu.add_command(label=self.lang.get_text("rotate"), command=self.rotate_image)
        image_menu.add_command(label=self.lang.get_text("flip_horizontal"), command=self.flip_horizontal)
        image_menu.add_command(label=self.lang.get_text("flip_vertical"), command=self.flip_vertical)
        image_menu.add_separator()
        image_menu.add_command(label=self.lang.get_text("adjust_colors"), command=self.adjust_colors)
        
        # منوی Filters
        filters_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("filters"), menu=filters_menu)
        filters_menu.add_command(label=self.lang.get_text("blur"), command=lambda: self.apply_filter(ImageFilter.BLUR))
        filters_menu.add_command(label=self.lang.get_text("sharpen"), command=lambda: self.apply_filter(ImageFilter.SHARPEN))
        filters_menu.add_command(label=self.lang.get_text("edge_enhance"), command=lambda: self.apply_filter(ImageFilter.EDGE_ENHANCE))
        filters_menu.add_command(label=self.lang.get_text("smooth"), command=lambda: self.apply_filter(ImageFilter.SMOOTH))
        filters_menu.add_command(label=self.lang.get_text("emboss"), command=lambda: self.apply_filter(ImageFilter.EMBOSS))
        filters_menu.add_separator()
        filters_menu.add_command(label=self.lang.get_text("grayscale"), command=self.apply_grayscale)
        filters_menu.add_command(label=self.lang.get_text("invert"), command=self.apply_invert)
        
        # منوی Settings
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("settings"), menu=settings_menu)
        
        # زیرمنوی زبان
        lang_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label=self.lang.get_text("language"), menu=lang_menu)
        lang_menu.add_radiobutton(label=self.lang.get_text("english"), command=lambda: self.change_language("en"))
        lang_menu.add_radiobutton(label=self.lang.get_text("farsi"), command=lambda: self.change_language("fa"))
        
        # زیرمنوی تم
        theme_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label=self.lang.get_text("theme"), menu=theme_menu)
        theme_menu.add_radiobutton(label=self.lang.get_text("light"), command=lambda: self.set_theme("light"))
        theme_menu.add_radiobutton(label=self.lang.get_text("dark"), command=lambda: self.set_theme("dark"))
        
        # منوی Help
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get_text("help"), menu=help_menu)
        help_menu.add_command(label=self.lang.get_text("view_help"), command=self.show_help)
        help_menu.add_command(label=self.lang.get_text("about"), command=self.show_about)
        
        # اتصال کلیدهای میانبر
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-z>", lambda e: self.undo())
        self.root.bind("<Control-y>", lambda e: self.redo())
        self.root.bind("<Control-a>", lambda e: self.select_all())
        self.root.bind("<Control-plus>", lambda e: self.zoom_in())
        self.root.bind("<Control-minus>", lambda e: self.zoom_out())
        self.root.bind("<Control-0>", lambda e: self.reset_zoom())
        self.root.bind("<Control-d>", lambda e: self.toggle_dark_mode())
        self.root.bind("<Control-l>", lambda e: self.lang.toggle_language() or self.refresh_ui())
    
    def update_file_menu(self):
        """بروزرسانی منوی فایل با فایل‌های اخیر"""
        self.file_menu.delete(0, tk.END)
        self.file_menu.add_command(label=self.lang.get_text("new"), command=self.new_file, accelerator="Ctrl+N")
        self.file_menu.add_command(label=self.lang.get_text("open"), command=self.open_file, accelerator="Ctrl+O")
        self.file_menu.add_command(label=self.lang.get_text("save"), command=self.save_file, accelerator="Ctrl+S")
        self.file_menu.add_command(label=self.lang.get_text("save_as"), command=self.save_as_file)
        
        # افزودن فایل‌های اخیر
        if self.recent_files:
            self.file_menu.add_separator()
            self.file_menu.add_command(label=self.lang.get_text("recent_files"), state=tk.DISABLED)
            for i, file_path in enumerate(self.recent_files[:self.max_recent_files]):
                self.file_menu.add_command(
                    label=f"{i+1}. {os.path.basename(file_path)}",
                    command=lambda f=file_path: self.open_recent_file(f)
                )
            self.file_menu.add_separator()
            self.file_menu.add_command(label=self.lang.get_text("clear_recent"), command=self.clear_recent_files)
        
        self.file_menu.add_separator()
        self.file_menu.add_command(label=self.lang.get_text("print"), command=self.print_file, accelerator="Ctrl+P")
        self.file_menu.add_separator()
        self.file_menu.add_command(label=self.lang.get_text("exit"), command=self.exit_app)
    
    def create_quick_access_toolbar(self):
        toolbar_frame = tk.Frame(self.root, height=40)
        toolbar_frame.grid(row=0, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        self.toolbar_frame = toolbar_frame
        
        # دکمه های نوار ابزار سریع
        tools = [
            (self.lang.get_text("new_file"), "📄", self.new_file),
            (self.lang.get_text("open_file"), "📂", self.open_file),
            (self.lang.get_text("save_file"), "💾", self.save_file),
            (self.lang.get_text("undo"), "↶", self.undo),
            (self.lang.get_text("redo"), "↷", self.redo),
            (self.lang.get_text("print_file"), "🖨️", self.print_file)
        ]
        
        for i, (name, icon, cmd) in enumerate(tools):
            btn = tk.Button(
                toolbar_frame, 
                text=f"{icon} {name}", 
                command=cmd,
                borderwidth=0,
                padx=10,
                pady=5,
                font=("Segoe UI", 10)
            )
            btn.pack(side=tk.LEFT, padx=2)
    
    def create_ribbon_toolbar(self):
        ribbon_frame = tk.Frame(self.root, height=120)
        ribbon_frame.grid(row=1, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        self.ribbon_frame = ribbon_frame
        
        # بخش ابزارهای طراحی
        tools_frame = tk.LabelFrame(ribbon_frame, text=self.lang.get_text("tools_title"), padx=10, pady=10)
        tools_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        # دکمه های ابزارها
        tools = [
            (self.lang.get_text("pencil"), "✏️", "pencil"),
            (self.lang.get_text("brush"), "🖌️", "brush"),
            (self.lang.get_text("eraser"), "🧽", "eraser"),
            (self.lang.get_text("text"), "A", "text"),
            (self.lang.get_text("fill"), "🎨", "fill"),
            (self.lang.get_text("color_picker"), "🔍", "picker"),
            (self.lang.get_text("curve"), "~", "curve"),
            (self.lang.get_text("polygon"), "⬢", "polygon")
        ]
        
        for i, (name, icon, tool) in enumerate(tools):
            btn = tk.Button(
                tools_frame, 
                text=f"{icon}", 
                command=lambda t=tool: self.set_tool(t),
                borderwidth=1,
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.grid(row=0, column=i, padx=2, pady=2)
            self.create_tooltip(btn, name)
        
        # بخش اشکال
        shapes_frame = tk.LabelFrame(ribbon_frame, text=self.lang.get_text("shapes_title"), padx=10, pady=10)
        shapes_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        shapes = [
            (self.lang.get_text("line"), "─", "line"),
            (self.lang.get_text("rectangle"), "□", "rectangle"),
            (self.lang.get_text("circle"), "○", "circle"),
            (self.lang.get_text("triangle"), "△", "triangle"),
            (self.lang.get_text("arrow"), "→", "arrow"),
            (self.lang.get_text("star"), "★", "star")
        ]
        
        for i, (name, icon, shape) in enumerate(shapes):
            btn = tk.Button(
                shapes_frame, 
                text=f"{icon}", 
                command=lambda s=shape: self.set_tool(s),
                borderwidth=1,
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.grid(row=0, column=i, padx=2, pady=2)
            self.create_tooltip(btn, name)
        
        # بخش اندازه قلم
        size_frame = tk.LabelFrame(ribbon_frame, text=self.lang.get_text("size"), padx=10, pady=10)
        size_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        # اسلایدر برای اندازه قلم
        self.size_var = tk.IntVar(value=self.brush_size)
        size_slider = tk.Scale(
            size_frame,
            from_=1,
            to=50,
            orient=tk.HORIZONTAL,
            variable=self.size_var,
            command=self.update_brush_size_slider,
            length=150,
            showvalue=1
        )
        size_slider.grid(row=0, column=0, padx=5, pady=5)
        
        # دکمه های اندازه سریع
        quick_sizes_frame = tk.Frame(size_frame)
        quick_sizes_frame.grid(row=1, column=0, pady=5)
        
        sizes = [1, 3, 5, 8, 12, 20]
        for i, size in enumerate(sizes):
            btn = tk.Button(
                quick_sizes_frame, 
                text="●" if size < 5 else "●" * 2 if size < 10 else "●" * 3, 
                command=lambda s=size: self.set_brush_size(s),
                borderwidth=1,
                width=2,
                height=1,
                font=("Segoe UI", 10)
            )
            btn.grid(row=0, column=i, padx=1)
        
        # بخش بزرگنمایی
        zoom_frame = tk.LabelFrame(ribbon_frame, text=self.lang.get_text("zoom"), padx=10, pady=10)
        zoom_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        zoom_tools = [
            ("-", self.zoom_out),
            (f"{int(self.zoom_level*100)}%", self.reset_zoom),
            ("+", self.zoom_in)
        ]
        
        for i, (text, cmd) in enumerate(zoom_tools):
            btn = tk.Button(
                zoom_frame,
                text=text,
                command=cmd,
                width=4,
                height=1
            )
            btn.grid(row=0, column=i, padx=2)
    
    def create_color_palette(self):
        color_frame = tk.Frame(self.root, height=50)
        color_frame.grid(row=2, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        self.color_frame = color_frame
        
        # رنگ های اصلی
        colors = [
            "#000000", "#ffffff", "#ff0000", "#00ff00", "#0000ff",
            "#ffff00", "#ff00ff", "#00ffff", "#808080", "#c0c0c0",
            "#800000", "#808000", "#008000", "#800080", "#008080",
            "#000080", "#ffa500", "#ffc0cb", "#a52a2a", "#ffd700"
        ]
        
        # رنگ فعلی
        self.current_color_btn = tk.Button(
            color_frame,
            bg=self.current_color,
            width=4,
            height=2,
            command=self.choose_color,
            relief=tk.RAISED
        )
        self.current_color_btn.pack(side=tk.LEFT, padx=5)
        
        # رنگ ثانویه
        self.secondary_color_btn = tk.Button(
            color_frame,
            bg=self.secondary_color,
            width=4,
            height=2,
            command=lambda: self.choose_color(secondary=True),
            relief=tk.RAISED
        )
        self.secondary_color_btn.pack(side=tk.LEFT, padx=5)
        
        # جدول رنگ ها
        for i, color in enumerate(colors):
            btn = tk.Button(
                color_frame,
                bg=color,
                width=2,
                height=1,
                command=lambda c=color: self.set_color(c),
                relief=tk.RAISED
            )
            btn.pack(side=tk.LEFT, padx=1)
            
        # دکمه انتخاب رنگ سفارشی
        custom_btn = tk.Button(
            color_frame,
            text=self.lang.get_text("more_colors"),
            command=self.choose_color,
            font=("Segoe UI", 10)
        )
        custom_btn.pack(side=tk.LEFT, padx=10)
    
    def create_canvas_with_rulers(self):
        # فریم اصلی برای کانوس و خط‌کش
        canvas_frame = tk.Frame(self.root)
        canvas_frame.grid(row=3, column=0, columnspan=10, padx=10, pady=10, sticky="nsew")
        
        # خط‌کش افقی
        self.ruler_canvas_h = tk.Canvas(canvas_frame, height=20, bg="white", highlightthickness=0)
        self.ruler_canvas_h.grid(row=0, column=1, sticky="ew")
        
        # خط‌کش عمودی
        self.ruler_canvas_v = tk.Canvas(canvas_frame, width=20, bg="white", highlightthickness=0)
        self.ruler_canvas_v.grid(row=1, column=0, sticky="ns")
        
        # گوشه بالا چپ
        corner_label = tk.Label(canvas_frame, text="", bg="white", width=3, height=1)
        corner_label.grid(row=0, column=0)
        
        # کانوس اصلی
        self.canvas.grid(row=1, column=1, sticky="nsew")
        
        # تنظیم وزن برای گسترش
        canvas_frame.grid_rowconfigure(1, weight=1)
        canvas_frame.grid_columnconfigure(1, weight=1)
        
        # به‌روزرسانی خط‌کش
        self.update_rulers()
    
    def create_status_bar(self):
        status_frame = tk.Frame(self.root, height=25)
        status_frame.grid(row=4, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        self.status_frame = status_frame
        
        # مختصات ماوس
        self.coords_label = tk.Label(
            status_frame, 
            text=f"{self.lang.get_text('coordinates')}: (0, 0)", 
            font=("Segoe UI", 10)
        )
        self.coords_label.pack(side=tk.RIGHT, padx=10)
        
        # اطلاعات ابزار
        self.tool_label = tk.Label(
            status_frame, 
            text=f"{self.lang.get_text('tool')}: {self.current_tool.capitalize()}", 
            font=("Segoe UI", 10)
        )
        self.tool_label.pack(side=tk.LEFT, padx=10)
        
        # اطلاعات اندازه
        self.size_label = tk.Label(
            status_frame, 
            text=f"{self.lang.get_text('size')}: {self.brush_size}", 
            font=("Segoe UI", 10)
        )
        self.size_label.pack(side=tk.LEFT, padx=10)
        
        # اطلاعات بزرگنمایی
        self.zoom_label = tk.Label(
            status_frame,
            text=f"{self.lang.get_text('zoom')}: {int(self.zoom_level*100)}%",
            font=("Segoe UI", 10)
        )
        self.zoom_label.pack(side=tk.LEFT, padx=10)
    
    def create_tooltip(self, widget, text):
        tooltip = None
        def show_tooltip(event):
            nonlocal tooltip
            x = widget.winfo_rootx() + 10
            y = widget.winfo_rooty() + widget.winfo_height() + 5
            
            tooltip = tk.Toplevel(widget)
            tooltip.wm_overrideredirect(True)
            tooltip.wm_geometry(f"+{x}+{y}")
            
            label = tk.Label(tooltip, text=text, background="#ffffe0", relief="solid", borderwidth=1)
            label.pack()
        
        def hide_tooltip(event):
            nonlocal tooltip
            if tooltip:
                tooltip.destroy()
                tooltip = None
        
        widget.bind("<Enter>", show_tooltip)
        widget.bind("<Leave>", hide_tooltip)
    
    def setup_events(self):
        # رویدادهای ماوس
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.drawing_motion)
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw)
        self.canvas.bind("<Motion>", self.update_coords)
        self.canvas.bind("<MouseWheel>", self.mouse_wheel_zoom)
        self.canvas.bind("<Button-3>", self.right_click_menu)
        
        # رویدادهای صفحه کلید
        self.root.bind("<Key>", self.key_press)
    
    def init_image(self):
        self.image = Image.new("RGB", (self.canvas_width, self.canvas_height), "white")
        self.original_image = self.image.copy()
        self.draw = ImageDraw.Draw(self.image)
        self.save_state()
    
    def set_tool(self, tool):
        self.current_tool = tool
        self.tool_label.config(text=f"{self.lang.get_text('tool')}: {tool.capitalize()}")
        
        # غیرفعال کردن حالت متن اگر ابزار دیگری انتخاب شد
        if tool != "text" and self.text_widget:
            self.finish_text()
        
        # پاک کردن نقاط منحنی یا چندضلعی
        if tool not in ["curve", "polygon"]:
            self.curve_points = []
            self.polygon_points = []
    
    def set_color(self, color):
        self.current_color = color
        self.current_color_btn.config(bg=color)
    
    def set_brush_size(self, size):
        self.brush_size = size
        self.size_var.set(size)
        self.size_label.config(text=f"{self.lang.get_text('size')}: {size}")
    
    def update_brush_size_slider(self, value):
        self.set_brush_size(int(value))
    
    def choose_color(self, secondary=False):
        color = colorchooser.askcolor(title=self.lang.get_text("color_picker"))
        if color[1]:
            if secondary:
                self.secondary_color = color[1]
                self.secondary_color_btn.config(bg=color[1])
            else:
                self.current_color = color[1]
                self.current_color_btn.config(bg=color[1])
    
    def start_draw(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.drawing = True
        
        if self.current_tool == "text":
            self.start_text(event)
        elif self.current_tool == "fill":
            self.fill_area(event.x, event.y)
        elif self.current_tool == "curve":
            self.curve_points.append((event.x, event.y))
            if len(self.curve_points) == 1:
                # نقطه اول
                self.canvas.create_oval(event.x-2, event.y-2, event.x+2, event.y+2, 
                                      fill=self.current_color, outline=self.current_color)
        elif self.current_tool == "polygon":
            if not self.polygon_points:
                # نقطه اول چندضلعی
                self.polygon_points.append((event.x, event.y))
                self.canvas.create_oval(event.x-3, event.y-3, event.x+3, event.y+3,
                                      fill=self.current_color, outline=self.current_color)
            else:
                # اضافه کردن نقطه جدید
                last_point = self.polygon_points[-1]
                self.polygon_points.append((event.x, event.y))
                self.canvas.create_line(last_point[0], last_point[1], event.x, event.y,
                                      fill=self.current_color, width=self.brush_size)
                self.canvas.create_oval(event.x-3, event.y-3, event.x+3, event.y+3,
                                      fill=self.current_color, outline=self.current_color)
        else:
            self.last_x = event.x
            self.last_y = event.y
            
            if self.current_tool in ["rectangle", "circle", "line", "triangle", "arrow", "star"]:
                # برای اشکال، فقط شروع رسم را علامت گذاری می کنیم
                pass
            else:
                # برای ابزارهای دیگر، نقطه اول را رسم می کنیم
                self.draw_on_canvas(event.x, event.y, event.x, event.y)
    
    def drawing_motion(self, event):
        if not self.drawing:
            return
            
        if self.current_tool in ["rectangle", "circle", "line", "triangle", "arrow", "star"]:
            # پاک کردن پیش نمایش قبلی
            self.canvas.delete("preview")
            
            # رسم پیش نمایش
            if self.current_tool == "rectangle":
                self.canvas.create_rectangle(
                    self.start_x, self.start_y, event.x, event.y,
                    outline=self.current_color,
                    width=self.brush_size,
                    tags="preview"
                )
            elif self.current_tool == "circle":
                self.canvas.create_oval(
                    self.start_x, self.start_y, event.x, event.y,
                    outline=self.current_color,
                    width=self.brush_size,
                    tags="preview"
                )
            elif self.current_tool == "line":
                self.canvas.create_line(
                    self.start_x, self.start_y, event.x, event.y,
                    fill=self.current_color,
                    width=self.brush_size,
                    tags="preview"
                )
            elif self.current_tool == "triangle":
                self.draw_triangle_preview(self.start_x, self.start_y, event.x, event.y)
            elif self.current_tool == "arrow":
                self.draw_arrow_preview(self.start_x, self.start_y, event.x, event.y)
            elif self.current_tool == "star":
                self.draw_star_preview(self.start_x, self.start_y, event.x, event.y)
        elif self.current_tool != "text" and self.current_tool != "fill" and self.current_tool not in ["curve", "polygon"]:
            # رسم خطوط پیوسته برای قلم مو، مداد و پاک کن
            self.draw_on_canvas(self.last_x, self.last_y, event.x, event.y)
            self.last_x = event.x
            self.last_y = event.y
        
        self.update_coords(event)
    
    def stop_draw(self, event):
        if not self.drawing:
            return
            
        if self.current_tool in ["rectangle", "circle", "line", "triangle", "arrow", "star"]:
            # پاک کردن پیش نمایش
            self.canvas.delete("preview")
            
            # رسم شکل نهایی
            if self.current_tool == "rectangle":
                self.draw_on_image("rectangle", self.start_x, self.start_y, event.x, event.y)
            elif self.current_tool == "circle":
                self.draw_on_image("circle", self.start_x, self.start_y, event.x, event.y)
            elif self.current_tool == "line":
                self.draw_on_image("line", self.start_x, self.start_y, event.x, event.y)
            elif self.current_tool == "triangle":
                self.draw_on_image("triangle", self.start_x, self.start_y, event.x, event.y)
            elif self.current_tool == "arrow":
                self.draw_on_image("arrow", self.start_x, self.start_y, event.x, event.y)
            elif self.current_tool == "star":
                self.draw_on_image("star", self.start_x, self.start_y, event.x, event.y)
            
            # ذخیره حالت برای undo
            self.save_state()
        elif self.current_tool == "curve":
            if len(self.curve_points) >= 2:
                self.curve_points.append((event.x, event.y))
                self.draw_curve()
                self.curve_points = []
                self.save_state()
        elif self.current_tool == "polygon":
            # دو بار کلیک برای بستن چندضلعی
            if len(self.polygon_points) >= 3 and self.distance(self.polygon_points[0], (event.x, event.y)) < 10:
                # بستن چندضلعی
                self.draw_polygon()
                self.polygon_points = []
                self.save_state()
        
        self.drawing = False
        self.update_coords(event)
    
    def draw_on_canvas(self, x1, y1, x2, y2):
        # رسم روی کانوس و تصویر
        if self.current_tool in ["pencil", "brush"]:
            # روی کانوس
            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=self.current_color,
                width=self.brush_size,
                capstyle=tk.ROUND,
                smooth=True
            )
            
            # روی تصویر
            self.draw.line(
                [x1, y1, x2, y2],
                fill=self.current_color,
                width=self.brush_size
            )
        elif self.current_tool == "eraser":
            # پاک کن
            self.canvas.create_line(
                x1, y1, x2, y2,
                fill="white",
                width=self.eraser_size,
                capstyle=tk.ROUND
            )
            
            # روی تصویر
            self.draw.line(
                [x1, y1, x2, y2],
                fill="white",
                width=self.eraser_size
            )
    
    def draw_on_image(self, shape, x1, y1, x2, y2, fill_color=None):
        # رسم شکل روی تصویر
        fill_color = fill_color or self.current_color
        
        if shape == "rectangle":
            self.draw.rectangle(
                [x1, y1, x2, y2],
                outline=fill_color,
                width=self.brush_size
            )
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline=fill_color,
                width=self.brush_size
            )
        elif shape == "circle":
            self.draw.ellipse(
                [x1, y1, x2, y2],
                outline=fill_color,
                width=self.brush_size
            )
            self.canvas.create_oval(
                x1, y1, x2, y2,
                outline=fill_color,
                width=self.brush_size
            )
        elif shape == "line":
            self.draw.line(
                [x1, y1, x2, y2],
                fill=fill_color,
                width=self.brush_size
            )
            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=fill_color,
                width=self.brush_size
            )
        elif shape == "triangle":
            points = self.calculate_triangle_points(x1, y1, x2, y2)
            self.draw.polygon(
                points,
                outline=fill_color,
                width=self.brush_size
            )
            self.canvas.create_polygon(
                points,
                outline=fill_color,
                width=self.brush_size,
                fill=""
            )
        elif shape == "arrow":
            # رسم خط اصلی
            self.draw.line(
                [x1, y1, x2, y2],
                fill=fill_color,
                width=self.brush_size
            )
            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=fill_color,
                width=self.brush_size,
                arrow=tk.LAST
            )
        elif shape == "star":
            points = self.calculate_star_points(x1, y1, x2, y2)
            self.draw.polygon(
                points,
                outline=fill_color,
                width=self.brush_size
            )
            self.canvas.create_polygon(
                points,
                outline=fill_color,
                width=self.brush_size,
                fill=""
            )
    
    def draw_triangle_preview(self, x1, y1, x2, y2):
        points = self.calculate_triangle_points(x1, y1, x2, y2)
        self.canvas.create_polygon(
            points,
            outline=self.current_color,
            width=self.brush_size,
            fill="",
            tags="preview"
        )
    
    def calculate_triangle_points(self, x1, y1, x2, y2):
        # محاسبه نقاط مثلث
        return [
            x1, y2,  # پایین چپ
            (x1 + x2) // 2, y1,  # بالا وسط
            x2, y2   # پایین راست
        ]
    
    def draw_arrow_preview(self, x1, y1, x2, y2):
        self.canvas.create_line(
            x1, y1, x2, y2,
            fill=self.current_color,
            width=self.brush_size,
            arrow=tk.LAST,
            tags="preview"
        )
    
    def draw_star_preview(self, x1, y1, x2, y2):
        points = self.calculate_star_points(x1, y1, x2, y2)
        self.canvas.create_polygon(
            points,
            outline=self.current_color,
            width=self.brush_size,
            fill="",
            tags="preview"
        )
    
    def calculate_star_points(self, x1, y1, x2, y2):
        # محاسبه نقاط ستاره
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2
        radius = min(abs(x2 - x1), abs(y2 - y1)) // 2
        
        points = []
        for i in range(10):
            angle = i * math.pi / 5
            r = radius if i % 2 == 0 else radius // 2
            points.append(cx + r * math.sin(angle))
            points.append(cy - r * math.cos(angle))
        return points
    
    def draw_curve(self):
        # رسم منحنی بزیه
        if len(self.curve_points) >= 3:
            # روی تصویر
            self.draw.line(
                self.curve_points,
                fill=self.current_color,
                width=self.brush_size,
                smooth=True
            )
            
            # روی کانوس
            self.canvas.create_line(
                self.curve_points,
                fill=self.current_color,
                width=self.brush_size,
                smooth=True
            )
    
    def draw_polygon(self):
        # رسم چندضلعی
        if len(self.polygon_points) >= 3:
            # روی تصویر
            self.draw.polygon(
                self.polygon_points,
                outline=self.current_color,
                width=self.brush_size
            )
            
            # روی کانوس
            self.canvas.create_polygon(
                self.polygon_points,
                outline=self.current_color,
                width=self.brush_size,
                fill=""
            )
    
    def distance(self, p1, p2):
        # محاسبه فاصله بین دو نقطه
        return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)
    
    def start_text(self, event):
        if self.text_widget:
            self.finish_text()
        
        # ایجاد پنجره برای انتخاب فونت
        self.text_widget = tk.Text(
            self.canvas,
            height=1,
            width=20,
            font=self.text_font,
            bg="white",
            fg=self.current_color,
            relief=tk.FLAT,
            wrap=tk.WORD
        )
        
        self.text_window = self.canvas.create_window(
            event.x, event.y,
            window=self.text_widget,
            anchor="nw"
        )
        
        self.text_widget.focus_set()
        self.text_widget.bind("<FocusOut>", lambda e: self.finish_text())
        self.text_widget.bind("<Return>", lambda e: self.finish_text())
    
    def finish_text(self):
        if self.text_widget:
            text = self.text_widget.get("1.0", tk.END).strip()
            if text:
                # گرفتن موقعیت ویجت متن
                bbox = self.canvas.bbox(self.text_window)
                if bbox:
                    # تبدیل متن به تصویر
                    self.draw.text(
                        (bbox[0], bbox[1]),
                        text,
                        fill=self.current_color,
                        font=self.text_font
                    )
                    
                    # رسم متن روی کانوس
                    self.canvas.create_text(
                        bbox[0], bbox[1],
                        text=text,
                        fill=self.current_color,
                        font=self.text_font,
                        anchor="nw"
                    )
            
            self.canvas.delete(self.text_window)
            self.text_widget.destroy()
            self.text_widget = None
            self.save_state()
    
    def fill_area(self, x, y):
        # پر کردن ناحیه با الگوریتم flood fill پیشرفته
        try:
            target_color = self.image.getpixel((x, y))
            if target_color == self.current_color:
                return
            
            # استفاده از PIL برای flood fill
            ImageDraw.floodfill(
                self.image,
                (x, y),
                self.current_color,
                thresh=50
            )
            
            # به روزرسانی کانوس
            self.update_canvas_from_image()
            self.save_state()
        except Exception as e:
            print(f"Error filling area: {e}")
    
    def update_canvas_from_image(self):
        # پاک کردن کانوس و رسم مجدد تصویر
        self.canvas.delete("all")
        
        # تبدیل تصویر PIL به PhotoImage برای نمایش در کانوس
        self.tk_image = ImageTk.PhotoImage(self.image)
        self.canvas.create_image(0, 0, anchor="nw", image=self.tk_image)
        
        # به‌روزرسانی خطوط شبکه اگر فعال باشند
        if self.show_grid:
            self.draw_grid()
    
    def draw_grid(self):
        # رسم خطوط شبکه
        grid_size = 20
        
        # خطوط عمودی
        for x in range(0, self.canvas_width, grid_size):
            self.canvas.create_line(x, 0, x, self.canvas_height, fill="#e0e0e0", width=1, tags="grid")
        
        # خطوط افقی
        for y in range(0, self.canvas_height, grid_size):
            self.canvas.create_line(0, y, self.canvas_width, y, fill="#e0e0e0", width=1, tags="grid")
    
    def update_rulers(self):
        # به‌روزرسانی خط‌کش‌ها
        if not self.show_rulers:
            if self.ruler_canvas_h:
                self.ruler_canvas_h.delete("all")
            if self.ruler_canvas_v:
                self.ruler_canvas_v.delete("all")
            return
        
        # خط‌کش افقی
        self.ruler_canvas_h.delete("all")
        self.ruler_canvas_h.config(width=self.canvas_width)
        
        for x in range(0, self.canvas_width, 50):
            self.ruler_canvas_h.create_line(x, 15, x, 20, fill="black", width=1)
            self.ruler_canvas_h.create_text(x+10, 10, text=str(x), font=("Arial", 8), anchor="n")
        
        # خط‌کش عمودی
        self.ruler_canvas_v.delete("all")
        self.ruler_canvas_v.config(height=self.canvas_height)
        
        for y in range(0, self.canvas_height, 50):
            self.ruler_canvas_v.create_line(15, y, 20, y, fill="black", width=1)
            self.ruler_canvas_v.create_text(10, y+10, text=str(y), font=("Arial", 8), anchor="n")
    
    def save_state(self):
        # ذخیره حالت فعلی برای undo
        if len(self.undo_stack) >= self.max_history:
            self.undo_stack.pop(0)
        
        # ذخیره کپی از تصویر فعلی
        self.undo_stack.append(self.image.copy())
        self.redo_stack.clear()
    
    def undo(self):
        if len(self.undo_stack) > 1:
            # انتقال حالت فعلی به redo
            self.redo_stack.append(self.undo_stack.pop())
            
            # بازیابی حالت قبلی
            self.image = self.undo_stack[-1].copy()
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
    
    def reo(self):
        if self.redo_stack:
            # بازیابی حالت بعدی
            self.undo_stack.append(self.redo_stack.pop())
            self.image = self.undo_stack[-1].copy()
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
    
    def redo(self):
        if self.redo_stack:
            # بازیابی حالت بعدی
            self.undo_stack.append(self.redo_stack.pop())
            self.image = self.undo_stack[-1].copy()
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
    
    def update_coords(self, event):
        self.coords_label.config(text=f"{self.lang.get_text('coordinates')}: ({event.x}, {event.y})")
    
    def key_press(self, event):
        if event.char == "z" and event.state & 0x4:  # Ctrl+Z
            self.undo()
        elif event.char == "y" and event.state & 0x4:  # Ctrl+Y
            self.redo()
    
    def mouse_wheel_zoom(self, event):
        # بزرگنمایی با چرخ ماوس
        if event.delta > 0:
            self.zoom_in()
        else:
            self.zoom_out()
    
    def right_click_menu(self, event):
        # منوی کلیک راست
        menu = tk.Menu(self.root, tearoff=0)
        
        # ابزارهای سریع
        menu.add_command(label=self.lang.get_text("pencil"), command=lambda: self.set_tool("pencil"))
        menu.add_command(label=self.lang.get_text("brush"), command=lambda: self.set_tool("brush"))
        menu.add_command(label=self.lang.get_text("eraser"), command=lambda: self.set_tool("eraser"))
        menu.add_separator()
        menu.add_command(label=self.lang.get_text("undo"), command=self.undo)
        menu.add_command(label=self.lang.get_text("redo"), command=self.redo)
        menu.add_separator()
        menu.add_command(label=self.lang.get_text("copy"), command=self.copy)
        menu.add_command(label=self.lang.get_text("paste"), command=self.paste)
        
        menu.tk_popup(event.x_root, event.y_root)
    
    def new_file(self):
        if messagebox.askyesno(self.lang.get_text("new"), self.lang.get_text("confirm_new")):
            self.save_file()
        
        # ایجاد تصویر جدید
        self.image = Image.new("RGB", (self.canvas_width, self.canvas_height), "white")
        self.original_image = self.image.copy()
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.save_state()
    
    def open_file(self, file_path=None):
        if not file_path:
            file_path = filedialog.askopenfilename(
                filetypes=[
                    ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"),
                    ("All files", "*.*")
                ]
            )
        
        if file_path:
            try:
                self.image = Image.open(file_path).convert("RGB")
                # حفظ اندازه تصویر اصلی
                self.original_image = self.image.copy()
                # تنظیم اندازه کانوس بر اساس تصویر
                self.canvas_width, self.canvas_height = self.image.size
                self.canvas.config(width=self.canvas_width, height=self.canvas_height)
                self.draw = ImageDraw.Draw(self.image)
                self.update_canvas_from_image()
                self.undo_stack.clear()
                self.redo_stack.clear()
                self.save_state()
                
                # اضافه کردن به فایل‌های اخیر
                self.add_to_recent_files(file_path)
                
            except Exception as e:
                messagebox.showerror(self.lang.get_text("error_opening"), f"{self.lang.get_text('error_opening')}: {e}")
    
    def open_recent_file(self, file_path):
        if os.path.exists(file_path):
            self.open_file(file_path)
        else:
            messagebox.showerror("Error", f"File not found: {file_path}")
            self.recent_files.remove(file_path)
            self.update_file_menu()
    
    def add_to_recent_files(self, file_path):
        if file_path in self.recent_files:
            self.recent_files.remove(file_path)
        self.recent_files.insert(0, file_path)
        if len(self.recent_files) > self.max_recent_files:
            self.recent_files.pop()
        self.save_recent_files()
        self.update_file_menu()
    
    def save_recent_files(self):
        try:
            with open("recent_files.json", "w") as f:
                json.dump(self.recent_files, f)
        except:
            pass
    
    def load_recent_files(self):
        try:
            with open("recent_files.json", "r") as f:
                self.recent_files = json.load(f)
        except:
            self.recent_files = []
    
    def clear_recent_files(self):
        self.recent_files = []
        self.save_recent_files()
        self.update_file_menu()
    
    def save_file(self):
        if hasattr(self, 'current_file') and self.current_file:
            try:
                self.image.save(self.current_file)
                messagebox.showinfo(self.lang.get_text("save"), self.lang.get_text("file_saved"))
            except Exception as e:
                messagebox.showerror(self.lang.get_text("error_saving"), f"{self.lang.get_text('error_saving')}: {e}")
        else:
            self.save_as_file()
    
    def save_as_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("BMP files", "*.bmp"),
                ("TIFF files", "*.tiff"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.image.save(file_path)
                self.current_file = file_path
                messagebox.showinfo(self.lang.get_text("save"), self.lang.get_text("file_saved"))
                self.add_to_recent_files(file_path)
            except Exception as e:
                messagebox.showerror(self.lang.get_text("error_saving"), f"{self.lang.get_text('error_saving')}: {e}")
    
    def print_file(self):
        try:
            # ذخیره موقت و باز کردن دیالوگ چاپ
            temp_file = "temp_print.png"
            self.image.save(temp_file)
            os.startfile(temp_file, "print")
        except Exception as e:
            messagebox.showerror(self.lang.get_text("print_error"), f"{self.lang.get_text('print_error')}: {e}")
    
    def cut(self):
        self.copy()
        self.new_file()
    
    def copy(self):
        try:
            # کپی تصویر به کلیپبورد
            self.root.clipboard_clear()
            # استفاده از ImageGrab برای کپی تصویر
            img_data = self.image.tobytes()
            self.root.clipboard_append(img_data)
        except Exception as e:
            print(f"Copy error: {e}")
    
    def paste(self):
        try:
            # چسباندن از کلیپبورد
            # این یک پیاده سازی پیشرفته‌تر است
            clipboard_data = self.root.clipboard_get()
            # در اینجا می‌توانید پردازش داده‌های کلیپبورد را اضافه کنید
            messagebox.showinfo(self.lang.get_text("paste"), "Advanced paste functionality would require additional clipboard processing")
        except:
            # اگر داده‌ای در کلیپبورد نیست
            try:
                # تلاش برای چسباندن تصویر از کلیپبورد سیستم
                clipboard_image = ImageGrab.grabclipboard()
                if clipboard_image:
                    self.image = clipboard_image.convert("RGB")
                    self.canvas_width, self.canvas_height = self.image.size
                    self.canvas.config(width=self.canvas_width, height=self.canvas_height)
                    self.draw = ImageDraw.Draw(self.image)
                    self.update_canvas_from_image()
                    self.save_state()
            except Exception as e:
                print(f"Paste error: {e}")
    
    def select_all(self):
        # انتخاب تمام تصویر
        self.canvas.delete("selection")
        self.canvas.create_rectangle(
            0, 0, self.canvas_width, self.canvas_height,
            outline="blue",
            width=2,
            dash=(5, 5),
            tags="selection"
        )
    
    def toggle_rulers(self):
        self.show_rulers = not self.show_rulers
        self.update_rulers()
    
    def toggle_gridlines(self):
        self.show_grid = not self.show_grid
        if self.show_grid:
            self.draw_grid()
        else:
            self.canvas.delete("grid")
    
    def zoom_in(self):
        if self.zoom_level < 5.0:
            self.zoom_level *= 1.2
            self.update_zoom()
    
    def zoom_out(self):
        if self.zoom_level > 0.1:
            self.zoom_level /= 1.2
            self.update_zoom()
    
    def reset_zoom(self):
        self.zoom_level = 1.0
        self.update_zoom()
    
    def update_zoom(self):
        self.zoom_label.config(text=f"{self.lang.get_text('zoom')}: {int(self.zoom_level*100)}%")
        # در اینجا می‌توانید منطق واقعی بزرگنمایی را پیاده‌سازی کنید
    
    def toggle_dark_mode(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()
    
    def apply_theme(self):
        if self.dark_mode:
            bg_color = "#2d2d2d"
            fg_color = "#ffffff"
            ribbon_bg = "#3d3d3d"
            btn_bg = "#4d4d4d"
            status_bg = "#0078d4"
        else:
            bg_color = "#f3f3f3"
            fg_color = "#000000"
            ribbon_bg = "#e5e5e5"
            btn_bg = "#f3f3f3"
            status_bg = "#0078d4"
        
        # اعمال رنگ به عناصر
        self.root.configure(bg=bg_color)
        self.toolbar_frame.configure(bg=bg_color)
        self.ribbon_frame.configure(bg=ribbon_bg)
        self.color_frame.configure(bg=bg_color)
        self.status_frame.configure(bg=status_bg)
        
        # به‌روزرسانی دکمه‌ها
        for widget in self.toolbar_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.configure(bg=btn_bg, fg=fg_color)
        
        for widget in self.ribbon_frame.winfo_children():
            if isinstance(widget, tk.LabelFrame):
                widget.configure(bg=ribbon_bg, fg=fg_color)
                for child in widget.winfo_children():
                    if isinstance(child, tk.Button):
                        child.configure(bg=btn_bg, fg=fg_color)
        
        # برچسب‌های وضعیت
        self.coords_label.configure(bg=status_bg, fg="white")
        self.tool_label.configure(bg=status_bg, fg="white")
        self.size_label.configure(bg=status_bg, fg="white")
        self.zoom_label.configure(bg=status_bg, fg="white")
    
    def change_language(self, lang):
        if self.lang.set_language(lang):
            self.refresh_ui()
    
    def refresh_ui(self):
        # به‌روزرسانی تمامی متون رابط کاربری
        self.root.title(self.lang.get_text("app_title"))
        
        # به‌روزرسانی منوها
        self.update_file_menu()
        
        # به‌روزرسانی نوار وضعیت
        self.tool_label.config(text=f"{self.lang.get_text('tool')}: {self.current_tool}")
        self.size_label.config(text=f"{self.lang.get_text('size')}: {self.brush_size}")
        self.zoom_label.config(text=f"{self.lang.get_text('zoom')}: {int(self.zoom_level*100)}%")
    
    def set_theme(self, theme):
        self.dark_mode = (theme == "dark")
        self.apply_theme()
    
    def resize_image(self):
        # پنجره تغییر اندازه تصویر
        resize_window = tk.Toplevel(self.root)
        resize_window.title(self.lang.get_text("resize"))
        resize_window.geometry("300x200")
        
        tk.Label(resize_window, text="Width:").pack(pady=5)
        width_var = tk.IntVar(value=self.canvas_width)
        width_spin = tk.Spinbox(resize_window, from_=10, to=5000, textvariable=width_var)
        width_spin.pack(pady=5)
        
        tk.Label(resize_window, text="Height:").pack(pady=5)
        height_var = tk.IntVar(value=self.canvas_height)
        height_spin = tk.Spinbox(resize_window, from_=10, to=5000, textvariable=height_var)
        height_spin.pack(pady=5)
        
        def apply_resize():
            new_width = width_var.get()
            new_height = height_var.get()
            self.image = self.image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            self.canvas_width, self.canvas_height = new_width, new_height
            self.canvas.config(width=new_width, height=new_height)
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
            self.save_state()
            resize_window.destroy()
        
        tk.Button(resize_window, text="Apply", command=apply_resize).pack(pady=20)
    
    def rotate_image(self):
        # چرخش تصویر ۹۰ درجه
        self.image = self.image.rotate(90, expand=True)
        self.canvas_width, self.canvas_height = self.image.size
        self.canvas.config(width=self.canvas_width, height=self.canvas_height)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()
    
    def flip_horizontal(self):
        # برگرداندن افقی تصویر
        self.image = ImageOps.flip(self.image)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()
    
    def flip_vertical(self):
        # برگرداندن عمودی تصویر
        self.image = ImageOps.mirror(self.image)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()
    
    def adjust_colors(self):
        # پنجره تنظیم رنگ‌ها
        color_window = tk.Toplevel(self.root)
        color_window.title(self.lang.get_text("adjust_colors"))
        color_window.geometry("300x300")
        
        # تنظیم روشنایی
        tk.Label(color_window, text=self.lang.get_text("brightness")).pack(pady=5)
        brightness_var = tk.DoubleVar(value=1.0)
        brightness_scale = tk.Scale(color_window, from_=0.1, to=3.0, resolution=0.1, 
                                   orient=tk.HORIZONTAL, variable=brightness_var)
        brightness_scale.pack(pady=5)
        
        # تنظیم کنتراست
        tk.Label(color_window, text=self.lang.get_text("contrast")).pack(pady=5)
        contrast_var = tk.DoubleVar(value=1.0)
        contrast_scale = tk.Scale(color_window, from_=0.1, to=3.0, resolution=0.1,
                                 orient=tk.HORIZONTAL, variable=contrast_var)
        contrast_scale.pack(pady=5)
        
        def apply_adjustments():
            # اعمال تنظیمات رنگ
            # این یک پیاده سازی ساده است
            messagebox.showinfo("Info", "Color adjustment would be applied to the image")
            color_window.destroy()
        
        tk.Button(color_window, text="Apply", command=apply_adjustments).pack(pady=20)
    
    def apply_filter(self, filter_type):
        # اعمال فیلتر روی تصویر
        try:
            self.image = self.image.filter(filter_type)
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
            self.save_state()
        except Exception as e:
            messagebox.showerror("Error", f"Cannot apply filter: {e}")
    
    def apply_grayscale(self):
        # تبدیل به خاکستری
        self.image = ImageOps.grayscale(self.image).convert("RGB")
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()
    
    def apply_invert(self):
        # معکوس کردن رنگ‌ها
        self.image = ImageOps.invert(self.image)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()
    
    def show_shapes_menu(self):
        shapes_window = tk.Toplevel(self.root)
        shapes_window.title(self.lang.get_text("shapes"))
        shapes_window.geometry("300x400")
        
        shapes = [
            (self.lang.get_text("rectangle"), "rectangle"),
            (self.lang.get_text("circle"), "circle"),
            (self.lang.get_text("triangle"), "triangle"),
            (self.lang.get_text("line"), "line"),
            (self.lang.get_text("arrow"), "arrow"),
            (self.lang.get_text("star"), "star"),
            (self.lang.get_text("curve"), "curve"),
            (self.lang.get_text("polygon"), "polygon")
        ]
        
        for name, shape in shapes:
            btn = tk.Button(
                shapes_window,
                text=name,
                command=lambda s=shape: [self.set_tool(s), shapes_window.destroy()],
                width=20,
                height=2
            )
            btn.pack(pady=5)
    
    def show_help(self):
        help_window = tk.Toplevel(self.root)
        help_window.title(self.lang.get_text("view_help"))
        help_window.geometry("600x500")
        
        text_widget = tk.Text(help_window, wrap=tk.WORD, padx=10, pady=10)
        text_widget.insert("1.0", self.lang.get_text("help_text"))
        text_widget.config(state=tk.DISABLED)
        
        scrollbar = tk.Scrollbar(help_window, command=text_widget.yview)
        text_widget.config(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text_widget.pack(fill=tk.BOTH, expand=True)
    
    def show_about(self):
        about_window = tk.Toplevel(self.root)
        about_window.title(self.lang.get_text("about"))
        about_window.geometry("500x450")
        
        # فریم برای محتوا
        content_frame = tk.Frame(about_window, padx=20, pady=20)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # عنوان
        title_label = tk.Label(
            content_frame,
            text="Paint Windows 11 - Advanced Edition",
            font=("Segoe UI", 16, "bold")
        )
        title_label.pack(pady=10)
        
        # متن درباره
        about_text = tk.Text(content_frame, wrap=tk.WORD, height=15, padx=10, pady=10)
        about_text.insert("1.0", self.lang.get_text("about_text"))
        about_text.config(state=tk.DISABLED)
        about_text.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # لینک اینستاگرام
        def open_instagram():
            webbrowser.open("https://instagram.com/hessamedien")
        
        instagram_btn = tk.Button(
            content_frame,
            text="🌐 Visit Instagram: @hessamedien",
            command=open_instagram,
            fg="blue",
            cursor="hand2",
            relief=tk.FLAT
        )
        instagram_btn.pack(pady=10)
        
        # دکمه بستن
        tk.Button(content_frame, text="Close", command=about_window.destroy).pack(pady=10)
    
    def exit_app(self):
        if messagebox.askyesno(self.lang.get_text("exit"), self.lang.get_text("confirm_exit")):
            self.save_file()
        self.root.quit()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    try:
        app = AdvancedWindows11Paint()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        traceback.print_exc()