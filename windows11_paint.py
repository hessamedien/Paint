import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox, font
from PIL import Image, ImageDraw, ImageTk, ImageGrab
import json
import os
from datetime import datetime

class Windows11Paint:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Paint Windows 11")
        self.root.geometry("1200x800")
        
        # تنظیم آیکون برنامه (اختیاری - اگر فایل آیکون موجود باشد)
        try:
            self.root.iconbitmap("paint_icon.ico")
        except:
            pass
        
        # تنظیم ظاهر ویندوز 11
        self.root.configure(bg="#f3f3f3")
        
        # متغیرهای اصلی
        self.current_tool = "pencil"
        self.current_color = "#000000"
        self.previous_color = "#000000"
        self.secondary_color = "#ffffff"
        self.brush_size = 3
        self.eraser_size = 20
        self.fill_mode = False
        self.text_font = font.Font(family="Segoe UI", size=12)
        self.text_content = ""
        
        # تاریخچه برای undo/redo
        self.undo_stack = []
        self.redo_stack = []
        self.max_history = 20
        
        # متغیرهای طراحی
        self.start_x = None
        self.start_y = None
        self.last_x = None
        self.last_y = None
        self.drawing = False
        self.image = None
        self.draw = None
        
        # حالت انتخاب
        self.selection_mode = False
        self.selection_start = None
        self.selection_end = None
        self.selection_rect = None
        
        # حالت متن
        self.text_mode = False
        self.text_widget = None
        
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
        
        # راه اندازی رابط کاربری
        self.setup_ui()
        
        # راه اندازی رویدادها
        self.setup_events()
        
        # راه اندازی تصویر
        self.init_image()
        
    def setup_ui(self):
        # نوار منوی بالا
        self.create_menu_bar()
        
        # نوار ابزار سریع (Quick Access Toolbar)
        self.create_quick_access_toolbar()
        
        # نوار عنوان ابزارها (Ribbon)
        self.create_ribbon_toolbar()
        
        # نوار وضعیت (Status Bar)
        self.create_status_bar()
        
        # نوار رنگ ها
        self.create_color_palette()
        
        # ناحیه طراحی
        self.canvas.grid(row=3, column=0, columnspan=10, padx=10, pady=10, sticky="nsew")
        
        # تنظیمات شبکه
        self.root.grid_rowconfigure(3, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
    def create_menu_bar(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # منوی File
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Open...", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As...", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="Print", command=self.print_file, accelerator="Ctrl+P")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_app)
        
        # منوی Edit
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=self.paste, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="Select All", command=self.select_all, accelerator="Ctrl+A")
        
        # منوی View
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_checkbutton(label="Rulers", command=self.toggle_rulers)
        view_menu.add_checkbutton(label="Gridlines", command=self.toggle_gridlines)
        view_menu.add_separator()
        view_menu.add_command(label="Zoom In", command=self.zoom_in, accelerator="Ctrl++")
        view_menu.add_command(label="Zoom Out", command=self.zoom_out, accelerator="Ctrl+-")
        view_menu.add_command(label="Reset Zoom", command=self.reset_zoom)
        
        # منوی Tools
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Pencil", command=lambda: self.set_tool("pencil"))
        tools_menu.add_command(label="Brush", command=lambda: self.set_tool("brush"))
        tools_menu.add_command(label="Eraser", command=lambda: self.set_tool("eraser"))
        tools_menu.add_separator()
        tools_menu.add_command(label="Text", command=lambda: self.set_tool("text"))
        tools_menu.add_command(label="Fill", command=lambda: self.set_tool("fill"))
        tools_menu.add_separator()
        tools_menu.add_command(label="Shapes", command=self.show_shapes_menu)
        
        # منوی Help
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="View Help", command=self.show_help)
        help_menu.add_command(label="About Paint", command=self.show_about)
        
        # اتصال کلیدهای میانبر
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-z>", lambda e: self.undo())
        self.root.bind("<Control-y>", lambda e: self.redo())
        self.root.bind("<Control-a>", lambda e: self.select_all())
        
    def create_quick_access_toolbar(self):
        toolbar_frame = tk.Frame(self.root, bg="#f3f3f3", height=40)
        toolbar_frame.grid(row=0, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        
        # دکمه های نوار ابزار سریع
        tools = [
            ("New", "📄", self.new_file),
            ("Open", "📂", self.open_file),
            ("Save", "💾", self.save_file),
            ("Undo", "↶", self.undo),
            ("Redo", "↷", self.redo),
            ("Print", "🖨️", self.print_file)
        ]
        
        for i, (name, icon, cmd) in enumerate(tools):
            btn = tk.Button(
                toolbar_frame, 
                text=f"{icon} {name}", 
                command=cmd,
                bg="#f3f3f3",
                fg="#000000",
                borderwidth=0,
                padx=10,
                pady=5,
                font=("Segoe UI", 10)
            )
            btn.pack(side=tk.LEFT, padx=2)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#e5e5e5"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#f3f3f3"))
    
    def create_ribbon_toolbar(self):
        ribbon_frame = tk.Frame(self.root, bg="#e5e5e5", height=120)
        ribbon_frame.grid(row=1, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        
        # بخش ابزارهای طراحی
        tools_frame = tk.LabelFrame(ribbon_frame, text="Tools", bg="#e5e5e5", padx=10, pady=10)
        tools_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        # دکمه های ابزارها
        tools = [
            ("Pencil", "✏️", "pencil"),
            ("Brush", "🖌️", "brush"),
            ("Eraser", "🧽", "eraser"),
            ("Text", "A", "text"),
            ("Fill", "🎨", "fill"),
            ("Color Picker", "🔍", "picker"),
            ("Magnifier", "🔎", "magnifier")
        ]
        
        for i, (name, icon, tool) in enumerate(tools):
            btn = tk.Button(
                tools_frame, 
                text=f"{icon}", 
                command=lambda t=tool: self.set_tool(t),
                bg="#e5e5e5" if self.current_tool != tool else "#cce5ff",
                fg="#000000",
                borderwidth=1,
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.grid(row=0, column=i, padx=2, pady=2)
            self.create_tooltip(btn, name)
        
        # بخش اشکال
        shapes_frame = tk.LabelFrame(ribbon_frame, text="Shapes", bg="#e5e5e5", padx=10, pady=10)
        shapes_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        shapes = [
            ("Line", "─", "line"),
            ("Rectangle", "□", "rectangle"),
            ("Circle", "○", "circle"),
            ("Triangle", "△", "triangle"),
            ("Arrow", "→", "arrow"),
            ("Star", "★", "star")
        ]
        
        for i, (name, icon, shape) in enumerate(shapes):
            btn = tk.Button(
                shapes_frame, 
                text=f"{icon}", 
                command=lambda s=shape: self.set_tool(s),
                bg="#e5e5e5" if self.current_tool != shape else "#cce5ff",
                fg="#000000",
                borderwidth=1,
                width=3,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.grid(row=0, column=i, padx=2, pady=2)
            self.create_tooltip(btn, name)
        
        # بخش اندازه قلم
        size_frame = tk.LabelFrame(ribbon_frame, text="Size", bg="#e5e5e5", padx=10, pady=10)
        size_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        sizes = [1, 3, 5, 8, 12, 20]
        for i, size in enumerate(sizes):
            btn = tk.Button(
                size_frame, 
                text="●" if size < 5 else "●" * 2 if size < 10 else "●" * 3, 
                command=lambda s=size: self.set_brush_size(s),
                bg="#e5e5e5" if self.brush_size != size else "#cce5ff",
                fg="#000000",
                borderwidth=1,
                width=4,
                height=1,
                font=("Segoe UI", 12)
            )
            btn.grid(row=0, column=i, padx=2, pady=2)
            self.create_tooltip(btn, f"Size: {size}")
    
    def create_status_bar(self):
        status_frame = tk.Frame(self.root, bg="#0078d4", height=25)
        status_frame.grid(row=4, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        
        # مختصات ماوس
        self.coords_label = tk.Label(
            status_frame, 
            text="(0, 0)", 
            bg="#0078d4", 
            fg="white",
            font=("Segoe UI", 10)
        )
        self.coords_label.pack(side=tk.RIGHT, padx=10)
        
        # اطلاعات ابزار
        self.tool_label = tk.Label(
            status_frame, 
            text=f"Tool: {self.current_tool.capitalize()}", 
            bg="#0078d4", 
            fg="white",
            font=("Segoe UI", 10)
        )
        self.tool_label.pack(side=tk.LEFT, padx=10)
        
        # اطلاعات اندازه
        self.size_label = tk.Label(
            status_frame, 
            text=f"Size: {self.brush_size}", 
            bg="#0078d4", 
            fg="white",
            font=("Segoe UI", 10)
        )
        self.size_label.pack(side=tk.LEFT, padx=10)
    
    def create_color_palette(self):
        color_frame = tk.Frame(self.root, bg="#f3f3f3", height=50)
        color_frame.grid(row=2, column=0, columnspan=10, sticky="ew", padx=5, pady=5)
        
        # رنگ های اصلی
        colors = [
            "#000000", "#ffffff", "#ff0000", "#00ff00", "#0000ff",
            "#ffff00", "#ff00ff", "#00ffff", "#808080", "#c0c0c0",
            "#800000", "#808000", "#008000", "#800080", "#008080",
            "#000080"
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
            text="More Colors...",
            command=self.choose_color,
            bg="#f3f3f3",
            fg="#000000",
            font=("Segoe UI", 10)
        )
        custom_btn.pack(side=tk.LEFT, padx=10)
    
    def create_tooltip(self, widget, text):
        tooltip = None
        def show_tooltip(event):
            nonlocal tooltip
            x, y, _, _ = widget.bbox("insert")
            x += widget.winfo_rootx() + 25
            y += widget.winfo_rooty() + 25
            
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
        
        # رویدادهای صفحه کلید
        self.root.bind("<Key>", self.key_press)
        self.root.bind("<Control-z>", lambda e: self.undo())
        self.root.bind("<Control-y>", lambda e: self.redo())
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-n>", lambda e: self.new_file())
        
    def init_image(self):
        self.image = Image.new("RGB", (self.canvas_width, self.canvas_height), "white")
        self.draw = ImageDraw.Draw(self.image)
        self.save_state()
    
    def set_tool(self, tool):
        self.current_tool = tool
        self.tool_label.config(text=f"Tool: {tool.capitalize()}")
        
        # غیرفعال کردن حالت متن اگر ابزار دیگری انتخاب شد
        if tool != "text" and self.text_widget:
            self.finish_text()
    
    def set_color(self, color):
        self.current_color = color
        self.current_color_btn.config(bg=color)
    
    def set_brush_size(self, size):
        self.brush_size = size
        self.size_label.config(text=f"Size: {size}")
    
    def choose_color(self, secondary=False):
        color = colorchooser.askcolor(title="Choose Color")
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
        elif self.current_tool != "text" and self.current_tool != "fill":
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
    
    def draw_on_image(self, shape, x1, y1, x2, y2):
        # رسم شکل روی تصویر
        if shape == "rectangle":
            self.draw.rectangle(
                [x1, y1, x2, y2],
                outline=self.current_color,
                width=self.brush_size
            )
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline=self.current_color,
                width=self.brush_size
            )
        elif shape == "circle":
            self.draw.ellipse(
                [x1, y1, x2, y2],
                outline=self.current_color,
                width=self.brush_size
            )
            self.canvas.create_oval(
                x1, y1, x2, y2,
                outline=self.current_color,
                width=self.brush_size
            )
        elif shape == "line":
            self.draw.line(
                [x1, y1, x2, y2],
                fill=self.current_color,
                width=self.brush_size
            )
            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=self.current_color,
                width=self.brush_size
            )
        elif shape == "triangle":
            points = self.calculate_triangle_points(x1, y1, x2, y2)
            self.draw.polygon(
                points,
                outline=self.current_color,
                width=self.brush_size
            )
            self.canvas.create_polygon(
                points,
                outline=self.current_color,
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
        # رسم ستاره ساده
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2
        radius = min(abs(x2 - x1), abs(y2 - y1)) // 2
        
        points = []
        for i in range(10):
            angle = i * 3.14159 / 5
            r = radius if i % 2 == 0 else radius // 2
            points.append(cx + r * 0.8 * math.sin(angle))
            points.append(cy - r * 0.8 * math.cos(angle))
        
        self.canvas.create_polygon(
            points,
            outline=self.current_color,
            width=self.brush_size,
            fill="",
            tags="preview"
        )
    
    def start_text(self, event):
        if self.text_widget:
            self.finish_text()
        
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
        # پر کردن ناحیه (الگوریتم ساده flood fill)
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
    
    def redo(self):
        if self.redo_stack:
            # بازیابی حالت بعدی
            self.undo_stack.append(self.redo_stack.pop())
            self.image = self.undo_stack[-1].copy()
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
    
    def update_coords(self, event):
        self.coords_label.config(text=f"({event.x}, {event.y})")
    
    def key_press(self, event):
        if event.char == "z" and event.state & 0x4:  # Ctrl+Z
            self.undo()
        elif event.char == "y" and event.state & 0x4:  # Ctrl+Y
            self.redo()
    
    def new_file(self):
        if messagebox.askyesno("New File", "Save current drawing?"):
            self.save_file()
        
        # ایجاد تصویر جدید
        self.image = Image.new("RGB", (self.canvas_width, self.canvas_height), "white")
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.save_state()
    
    def open_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.image = Image.open(file_path).convert("RGB")
                self.image = self.image.resize((self.canvas_width, self.canvas_height), Image.Resampling.LANCZOS)
                self.draw = ImageDraw.Draw(self.image)
                self.update_canvas_from_image()
                self.undo_stack.clear()
                self.redo_stack.clear()
                self.save_state()
            except Exception as e:
                messagebox.showerror("Error", f"Cannot open file: {e}")
    
    def save_file(self):
        if hasattr(self, 'current_file') and self.current_file:
            self.image.save(self.current_file)
            messagebox.showinfo("Saved", f"File saved to {self.current_file}")
        else:
            self.save_as_file()
    
    def save_as_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("BMP files", "*.bmp"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.image.save(file_path)
                self.current_file = file_path
                messagebox.showinfo("Saved", f"File saved to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot save file: {e}")
    
    def print_file(self):
        try:
            # ذخیره موقت و باز کردن دیالوگ چاپ
            temp_file = "temp_print.png"
            self.image.save(temp_file)
            os.startfile(temp_file, "print")
        except Exception as e:
            messagebox.showerror("Print Error", f"Cannot print: {e}")
    
    def cut(self):
        self.copy()
        self.new_file()
    
    def copy(self):
        try:
            # کپی تصویر به کلیپبورد
            self.root.clipboard_clear()
            self.root.clipboard_append(self.image.tobytes())
        except Exception as e:
            print(f"Copy error: {e}")
    
    def paste(self):
        try:
            # چسباندن از کلیپبورد
            # این یک پیاده سازی ساده است
            # در عمل نیاز به پردازش داده های کلیپبورد است
            messagebox.showinfo("Paste", "Paste functionality would require clipboard image processing")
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
        messagebox.showinfo("Rulers", "Rulers toggle - This would show/hide rulers in a full implementation")
    
    def toggle_gridlines(self):
        messagebox.showinfo("Gridlines", "Gridlines toggle - This would show/hide gridlines in a full implementation")
    
    def zoom_in(self):
        messagebox.showinfo("Zoom In", "Zoom In - This would zoom in on the canvas in a full implementation")
    
    def zoom_out(self):
        messagebox.showinfo("Zoom Out", "Zoom Out - This would zoom out on the canvas in a full implementation")
    
    def reset_zoom(self):
        messagebox.showinfo("Reset Zoom", "Reset Zoom - This would reset zoom level in a full implementation")
    
    def show_shapes_menu(self):
        shapes_window = tk.Toplevel(self.root)
        shapes_window.title("Shapes")
        shapes_window.geometry("300x400")
        
        shapes = [
            ("Rectangle", "rectangle"),
            ("Circle", "circle"),
            ("Triangle", "triangle"),
            ("Line", "line"),
            ("Arrow", "arrow"),
            ("Star", "star"),
            ("Heart", "heart"),
            ("Hexagon", "hexagon")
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
        help_text = """
        Windows 11 Paint - Python Edition
        
        Tools:
        - Pencil: Draw freehand with a thin line
        - Brush: Draw freehand with a thicker, smoother line
        - Eraser: Erase parts of your drawing
        - Text: Add text to your image
        - Fill: Fill an area with color
        - Shapes: Draw various shapes
        
        Shortcuts:
        - Ctrl+N: New file
        - Ctrl+O: Open file
        - Ctrl+S: Save file
        - Ctrl+Z: Undo
        - Ctrl+Y: Redo
        - Ctrl+A: Select all
        
        Click and drag to draw. Use the color palette to choose colors.
        """
        
        help_window = tk.Toplevel(self.root)
        help_window.title("Help")
        help_window.geometry("500x400")
        
        text_widget = tk.Text(help_window, wrap=tk.WORD, padx=10, pady=10)
        text_widget.insert("1.0", help_text)
        text_widget.config(state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True)
    
    def show_about(self):
        about_text = """
        Paint Windows 11 - Python Edition
        
        A complete recreation of Windows 11 Paint application
        using Python and Tkinter.
        
        Features:
        - All basic drawing tools
        - Multiple shapes
        - Color palette
        - Text tool
        - Fill tool
        - Undo/Redo functionality
        - File operations (Open, Save, Print)
        
        Created with Python 3 and PIL (Pillow) library
        
        Version 1.0
        © 2023
        """
        
        messagebox.showinfo("About Paint", about_text)
    
    def exit_app(self):
        if messagebox.askyesno("Exit", "Save changes before exiting?"):
            self.save_file()
        self.root.quit()
    
    def run(self):
        self.root.mainloop()

# وارد کردن ماژول ریاضی برای اشکال
import math

if __name__ == "__main__":
    app = Windows11Paint()
    app.run()