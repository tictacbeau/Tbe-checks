"""
GUI Reviewer Module
Provides graphical interface for human review and manual data entry
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
from typing import Dict, Any, List, Callable, Optional
import os


class CheckReviewGUI:
    """GUI for reviewing and correcting check parsing results"""

    def __init__(self, master=None):
        """
        Initialize the review GUI

        Args:
            master: Parent tkinter window (creates new if None)
        """
        if master is None:
            self.root = tk.Tk()
            self.is_standalone = True
        else:
            self.root = master
            self.is_standalone = False

        self.root.title("Check Parsing Review System")
        self.root.geometry("1200x800")

        self.current_check_index = 0
        self.checks_data = []
        self.callback = None
        self.completed = False

        self._create_widgets()

    def _create_widgets(self):
        """Create GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Title
        title_label = ttk.Label(main_frame, text="Check Data Review",
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Left panel - Image display
        image_frame = ttk.LabelFrame(main_frame, text="Check Image", padding="10")
        image_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)

        self.image_label = ttk.Label(image_frame)
        self.image_label.pack(fill=tk.BOTH, expand=True)

        # Scrollbar for image if needed
        self.image_canvas = tk.Canvas(image_frame, bg='gray')
        self.image_scrollbar_y = ttk.Scrollbar(image_frame, orient=tk.VERTICAL,
                                               command=self.image_canvas.yview)
        self.image_scrollbar_x = ttk.Scrollbar(image_frame, orient=tk.HORIZONTAL,
                                               command=self.image_canvas.xview)

        # Right panel - Data entry
        data_frame = ttk.LabelFrame(main_frame, text="Check Information", padding="10")
        data_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)

        # Progress indicator
        self.progress_label = ttk.Label(data_frame, text="Check 0 of 0",
                                       font=('Arial', 10))
        self.progress_label.grid(row=0, column=0, columnspan=2, pady=5)

        # Check Number field
        ttk.Label(data_frame, text="Check Number:", font=('Arial', 11, 'bold')).grid(
            row=1, column=0, sticky=tk.W, pady=10
        )
        self.check_number_var = tk.StringVar()
        self.check_number_entry = ttk.Entry(data_frame, textvariable=self.check_number_var,
                                           font=('Arial', 11), width=30)
        self.check_number_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=10)

        # Amount field
        ttk.Label(data_frame, text="Amount:", font=('Arial', 11, 'bold')).grid(
            row=2, column=0, sticky=tk.W, pady=10
        )
        self.amount_var = tk.StringVar()
        self.amount_entry = ttk.Entry(data_frame, textvariable=self.amount_var,
                                     font=('Arial', 11), width=30)
        self.amount_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=10)

        # Payor field
        ttk.Label(data_frame, text="Payor:", font=('Arial', 11, 'bold')).grid(
            row=3, column=0, sticky=tk.W, pady=10
        )
        self.payor_var = tk.StringVar()
        self.payor_entry = ttk.Entry(data_frame, textvariable=self.payor_var,
                                    font=('Arial', 11), width=30)
        self.payor_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=10)

        # Confidence indicators
        ttk.Label(data_frame, text="Confidence Scores:", font=('Arial', 10, 'bold')).grid(
            row=4, column=0, columnspan=2, sticky=tk.W, pady=(20, 5)
        )

        self.confidence_frame = ttk.Frame(data_frame)
        self.confidence_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E))

        self.check_num_confidence_label = ttk.Label(self.confidence_frame,
                                                    text="Check #: N/A")
        self.check_num_confidence_label.grid(row=0, column=0, sticky=tk.W, padx=5)

        self.amount_confidence_label = ttk.Label(self.confidence_frame,
                                                text="Amount: N/A")
        self.amount_confidence_label.grid(row=0, column=1, sticky=tk.W, padx=5)

        self.payor_confidence_label = ttk.Label(self.confidence_frame,
                                               text="Payor: N/A")
        self.payor_confidence_label.grid(row=0, column=2, sticky=tk.W, padx=5)

        # Warnings/Notes area
        ttk.Label(data_frame, text="Notes:", font=('Arial', 10, 'bold')).grid(
            row=6, column=0, columnspan=2, sticky=tk.W, pady=(20, 5)
        )

        self.notes_text = tk.Text(data_frame, height=4, width=40, font=('Arial', 9),
                                 state=tk.DISABLED, bg='#f0f0f0')
        self.notes_text.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # Navigation buttons
        button_frame = ttk.Frame(data_frame)
        button_frame.grid(row=8, column=0, columnspan=2, pady=20)

        self.prev_button = ttk.Button(button_frame, text="← Previous",
                                     command=self._prev_check)
        self.prev_button.grid(row=0, column=0, padx=5)

        self.skip_button = ttk.Button(button_frame, text="Skip",
                                     command=self._skip_check)
        self.skip_button.grid(row=0, column=1, padx=5)

        self.save_next_button = ttk.Button(button_frame, text="Save & Next →",
                                          command=self._save_and_next,
                                          style='Accent.TButton')
        self.save_next_button.grid(row=0, column=2, padx=5)

        # Finish button
        self.finish_button = ttk.Button(data_frame, text="Finish Review",
                                       command=self._finish_review)
        self.finish_button.grid(row=9, column=0, columnspan=2, pady=10)

        # Configure column weights
        data_frame.columnconfigure(1, weight=1)

    def load_checks(self, checks_data: List[Dict[str, Any]]):
        """
        Load check data for review

        Args:
            checks_data: List of check dictionaries with parsed data and image paths
        """
        self.checks_data = checks_data
        self.current_check_index = 0
        if self.checks_data:
            self._display_check(0)

    def _display_check(self, index: int):
        """
        Display check at given index

        Args:
            index: Index of check to display
        """
        if not self.checks_data or index >= len(self.checks_data):
            return

        check = self.checks_data[index]
        self.current_check_index = index

        # Update progress
        self.progress_label.config(
            text=f"Check {index + 1} of {len(self.checks_data)}"
        )

        # Load and display image
        image_path = check.get('check_page') or check.get('image_path')
        if image_path and os.path.exists(image_path):
            self._display_image(image_path)

        # Populate fields with parsed data
        parsed = check.get('parsed_data', {})
        self.check_number_var.set(parsed.get('check_number', ''))
        self.amount_var.set(parsed.get('amount', ''))
        self.payor_var.set(parsed.get('payor', ''))

        # Update confidence indicators
        confidence = parsed.get('confidence', {})
        self._update_confidence_display(confidence)

        # Update notes
        self._update_notes(check)

        # Enable/disable navigation buttons
        self.prev_button.config(state=tk.NORMAL if index > 0 else tk.DISABLED)

    def _display_image(self, image_path: str):
        """
        Display check image

        Args:
            image_path: Path to image file
        """
        try:
            # Load image
            img = Image.open(image_path)

            # Resize to fit display area (max 600x700)
            max_width, max_height = 600, 700
            img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)

            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(img)

            # Update label
            self.image_label.configure(image=photo)
            self.image_label.image = photo  # Keep a reference

        except Exception as e:
            self.image_label.configure(text=f"Error loading image:\n{str(e)}")

    def _update_confidence_display(self, confidence: Dict[str, float]):
        """
        Update confidence score displays

        Args:
            confidence: Dictionary with confidence scores
        """
        check_conf = confidence.get('check_number', 0)
        amount_conf = confidence.get('amount', 0)
        payor_conf = confidence.get('payor', 0)

        # Color code based on confidence
        def get_color(conf):
            if conf >= 0.8:
                return 'green'
            elif conf >= 0.5:
                return 'orange'
            else:
                return 'red'

        self.check_num_confidence_label.config(
            text=f"Check #: {check_conf:.0%}",
            foreground=get_color(check_conf)
        )

        self.amount_confidence_label.config(
            text=f"Amount: {amount_conf:.0%}",
            foreground=get_color(amount_conf)
        )

        self.payor_confidence_label.config(
            text=f"Payor: {payor_conf:.0%}",
            foreground=get_color(payor_conf)
        )

    def _update_notes(self, check: Dict[str, Any]):
        """
        Update notes/warnings display

        Args:
            check: Check dictionary
        """
        self.notes_text.config(state=tk.NORMAL)
        self.notes_text.delete(1.0, tk.END)

        notes = []

        # Add validation warnings
        validation = check.get('validation', {})
        warnings = validation.get('warnings', [])
        if warnings:
            notes.extend(warnings)

        # Add backup information
        if check.get('has_backup'):
            backup_count = len(check.get('backup_pages', []))
            notes.append(f"Has {backup_count} backup page(s)")

        # Add barcode info
        barcode_data = check.get('barcode_data')
        if barcode_data:
            notes.append(f"Barcode: {barcode_data.get('data', 'N/A')}")

        if notes:
            self.notes_text.insert(1.0, '\n'.join(f"• {note}" for note in notes))
        else:
            self.notes_text.insert(1.0, "No warnings or notes")

        self.notes_text.config(state=tk.DISABLED)

    def _save_current(self):
        """Save current check data"""
        if not self.checks_data:
            return

        check = self.checks_data[self.current_check_index]

        # Update with user-entered values
        if 'parsed_data' not in check:
            check['parsed_data'] = {}

        check['parsed_data']['check_number'] = self.check_number_var.get()
        check['parsed_data']['amount'] = self.amount_var.get()
        check['parsed_data']['payor'] = self.payor_var.get()
        check['parsed_data']['manually_reviewed'] = True

    def _prev_check(self):
        """Go to previous check"""
        if self.current_check_index > 0:
            self._save_current()
            self._display_check(self.current_check_index - 1)

    def _skip_check(self):
        """Skip current check without saving"""
        if self.current_check_index < len(self.checks_data) - 1:
            self._display_check(self.current_check_index + 1)
        else:
            messagebox.showinfo("End", "This is the last check")

    def _save_and_next(self):
        """Save current and move to next"""
        self._save_current()

        if self.current_check_index < len(self.checks_data) - 1:
            self._display_check(self.current_check_index + 1)
        else:
            messagebox.showinfo("Complete", "All checks reviewed!")
            self._finish_review()

    def _finish_review(self):
        """Finish review process"""
        self._save_current()

        response = messagebox.askyesno(
            "Finish Review",
            "Are you sure you want to finish the review?\n"
            "All changes will be saved."
        )

        if response:
            self.completed = True
            if self.callback:
                self.callback(self.checks_data)
            if self.is_standalone:
                self.root.quit()

    def set_completion_callback(self, callback: Callable):
        """
        Set callback function to be called when review is complete

        Args:
            callback: Function to call with final check data
        """
        self.callback = callback

    def run(self):
        """Run the GUI main loop (if standalone)"""
        if self.is_standalone:
            self.root.mainloop()

    def get_reviewed_data(self) -> List[Dict[str, Any]]:
        """
        Get the reviewed check data

        Returns:
            List of reviewed check dictionaries
        """
        return self.checks_data


def review_checks(checks_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Open GUI to review checks and return reviewed data

    Args:
        checks_data: List of check dictionaries to review

    Returns:
        List of reviewed check dictionaries
    """
    gui = CheckReviewGUI()
    gui.load_checks(checks_data)
    gui.run()
    return gui.get_reviewed_data()
