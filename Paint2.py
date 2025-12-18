import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox, simpledialog
from PIL import Image, ImageTk, ImageDraw, ImageGrab
import os

class PaintXP:
    def __init__(self, root):
        self.root = root
        self.root.title("Paint - @hessamedien")
        self.root.geometry("800x600")
        self.root.configure(bg='#ece9d8')
        
        # Variables
        self.last_x, self.last_y = None, None
        self.color = "black"
        self.bg_color = "white"
        self.brush_size = 1
        self.tool = "pencil"
        self.fill_mode = False
        self.start_x, self.start_y = None, None
        self.selected_item = None
        self.undo_stack = []
        self.redo_stack = []
        self.zoom = 1.0
        self.current_image = None
        self.stamp_image = None
        self.text_item = None
        self.text_start_pos = None
        
        # Create menu
        self.create_menu()
        
        # Create toolbar
        self.create_toolbar()
        
        # Create color boxes
        self.create_color_palette()
        
        # Create status bar
        self.status_bar = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create canvas
        self.canvas_frame = tk.Frame(root, bg='#d4d0c8')
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        self.canvas = tk.Canvas(self.canvas_frame, bg="white", cursor="cross", 
                               width=600, height=400, scrollregion=(0, 0, 600, 400))
        
        # Add scrollbars
        self.v_scroll = tk.Scrollbar(self.canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.h_scroll = tk.Scrollbar(self.canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        self.canvas.configure(yscrollcommand=self.v_scroll.set, xscrollcommand=self.h_scroll.set)
        
        self.h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Initialize image
        self.image = Image.new("RGB", (600, 400), "white")
        self.draw = ImageDraw.Draw(self.image)
        
        # Bind events
        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<ButtonRelease-1>", self.reset)
        self.canvas.bind("<Motion>", self.update_status)
        self.canvas.bind("<Double-Button-1>", self.double_click)
        self.canvas.bind("<ButtonPress-3>", self.right_click)
        
        # Initialize with empty undo stack
        self.save_state()

    def create_menu(self):
        menu_bar = tk.Menu(self.root)
        
        # File menu
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="New", command=self.new_image, accelerator="Ctrl+N")
        file_menu.add_command(label="Open...", command=self.open_image, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_image, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As...", command=self.save_as_image)
        file_menu.add_separator()
        file_menu.add_command(label="Print...", command=self.print_image)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_app, accelerator="Alt+F4")
        menu_bar.add_cascade(label="File", menu=file_menu)
        
        # Edit menu
        edit_menu = tk.Menu(menu_bar, tearoff=0)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=self.paste, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="Select All", command=self.select_all, accelerator="Ctrl+A")
        edit_menu.add_command(label="Clear Selection", command=self.clear_selection)
        menu_bar.add_cascade(label="Edit", menu=edit_menu)
        
        # View menu
        view_menu = tk.Menu(menu_bar, tearoff=0)
        view_menu.add_command(label="Zoom In", command=self.zoom_in, accelerator="Ctrl+Plus")
        view_menu.add_command(label="Zoom Out", command=self.zoom_out, accelerator="Ctrl+Minus")
        view_menu.add_command(label="View Bitmap", command=self.view_bitmap, accelerator="Ctrl+F")
        menu_bar.add_cascade(label="View", menu=view_menu)
        
        # Image menu
        image_menu = tk.Menu(menu_bar, tearoff=0)
        image_menu.add_command(label="Flip/Rotate", command=self.flip_rotate, accelerator="Ctrl+R")
        image_menu.add_command(label="Stretch/Skew", command=self.stretch_skew, accelerator="Ctrl+W")
        image_menu.add_command(label="Invert Colors", command=self.invert_colors, accelerator="Ctrl+I")
        image_menu.add_command(label="Attributes", command=self.image_attributes, accelerator="Ctrl+E")
        image_menu.add_command(label="Clear Image", command=self.clear_image, accelerator="Ctrl+Shift+N")
        menu_bar.add_cascade(label="Image", menu=image_menu)
        
        # Colors menu
        colors_menu = tk.Menu(menu_bar, tearoff=0)
        colors_menu.add_command(label="Edit Colors...", command=self.edit_colors)
        menu_bar.add_cascade(label="Colors", menu=colors_menu)
        
        # Help menu
        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="Help Topics", command=self.help_topics)
        help_menu.add_separator()
        help_menu.add_command(label="About Paint", command=self.about_paint)
        menu_bar.add_cascade(label="Help", menu=help_menu)
        
        self.root.config(menu=menu_bar)
        
        # Bind keyboard shortcuts
        self.root.bind("<Control-n>", lambda e: self.new_image())
        self.root.bind("<Control-o>", lambda e: self.open_image())
        self.root.bind("<Control-s>", lambda e: self.save_image())
        self.root.bind("<Control-z>", lambda e: self.undo())
        self.root.bind("<Control-y>", lambda e: self.redo())
        self.root.bind("<Control-x>", lambda e: self.cut())
        self.root.bind("<Control-c>", lambda e: self.copy())
        self.root.bind("<Control-v>", lambda e: self.paste())
        self.root.bind("<Control-a>", lambda e: self.select_all())
        self.root.bind("<Control-plus>", lambda e: self.zoom_in())
        self.root.bind("<Control-minus>", lambda e: self.zoom_out())
        self.root.bind("<Control-f>", lambda e: self.view_bitmap())
        self.root.bind("<Control-r>", lambda e: self.flip_rotate())
        self.root.bind("<Control-w>", lambda e: self.stretch_skew())
        self.root.bind("<Control-i>", lambda e: self.invert_colors())
        self.root.bind("<Control-e>", lambda e: self.image_attributes())

    def create_toolbar(self):
        toolbar = tk.Frame(self.root, bd=1, relief=tk.RAISED, bg='#d4d0c8')
        toolbar.pack(side=tk.LEFT, fill=tk.Y)
        
        # Tool buttons with icons (using text as placeholder)
        tools = [
            ("select", "Select", self.select_tool),
            ("eraser", "Eraser", self.eraser_tool),
            ("fill", "Fill", self.fill_tool),
            ("pickcolor", "Pick Color", self.pickcolor_tool),
            ("magnifier", "Magnifier", self.magnifier_tool),
            ("pencil", "Pencil", self.pencil_tool),
            ("brush", "Brush", self.brush_tool),
            ("airbrush", "Airbrush", self.airbrush_tool),
            ("text", "Text", self.text_tool),
            ("line", "Line", self.line_tool),
            ("curve", "Curve", self.curve_tool),
            ("rect", "Rectangle", self.rectangle_tool),
            ("polygon", "Polygon", self.polygon_tool),
            ("ellipse", "Ellipse", self.ellipse_tool),
            ("rounded", "Rounded Rect", self.rounded_tool)
        ]
        
        for tool, text, command in tools:
            btn = tk.Button(toolbar, text=text, command=command, relief=tk.RAISED, 
                           bg='#d4d0c8', width=10, anchor=tk.W)
            btn.pack(side=tk.TOP, padx=2, pady=1, fill=tk.X)
        
        # Separator
        sep = tk.Frame(toolbar, width=2, bg='#a0a0a0', height=2)
        sep.pack(side=tk.TOP, padx=2, pady=5, fill=tk.X)
        
        # Brush shapes
        brush_frame = tk.Frame(toolbar, bg='#d4d0c8')
        brush_frame.pack(side=tk.TOP, padx=2, pady=5)
        tk.Label(brush_frame, text="Brush Shape:", bg='#d4d0c8').pack(anchor=tk.W)
        
        brush_shapes = [("Round", "round"), ("Square", "square"), ("Line", "line")]
        self.brush_shape = tk.StringVar(value="round")
        for text, value in brush_shapes:
            tk.Radiobutton(brush_frame, text=text, variable=self.brush_shape, 
                          value=value, bg='#d4d0c8').pack(anchor=tk.W)
        
        # Line width
        width_frame = tk.Frame(toolbar, bg='#d4d0c8')
        width_frame.pack(side=tk.TOP, padx=2, pady=5)
        tk.Label(width_frame, text="Line Width:", bg='#d4d0c8').pack(anchor=tk.W)
        
        line_widths = [("1px", 1), ("2px", 2), ("3px", 3), ("4px", 4), ("5px", 5)]
        self.line_width = tk.IntVar(value=1)
        for text, value in line_widths:
            tk.Radiobutton(width_frame, text=text, variable=self.line_width, 
                          value=value, bg='#d4d0c8', command=self.change_width).pack(anchor=tk.W)

    def create_color_palette(self):
        color_palette = tk.Frame(self.root, height=30, bg='#d4d0c8')
        color_palette.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Color boxes
        colors = [
            "#000000", "#808080", "#800000", "#808000", "#008000", 
            "#008080", "#000080", "#800080", "#808040", "#004040", 
            "#0080ff", "#004080", "#8000ff", "#ffffff", "#c0c0c0", 
            "#ff0000", "#ffff00", "#00ff00", "#00ffff", "#0000ff", 
            "#ff00ff", "#ffff80", "#00ff80", "#80ffff", "#8080ff", 
            "#ff80ff", "#ff8040", "#ff0080", "#804000", "#ffffff"
        ]
        
        color_frame = tk.Frame(color_palette, bg='#d4d0c8')
        color_frame.pack(side=tk.LEFT, padx=5, pady=2)
        
        for i, color in enumerate(colors):
            btn = tk.Button(color_frame, bg=color, width=2, height=1, relief=tk.RAISED,
                           command=lambda c=color: self.set_color(c))
            btn.grid(row=i//7, column=i%7, padx=1, pady=1)
        
        # Current color display
        color_display_frame = tk.Frame(color_palette, bg='#d4d0c8')
        color_display_frame.pack(side=tk.RIGHT, padx=5, pady=2)
        
        tk.Label(color_display_frame, text="Colors:", bg='#d4d0c8').pack(side=tk.LEFT)
        
        self.foreground_display = tk.Label(color_display_frame, bg=self.color, 
                                         relief=tk.SUNKEN, width=4, height=1)
        self.foreground_display.pack(side=tk.LEFT, padx=2)
        
        self.background_display = tk.Label(color_display_frame, bg=self.bg_color, 
                                         relief=tk.SUNKEN, width=4, height=1)
        self.background_display.pack(side=tk.LEFT, padx=2)
        
        # Swap colors button
        swap_btn = tk.Button(color_display_frame, text="↔", command=self.swap_colors,
                            relief=tk.RAISED, width=2)
        swap_btn.pack(side=tk.LEFT, padx=2)

    def set_tool(self, tool):
        self.tool = tool
        self.status_bar.config(text=f"Tool: {tool.capitalize()}")

    def select_tool(self):
        self.set_tool("select")
        
    def eraser_tool(self):
        self.set_tool("eraser")
        
    def fill_tool(self):
        self.set_tool("fill")
        
    def pickcolor_tool(self):
        self.set_tool("pickcolor")
        
    def magnifier_tool(self):
        self.set_tool("magnifier")
        
    def pencil_tool(self):
        self.set_tool("pencil")
        
    def brush_tool(self):
        self.set_tool("brush")
        
    def airbrush_tool(self):
        self.set_tool("airbrush")
        
    def text_tool(self):
        self.set_tool("text")
        
    def line_tool(self):
        self.set_tool("line")
        
    def curve_tool(self):
        self.set_tool("curve")
        
    def rectangle_tool(self):
        self.set_tool("rectangle")
        
    def polygon_tool(self):
        self.set_tool("polygon")
        
    def ellipse_tool(self):
        self.set_tool("ellipse")
        
    def rounded_tool(self):
        self.set_tool("rounded")

    def set_color(self, color):
        self.color = color
        self.foreground_display.config(bg=color)

    def set_bg_color(self, color):
        self.bg_color = color
        self.background_display.config(bg=color)

    def swap_colors(self):
        self.color, self.bg_color = self.bg_color, self.color
        self.foreground_display.config(bg=self.color)
        self.background_display.config(bg=self.bg_color)

    def change_width(self):
        self.brush_size = self.line_width.get()

    def start_draw(self, event):
        self.start_x, self.start_y = event.x, event.y
        self.last_x, self.last_y = event.x, event.y
        
        if self.tool == "text":
            self.text_start_pos = (event.x, event.y)
            self.text_item = self.canvas.create_text(event.x, event.y, text="", fill=self.color, anchor=tk.NW)
            self.text_window = tk.Toplevel(self.root)
            self.text_window.title("Text Tool")
            text_entry = tk.Text(self.text_window, height=5, width=30)
            text_entry.pack(padx=5, pady=5)
            text_entry.focus_set()
            
            def apply_text():
                text = text_entry.get("1.0", tk.END).strip()
                self.canvas.itemconfig(self.text_item, text=text)
                self.draw.text(self.text_start_pos, text, fill=self.color)
                self.text_window.destroy()
                self.save_state()
            
            apply_btn = tk.Button(self.text_window, text="Apply", command=apply_text)
            apply_btn.pack(side=tk.RIGHT, padx=5, pady=5)
            cancel_btn = tk.Button(self.text_window, text="Cancel", command=self.text_window.destroy)
            cancel_btn.pack(side=tk.RIGHT, padx=5, pady=5)
        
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
                brush_shape = self.brush_shape.get()
                if brush_shape == "round":
                    radius = self.brush_size
                    self.canvas.create_oval(event.x-radius, event.y-radius, 
                                           event.x+radius, event.y+radius, 
                                           fill=self.color, outline=self.color)
                    self.draw.ellipse((event.x-radius, event.y-radius, 
                                      event.x+radius, event.y+radius), 
                                     fill=self.color, outline=self.color)
                elif brush_shape == "square":
                    size = self.brush_size
                    self.canvas.create_rectangle(event.x-size, event.y-size, 
                                                event.x+size, event.y+size, 
                                                fill=self.color, outline=self.color)
                    self.draw.rectangle((event.x-size, event.y-size, 
                                       event.x+size, event.y+size), 
                                      fill=self.color, outline=self.color)
            self.last_x, self.last_y = event.x, event.y
            
        elif self.tool == "eraser":
            if self.last_x and self.last_y:
                self.canvas.create_line(self.last_x, self.last_y, event.x, event.y, 
                                       fill="white", width=self.brush_size*3, capstyle=tk.ROUND)
                self.draw.line((self.last_x, self.last_y, event.x, event.y), 
                              fill="white", width=self.brush_size*3)
            self.last_x, self.last_y = event.x, event.y
            
        elif self.tool == "fill":
            # Flood fill implementation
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
            
        elif self.tool == "ellipse" and self.start_x and self.start_y:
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
        
        self.start_x, self.start_y = None, None
        self.last_x, self.last_y = None, None
        
        # Save state for undo
        self.save_state()

    def update_status(self, event):
        self.status_bar.config(text=f"Position: ({event.x}, {event.y}) | Tool: {self.tool.capitalize()} | Size: {self.brush_size}")

    def double_click(self, event):
        if self.tool == "fill":
            self.paint(event)

    def right_click(self, event):
        if self.tool == "pickcolor":
            try:
                color = self.image.getpixel((event.x, event.y))
                self.set_bg_color(f"#{color[0]:02x}{color[1]:02x}{color[2]:02x}")
            except:
                pass

    def save_state(self):
        # Save current canvas state for undo
        if len(self.undo_stack) > 10:  # Limit undo history
            self.undo_stack.pop(0)
        self.undo_stack.append(self.image.copy())
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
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
        if messagebox.askyesno("New Image", "Start a new image?"):
            width = simpledialog.askinteger("New Image", "Width:", initialvalue=600, minvalue=1, maxvalue=5000)
            height = simpledialog.askinteger("New Image", "Height:", initialvalue=400, minvalue=1, maxvalue=5000)
            if width and height:
                self.image = Image.new("RGB", (width, height), "white")
                self.draw = ImageDraw.Draw(self.image)
                self.canvas.config(scrollregion=(0, 0, width, height))
                self.update_canvas_from_image()
                self.save_state()

    def open_image(self):
        file_path = filedialog.askopenfilename(filetypes=[
            ("Image files", "*.bmp;*.png;*.jpg;*.jpeg;*.gif"),
            ("All files", "*.*")
        ])
        if file_path:
            try:
                self.image = Image.open(file_path).convert("RGB")
                self.draw = ImageDraw.Draw(self.image)
                width, height = self.image.size
                self.canvas.config(scrollregion=(0, 0, width, height))
                self.update_canvas_from_image()
                self.save_state()
            except Exception as e:
                messagebox.showerror("Error", f"Could not open image: {e}")

    def save_image(self):
        if not hasattr(self, 'current_file') or not self.current_file:
            self.save_as_image()
        else:
            try:
                self.image.save(self.current_file)
                messagebox.showinfo("Saved", "Image saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save image: {e}")

    def save_as_image(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg;*.jpeg"),
                ("BMP files", "*.bmp"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            try:
                self.image.save(file_path)
                self.current_file = file_path
                messagebox.showinfo("Saved", "Image saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save image: {e}")

    def clear_image(self):
        if messagebox.askyesno("Clear Image", "Clear the entire image?"):
            self.image = Image.new("RGB", self.image.size, "white")
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
            self.save_state()

    def select_all(self):
        self.canvas.select_all()

    def clear_selection(self):
        self.canvas.clear_selection()

    def cut(self):
        # Implementation for cut
        pass

    def copy(self):
        # Implementation for copy
        pass

    def paste(self):
        # Implementation for paste
        pass

    def zoom_in(self):
        self.zoom(1.25)

    def zoom_out(self):
        self.zoom(0.8)

    def zoom(self, factor):
        self.zoom *= factor
        # Implementation for zoom
        pass

    def view_bitmap(self):
        # Show image in full screen
        view_window = tk.Toplevel(self.root)
        view_window.title("Bitmap View")
        view_window.attributes('-fullscreen', True)
        
        photo = ImageTk.PhotoImage(self.image)
        label = tk.Label(view_window, image=photo)
        label.image = photo
        label.pack(expand=True, fill=tk.BOTH)
        
        def close_view(event):
            view_window.destroy()
        
        view_window.bind("<Escape>", close_view)
        view_window.bind("<Button-1>", close_view)

    def flip_rotate(self):
        # Flip or rotate dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Flip and Rotate")
        dialog.transient(self.root)
        dialog.grab_set()
        
        option = tk.IntVar(value=1)
        tk.Radiobutton(dialog, text="Flip horizontal", variable=option, value=1).pack(anchor=tk.W)
        tk.Radiobutton(dialog, text="Flip vertical", variable=option, value=2).pack(anchor=tk.W)
        tk.Radiobutton(dialog, text="Rotate by angle", variable=option, value=3).pack(anchor=tk.W)
        
        angle_frame = tk.Frame(dialog)
        angle_frame.pack(fill=tk.X, padx=5, pady=5)
        tk.Radiobutton(angle_frame, text="90°", variable=option, value=4).pack(side=tk.LEFT)
        tk.Radiobutton(angle_frame, text="180°", variable=option, value=5).pack(side=tk.LEFT)
        tk.Radiobutton(angle_frame, text="270°", variable=option, value=6).pack(side=tk.LEFT)
        
        def apply():
            if option.get() == 1:
                self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
            elif option.get() == 2:
                self.image = self.image.transpose(Image.FLIP_TOP_BOTTOM)
            elif option.get() == 4:
                self.image = self.image.transpose(Image.ROTATE_90)
            elif option.get() == 5:
                self.image = self.image.transpose(Image.ROTATE_180)
            elif option.get() == 6:
                self.image = self.image.transpose(Image.ROTATE_270)
            
            self.draw = ImageDraw.Draw(self.image)
            self.update_canvas_from_image()
            self.save_state()
            dialog.destroy()
        
        btn_frame = tk.Frame(dialog)
        btn_frame.pack(fill=tk.X, padx=5, pady=5)
        tk.Button(btn_frame, text="OK", command=apply).pack(side=tk.RIGHT, padx=5)
        tk.Button(btn_frame, text="Cancel", command=dialog.destroy).pack(side=tk.RIGHT, padx=5)

    def stretch_skew(self):
        # Stretch and skew dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Stretch and Skew")
        dialog.transient(self.root)
        dialog.grab_set()
        
        notebook = tk.ttk.Notebook(dialog)
        stretch_frame = tk.Frame(notebook)
        skew_frame = tk.Frame(notebook)
        notebook.add(stretch_frame, text="Stretch")
        notebook.add(skew_frame, text="Skew")
        notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Stretch tab
        tk.Label(stretch_frame, text="Horizontal (%):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        h_stretch = tk.Entry(stretch_frame, width=10)
        h_stretch.insert(0, "100")
        h_stretch.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(stretch_frame, text="Vertical (%):").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        v_stretch = tk.Entry(stretch_frame, width=10)
        v_stretch.insert(0, "100")
        v_stretch.grid(row=1, column=1, padx=5, pady=5)
        
        # Skew tab
        tk.Label(skew_frame, text="Horizontal (degrees):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        h_skew = tk.Entry(skew_frame, width=10)
        h_skew.insert(0, "0")
        h_skew.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(skew_frame, text="Vertical (degrees):").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        v_skew = tk.Entry(skew_frame, width=10)
        v_skew.insert(0, "0")
        v_skew.grid(row=1, column=1, padx=5, pady=5)
        
        def apply():
            # Implementation for stretch/skew
            dialog.destroy()
        
        btn_frame = tk.Frame(dialog)
        btn_frame.pack(fill=tk.X, padx=5, pady=5)
        tk.Button(btn_frame, text="OK", command=apply).pack(side=tk.RIGHT, padx=5)
        tk.Button(btn_frame, text="Cancel", command=dialog.destroy).pack(side=tk.RIGHT, padx=5)

    def invert_colors(self):
        # Invert colors
        from PIL import ImageOps
        self.image = ImageOps.invert(self.image)
        self.draw = ImageDraw.Draw(self.image)
        self.update_canvas_from_image()
        self.save_state()

    def image_attributes(self):
        # Image attributes dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Attributes")
        dialog.transient(self.root)
        dialog.grab_set()
        
        width, height = self.image.size
        
        tk.Label(dialog, text="Width:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        width_entry = tk.Entry(dialog, width=10)
        width_entry.insert(0, str(width))
        width_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Height:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        height_entry = tk.Entry(dialog, width=10)
        height_entry.insert(0, str(height))
        height_entry.grid(row=1, column=1, padx=5, pady=5)
        
        units = tk.StringVar(value="pixels")
        tk.Radiobutton(dialog, text="Pixels", variable=units, value="pixels").grid(row=2, column=0, sticky=tk.W, padx=5)
        tk.Radiobutton(dialog, text="Inches", variable=units, value="inches").grid(row=2, column=1, sticky=tk.W, padx=5)
        tk.Radiobutton(dialog, text="Cm", variable=units, value="cm").grid(row=2, column=2, sticky=tk.W, padx=5)
        
        colors = tk.StringVar(value="colors")
        tk.Radiobutton(dialog, text="Colors", variable=colors, value="colors").grid(row=3, column=0, sticky=tk.W, padx=5)
        tk.Radiobutton(dialog, text="Black and white", variable=colors, value="bw").grid(row=3, column=1, sticky=tk.W, padx=5)
        
        def apply():
            new_width = int(width_entry.get())
            new_height = int(height_entry.get())
            if new_width != width or new_height != height:
                self.image = self.image.resize((new_width, new_height))
                self.draw = ImageDraw.Draw(self.image)
                self.canvas.config(scrollregion=(0, 0, new_width, new_height))
                self.update_canvas_from_image()
                self.save_state()
            
            if colors.get() == "bw":
                self.image = self.image.convert("L").convert("RGB")
                self.draw = ImageDraw.Draw(self.image)
                self.update_canvas_from_image()
                self.save_state()
            
            dialog.destroy()
        
        btn_frame = tk.Frame(dialog)
        btn_frame.grid(row=4, column=0, columnspan=3, pady=10)
        tk.Button(btn_frame, text="OK", command=apply).pack(side=tk.RIGHT, padx=5)
        tk.Button(btn_frame, text="Cancel", command=dialog.destroy).pack(side=tk.RIGHT, padx=5)

    def edit_colors(self):
        color = colorchooser.askcolor(self.color, title="Edit Colors")[1]
        if color:
            self.set_color(color)

    def print_image(self):
        messagebox.showinfo("Print", "Print functionality would be implemented here")

    def help_topics(self):
        messagebox.showinfo("Help", "Paint Help topics would be displayed here")

    def about_paint(self):
        about = tk.Toplevel(self.root)
        about.title("About Paint")
        about.geometry("300x200")
        about.resizable(False, False)
        about.transient(self.root)
        about.grab_set()
        
        tk.Label(about, text="Paint", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Label(about, text="Version 1.0 (Python Edition)").pack(pady=5)
        tk.Label(about, text="© 2023 @hessamedien").pack(pady=5)
        tk.Label(about, text="A clone of Microsoft Paint for Windows XP").pack(pady=10)
        
        ok_btn = tk.Button(about, text="OK", command=about.destroy, width=10)
        ok_btn.pack(pady=10)
        ok_btn.focus_set()

    def exit_app(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = PaintXP(root)
    root.mainloop()