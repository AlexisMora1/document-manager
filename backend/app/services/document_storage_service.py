from app.utils.logger_utils import get_logger
import fitz
import os

STORAGE_PATH = os.getenv("STORAGE_PATH")

logger = get_logger(__name__)

class DocumentStorageService:
    @staticmethod
    async def save_document(pdf_path: str, img_path: str, content: fitz.Document):
        os.makedirs(os.path.dirname(pdf_path), exist_ok=True)

        content.save(pdf_path)
        logger.info(f"Final pdf file path: {pdf_path}")

        first_page = content[0]  # página 0 = primera
        pix = first_page.get_pixmap()  # Renderizar página
        logger.info(f"Final preview png path: {img_path}")
        pix.save(img_path)

    @staticmethod
    async def remove_documents(pdf_path: str, img_path: str):
        try:
            os.remove(pdf_path)
            logger.info("PDF file removed from the storage path...")

            os.remove(img_path)
            logger.info("PNG file removed from the storage path...")
        except FileNotFoundError:
            pass
        except Exception as e:
            logger.error(f"Error removing files: {e}")
