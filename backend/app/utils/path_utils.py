import os

def create_storage_paths(
    storage: str, 
    username:str, 
    document_id: str, 
    file_name:str
) -> tuple[str]:
    file_name = file_name[:-4]

    pdf_path = os.path.join(storage, username, f"{document_id}_{file_name}.pdf")
    img_path = os.path.join(storage, username, f"{document_id}.png")

    pdf_path = pdf_path.replace("\\", "/")
    img_path = img_path.replace("\\", "/")

    return pdf_path, img_path

def construct_img_path(
    storage: str,
    username: str,
    document_id: str 
):
    img_path = os.path.join(storage, username, f"{document_id}.png")

    img_path = img_path.replace("\\", "/")

    return img_path
