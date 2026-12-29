import requests
from datetime import date
import tqdm
import gzip
import shutil
import os


files_to_download = [
    'title.basics.tsv.gz',
    'title.episode.tsv.gz',
    'title.ratings.tsv.gz'
]


FILE_IMDB_PATH = 'data/'
IMDB_DB_URL = 'https://datasets.imdbws.com/'


def database_download():
    print('---------------------------------------------')
    print(f'Downloading IMDB Database on: {date.today().day}-{date.today().month}-{date.today().year}')
    print('-------------------------------------------\n')
    
    for filename in files_to_download:
        try:
            file_path = FILE_IMDB_PATH + filename
            with open(file_path, "wb") as f:
                url = IMDB_DB_URL + filename

                # Obtaining the file with a GET
                with requests.get(url, stream=True) as r:
                    r.raise_for_status()
                    total = int(r.headers.get('content-length', 0))

                    tqdm_params = {
                        'desc': f' - {filename}',
                        'total': total,
                        'miniters': 1,
                        'unit': 'B',
                        'unit_scale': True,
                        'unit_divisor': 1024,
                    }

                    # Showing the download progress with tqdm
                    with tqdm.tqdm(**tqdm_params) as pb:
                        for chunk in r.iter_content(chunk_size=8192):
                            pb.update(len(chunk))
                            f.write(chunk)

        except Exception as e:
            print(f'An error occurred obtaining the file: {filename}\n{e}')
            raise

    print('\n---------------------------------------------')
    print('Extracting the TSV and removing .gz files')
    print('-------------------------------------------\n')
    for filename in files_to_download:

        # Removing the old .tsv file
        if os.path.isfile(filename[:-3]):
            os.remove(filename[:-3])    

        filename = FILE_IMDB_PATH + filename
        print(f' - Extracting {filename[:-3]}...')

        # Extracting the .tsv file from the .gz
        with gzip.open(filename, 'rb') as f_in:
            with open(filename[:-3], 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

        # Removing the .gz file
        os.remove(filename)

    print('\nDone!\n')

if __name__ == '__main__':
    database_download()