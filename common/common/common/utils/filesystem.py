import logging
import os
import shutil
import zipfile

logger = logging.getLogger()


def zip_output_dir(filename, contents, relative=False, root_dir=None,
                   mode='a'):
    zipf = zipfile.ZipFile(filename, mode, zipfile.ZIP_DEFLATED)
    zipf = compress_dir(contents, zipf, relative, root_dir)
    zipf.close()
    return zipf.filename


def compress_dir(dir, zipf, relative, root_dir):
    logger.debug(f'Zipping dir {dir} into {zipf.filename} from {root_dir}...')
    for root, dirs, files in os.walk(dir):
        root_dir = root_dir if root_dir is not None else root
        for file in files:
            if relative:
                arcname = os.path.join(root, file)
                arcname = arcname.replace(root_dir + '/', '')
            else:
                arcname = file

            file_to_zip = os.path.join(root, file)
            logger.info(f'Adding file {file_to_zip}'
                        f' to archive {zipf.filename}'
                        f' as {arcname}'
                        f' rooted at {root_dir}')
            zipf.write(file_to_zip, arcname=arcname)
    return zipf


def remove_dir(dir):
    if allowed_rm(dir):
        logging.info('Removing dir: {}'.format(dir))
        for root, dirs, files in os.walk(dir, topdown=False):
            for file in files:
                os.remove(os.path.join(root, file))
            for dir in dirs:
                pass
            os.rmdir(root)
        return True
    else:
        logging.warning('Dir {} cannot be deleted - not output.'.format(dir))


def remove_file(file):
    if allowed_rm(file):
        logging.debug('Removing file: {}'.format(file))
        try:
            os.remove(file)
        except Exception as e:
            logging.debug('Could not remove file: {}'.format(str(e)))
        return True
    else:
        logging.warning('File {} cannot be deleted - not output.'.format(file))


def remove_files(files):
    for f in files:
        if os.path.isfile(f):
            remove_file(f)
        if os.path.isdir(f):
            remove_dir(f)


def allowed_rm(object):
    allowed_paths = [
        '/tmp/'
    ]
    matches = [x for x in allowed_paths if x in object]
    if len(matches) > 0:
        return True
    return False


def move_files(files, target_path=None):
    if target_path is None:
        for item in files:
            file, target = item
            move_file(file, target)
    elif isinstance(target_path, str):
        for file in files:
            move_file(file, target_path)
    elif isinstance(target_path, list):
        target = os.path.join(*target_path)
        for file in files:
            move_file(file, target)


def move_file(file, target_path):
    s_head, s_tail = os.path.split(file)
    target_file = os.path.join(target_path, s_tail)
    shutil.copyfile(file, target_file)
