import tkinter as tk
from tkinter import ttk, filedialog, colorchooser, messagebox, simpledialog, font
from PIL import Image, ImageTk, ImageDraw, ImageFont, ImageGrab
import os
import math

class PaintApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Paint Advanced")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f5f5f5')
        self.root.minsize(1000, 700)
        
        # Style configuration
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()
        
        # Variables
        self.last_x, self.last_y = None, None
        self.color = "#000000"
        self.bg_color = "#ffffff"
        self.brush_size = 2
        self.tool = "pencil"
        self.fill_mode = False
        self.start_x, self.start_y = None, None
        self.undo_stack = []
        self.redo_stack = []
        self.current_file = None
        self.text_font = ("Segoe UI", 12)
        self.text_bold = False
        self.text_italic = False
        self.text_underline = False
        self.selected_item = None
        self.is_dragging = False
        self.drag_start_x = 0
        self.drag_start_y = 0
        self.zoom_level = 1.0
        self.canvas_width = 800
        self.canvas_height = 600
        self.shape_points = []
        self.current_text_item = None
        self.current_text = ""
        self.clipboard_image = None
        self.selection_rect = None
        self.crop_selection = None
        
        # Create UI
        self.setup_ui()
        
        # Initialize image
        self.image = Image.new("RGB", (self.canvas_width, self.canvas_height), "white")
        self.draw = ImageDraw.Draw(self.image)
        
        # Bind events
        self.bind_events()
        
        # Initialize with empty undo stack
        self.save_state()
        
        # Update canvas
        self.update_canvas_from_image()

    def configure_styles(self):
        # Configure ttk styles for Windows 11 look
        self.style.configure('Title.TFrame', background='#2d2d30')
        self.style.configure('Title.TLabel', background='#2d2d30', foreground='white', font=('Segoe UI', 10))
        self.style.configure('Title.TButton', background='#2d2d30', foreground='white', borderwidth=0)
        self.style.configure('Ribbon.TFrame', background='#f3f5f7')
        self.style.configure('Ribbon.TLabelframe', background='#f3f5f7', foreground='#333333')
        self.style.configure('Ribbon.TLabelframe.Label', background='#f3f5f7', foreground='#333333')
        self.style.configure('Ribbon.TButton', background='#f3f5f7', foreground='#333333', borderwidth=0)
        self.style.configure('Toolbox.TFrame', background='#e9ecef')
        self.style.configure('Toolbox.TButton', background='#e9ecef', foreground='#333333', 
                            anchor='w', borderwidth=0, width=12)
        self.style.configure('Status.TFrame', background='#0078d4')
        self.style.configure('Status.TLabel', background='#0078d4', foreground='white')
        self.style.configure('Canvas.TFrame', background='#e5e5e5')
        self.style.configure('Toolbox.TCheckbutton', background='#e9ecef', foreground='#333333')
        self.style.configure('Toolbox.TLabel', background='#e9ecef', foreground='#333333')

    def setup_ui(self):
        # Title bar
        title_bar = ttk.Frame(self.root, style='Title.TFrame', height=32)
        title_bar.pack(fill=tk.X)
        title_bar.pack_propagate(False)
        
        title_label = ttk.Label(title_bar, text="Paint Advanced", style='Title.TLabel')
        title_label.pack(side=tk.LEFT, padx=12)
        
        # Window controls
        controls = ttk.Frame(title_bar, style='Title.TFrame')
        controls.pack(side=tk.RIGHT)
        
        min_btn = ttk.Button(controls, text="─", style='Title.TButton', width=3,
                           command=lambda: self.root.iconify())
        min_btn.pack(side=tk.LEFT)
        
        close_btn = ttk.Button(controls, text="×", style='Title.TButton', width=3,
                             command=self.exit_app)
        close_btn.pack(side=tk.LEFT)
        
        # Main container
        main_container = ttk.Frame(self.root, style='Ribbon.TFrame')
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Ribbon menu
        self.create_ribbon_menu(main_container)
        
        # Toolbox
        self.create_toolbox(main_container)
        
        # Canvas area
        canvas_frame = ttk.Frame(main_container, style='Canvas.TFrame')
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        
        # Canvas with scrollbars
        self.canvas = tk.Canvas(canvas_frame, bg="white", cursor="cross")
        
        self.h_scroll = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        self.v_scroll = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        
        self.canvas.configure(xscrollcommand=self.h_scroll.set, yscrollcommand=self.v_scroll.set)
        self.canvas.configure(scrollregion=(0, 0, self.canvas_width, self.canvas_height))
        
        self.h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Status bar
        self.status_bar = ttk.Frame(self.root, style='Status.TFrame', height=24)
        self.status_bar.pack(fill=tk.X)
        self.status_bar.pack_propagate(False)
        
        self.status_text = ttk.Label(self.status_bar, text="Ready", style='Status.TLabel')
        self.status_text.pack(side=tk.LEFT, padx=10)
        
        self.coord_text = ttk.Label(self.status_bar, text="(0, 0)", style='Status.TLabel')
        self.coord_text.pack(side=tk.RIGHT, padx=10)

    def create_ribbon_menu(self, parent):
        ribbon = ttk.Frame(parent, style='Ribbon.TFrame', height=120)
        ribbon.pack(fill=tk.X)
        ribbon.pack_propagate(False)
        
        # File section
        file_frame = ttk.LabelFrame(ribbon, text="File", style='Ribbon.TLabelframe')
        file_frame.pack(side=tk.LEFT, padx=5, pady=5)
        
        new_btn = ttk.Button(file_frame, text="New\nCtrl+N", command=self.new_image,
                           style='Ribbon.TButton')
        new_btn.pack(side=tk.LEFT, padx=5)
        
        open_btn = ttk.Button(file_frame, text="Open\nCtrl+O", command=self.open_image,
                            style='Ribbon.TButton')
        open_btn.pack(side=tk.LEFT, padx=5)
        
        save_btn = ttk.Button(file_frame, text="Save\nCtrl+S", command=self.save_image,
                            style='Ribbon.TButton')
        save_btn.pack(side=tk.LEFT, padx=5)
        
        save_as_btn = ttk.Button(file_frame, text="Save As", command=self.save_as_image,
                               style='Ribbon.TButton')
        save_as_btn.pack(side=tk.LEFT, padx=5)
        
        print_btn = ttk.Button(file_frame, text="Print", command=self.print_image,
                              style='Ribbon.TButton')
        print_btn.pack(side=tk.LEFT, padx=5)
        
        # Edit section
        edit_frame = ttk.LabelFrame(ribbon, text="Edit", style='Ribbon.TLabelframe')
        edit_frame.pack(side=tk.LEFT, padx=5, pady=5)
        
        undo_btn = ttk.Button(edit_frame, text="Undo\nCtrl+Z", command=self.undo,
                            style='Ribbon.TButton')
        undo_btn.pack(side=tk.LEFT, padx=5)
        
        redo_btn = ttk.Button(edit_frame, text="Redo\nCtrl+Y", command=self.redo,
                            style='Ribbon.TButton')
        redo_btn.pack(side=tk.LEFT, padx=5)
        
        cut_btn = ttk.Button(edit_frame, text="Cut\nCtrl+X", command=self.cut,
                           style='Ribbon.TButton')
        cut_btn.pack(side=tk.LEFT, padx=5)
        
        copy_btn = ttk.Button(edit_frame, text="Copy\nCtrl+C", command=self.copy,
                            style='Ribbon.TButton')
        copy_btn.pack(side=tk.LEFT, padx=5)
        
        paste_btn = ttk.Button(edit_frame, text="Paste\nCtrl+V", command=self.paste,
                             style='Ribbon.TButton')
        paste_btn.pack(side=tk.LEFT, padx=5)
        
        # Tools section
        tools_frame = ttk.LabelFrame(ribbon, text="Tools", style='Ribbon.TLabelframe')
        tools_frame.pack(side=tk.LEFT, padx=5, pady=5)
        
        select_btn = ttk.Button(tools_frame, text="Select", command=self.select_tool,
                              style='Ribbon.TButton')
        select_btn.pack(side=tk.LEFT, padx=5)
        
        crop_btn = ttk.Button(tools_frame, text="Crop", command=self.crop_tool,
                            style='Ribbon.TButton')
        crop_btn.pack(side=tk.LEFT, padx=5)
        
        # View section
        view_frame = ttk.LabelFrame(ribbon, text="View", style='Ribbon.TLabelframe')
        view_frame.pack(side=tk.LEFT, padx=5, pady=5)
        
        zoom_in_btn = ttk.Button(view_frame, text="Zoom In\nCtrl++", command=self.zoom_in,
                               style='Ribbon.TButton')
        zoom_in_btn.pack(side=tk.LEFT, padx=5)
        
        zoom_out_btn = ttk.Button(view_frame, text="Zoom Out\nCtrl+-", command=self.zoom_out,
                                style='Ribbon.TButton')
        zoom_out_btn.pack(side=tk.LEFT, padx=5)
        
        zoom_100_btn = ttk.Button(view_frame, text="100%", command=self.zoom_100,
                                style='Ribbon.TButton')
        zoom_100_btn.pack(side=tk.LEFT, padx=5)
        
        # Image section
        image_frame = ttk.LabelFrame(ribbon, text="Image", style='Ribbon.TLabelframe')
        image_frame.pack(side=tk.LEFT, padx=5, pady=5)
        
        rotate_btn = ttk.Button(image_frame, text="Rotate", command=self.rotate_image,
                              style='Ribbon.TButton')
        rotate_btn.pack(side=tk.LEFT, padx=5)
        
        flip_h_btn = ttk.Button(image_frame, text="Flip H", command=self.flip_horizontal,
                              style='Ribbon.TButton')
        flip_h_btn.pack(side=tk.LEFT, padx=5)
        
        flip_v_btn = ttk.Button(image_frame, text="Flip V", command=self.flip_vertical,
                              style='Ribbon.TButton')
        flip_v_btn.pack(side=tk.LEFT, padx=5)
        
        # Filters section
        filters_frame = ttk.LabelFrame(ribbon, text="Filters", style='Ribbon.TLabelframe')
        filters_frame.pack(side=tk.LEFT, padx=5, pady=5)
        
        grayscale_btn = ttk.Button(filters_frame, text="Grayscale", command=self.apply_grayscale,
                                 style='Ribbon.TButton')
        grayscale_btn.pack(side=tk.LEFT, padx=5)
        
        blur_btn = ttk.Button(filters_frame, text="Blur", command=self.apply_blur,
                            style='Ribbon.TButton')
        blur_btn.pack(side=tk.LEFT, padx=5)

    def create_toolbox(self, parent):
        toolbox = ttk.Frame(parent, style='Toolbox.TFrame', width=80)
        toolbox.pack(side=tk.LEFT, fill=tk.Y)
        toolbox.pack_propagate(False)
        
        tools = [
            ("Pencil", self.pencil_tool),
            ("Brush", self.brush_tool),
            ("Eraser", self.eraser_tool),
            ("Text", self.text_tool),
            ("Line", self.line_tool),
            ("Rectangle", self.rectangle_tool),
            ("Circle", self.circle_tool),
            ("Polygon", self.polygon_tool),
            ("Curve", self.curve_tool),
            ("Fill", self.fill_tool),
            ("Pick Color", self.pick_color_tool),
        ]
        
        for text, command in tools:
            btn = ttk.Button(toolbox, text=text, command=command, 
                           style='Toolbox.TButton')
            btn.pack(fill=tk.X, pady=2)
        
        # Fill mode checkbox
        self.fill_var = tk.BooleanVar(value=False)
        fill_check = ttk.Checkbutton(toolbox, text="Fill", variable=self.fill_var,
                                   command=self.toggle_fill_mode, style='Toolbox.TCheckbutton')
        fill_check.pack(fill=tk.X, pady=5)
        
        # Color palette
        color_frame = ttk.Frame(toolbox, style='Toolbox.TFrame', pady=10)
        color_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(color_frame, text="Colors:", style='Toolbox.TLabel').pack(anchor=tk.W, padx=10)
        
        colors = [
            "#000000", "#7f7f7f", "#880015", "#ed1c24", "#ff7f27", 
            "#fff200", "#22b14c", "#00a2e8", "#3f48cc", "#a349a4",
            "#ffffff", "#c3c3c3", "#b97a57", "#ffaec9", "#ffc90e",
            "#efe4b0", "#b5e61d", "#99d9ea", "#7092be", "#c8bfe7"
        ]
        
        color_grid = ttk.Frame(color_frame, style='Toolbox.TFrame')
        color_grid.pack(fill=tk.X, padx=10, pady=5)
        
        for i, color in enumerate(colors):
            btn = tk.Button(color_grid, bg=color, width=2, height=1, relief=tk.FLAT,
                           command=lambda c=color: self.set_color(c))
            btn.grid(row=i//5, column=i%5, padx=1, pady=1)
        
        # Current color display
        self.color_display = tk.Frame(color_frame, bg=self.color, height=20)
        self.color_display.pack(fill=tk.X, padx=10, pady=5)
        
        # Color picker button
        picker_btn = ttk.Button(color_frame, text="More Colors...", command=self.choose_color,
                              style='Toolbox.TButton')
        picker_btn.pack(fill=tk.X, padx=10, pady=5)
        
        # Brush size
        size_frame = ttk.Frame(toolbox, style='Toolbox.TFrame', pady=10)
        size_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(size_frame, text="Brush Size:", style='Toolbox.TLabel').pack(anchor=tk.W, padx=10)
        
        self.size_var = tk.IntVar(value=2)
        size_scale = ttk.Scale(size_frame, from_=1, to=50, orient=tk.HORIZONTAL,
                             variable=self.size_var, command=self.change_width)
        size_scale.pack(fill=tk.X, padx=10, pady=5)
        
        # Opacity control
        opacity_frame = ttk.Frame(toolbox, style='Toolbox.TFrame', pady=10)
        opacity_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(opacity_frame, text="Opacity:", style='Toolbox.TLabel').pack(anchor=tk.W, padx=10)
        
        self.opacity_var = tk.IntVar(value=100)
        opacity_scale = ttk.Scale(opacity_frame, from_=1, to=100, orient=tk.HORIZONTAL,
                                variable=self.opacity_var)
        opacity_scale.pack(fill=tk.X, padx=10, pady=5)

    def bind_events(self):
        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<ButtonRelease-1>", self.reset)
        self.canvas.bind("<Motion>", self.update_status)
        self.canvas.bind("<ButtonPress-3>", self.right_click)
        self.canvas.bind("<ButtonPress-2>", self.start_pan)
        self.canvas.bind("<B2-Motion>", self.pan)
        
        # Keyboard shortcuts
        self.root.bind("<Control-n>", lambda e: self.new_image())
        self.root.bind("<Control-o>", lambda e: self.open_image())
        self.root.bind("<Control-s>", lambda e: self.save_image())
        self.root.bind("<Control-z>", lambda e: self.undo())
        self.root.bind("<Control-y>", lambda e: self.redo())
        self.root.bind("<Control-plus>", lambda e: self.zoom_in())
        self.root.bind("<Control-minus>", lambda e: self.zoom_out())
        self.root.bind("<Control-0>", lambda e: self.zoom_100())
        self.root.bind("<Control-a>", lambda e: self.select_all())
        self.root.bind("<Control-c>", lambda e: self.copy())
        self.root.bind("<Control-x>", lambda e: self.cut())
        self.root.bind("<Control-v>", lambda e: self.paste())
        self.root.bind("<Delete>", lambda e: self.delete_selection())
        self.root.bind("<Control-f>", lambda e: self.toggle_fill_mode())
        self.root.bind("<Escape>", lambda e: self.clear_selection())

    def set_tool(self, tool):
        self.tool = tool
        self.status_text.config(text=f"Tool: {tool.capitalize()}")
        
        # Update cursor
        if tool in ["pencil", "brush", "eraser", "line", "rectangle", "circle", "polygon", "curve"]:
            self.canvas.config(cursor="cross")
        elif tool in ["select", "crop"]:
            self.canvas.config(cursor="cross")
        elif tool == "text":
            self.canvas.config(cursor="xterm")
        elif tool == "fill":
            self.canvas.config(cursor="spraycan")
        elif tool == "pickcolor":
            self.canvas.config(cursor="hand2")

    def pencil_tool(self):
        self.set_tool("pencil")
        
    def brush_tool(self):
        self.set_tool("brush")
        
    def eraser_tool(self):
        self.set_tool("eraser")
        
    def text_tool(self):
        self.set_tool("text")
        
    def line_tool(self):
        self.set_tool("line")
        
    def rectangle_tool(self):
        self.set_tool("rectangle")
        
    def circle_tool(self):
        self.set_tool("circle")
        
    def polygon_tool(self):
        self.set_tool("polygon")
        self.shape_points = []
        
    def curve_tool(self):
        self.set_tool("curve")
        self.shape_points = []
        
    def fill_tool(self):
        self.set_tool("fill")
        
    def pick_color_tool(self):
        self.set_tool("pickcolor")
        
    def select_tool(self):
        self.set_tool("select")
        self.clear_selection()
        
    def crop_tool(self):
        self.set_tool("crop")
        self.clear_selection()

    def set_color(self, color):
        self.color = color
        self.color_display.config(bg=color)

    def choose_color(self):
        color = colorchooser.askcolor(self.color, title="Choose color")[1]
        if color:
            self.set_color(color)

    def change_width(self, value):
        self.brush_size = self.size_var.get()

    def toggle_fill_mode(self):
        self.fill_mode = self.fill_var.get()

    def start_draw(self, event):
        self.start_x, self.start_y = event.x, event.y
        self.last_x, self.last_y = event.x, event.y
        
        if self.tool == "text":
            self.start_text_entry(event.x, event.y)
        elif self.tool == "polygon":
            if not self.shape_points:
                self.shape_points = [(event.x, event.y)]
                self.save_state()
            else:
                self.shape_points.append((event.x, event.y))
                self.canvas.create_line(self.shape_points[-2][0], self.shape_points[-2][1],
                                       event.x, event.y, fill=self.color, width=self.brush_size)
        elif self.tool == "curve":
            if not self.shape_points:
                self.shape_points = [(event.x, event.y)]
                self.save_state()
        elif self.tool == "select":
            self.clear_selection()
            self.selection_rect = self.canvas.create_rectangle(event.x, event.y, event.x, event.y,
                                                             outline="blue", dash=(4, 2))
        elif self.tool == "crop":
            self.clear_selection()
            self.crop_selection = self.canvas.create_rectangle(event.x, event.y, event.x, event.y,
                                                             outline="red", dash=(2, 2))
        else:
            self.save_state()

    def paint(self, event):
        if self.tool == "pencil":
            if self.last_x and self.last_y:
                self.canvas.create_line(self.last_x, self.last_y, event.x, event.y, 
                                       fill=self.color, width=self.brush_size, capstyle=tk.ROUND)
                self.draw.line((self.last_x, self.last_y, event.x, event.y), 
                              fill=self.color, width=self.brush_size)
            self.last_x, self.last_y = event.x, event.y
            
        elif self.tool == "brush":
            if self.last_x and self.last_y:
                self.canvas.create_line(self.last_x, self.last_y, event.x, event.y, 
                                       fill=self.color, width=self.brush_size*2, capstyle=tk.ROUND)
                self.draw.line((self.last_x, self.last_y, event.x, event.y), 
                              fill=self.color, width=self.brush_size*2)
            self.last_x, self.last_y = event.x, event.y
            
        elif self.tool == "eraser":
            if self.last_x and self.last_y:
                self.canvas.create_line(self.last_x, self.last_y, event.x, event.y, 
                                       fill="white", width=self.brush_size*3, capstyle=tk.ROUND)
                self.draw.line((self.last_x, self.last_y, event.x, event.y), 
                              fill="white", width=self.brush_size*3)
            self.last_x, self.last_y = event.x, event.y
            
        elif self.tool == "fill":
            # Simple flood fill implementation
            x, y = event.x, event.y
            try:
                # Get the color at the clicked position
                pixel_color = self.image.getpixel((x, y))
                # Create a mask for the flood fill
                mask = Image.new('1', self.image.size, 0)
                ImageDraw.floodfill(mask, (x, y), 1, thresh=50)
                # Apply the fill color to the original image
                filled = Image.new('RGB', self.image.size, self.color)
                self.image.paste(filled, mask=mask)
                # Update the canvas
                self.update_canvas_from_image()
            except Exception as e:
                print(f"Fill error: {e}")
        
        elif self.tool == "pickcolor":
            try:
                color = self.image.getpixel((event.x, event.y))
                self.set_color(f"#{color[0]:02x}{color[1]:02x}{color[2]:02x}")
            except:
                pass
                
        elif self.tool == "curve" and self.shape_points:
            if len(self.shape_points) == 1:
                self.canvas.create_line(self.shape_points[0][0], self.shape_points[0][1],
                                       event.x, event.y, fill=self.color, width=self.brush_size)
        
        elif self.tool == "select" and self.selection_rect:
            self.canvas.coords(self.selection_rect, self.start_x, self.start_y, event.x, event.y)
            
        elif self.tool == "crop" and self.crop_selection:
            self.canvas.coords(self.crop_selection, self.start_x, self.start_y, event.x, event.y)

    def reset(self, event):
        if self.tool == "line" and self.start_x and self.start_y:
            self.canvas.create_line(self.start_x, self.start_y, event.x, event.y, 
                                   fill=self.color, width=self.brush_size)
            self.draw.line((self.start_x, self.start_y, event.x, event.y), 
                          fill=self.color, width=self.brush_size)
            
        elif self.tool == "rectangle" and self.start_x and self.start_y:
            if self.fill_mode:
                self.canvas.create_rectangle(self.start_x, self.start_y, event.x, event.y, 
                                           fill=self.color, outline=self.color, width=self.brush_size)
                self.draw.rectangle((self.start_x, self.start_y, event.x, event.y), 
                                   fill=self.color, outline=self.color, width=self.brush_size)
            else:
                self.canvas.create_rectangle(self.start_x, self.start_y, event.x, event.y, 
                                           outline=self.color, width=self.brush_size)
                self.draw.rectangle((self.start_x, self.start_y, event.x, event.y), 
                                   outline=self.color, width=self.brush_size)
            
        elif self.tool == "circle" and self.start_x and self.start_y:
            if self.fill_mode:
                self.canvas.create_oval(self.start_x, self.start_y, event.x, event.y, 
                                      fill=self.color, outline=self.color, width=self.brush_size)
                self.draw.ellipse((self.start_x, self.start_y, event.x, event.y), 
                                 fill=self.color, outline=self.color, width=self.brush_size)
            else:
                self.canvas.create_oval(self.start_x, self.start_y, event.x, event.y, 
                                      outline=self.color, width=self.brush_size)
                self.draw.ellipse((self.start_x, self.start_y, event.x, event.y), 
                                 outline=self.color, width=self.brush_size)
                                 
        elif self.tool == "polygon" and len(self.shape_points) > 1:
            if self.fill_mode:
                self.canvas.create_polygon(self.shape_points, fill=self.color, outline=self.color, width=self.brush_size)
                self.draw.polygon(self.shape_points, fill=self.color, outline=self.color, width=self.brush_size)
            else:
                self.canvas.create_polygon(self.shape_points, outline=self.color, width=self.brush_size)
                self.draw.polygon(self.shape_points, outline=self.color, width=self.brush_size)
            self.shape_points = []
            
        elif self.tool == "curve" and len(self.shape_points) == 2:
            # Draw a simple curve using the two points
            x1, y1 = self.shape_points[0]
            x2, y2 = self.shape_points[1]
            x3, y3 = event.x, event.y
            
            # Draw a quadratic bezier curve
            self.canvas.create_line(x1, y1, x2, y2, x3, y3, smooth=True, 
                                  fill=self.color, width=self.brush_size)
            # For PIL, we'll approximate with multiple line segments
            for t in range(0, 101, 5):
                t = t / 100
                x = (1-t)**2*x1 + 2*(1-t)*t*x2 + t**2*x3
                y = (1-t)**2*y1 + 2*(1-t)*t*y2 + t**2*y3
                if t == 0:
                    last_x, last_y = x, y
                else:
                    self.draw.line((last_x, last_y, x, y), fill=self.color, width=self.brush_size)
                    last_x, last_y = x, y
            self.shape_points = []
        
        elif self.tool == "crop" and self.crop_selection:
            coords = self.canvas.coords(self.crop_selection)
            if coords[2] - coords[0] > 5 and coords[3] - coords[1] > 5:
                x1, y1, x2, y2 = map(int, coords)
                # Crop the image
                self.image = self.image.crop((x1, y1, x2, y2))
                self.draw = ImageDraw.Draw(self.image)
                width, height = self.image.size
                self.canvas_width = width
                self.canvas_height = height
                self.canvas.config(scrollregion=(0, 0, width, height))
                self.update_canvas_from_image()
                self.save_state()
            self.canvas.delete(self.crop_selection)
            self.crop_selection = None
        
        self.start_x, self.start_y = None, None
        self.last_x, self.last_y = None, None

    def update_status(self, event):
        self.status_text.config(text=f"Tool: {self.tool.capitalize()} | Size: {self.brush_size}")
        self.coord_text.config(text=f"({event.x}, {event.y})")

    def right_click(self, event):
        if self.tool == "pickcolor":
            try:
                color = self.image.getpixel((event.x, event.y))
                self.bg_color = f"#{color[0]:02x}{color[1]:02x}{color[2]:02x}"
            except:
                pass

    def start_pan(self, event):
        self.canvas.scan_mark(event.x, event.y)
        self.canvas.config(cursor="fleur")

    def pan(self, event):
        self.canvas.scan_dragto(event.x, event.y, gain=1)

    def start_text_entry(self, x, y):
        text_window = tk.Toplevel(self.root)
        text_window.title("Text Tool")
        text_window.geometry("400x300")
        text_window.transient(self.root)
        
        # Text formatting toolbar
        format_frame = ttk.Frame(text_window)
        format_frame.pack(fill=tk.X, padx=10, pady=5)
        
        font_label = ttk.Label(format_frame, text="Font:")
        font_label.pack(side=tk.LEFT)
        
        fonts = ["Arial", "Times New Roman", "Courier New", "Segoe UI", "Verdana", "Comic Sans MS"]
        font_var = tk.StringVar(value="Segoe UI")
        font_combo = ttk.Combobox(format_frame, textvariable=font_var, values=fonts, state="readonly")
        font_combo.pack(side=tk.LEFT, padx=5)
        
        size_label = ttk.Label(format_frame, text="Size:")
        size_label.pack(side=tk.LEFT, padx=(10, 0))
        
        sizes = [8, 9, 10, 11, 12, 14, 16, 18, 20, 24, 28, 32, 36, 48, 72]
        size_var = tk.StringVar(value="12")
        size_combo = ttk.Combobox(format_frame, textvariable=size_var, values=sizes, state="readonly", width=5)
        size_combo.pack(side=tk.LEFT, padx=5)
        
        # Text entry area
        text_entry = tk.Text(text_window, wrap=tk.WORD, font=("Segoe UI", 12))
        text_entry.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_entry.focus_set()
        
        def apply_text():
            text = text_entry.get("1.0", tk.END).strip()
            if text:
                font_name = font_var.get()
                font_size = int(size_var.get())
                font_config = (font_name, font_size)
                
                self.canvas.create_text(x, y, text=text, fill=self.color, 
                                      font=font_config, anchor=tk.NW)
                # For PIL, we need to use a different approach for text
                try:
                    # Try to load the font
                    font_obj = ImageFont.truetype(font_name.lower().replace(" ", "") + ".ttf", font_size)
                except:
                    try:
                        # Try common font paths
                        font_obj = ImageFont.truetype("arial.ttf", font_size)
                    except:
                        # Fall back to default font
                        font_obj = ImageFont.load_default()
                
                self.draw.text((x, y), text, fill=self.color, font=font_obj)
                self.save_state()
            text_window.destroy()
        
        btn_frame = ttk.Frame(text_window)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(btn_frame, text="Apply", command=apply_text).pack(side=tk.RIGHT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=text_window.destroy).pack(side=tk.RIGHT)

    def save_state(self):
        if len(self.undo_stack) > 50:  # Limit undo history
            self.undo_stack.pop(0)
        self.undo_stack.append(self.image.copy())
        self.redo_stack.clear()

    def undo(self):
        if len(self.undo_stack) > 1:
            self.redo_stack.append(self.image.copy())
            self.image = self.undo_stack.pop()
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.image.copy())
            self.image = self.redo_stack.pop()
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()

    def update_canvas_from_image(self):
        self.canvas.delete("all")
        photo = ImageTk.PhotoImage(self.image)
        self.canvas.create_image(0, 0, image=photo, anchor=tk.NW)
        self.canvas.image = photo

    def new_image(self):
        if messagebox.askyesno("New Image", "Create a new image? Current unsaved changes will be lost."):
            width = simpledialog.askinteger("New Image", "Width:", initialvalue=800, minvalue=1, maxvalue=5000)
            height = simpledialog.askinteger("New Image", "Height:", initialvalue=600, minvalue=1, maxvalue=5000)
            if width and height:
                self.canvas_width = width
                self.canvas_height = height
                self.image = Image.new("RGB", (width, height), "white")
                self.draw = ImageDraw.Draw(self.image)
                self.canvas.config(scrollregion=(0, 0, width, height))
                self.update_canvas_from_image()
                self.undo_stack.clear()
                self.redo_stack.clear()
                self.save_state()

    def open_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.tiff"),
                      ("All files", "*.*")]
        )
        if file_path:
            try:
                self.image = Image.open(file_path).convert("RGB")
                self.draw = ImageDraw.Draw(self.image)
                width, height = self.image.size
                self.canvas_width = width
                self.canvas_height = height
                self.canvas.config(scrollregion=(0, 0, width, height))
                self.update_canvas_from_image()
                self.current_file = file_path
                self.undo_stack.clear()
                self.redo_stack.clear()
                self.save_state()
            except Exception as e:
                messagebox.showerror("Error", f"Cannot open image: {e}")

    def save_image(self):
        if not self.current_file:
            self.save_as_image()
        else:
            try:
                self.image.save(self.current_file)
                messagebox.showinfo("Saved", "Image saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot save image: {e}")

    def save_as_image(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg;*.jpeg"), 
                      ("BMP files", "*.bmp"), ("GIF files", "*.gif"),
                      ("TIFF files", "*.tiff"), ("All files", "*.*")]
        )
        if file_path:
            try:
                self.image.save(file_path)
                self.current_file = file_path
                messagebox.showinfo("Saved", "Image saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Cannot save image: {e}")

    def print_image(self):
        messagebox.showinfo("Print", "Print functionality would be implemented here. In a real application, this would send the image to a printer.")

    def zoom_in(self):
        self.zoom_level *= 1.2
        self.canvas.scale("all", 0, 0, 1.2, 1.2)

    def zoom_out(self):
        self.zoom_level /= 1.2
        self.canvas.scale("all", 0, 0, 1/1.2, 1/1.2)

    def zoom_100(self):
        scale_factor = 1.0 / self.zoom_level
        self.canvas.scale("all", 0, 0, scale_factor, scale_factor)
        self.zoom_level = 1.0

    def rotate_image(self):
        angle = simpledialog.askinteger("Rotate", "Enter rotation angle (degrees):", initialvalue=90)
        if angle:
            self.image = self.image.rotate(angle, expand=True)
            self.draw = ImageDraw.Draw(self.image)
            width, height = self.image.size
            self.canvas.config(scrollregion=(0, 0, width, height))
            self.update_canvas_from_image()
            self.save_state()

    def flip_horizontal(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()

    def flip_vertical(self):
        self.image = self.image.transpose(Image.FLIP_TOP_BOTTOM)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()

    def apply_grayscale(self):
        self.image = self.image.convert("L").convert("RGB")
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()

    def apply_blur(self):
        self.image = self.image.filter(ImageFilter.BLUR)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()

    def select_all(self):
        self.clear_selection()
        self.selection_rect = self.canvas.create_rectangle(0, 0, self.canvas_width, self.canvas_height,
                                                         outline="blue", dash=(4, 2))
        self.tool = "select"

    def clear_selection(self):
        if self.selection_rect:
            self.canvas.delete(self.selection_rect)
            self.selection_rect = None
        if self.crop_selection:
            self.canvas.delete(self.crop_selection)
            self.crop_selection = None

    def cut(self):
        if self.selection_rect:
            coords = self.canvas.coords(self.selection_rect)
            x1, y1, x2, y2 = map(int, coords)
            # Copy to clipboard
            self.clipboard_image = self.image.crop((x1, y1, x2, y2))
            # Clear the selected area
            self.draw.rectangle((x1, y1, x2, y2), fill="white")
            self.update_canvas_from_image()
            self.save_state()
            self.clear_selection()

    def copy(self):
        if self.selection_rect:
            coords = self.canvas.coords(self.selection_rect)
            x1, y1, x2, y2 = map(int, coords)
            # Copy to clipboard
            self.clipboard_image = self.image.crop((x1, y1, x2, y2))

    def paste(self):
        if self.clipboard_image:
            # Ask for position
            x = simpledialog.askinteger("Paste", "X position:", initialvalue=10)
            y = simpledialog.askinteger("Paste", "Y position:", initialvalue=10)
            if x is not None and y is not None:
                self.image.paste(self.clipboard_image, (x, y))
                self.update_canvas_from_image()
                self.save_state()

    def delete_selection(self):
        if self.selection_rect:
            coords = self.canvas.coords(self.selection_rect)
            x1, y1, x2, y2 = map(int, coords)
            self.draw.rectangle((x1, y1, x2, y2), fill="white")
            self.update_canvas_from_image()
            self.save_state()
            self.clear_selection()

    def exit_app(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = PaintApp(root)
    root.mainloop()