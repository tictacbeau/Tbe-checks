# ====================================================================
# PDF Merger - PowerShell Reference Implementation
# ====================================================================
#
# IMPORTANT NOTE:
# This PowerShell script is provided FOR REFERENCE ONLY.
# It CANNOT create a true single-file executable because:
#   - PS2EXE cannot embed .NET DLL files
#   - PdfSharp.dll must be distributed alongside the EXE
#   - Not suitable for truly portable deployment
#
# RECOMMENDED APPROACH:
# Use the C# application (Program.cs) with "dotnet publish" instead.
# See BUILD.ps1 for the proper single-file executable build process.
#
# This script demonstrates the logic but is NOT the final deliverable.
# ====================================================================

# Stop on errors
$ErrorActionPreference = "Stop"

# Load required .NET assemblies for Windows Forms (file dialog)
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

# ====================================================================
# STEP 1: File Selection Dialog
# ====================================================================

function Select-PDFFiles {
    <#
    .SYNOPSIS
    Opens a File Explorer dialog to select multiple PDF files

    .DESCRIPTION
    Creates an OpenFileDialog with PDF filter and multiselect enabled

    .OUTPUTS
    Array of selected file paths, or null if user cancels
    #>

    Write-Host "Opening file selection dialog..." -ForegroundColor Cyan

    # Create file dialog object
    $dialog = New-Object System.Windows.Forms.OpenFileDialog

    # Configure dialog properties
    $dialog.Title = "Select PDF Files to Merge"
    $dialog.Filter = "PDF Files (*.pdf)|*.pdf|All Files (*.*)|*.*"
    $dialog.FilterIndex = 1
    $dialog.Multiselect = $true              # Allow multiple file selection
    $dialog.CheckFileExists = $true
    $dialog.CheckPathExists = $true

    # Show dialog and capture result
    $result = $dialog.ShowDialog()

    if ($result -eq [System.Windows.Forms.DialogResult]::OK) {
        return $dialog.FileNames
    }
    else {
        return $null  # User cancelled
    }
}

# ====================================================================
# STEP 2: Numeric Sorting
# ====================================================================

function Sort-FilesByNumericName {
    <#
    .SYNOPSIS
    Sorts file paths by numeric value in filename

    .DESCRIPTION
    Extracts first numeric value from filename and sorts accordingly
    Example: "123.pdf" < "124.pdf" < "1000.pdf"

    .PARAMETER Files
    Array of file paths to sort

    .OUTPUTS
    Sorted array of file paths
    #>

    param(
        [Parameter(Mandatory=$true)]
        [string[]]$Files
    )

    # Sort files by extracting numeric value from filename
    $sorted = $Files | Sort-Object {
        $filename = [System.IO.Path]::GetFileNameWithoutExtension($_)

        # Use regex to extract first numeric sequence
        if ($filename -match '(\d+)') {
            # Convert to integer for proper numeric sorting
            [int]$matches[1]
        }
        else {
            # Files without numbers sort last, then alphabetically
            [int]::MaxValue
        }
    }, {
        # Secondary sort: alphabetical by full filename
        [System.IO.Path]::GetFileName($_)
    }

    return $sorted
}

# ====================================================================
# STEP 3: PDF Merging (REQUIRES PdfSharp.dll)
# ====================================================================

function Merge-PDFFiles {
    <#
    .SYNOPSIS
    Merges multiple PDF files into one

    .DESCRIPTION
    Uses PdfSharp library to combine PDFs into a single output file

    .PARAMETER InputFiles
    Array of PDF file paths to merge (in order)

    .PARAMETER OutputPath
    Path where merged PDF will be saved

    .NOTES
    *** CRITICAL LIMITATION ***
    This function requires PdfSharp.dll to be in the same directory!
    PS2EXE CANNOT embed this DLL into the executable.

    This is why the C# approach is superior - it can embed everything.
    #>

    param(
        [Parameter(Mandatory=$true)]
        [string[]]$InputFiles,

        [Parameter(Mandatory=$true)]
        [string]$OutputPath
    )

    try {
        # Attempt to load PdfSharp assembly
        # This will FAIL if PdfSharp.dll is not present
        $dllPath = Join-Path $PSScriptRoot "PdfSharp.dll"

        if (-not (Test-Path $dllPath)) {
            throw "PdfSharp.dll not found at: $dllPath`n`nThis PowerShell approach requires manual DLL management.`n`nRecommendation: Use the C# application instead for true single-file deployment."
        }

        Add-Type -Path $dllPath

        Write-Host "Merging $($InputFiles.Count) PDF files..." -ForegroundColor Yellow

        # Create new PDF document for output
        $outputDoc = New-Object PdfSharp.Pdf.PdfDocument

        $totalPages = 0

        # Process each input PDF
        foreach ($file in $InputFiles) {
            Write-Host "  Processing: $([System.IO.Path]::GetFileName($file))" -ForegroundColor Gray

            # Open input PDF (read-only mode)
            $inputDoc = [PdfSharp.Pdf.IO.PdfReader]::Open($file, [PdfSharp.Pdf.IO.PdfDocumentOpenMode]::Import)

            # Copy all pages from input to output
            for ($i = 0; $i -lt $inputDoc.PageCount; $i++) {
                $page = $inputDoc.Pages[$i]
                $outputDoc.AddPage($page) | Out-Null
                $totalPages++
            }

            # Clean up input document
            $inputDoc.Dispose()
        }

        # Validate we have pages
        if ($outputDoc.PageCount -eq 0) {
            throw "No pages to merge. All input PDFs may be empty or corrupted."
        }

        # Save merged PDF
        $outputDoc.Save($OutputPath)
        $outputDoc.Dispose()

        Write-Host "  ✓ Successfully merged $totalPages pages" -ForegroundColor Green

        return $true
    }
    catch {
        Write-Host "  ✗ Merge failed: $($_.Exception.Message)" -ForegroundColor Red
        return $false
    }
}

# ====================================================================
# STEP 4: Main Application Logic
# ====================================================================

function Main {
    <#
    .SYNOPSIS
    Main entry point for PDF merger application
    #>

    Write-Host ""
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "  PDF Merger (PowerShell Reference)" -ForegroundColor Cyan
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "WARNING: This script requires PdfSharp.dll" -ForegroundColor Yellow
    Write-Host "         See README.md for the C# single-file approach" -ForegroundColor Yellow
    Write-Host ""

    # Step 1: Select files
    $selectedFiles = Select-PDFFiles

    # Handle no selection
    if ($null -eq $selectedFiles -or $selectedFiles.Count -eq 0) {
        [System.Windows.Forms.MessageBox]::Show(
            "No PDF files were selected. The application will now exit.",
            "No Files Selected",
            [System.Windows.Forms.MessageBoxButtons]::OK,
            [System.Windows.Forms.MessageBoxIcon]::Information
        ) | Out-Null
        return
    }

    Write-Host "Selected $($selectedFiles.Count) file(s)" -ForegroundColor Green

    # Step 2: Sort files by numeric value
    $sortedFiles = Sort-FilesByNumericName -Files $selectedFiles

    Write-Host ""
    Write-Host "Files will be merged in this order:" -ForegroundColor Cyan
    for ($i = 0; $i -lt $sortedFiles.Count; $i++) {
        Write-Host "  $($i + 1). $([System.IO.Path]::GetFileName($sortedFiles[$i]))" -ForegroundColor White
    }
    Write-Host ""

    # Step 3: Determine output path (same folder as first file)
    $outputFolder = [System.IO.Path]::GetDirectoryName($sortedFiles[0])
    $outputPath = Join-Path $outputFolder "Merged.pdf"

    # Handle existing file
    if (Test-Path $outputPath) {
        $overwrite = [System.Windows.Forms.MessageBox]::Show(
            "The file 'Merged.pdf' already exists in:`n$outputFolder`n`nDo you want to overwrite it?",
            "File Exists",
            [System.Windows.Forms.MessageBoxButtons]::YesNo,
            [System.Windows.Forms.MessageBoxIcon]::Warning
        )

        if ($overwrite -ne [System.Windows.Forms.DialogResult]::Yes) {
            Write-Host "Operation cancelled by user." -ForegroundColor Yellow
            return
        }
    }

    # Step 4: Merge PDFs
    $success = Merge-PDFFiles -InputFiles $sortedFiles -OutputPath $outputPath

    # Step 5: Show results
    if ($success) {
        $fileSize = (Get-Item $outputPath).Length
        $fileSizeMB = [math]::Round($fileSize / 1MB, 2)

        $openFolder = [System.Windows.Forms.MessageBox]::Show(
            "✓ Successfully merged $($sortedFiles.Count) PDF file(s)!`n`nOutput saved to:`n$outputPath`n`nFile size: $fileSizeMB MB`n`nWould you like to open the folder?",
            "Success",
            [System.Windows.Forms.MessageBoxButtons]::YesNo,
            [System.Windows.Forms.MessageBoxIcon]::Information
        )

        if ($openFolder -eq [System.Windows.Forms.DialogResult]::Yes) {
            # Open Explorer to the output folder
            explorer.exe "/select,`"$outputPath`""
        }
    }
    else {
        [System.Windows.Forms.MessageBox]::Show(
            "Failed to merge PDF files. See console for details.",
            "Error",
            [System.Windows.Forms.MessageBoxButtons]::OK,
            [System.Windows.Forms.MessageBoxIcon]::Error
        ) | Out-Null
    }
}

# ====================================================================
# Entry Point
# ====================================================================

# Run main function
try {
    Main
}
catch {
    Write-Host ""
    Write-Host "FATAL ERROR:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Press any key to exit..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}
