"""Document parsers for various file formats."""

from pathlib import Path
from typing import Optional


class DocumentParser:
    """Parse documents in various formats."""

    @staticmethod
    def parse(file_path: str | Path) -> Optional[str]:
        """Parse a document and extract text content.
        
        Args:
            file_path: Path to the file to parse
            
        Returns:
            Extracted text content or None if parsing fails
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            return None
        
        suffix = file_path.suffix.lower()
        
        if suffix == ".pdf":
            return DocumentParser.parse_pdf(file_path)
        elif suffix in [".docx", ".doc"]:
            return DocumentParser.parse_docx(file_path)
        elif suffix in [".xlsx", ".xls"]:
            return DocumentParser.parse_xlsx(file_path)
        elif suffix in [".eml", ".msg"]:
            return DocumentParser.parse_email(file_path)
        elif suffix in [".txt", ".md"]:
            return file_path.read_text(encoding="utf-8", errors="ignore")
        else:
            return None

    @staticmethod
    def parse_pdf(file_path: Path) -> Optional[str]:
        """Parse PDF file and extract text.
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Extracted text or None if parsing fails
        """
        try:
            import PyPDF2
            
            text = []
            with open(file_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text.append(page.extract_text())
            return "\n".join(text) if text else None
        except Exception:
            return None

    @staticmethod
    def parse_docx(file_path: Path) -> Optional[str]:
        """Parse DOCX file and extract text.
        
        Args:
            file_path: Path to DOCX file
            
        Returns:
            Extracted text or None if parsing fails
        """
        try:
            from docx import Document
            
            doc = Document(file_path)
            text = [paragraph.text for paragraph in doc.paragraphs]
            return "\n".join(text) if text else None
        except Exception:
            return None

    @staticmethod
    def parse_xlsx(file_path: Path) -> Optional[str]:
        """Parse XLSX file and extract data.
        
        Args:
            file_path: Path to XLSX file
            
        Returns:
            Extracted data as formatted text or None if parsing fails
        """
        try:
            import openpyxl
            
            wb = openpyxl.load_workbook(file_path, data_only=True)
            text = []
            for sheet_name in wb.sheetnames:
                sheet = wb[sheet_name]
                text.append(f"\n=== Sheet: {sheet_name} ===\n")
                for row in sheet.iter_rows(values_only=True):
                    text.append(str(row))
            return "\n".join(text) if text else None
        except Exception:
            return None

    @staticmethod
    def parse_email(file_path: Path) -> Optional[str]:
        """Parse email file (EML/MSG format) and extract content.
        
        Args:
            file_path: Path to email file
            
        Returns:
            Extracted email content or None if parsing fails
        """
        try:
            import email
            
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                msg = email.message_from_file(f)
            
            text = []
            text.append(f"From: {msg.get('From', 'Unknown')}")
            text.append(f"To: {msg.get('To', 'Unknown')}")
            text.append(f"Subject: {msg.get('Subject', 'No subject')}")
            text.append(f"Date: {msg.get('Date', 'Unknown')}")
            text.append("\n--- Body ---\n")
            
            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        text.append(part.get_payload(decode=True).decode(errors="ignore"))
            else:
                text.append(msg.get_payload(decode=True).decode(errors="ignore"))
            
            return "\n".join(text) if text else None
        except Exception:
            return None
