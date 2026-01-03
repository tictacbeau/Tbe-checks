"""
Excel Exporter Module
Exports parsed check data to Excel with 3 columns
"""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from typing import List, Dict, Any
from datetime import datetime
import os


class ExcelExporter:
    """Export check data to Excel format"""

    def __init__(self):
        """Initialize Excel exporter"""
        self.column_headers = ['Check Number', 'Amount', 'Payor']

    def export_to_excel(self, check_data: List[Dict[str, Any]],
                       output_path: str,
                       include_metadata: bool = True) -> str:
        """
        Export check data to Excel file

        Args:
            check_data: List of dictionaries with check information
                Each dict should have: check_number, amount, payor
            output_path: Path to save Excel file
            include_metadata: Whether to include metadata sheet

        Returns:
            Path to created Excel file
        """
        # Create DataFrame
        df = self._create_dataframe(check_data)

        # Create Excel writer
        with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
            # Write main data sheet
            df.to_excel(writer, sheet_name='Check Data', index=False)

            # Get workbook and worksheet for formatting
            workbook = writer.book
            worksheet = writer.sheets['Check Data']

            # Apply formatting
            self._format_worksheet(worksheet, len(df))

            # Add metadata sheet if requested
            if include_metadata:
                metadata_df = self._create_metadata(check_data)
                metadata_df.to_excel(writer, sheet_name='Metadata', index=False)
                self._format_worksheet(writer.sheets['Metadata'], len(metadata_df))

        return output_path

    def _create_dataframe(self, check_data: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        Create pandas DataFrame from check data

        Args:
            check_data: List of check dictionaries

        Returns:
            DataFrame with check information
        """
        rows = []

        for check in check_data:
            row = {
                'Check Number': check.get('check_number', ''),
                'Amount': check.get('amount', ''),
                'Payor': check.get('payor', '')
            }
            rows.append(row)

        df = pd.DataFrame(rows, columns=self.column_headers)
        return df

    def _format_worksheet(self, worksheet, num_rows: int):
        """
        Apply formatting to Excel worksheet

        Args:
            worksheet: openpyxl worksheet object
            num_rows: Number of data rows
        """
        # Header formatting
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=12)
        header_alignment = Alignment(horizontal="center", vertical="center")

        # Border style
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )

        # Format header row
        for cell in worksheet[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = header_alignment
            cell.border = thin_border

        # Format data rows
        for row in worksheet.iter_rows(min_row=2, max_row=num_rows + 1):
            for cell in row:
                cell.border = thin_border
                cell.alignment = Alignment(vertical="center")

        # Adjust column widths
        worksheet.column_dimensions['A'].width = 15  # Check Number
        worksheet.column_dimensions['B'].width = 15  # Amount
        worksheet.column_dimensions['C'].width = 40  # Payor

        # Freeze header row
        worksheet.freeze_panes = 'A2'

    def _create_metadata(self, check_data: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        Create metadata DataFrame with processing information

        Args:
            check_data: List of check dictionaries

        Returns:
            DataFrame with metadata
        """
        metadata_rows = []

        # Summary information
        metadata_rows.append({
            'Property': 'Total Checks',
            'Value': str(len(check_data))
        })

        metadata_rows.append({
            'Property': 'Export Date',
            'Value': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })

        # Count checks with missing data
        missing_check_num = sum(1 for c in check_data if not c.get('check_number'))
        missing_amount = sum(1 for c in check_data if not c.get('amount'))
        missing_payor = sum(1 for c in check_data if not c.get('payor'))

        metadata_rows.append({
            'Property': 'Missing Check Numbers',
            'Value': str(missing_check_num)
        })

        metadata_rows.append({
            'Property': 'Missing Amounts',
            'Value': str(missing_amount)
        })

        metadata_rows.append({
            'Property': 'Missing Payors',
            'Value': str(missing_payor)
        })

        # Average confidence scores if available
        if check_data and 'confidence' in check_data[0]:
            avg_check_conf = sum(c.get('confidence', {}).get('check_number', 0)
                               for c in check_data) / len(check_data)
            avg_amount_conf = sum(c.get('confidence', {}).get('amount', 0)
                                for c in check_data) / len(check_data)
            avg_payor_conf = sum(c.get('confidence', {}).get('payor', 0)
                               for c in check_data) / len(check_data)

            metadata_rows.append({
                'Property': 'Avg Check Number Confidence',
                'Value': f'{avg_check_conf:.2%}'
            })

            metadata_rows.append({
                'Property': 'Avg Amount Confidence',
                'Value': f'{avg_amount_conf:.2%}'
            })

            metadata_rows.append({
                'Property': 'Avg Payor Confidence',
                'Value': f'{avg_payor_conf:.2%}'
            })

        return pd.DataFrame(metadata_rows)

    def export_simple(self, check_data: List[Dict[str, Any]], output_path: str) -> str:
        """
        Export check data to simple Excel file (basic formatting)

        Args:
            check_data: List of check dictionaries
            output_path: Path to save Excel file

        Returns:
            Path to created Excel file
        """
        df = self._create_dataframe(check_data)
        df.to_excel(output_path, index=False, sheet_name='Check Data')
        return output_path

    def append_to_excel(self, check_data: List[Dict[str, Any]], excel_path: str):
        """
        Append check data to existing Excel file

        Args:
            check_data: List of check dictionaries
            excel_path: Path to existing Excel file
        """
        # Read existing data
        existing_df = pd.read_excel(excel_path, sheet_name='Check Data')

        # Create new data
        new_df = self._create_dataframe(check_data)

        # Combine
        combined_df = pd.concat([existing_df, new_df], ignore_index=True)

        # Write back
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            combined_df.to_excel(writer, sheet_name='Check Data', index=False)
            worksheet = writer.sheets['Check Data']
            self._format_worksheet(worksheet, len(combined_df))

    def create_review_template(self, output_path: str, num_rows: int = 10) -> str:
        """
        Create an empty Excel template for manual data entry

        Args:
            output_path: Path to save template file
            num_rows: Number of empty rows to include

        Returns:
            Path to created template file
        """
        # Create empty dataframe with specified columns
        df = pd.DataFrame(columns=self.column_headers)

        # Add empty rows
        for _ in range(num_rows):
            df = pd.concat([df, pd.DataFrame([['', '', '']], columns=self.column_headers)],
                          ignore_index=True)

        # Export
        with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Check Data', index=False)
            worksheet = writer.sheets['Check Data']
            self._format_worksheet(worksheet, num_rows)

        return output_path
