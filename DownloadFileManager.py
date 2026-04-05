import os
from pathlib import Path


EXTENSION_MAP = {
    # Изображения
    '.jpg': 'Images', '.jpeg': 'Images', '.png': 'Images', '.gif': 'Images',
    '.bmp': 'Images', '.svg': 'Images',
    # Документы
    '.pdf': 'Documents', '.docx': 'Documents', '.txt': 'Documents',
    '.xlsx': 'Documents', '.pptx': 'Documents',
    # Видео
    '.mp4': 'Videos', '.avi': 'Videos', '.mov': 'Videos', '.mkv': 'Videos',
    # Музыка
    '.mp3': 'Music', '.wav': 'Music', '.flac': 'Music',
    # Архивы
    '.zip': 'Archives', '.rar': 'Archives', '.7z': 'Archives',
    # Код
    '.py': 'Scripts', '.js': 'Scripts', '.html': 'Scripts', '.css': 'Scripts',
    # Загрузчики
    '.exe': 'Loaders',
}

def sort_files(source_dir):
    source_path = Path(source_dir)
    if not source_path.exists():
        print(f"Folder {source_dir} not found")
        return
    
    for item in source_path.iterdir():
        if item.is_file():
            ext = item.suffix # берём расширение с точкой
            target_folder = EXTENSION_MAP.get(ext, 'Other') # проверяем ключ, если нет, то возвращаем Other
            target_path = source_path / target_folder 
            target_path.mkdir(exist_ok=True) # создаём папку если её нет. exist_ok=True для обработки если папка уже есть
            item.rename(target_path / item.name) # кидаем файл в нужную папку


if __name__ == "__main__":
    sort_files("D:/Download")