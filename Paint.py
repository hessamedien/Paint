import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox
from PIL import Image, ImageDraw, ImageTk

class XPPaint:
    def __init__(self, root):
        self.root = root
        self.root.title("XP Paint - @hessamedien")
        self.root.geometry("1000x700")
        self.root.configure(bg="#d4d0c8")

        self.brush_color = "#000000"
        self.bg_color = "#ffffff"
        self.brush_size = 3
        self.tool = "brush"
        self.drawing = False
        self.last_x, self.last_y = None, None

        self.image = Image.new("RGB", (900, 600), self.bg_color)
        self.draw = ImageDraw.Draw(self.image)

        self.setup_ui()

    def setup_ui(self):
        # Menu
        menubar = tk.Menu(self.root)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="New", command=self.clear_canvas)
        filemenu.add_command(label="Open", command=self.open_image)
        filemenu.add_command(label="Save", command=self.save_image)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=filemenu)

        editmenu = tk.Menu(menubar, tearoff=0)
        editmenu.add_command(label="Undo", command=self.undo)
        menubar.add_cascade(label="Edit", menu=editmenu)

        self.root.config(menu=menubar)

        # Toolbar
        toolbar = tk.Frame(self.root, bg="#d4d0c8", height=40)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        def tool_button(name, cmd):
            return tk.Button(toolbar, text=name, width=8, relief=tk.RAISED, bg="#f0f0f0", command=cmd)

        tool_button("Brush", lambda: self.set_tool("brush")).pack(side=tk.LEFT, padx=2, pady=2)
        tool_button("Eraser", lambda: self.set_tool("eraser")).pack(side=tk.LEFT, padx=2, pady=2)
        tool_button("Line", lambda: self.set_tool("line")).pack(side=tk.LEFT, padx=2, pady=2)
        tool_button("Rect", lambda: self.set_tool("rect")).pack(side=tk.LEFT, padx=2, pady=2)
        tool_button("Oval", lambda: self.set_tool("oval")).pack(side=tk.LEFT, padx=2, pady=2)
        tool_button("Color", self.choose_color).pack(side=tk.LEFT, padx=2, pady=2)
        tool_button("Clear", self.clear_canvas).pack(side=tk.LEFT, padx=2, pady=2)

        # Canvas
        self.canvas = tk.Canvas(self.root, bg=self.bg_color, width=900, height=600, cursor="cross")
        self.canvas.pack(padx=10, pady=10)
        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw_motion)
        self.canvas.bind("<ButtonRelease-1>", self.end_draw)

        self.canvas_image = ImageTk.PhotoImage(self.image)
        self.canvas_img_id = self.canvas.create_image(0, 0, anchor=tk.NW, image=self.canvas_image)

    def set_tool(self, tool):
        self.tool = tool

    def choose_color(self):
        color = colorchooser.askcolor(title="Select Color")[1]
        if color:
            self.brush_color = color

    def clear_canvas(self):
        self.canvas.delete("all")
        self.image.paste(self.bg_color, [0, 0, self.image.size[0], self.image.size[1]])
        self.canvas_image = ImageTk.PhotoImage(self.image)
        self.canvas_img_id = self.canvas.create_image(0, 0, anchor=tk.NW, image=self.canvas_image)

    def save_image(self):
        file = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG files", "*.png"), ("All files", "*.*")])
        if file:
            self.image.save(file)
            messagebox.showinfo("Saved", f"Image saved to:\n{file}")

    def open_image(self):
        file = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.bmp")])
        if file:
            opened = Image.open(file).resize((900, 600))
            self.image.paste(opened)
            self.draw = ImageDraw.Draw(self.image)
            self.canvas_image = ImageTk.PhotoImage(self.image)
            self.canvas.create_image(0, 0, anchor=tk.NW, image=self.canvas_image)

    def undo(self):
        # Placeholder for undo logic
        messagebox.showinfo("Undo", "Undo not implemented yet.")

    def start_draw(self, event):
        self.drawing = True
        self.last_x, self.last_y = event.x, event.y
        self.start_x, self.start_y = event.x, event.y

    def draw_motion(self, event):
        if not self.drawing:
            return
        if self.tool == "brush":
            self.canvas.create_line(self.last_x, self.last_y, event.x, event.y,
                                    fill=self.brush_color, width=self.brush_size, capstyle=tk.ROUND)
            self.draw.line([self.last_x, self.last_y, event.x, event.y],
                           fill=self.brush_color, width=self.brush_size)
            self.last_x, self.last_y = event.x, event.y
        elif self.tool == "eraser":
            eraser_size = 10
            x1, y1 = (event.x - eraser_size), (event.y - eraser_size)
            x2, y2 = (event.x + eraser_size), (event.y + eraser_size)
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=self.bg_color, outline=self.bg_color)
            self.draw.rectangle([x1, y1, x2, y2], fill=self.bg_color)

    def end_draw(self, event):
        if not self.drawing:
            return
        if self.tool == "line":
            self.canvas.create_line(self.start_x, self.start_y, event.x, event.y,
                                    fill=self.brush_color, width=self.brush_size)
            self.draw.line([self.start_x, self.start_y, event.x, event.y],
                           fill=self.brush_color, width=self.brush_size)
        elif self.tool == "rect":
            self.canvas.create_rectangle(self.start_x, self.start_y, event.x, event.y,
                                         outline=self.brush_color, width=self.brush_size)
            self.draw.rectangle([self.start_x, self.start_y, event.x, event.y],
                                outline=self.brush_color, width=self.brush_size)
        elif self.tool == "oval":
            self.canvas.create_oval(self.start_x, self.start_y, event.x, event.y,
                                    outline=self.brush_color, width=self.brush_size)
            self.draw.ellipse([self.start_x, self.start_y, event.x, event.y],
                              outline=self.brush_color, width=self.brush_size)
        self.drawing = False

if __name__ == "__main__":
    root = tk.Tk()
    app = XPPaint(root)
    root.mainloop()