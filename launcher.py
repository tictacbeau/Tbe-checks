#!/usr/bin/env python3
"""
Check Parser - Desktop GUI Launcher
Simple graphical interface for launching the check parsing system
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import sys
import threading
import subprocess

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import CheckParsingSystem


class LauncherGUI:
    """Simple launcher GUI for check parsing system"""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Check Parser - Launcher")
        self.root.geometry("700x500")
        self.root.resizable(True, True)

        # Variables
        self.input_files = []
        self.output_path = tk.StringVar()
        self.dpi_var = tk.StringVar(value="300")
        self.enable_gui_var = tk.BooleanVar(value=True)
        self.batch_mode_var = tk.BooleanVar(value=False)
        self.processing = False

        self._create_widgets()
        self._center_window()

    def _center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def _create_widgets(self):
        """Create GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Title
        title = ttk.Label(main_frame, text="Check Parser",
                         font=('Arial', 20, 'bold'))
        title.grid(row=0, column=0, columnspan=3, pady=(0, 10))

        subtitle = ttk.Label(main_frame,
                            text="Parse check information from multi-page documents",
                            font=('Arial', 10))
        subtitle.grid(row=1, column=0, columnspan=3, pady=(0, 20))

        # Input files section
        ttk.Label(main_frame, text="Input Files:", font=('Arial', 11, 'bold')).grid(
            row=2, column=0, sticky=tk.W, pady=(10, 5)
        )

        # File list
        self.file_listbox = tk.Listbox(main_frame, height=6, width=60)
        self.file_listbox.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # Scrollbar for listbox
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL,
                                 command=self.file_listbox.yview)
        scrollbar.grid(row=3, column=2, sticky=(tk.N, tk.S, tk.W), pady=5)
        self.file_listbox.config(yscrollcommand=scrollbar.set)

        # File buttons
        file_btn_frame = ttk.Frame(main_frame)
        file_btn_frame.grid(row=4, column=0, columnspan=3, pady=5)

        ttk.Button(file_btn_frame, text="Add File(s)",
                  command=self._add_files).grid(row=0, column=0, padx=5)
        ttk.Button(file_btn_frame, text="Remove Selected",
                  command=self._remove_file).grid(row=0, column=1, padx=5)
        ttk.Button(file_btn_frame, text="Clear All",
                  command=self._clear_files).grid(row=0, column=2, padx=5)

        # Output section
        ttk.Label(main_frame, text="Output:", font=('Arial', 11, 'bold')).grid(
            row=5, column=0, sticky=tk.W, pady=(20, 5)
        )

        output_frame = ttk.Frame(main_frame)
        output_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        output_frame.columnconfigure(0, weight=1)

        ttk.Entry(output_frame, textvariable=self.output_path, width=50).grid(
            row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5)
        )
        ttk.Button(output_frame, text="Browse...",
                  command=self._select_output).grid(row=0, column=1)

        # Options section
        ttk.Label(main_frame, text="Options:", font=('Arial', 11, 'bold')).grid(
            row=7, column=0, sticky=tk.W, pady=(20, 5)
        )

        options_frame = ttk.Frame(main_frame)
        options_frame.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        ttk.Label(options_frame, text="DPI:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        dpi_combo = ttk.Combobox(options_frame, textvariable=self.dpi_var,
                                 values=["150", "200", "300", "400", "600"],
                                 width=10, state='readonly')
        dpi_combo.grid(row=0, column=1, sticky=tk.W, padx=(0, 20))

        ttk.Checkbutton(options_frame, text="Enable Review GUI",
                       variable=self.enable_gui_var).grid(row=0, column=2, padx=10)

        ttk.Checkbutton(options_frame, text="Batch Mode (multiple files)",
                       variable=self.batch_mode_var).grid(row=0, column=3, padx=10)

        # Progress section
        self.progress_label = ttk.Label(main_frame, text="Ready",
                                       font=('Arial', 9), foreground='green')
        self.progress_label.grid(row=9, column=0, columnspan=3, pady=(20, 5))

        self.progress_bar = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress_bar.grid(row=10, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        # Action buttons
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=11, column=0, columnspan=3, pady=(20, 0))

        self.process_btn = ttk.Button(action_frame, text="Process Checks",
                                      command=self._process_checks,
                                      style='Accent.TButton')
        self.process_btn.grid(row=0, column=0, padx=5, ipadx=20, ipady=5)

        ttk.Button(action_frame, text="Open Command Line",
                  command=self._open_terminal).grid(row=0, column=1, padx=5)

        ttk.Button(action_frame, text="Exit",
                  command=self.root.quit).grid(row=0, column=2, padx=5)

        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)

    def _add_files(self):
        """Add files to process"""
        files = filedialog.askopenfilenames(
            title="Select Check Documents",
            filetypes=[
                ("All Supported", "*.pdf *.tiff *.tif *.jpg *.jpeg *.png *.bmp"),
                ("PDF Files", "*.pdf"),
                ("TIFF Files", "*.tiff *.tif"),
                ("Image Files", "*.jpg *.jpeg *.png *.bmp"),
                ("All Files", "*.*")
            ]
        )

        for file in files:
            if file not in self.input_files:
                self.input_files.append(file)
                self.file_listbox.insert(tk.END, os.path.basename(file))

    def _remove_file(self):
        """Remove selected file"""
        selection = self.file_listbox.curselection()
        if selection:
            index = selection[0]
            self.file_listbox.delete(index)
            del self.input_files[index]

    def _clear_files(self):
        """Clear all files"""
        self.file_listbox.delete(0, tk.END)
        self.input_files = []

    def _select_output(self):
        """Select output file or directory"""
        if self.batch_mode_var.get() or len(self.input_files) > 1:
            # Select directory for batch mode
            path = filedialog.askdirectory(title="Select Output Directory")
        else:
            # Select file for single mode
            path = filedialog.asksaveasfilename(
                title="Save Output Excel File",
                defaultextension=".xlsx",
                filetypes=[("Excel Files", "*.xlsx"), ("All Files", "*.*")]
            )

        if path:
            self.output_path.set(path)

    def _open_terminal(self):
        """Open terminal window"""
        script_dir = os.path.dirname(os.path.abspath(__file__))

        try:
            if sys.platform.startswith('linux'):
                subprocess.Popen(['x-terminal-emulator'], cwd=script_dir)
            elif sys.platform == 'darwin':
                subprocess.Popen(['open', '-a', 'Terminal', script_dir])
            elif sys.platform == 'win32':
                subprocess.Popen(['cmd'], cwd=script_dir, creationflags=subprocess.CREATE_NEW_CONSOLE)
        except Exception as e:
            messagebox.showerror("Error", f"Could not open terminal: {e}")

    def _process_checks(self):
        """Process the checks"""
        # Validate inputs
        if not self.input_files:
            messagebox.showerror("Error", "Please add at least one input file")
            return

        if not self.output_path.get():
            messagebox.showerror("Error", "Please select an output location")
            return

        if self.processing:
            messagebox.showwarning("Warning", "Processing already in progress")
            return

        # Start processing in background thread
        self.processing = True
        self.process_btn.config(state=tk.DISABLED)
        self.progress_bar.start(10)
        self.progress_label.config(text="Processing...", foreground='blue')

        thread = threading.Thread(target=self._run_processing, daemon=True)
        thread.start()

    def _run_processing(self):
        """Run the processing (in background thread)"""
        try:
            system = CheckParsingSystem(
                dpi=int(self.dpi_var.get()),
                enable_gui=self.enable_gui_var.get()
            )

            if self.batch_mode_var.get() or len(self.input_files) > 1:
                # Batch processing
                results = system.batch_process(self.input_files, self.output_path.get())

                successful = sum(1 for r in results if r['success'])
                message = f"Batch processing complete!\n\n"
                message += f"Total files: {len(results)}\n"
                message += f"Successful: {successful}\n"
                message += f"Failed: {len(results) - successful}"

                self.root.after(0, self._show_success, message)
            else:
                # Single file processing
                result = system.process_document(
                    self.input_files[0],
                    self.output_path.get(),
                    auto_review=not self.enable_gui_var.get()
                )

                if result['success']:
                    stats = result['statistics']
                    message = f"Processing complete!\n\n"
                    message += f"Output: {result['output_file']}\n\n"
                    message += f"Total checks: {stats['total_checks']}\n"
                    message += f"Successfully parsed: {stats['fully_parsed']}\n"
                    message += f"Manually reviewed: {stats['manually_reviewed']}"

                    self.root.after(0, self._show_success, message)
                else:
                    self.root.after(0, self._show_error, result['error'])

        except Exception as e:
            self.root.after(0, self._show_error, str(e))
        finally:
            self.root.after(0, self._processing_complete)

    def _show_success(self, message):
        """Show success message (called from main thread)"""
        messagebox.showinfo("Success", message)

    def _show_error(self, error):
        """Show error message (called from main thread)"""
        messagebox.showerror("Error", f"Processing failed:\n\n{error}")

    def _processing_complete(self):
        """Reset UI after processing"""
        self.processing = False
        self.process_btn.config(state=tk.NORMAL)
        self.progress_bar.stop()
        self.progress_label.config(text="Ready", foreground='green')

    def run(self):
        """Run the launcher"""
        self.root.mainloop()


def main():
    """Main entry point"""
    launcher = LauncherGUI()
    launcher.run()


if __name__ == '__main__':
    main()
