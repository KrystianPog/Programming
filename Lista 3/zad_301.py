# lista  3 zad 1

import datetime
import os
import shutil

def backup(list_of_directories: list[str], extension: str, no_days: int=3):
    list_of_files = []
    for direction in list_of_directories:
        for (root,dirs,files) in os.walk(direction):
            for file in files:
                if file.endswith(f'.{extension}'):
                    path = os.path.join(root, file)
                    seconds = os.path.getmtime(path)
                    mod_time = datetime.date.fromtimestamp(seconds)
                    time = datetime.date.today() - datetime.timedelta(days=no_days)
                    if mod_time >= time:
                        list_of_files.append(os.path.join(root,file))

    target = f'Lista 3/example outputs/backup/copy-{str(datetime.date.today())}'
    try:
        os.mkdir(target)
    except:
        None

    for wanted_file in list_of_files:
        shutil.copy2(wanted_file, target)
                        

backup(["Lista 3/example inputs/folder1","Lista 3/example inputs/folder2","Lista 3/example inputs/folder3"],"txt")