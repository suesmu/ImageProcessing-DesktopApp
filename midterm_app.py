import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import cv2
import numpy as np
from PIL import Image, ImageTk
from matplotlib import pyplot as plt

class ImageProcessingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Midterm-Sultan Esen Murat 21070006039")
        self.root.geometry("1300x850")

        self.original_image = None
        self.processed_image = None

        self.setup_ui()

    def setup_ui(self):
        # Üst
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open Image", command=self.open_image)
        file_menu.add_command(label="Save Result", command=self.save_image)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        # Ana Düzen
        main_pane = tk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_pane.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Sol
        control_frame = tk.Frame(main_pane, width=300)
        self.tabs = ttk.Notebook(control_frame)
        self.tabs.pack(fill=tk.BOTH, expand=True)

        # Sekmeler
        self.create_basic_tab()
        self.create_affine_tab()
        self.create_intensity_tab()
        self.create_spatial_tab()
        self.create_morph_tab()
        self.create_hist_tab()


        tk.Button(control_frame, text="RESET TO ORIGINAL", bg="#ffcccc", command=self.reset_image).pack(fill=tk.X,
                                                                                                        pady=10)

        main_pane.add(control_frame)

        # Sağ
        image_frame = tk.Frame(main_pane)
        main_pane.add(image_frame)

        # İki panel yan yana
        self.lbl_original = tk.Label(image_frame, text="Original Image", bg="gray", relief="sunken")
        self.lbl_original.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=2)

        self.lbl_processed = tk.Label(image_frame, text="Processed Image", bg="gray", relief="sunken")
        self.lbl_processed.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH, padx=2)

    # UI Sekme Oluşturucuları

    def create_basic_tab(self):
        tab = tk.Frame(self.tabs)
        self.tabs.add(tab, text="Basics")

        tk.Button(tab, text="Grayscale", command=self.convert_grayscale).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Flip Horizontal", command=lambda: self.flip_image(1)).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Flip Vertical", command=lambda: self.flip_image(0)).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Rotate 90° Clockwise", command=lambda: self.rotate_90(cv2.ROTATE_90_CLOCKWISE)).pack(
            fill=tk.X, pady=2)
        tk.Button(tab, text="Rotate 90° Counter Clockwise", command=lambda: self.rotate_90(cv2.ROTATE_90_COUNTERCLOCKWISE)).pack(
            fill=tk.X, pady=2)

    def create_affine_tab(self):
        tab = tk.Frame(self.tabs)
        self.tabs.add(tab, text="Affine")

        #Rotate Custom
        lf_rot = tk.LabelFrame(tab, text="Rotate")
        lf_rot.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(lf_rot, text="Angle:").pack(side=tk.LEFT, padx=2)
        self.entry_angle = tk.Entry(lf_rot, width=5)
        self.entry_angle.insert(0, "45")
        self.entry_angle.pack(side=tk.LEFT, padx=2)
        tk.Button(lf_rot, text="Apply", command=self.affine_rotate).pack(side=tk.LEFT, padx=5)

        # Scale
        lf_scale = tk.LabelFrame(tab, text="Scale (X / Y)")
        lf_scale.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(lf_scale, text="X:").pack(side=tk.LEFT)
        self.entry_scale_x = tk.Entry(lf_scale, width=4)
        self.entry_scale_x.insert(0, "1.0")
        self.entry_scale_x.pack(side=tk.LEFT, padx=2)

        tk.Label(lf_scale, text="Y:").pack(side=tk.LEFT)
        self.entry_scale_y = tk.Entry(lf_scale, width=4)
        self.entry_scale_y.insert(0, "1.0")
        self.entry_scale_y.pack(side=tk.LEFT, padx=2)

        tk.Button(lf_scale, text="Apply", command=self.affine_scale).pack(side=tk.LEFT, padx=5)

        # Translate
        lf_trans = tk.LabelFrame(tab, text="Translate (px)")
        lf_trans.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(lf_trans, text="X:").pack(side=tk.LEFT)
        self.entry_trans_x = tk.Entry(lf_trans, width=4)
        self.entry_trans_x.insert(0, "50")
        self.entry_trans_x.pack(side=tk.LEFT, padx=2)

        tk.Label(lf_trans, text="Y:").pack(side=tk.LEFT)
        self.entry_trans_y = tk.Entry(lf_trans, width=4)
        self.entry_trans_y.insert(0, "50")
        self.entry_trans_y.pack(side=tk.LEFT, padx=2)

        tk.Button(lf_trans, text="Apply", command=self.affine_translate).pack(side=tk.LEFT, padx=5)

        # Shear
        lf_shear = tk.LabelFrame(tab, text="Shear")
        lf_shear.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(lf_shear, text="X:").pack(side=tk.LEFT)
        self.entry_shear_x = tk.Entry(lf_shear, width=4)
        self.entry_shear_x.insert(0, "0.2")
        self.entry_shear_x.pack(side=tk.LEFT, padx=2)

        tk.Label(lf_shear, text="Y:").pack(side=tk.LEFT)
        self.entry_shear_y = tk.Entry(lf_shear, width=4)
        self.entry_shear_y.insert(0, "0.0")
        self.entry_shear_y.pack(side=tk.LEFT, padx=2)

        tk.Button(lf_shear, text="Apply", command=self.affine_shear).pack(side=tk.LEFT, padx=5)

    def create_intensity_tab(self):
        tab = tk.Frame(self.tabs)
        self.tabs.add(tab, text="Intensity")

        tk.Button(tab, text="Negative", command=self.apply_negative).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Contrast Stretching", command=self.apply_contrast_stretching).pack(fill=tk.X, pady=2)

        tk.Label(tab, text="Gamma Correction:").pack(pady=5)
        self.gamma_val = tk.DoubleVar(value=1.0)
        scale = tk.Scale(tab, variable=self.gamma_val, from_=0.1, to=3.0, resolution=0.1, orient=tk.HORIZONTAL)
        scale.pack(fill=tk.X)
        tk.Button(tab, text="Apply Gamma", command=self.apply_gamma).pack(fill=tk.X, pady=2)

    def create_spatial_tab(self):
        tab = tk.Frame(self.tabs)
        self.tabs.add(tab, text="Filters")

        tk.Label(tab, text="Kernel Size (k):").pack()
        self.kernel_size = tk.IntVar(value=3)
        # Sadece Spinbox ile kontrol sağlıyoruz, ekstra fonksiyon yok.
        tk.Spinbox(tab, from_=3, to=15, increment=2, textvariable=self.kernel_size).pack()

        tk.Button(tab, text="Mean / Box Filter", command=self.apply_mean_filter).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Gaussian Filter", command=self.apply_gaussian_filter).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Median Filter", command=self.apply_median_filter).pack(fill=tk.X, pady=2)
        tk.Label(tab, text="Edges:").pack(pady=5)
        tk.Button(tab, text="Laplacian", command=self.apply_laplacian).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Sobel X", command=lambda: self.apply_sobel(1, 0)).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Sobel Y", command=lambda: self.apply_sobel(0, 1)).pack(fill=tk.X, pady=2)

    def create_morph_tab(self):
        tab = tk.Frame(self.tabs)
        self.tabs.add(tab, text="Morph")

        tk.Button(tab, text="Otsu Threshold (Binary)", command=self.apply_otsu).pack(fill=tk.X, pady=2)

        tk.Label(tab, text="Morph Operations (k=3):").pack(pady=5)
        tk.Button(tab, text="Erode", command=lambda: self.apply_morph(cv2.MORPH_ERODE)).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Dilate", command=lambda: self.apply_morph(cv2.MORPH_DILATE)).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Open", command=lambda: self.apply_morph(cv2.MORPH_OPEN)).pack(fill=tk.X, pady=2)
        tk.Button(tab, text="Close", command=lambda: self.apply_morph(cv2.MORPH_CLOSE)).pack(fill=tk.X, pady=2)

    def create_hist_tab(self):
        tab = tk.Frame(self.tabs)
        self.tabs.add(tab, text="Hist")

        tk.Button(tab, text="Show Histogram", command=self.show_histogram).pack(fill=tk.X, pady=5)
        tk.Button(tab, text="Histogram Equalization", command=self.hist_equalization).pack(fill=tk.X, pady=5)
        tk.Label(tab, text="* Eq requires Grayscale", fg="red", font=("Arial", 8)).pack()

    # Yardımcı Fonksiyonlar

    def ensure_gray(self):
        if len(self.processed_image.shape) == 3:
            return cv2.cvtColor(self.processed_image, cv2.COLOR_BGR2GRAY)
        return self.processed_image

    def refresh_display(self):
        if self.original_image is None: return

        self.display_image(self.original_image, self.lbl_original)

        if self.processed_image is not None:
            self.display_image(self.processed_image, self.lbl_processed)

    def display_image(self, img_arr, label_widget):
        # BGR to RGB
        if len(img_arr.shape) == 3:
            img_rgb = cv2.cvtColor(img_arr, cv2.COLOR_BGR2RGB)
        else:
            img_rgb = cv2.cvtColor(img_arr, cv2.COLOR_GRAY2RGB)

        img_pil = Image.fromarray(img_rgb)

        #Sığdırma
        base_width = 600
        w_percent = (base_width / float(img_pil.size[0]))
        h_size = int((float(img_pil.size[1]) * float(w_percent)))

        if h_size > 600:
            h_size = 600
            w_percent = (h_size / float(img_pil.size[1]))
            base_width = int((float(img_pil.size[0]) * float(w_percent)))

        img_pil = img_pil.resize((base_width, h_size), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img_pil)

        label_widget.config(image=img_tk)
        label_widget.image = img_tk

    #Dosya İşlemleri
    def open_image(self):
        path = filedialog.askopenfilename()
        if path:
            self.original_image = cv2.imread(path)
            if self.original_image is None:
                messagebox.showerror("Error", "Could not load image.")
                return
            self.processed_image = self.original_image.copy()
            self.refresh_display()

    def save_image(self):
        if self.processed_image is None: return
        path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png"), ("JPG", "*.jpg")])
        if path:
            cv2.imwrite(path, self.processed_image)
            messagebox.showinfo("Saved", "Image saved successfully.")

    def reset_image(self):
        if self.original_image is not None:
            self.processed_image = self.original_image.copy()
            self.refresh_display()

    #ÖZELLİK

    # 1. BASICS
    def convert_grayscale(self):
        if self.processed_image is None: return
        if len(self.processed_image.shape) == 3:
            self.processed_image = cv2.cvtColor(self.processed_image, cv2.COLOR_BGR2GRAY)
        self.refresh_display()

    def flip_image(self, code):
        if self.processed_image is None: return
        self.processed_image = cv2.flip(self.processed_image, code)
        self.refresh_display()

    def rotate_90(self, code):
        if self.processed_image is None: return
        self.processed_image = cv2.rotate(self.processed_image, code)
        self.refresh_display()

    # 2. AFFINE TRANSFORMS

    def affine_rotate(self):
        if self.processed_image is None: return
        try:
            angle = float(self.entry_angle.get())
            rows, cols = self.processed_image.shape[:2]
            M = cv2.getRotationMatrix2D((cols / 2, rows / 2), angle, 1)
            self.processed_image = cv2.warpAffine(self.processed_image, M, (cols, rows))
            self.refresh_display()
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid number for Angle.")

    def affine_scale(self):
        if self.processed_image is None: return
        try:
            fx = float(self.entry_scale_x.get())
            fy = float(self.entry_scale_y.get())
            if fx > 0 and fy > 0:
                self.processed_image = cv2.resize(self.processed_image, None, fx=fx, fy=fy)
                self.refresh_display()
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numbers for Scale.")

    def affine_translate(self):
        if self.processed_image is None: return
        try:
            dx = int(self.entry_trans_x.get())
            dy = int(self.entry_trans_y.get())
            rows, cols = self.processed_image.shape[:2]
            M = np.float32([[1, 0, dx], [0, 1, dy]])
            self.processed_image = cv2.warpAffine(self.processed_image, M, (cols, rows))
            self.refresh_display()
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid integers for Translate.")

    def affine_shear(self):
        if self.processed_image is None: return
        try:
            shx = float(self.entry_shear_x.get())
            shy = float(self.entry_shear_y.get())
            rows, cols = self.processed_image.shape[:2]
            M = np.float32([[1, shx, 0], [shy, 1, 0]])
            self.processed_image = cv2.warpAffine(self.processed_image, M, (int(cols * 1.5), int(rows * 1.5)))
            self.refresh_display()
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numbers for Shear.")

    # 3. INTENSITY
    def apply_negative(self):
        if self.processed_image is None: return
        self.processed_image = 255 - self.processed_image
        self.refresh_display()

    def apply_contrast_stretching(self):
        if self.processed_image is None: return
        norm_img = cv2.normalize(self.processed_image, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX,
                                 dtype=cv2.CV_8U)
        self.processed_image = norm_img
        self.refresh_display()

    def apply_gamma(self):
        if self.processed_image is None: return
        gamma = self.gamma_val.get()
        invGamma = 1.0 / gamma
        table = np.array([((i / 255.0) ** invGamma) * 255 for i in np.arange(0, 256)]).astype("uint8")
        self.processed_image = cv2.LUT(self.processed_image, table)
        self.refresh_display()

    # 4. SPATIAL FILTERS
    def apply_mean_filter(self):
        if self.processed_image is None: return
        k = self.kernel_size.get()
        self.processed_image = cv2.blur(self.processed_image, (k, k))
        self.refresh_display()

    def apply_gaussian_filter(self):
        if self.processed_image is None: return
        k = self.kernel_size.get()
        if k % 2 == 0: k += 1
        self.processed_image = cv2.GaussianBlur(self.processed_image, (k, k), 0)
        self.refresh_display()

    def apply_median_filter(self):
        if self.processed_image is None: return
        k = self.kernel_size.get()
        if k % 2 == 0: k += 1  #tek sayı
        self.processed_image = cv2.medianBlur(self.processed_image, k)
        self.refresh_display()

    def apply_laplacian(self):
        if self.processed_image is None: return
        lap = cv2.Laplacian(self.processed_image, cv2.CV_64F)
        self.processed_image = cv2.convertScaleAbs(lap)
        self.refresh_display()

    def apply_sobel(self, dx, dy):
        if self.processed_image is None: return
        sobel = cv2.Sobel(self.processed_image, cv2.CV_64F, dx, dy, ksize=3)
        self.processed_image = cv2.convertScaleAbs(sobel)
        self.refresh_display()

    # 5. MORPHOLOGY
    def apply_otsu(self):
        if self.processed_image is None: return
        gray = self.ensure_gray()
        _, self.processed_image = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        self.refresh_display()

    def apply_morph(self, op):
        if self.processed_image is None: return
        kernel = np.ones((3, 3), np.uint8)
        self.processed_image = cv2.morphologyEx(self.processed_image, op, kernel)
        self.refresh_display()

    # 6. HISTOGRAM
    def show_histogram(self):
        if self.processed_image is None: return

        plt.figure("Histogram")
        if len(self.processed_image.shape) == 2:
            plt.hist(self.processed_image.ravel(), 256, [0, 256], color='black')
        else:
            colors = ('b', 'g', 'r')
            for i, col in enumerate(colors):
                hist = cv2.calcHist([self.processed_image], [i], None, [256], [0, 256])
                plt.plot(hist, color=col)
                plt.xlim([0, 256])
        plt.title("Histogram")
        plt.show()

    def hist_equalization(self):
        if self.processed_image is None: return
        if len(self.processed_image.shape) == 3:
            ycrcb = cv2.cvtColor(self.processed_image, cv2.COLOR_BGR2YCrCb)
            channels = list(cv2.split(ycrcb))
            channels[0] = cv2.equalizeHist(channels[0])
            ycrcb = cv2.merge(channels)
            self.processed_image = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
        else:
            self.processed_image = cv2.equalizeHist(self.processed_image)
        self.refresh_display()

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessingApp(root)
    root.mainloop()