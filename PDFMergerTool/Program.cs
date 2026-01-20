using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.RegularExpressions;
using System.Windows.Forms;
using PdfSharp.Pdf;
using PdfSharp.Pdf.IO;

namespace PDFMerger
{
    /// <summary>
    /// Portable PDF Merger - Selects, sorts, and merges PDF files into a single document
    /// </summary>
    internal static class Program
    {
        /// <summary>
        /// Application entry point
        /// </summary>
        [STAThread]
        static void Main()
        {
            // Enable visual styles for modern Windows UI
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);

            try
            {
                // Step 1: Select PDF files using File Explorer dialog
                string[] selectedFiles = SelectPDFFiles();

                // Handle case where no files were selected
                if (selectedFiles == null || selectedFiles.Length == 0)
                {
                    ShowMessage("No Files Selected",
                        "No PDF files were selected. The application will now exit.",
                        MessageBoxIcon.Information);
                    return;
                }

                // Step 2: Sort files by numeric value in filename
                var sortedFiles = SortFilesByNumericName(selectedFiles);

                // Step 3: Determine output location (same folder as first selected file)
                string outputFolder = Path.GetDirectoryName(sortedFiles[0]) ?? Environment.CurrentDirectory;
                string outputPath = Path.Combine(outputFolder, "Merged.pdf");

                // Handle if Merged.pdf already exists
                if (File.Exists(outputPath))
                {
                    var result = MessageBox.Show(
                        $"The file 'Merged.pdf' already exists in:\n{outputFolder}\n\nDo you want to overwrite it?",
                        "File Exists",
                        MessageBoxButtons.YesNo,
                        MessageBoxIcon.Warning);

                    if (result != DialogResult.Yes)
                    {
                        ShowMessage("Operation Cancelled",
                            "PDF merge operation was cancelled by user.",
                            MessageBoxIcon.Information);
                        return;
                    }
                }

                // Step 4: Show progress (file list preview)
                ShowProgress(sortedFiles, outputPath);

                // Step 5: Merge PDFs
                MergePDFs(sortedFiles, outputPath);

                // Step 6: Show success message
                ShowSuccess(outputPath, sortedFiles.Length);
            }
            catch (Exception ex)
            {
                // Handle any unexpected errors gracefully
                ShowMessage("Error",
                    $"An error occurred:\n\n{ex.Message}\n\nDetails:\n{ex.GetType().Name}",
                    MessageBoxIcon.Error);
            }
        }

        /// <summary>
        /// Opens File Explorer dialog to select multiple PDF files
        /// </summary>
        /// <returns>Array of selected file paths, or null if cancelled</returns>
        private static string[] SelectPDFFiles()
        {
            using (var openFileDialog = new OpenFileDialog())
            {
                // Configure the file dialog
                openFileDialog.Title = "Select PDF Files to Merge";
                openFileDialog.Filter = "PDF Files (*.pdf)|*.pdf|All Files (*.*)|*.*";
                openFileDialog.FilterIndex = 1;
                openFileDialog.Multiselect = true; // Enable multiple file selection
                openFileDialog.CheckFileExists = true;
                openFileDialog.CheckPathExists = true;

                // Show the dialog and return results
                if (openFileDialog.ShowDialog() == DialogResult.OK)
                {
                    return openFileDialog.FileNames;
                }

                return null; // User cancelled
            }
        }

        /// <summary>
        /// Sorts files by numeric value extracted from filename
        /// Example: "123.pdf" < "124.pdf" < "1000.pdf"
        /// Falls back to alphabetical sorting for non-numeric names
        /// </summary>
        /// <param name="files">Array of file paths to sort</param>
        /// <returns>Sorted list of file paths</returns>
        private static List<string> SortFilesByNumericName(string[] files)
        {
            // Regular expression to extract numeric portions from filename
            var numericPattern = new Regex(@"(\d+)");

            return files.OrderBy(file =>
            {
                // Get just the filename without extension
                string fileName = Path.GetFileNameWithoutExtension(file);

                // Try to extract first numeric value from filename
                var match = numericPattern.Match(fileName);

                if (match.Success)
                {
                    // Parse as integer for proper numeric sorting
                    // Example: "file123.pdf" extracts 123
                    return int.Parse(match.Groups[1].Value);
                }
                else
                {
                    // If no numeric value found, use a high number to sort these last
                    // Then they'll be sorted alphabetically among themselves
                    return int.MaxValue;
                }
            })
            .ThenBy(file => Path.GetFileName(file)) // Secondary alphabetical sort
            .ToList();
        }

        /// <summary>
        /// Shows a progress dialog with the list of files to be merged
        /// </summary>
        /// <param name="files">List of files that will be merged</param>
        /// <param name="outputPath">Path where the merged PDF will be saved</param>
        private static void ShowProgress(List<string> files, string outputPath)
        {
            string fileList = string.Join("\n", files.Select((f, i) => $"{i + 1}. {Path.GetFileName(f)}"));

            MessageBox.Show(
                $"Merging {files.Count} PDF file(s) in this order:\n\n{fileList}\n\nOutput: {Path.GetFileName(outputPath)}",
                "PDF Merger - Processing",
                MessageBoxButtons.OK,
                MessageBoxIcon.Information);
        }

        /// <summary>
        /// Merges multiple PDF files into a single output PDF
        /// Uses PdfSharp library for PDF manipulation
        /// </summary>
        /// <param name="inputFiles">List of PDF files to merge (in order)</param>
        /// <param name="outputPath">Path where merged PDF will be saved</param>
        private static void MergePDFs(List<string> inputFiles, string outputPath)
        {
            // Set PdfSharp encoding to support Unicode properly
            System.Text.Encoding.RegisterProvider(System.Text.CodePagesEncodingProvider.Instance);

            // Create new PDF document for merged output
            using (PdfDocument outputDocument = new PdfDocument())
            {
                int totalPages = 0;

                // Process each input PDF file
                foreach (string file in inputFiles)
                {
                    try
                    {
                        // Open the input PDF (read-only)
                        using (PdfDocument inputDocument = PdfReader.Open(file, PdfDocumentOpenMode.Import))
                        {
                            int pageCount = inputDocument.PageCount;
                            totalPages += pageCount;

                            // Copy all pages from input PDF to output PDF
                            for (int pageIndex = 0; pageIndex < pageCount; pageIndex++)
                            {
                                // Import page from source document
                                PdfPage page = inputDocument.Pages[pageIndex];
                                outputDocument.AddPage(page);
                            }
                        }
                    }
                    catch (Exception ex)
                    {
                        // Handle individual file errors gracefully
                        throw new Exception($"Failed to process '{Path.GetFileName(file)}': {ex.Message}", ex);
                    }
                }

                // Validate that we have pages to save
                if (outputDocument.PageCount == 0)
                {
                    throw new Exception("No pages to merge. All input PDFs may be empty or corrupted.");
                }

                // Save the merged PDF to disk
                try
                {
                    outputDocument.Save(outputPath);
                }
                catch (UnauthorizedAccessException)
                {
                    throw new Exception($"Access denied. Cannot write to:\n{outputPath}\n\nPlease check folder permissions.");
                }
                catch (IOException ex)
                {
                    throw new Exception($"Cannot save file. It may be open in another program:\n{outputPath}\n\nDetails: {ex.Message}");
                }
            }
        }

        /// <summary>
        /// Shows a success message with merge results
        /// </summary>
        /// <param name="outputPath">Path to the created merged PDF</param>
        /// <param name="fileCount">Number of files that were merged</param>
        private static void ShowSuccess(string outputPath, int fileCount)
        {
            var result = MessageBox.Show(
                $"✓ Successfully merged {fileCount} PDF file(s)!\n\n" +
                $"Output saved to:\n{outputPath}\n\n" +
                $"File size: {GetFileSizeString(outputPath)}\n\n" +
                $"Would you like to open the folder?",
                "PDF Merger - Success",
                MessageBoxButtons.YesNo,
                MessageBoxIcon.Information);

            // Open Windows Explorer to the output folder if user clicks Yes
            if (result == DialogResult.Yes)
            {
                try
                {
                    string folder = Path.GetDirectoryName(outputPath);
                    System.Diagnostics.Process.Start("explorer.exe", $"/select,\"{outputPath}\"");
                }
                catch
                {
                    // Fallback: just open the folder without selecting the file
                    try
                    {
                        string folder = Path.GetDirectoryName(outputPath);
                        System.Diagnostics.Process.Start("explorer.exe", $"\"{folder}\"");
                    }
                    catch
                    {
                        // Silently fail if cannot open explorer
                    }
                }
            }
        }

        /// <summary>
        /// Gets human-readable file size string (e.g., "1.5 MB")
        /// </summary>
        /// <param name="filePath">Path to file</param>
        /// <returns>Formatted file size string</returns>
        private static string GetFileSizeString(string filePath)
        {
            try
            {
                long bytes = new FileInfo(filePath).Length;

                if (bytes >= 1073741824) // 1 GB
                    return $"{bytes / 1073741824.0:F2} GB";
                else if (bytes >= 1048576) // 1 MB
                    return $"{bytes / 1048576.0:F2} MB";
                else if (bytes >= 1024) // 1 KB
                    return $"{bytes / 1024.0:F2} KB";
                else
                    return $"{bytes} bytes";
            }
            catch
            {
                return "Unknown size";
            }
        }

        /// <summary>
        /// Helper method to show message boxes
        /// </summary>
        /// <param name="title">Window title</param>
        /// <param name="message">Message content</param>
        /// <param name="icon">Icon type</param>
        private static void ShowMessage(string title, string message, MessageBoxIcon icon)
        {
            MessageBox.Show(message, title, MessageBoxButtons.OK, icon);
        }
    }
}
