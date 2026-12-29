import pandas as pd
import json


def eda(dataset: str, df: pd.DataFrame):

    return df

def data_cleaning():
    print('---------------------------------------------')
    print('Starting data cleaning')
    print('---------------------------------------------\n')

    ## Importing the datasets
    dfs = {'basics': pd.read_csv('data/title.basics.tsv', sep='\t', index_col=False, na_values="\\N"), 
        'episode': pd.read_csv('data/title.episode.tsv', sep='\t', index_col=False, na_values="\\N"), 
        'ratings': pd.read_csv('data/title.ratings.tsv', sep='\t', index_col=False, na_values="\\N")}

    files = ['title.basics.tsv', 'title.episode.tsv', 'title.ratings.tsv']

    ## Setting runtimeMinutes column as float
    dfs['basics']['runtimeMinutes'] = dfs['basics'].runtimeMinutes.apply(pd.to_numeric, errors='coerce')

    ## Selecting only the tv episodes (and series) from basics
    print('\n--- Keeping only the data from TV series or episodes ---\n')
    tv_cond = (dfs['basics'].titleType == 'tvEpisode') | (dfs['basics'].titleType == 'tvSeries')
    print(f'{len(dfs['basics'])-sum(tv_cond)} rows removed from title.basics.tsv ({((len(dfs['basics'])-sum(tv_cond))/len(dfs['basics']))*100:.1f}%).')
    dfs['basics'] = dfs['basics'].loc[tv_cond]

    # Saving the title basics file (only tv episodes and series)
    dfs['basics'].to_csv('data/title.basics.tsv', sep='\t', index=False)

    # Saving the tconst of each Tv title
    tconst_id = dfs['basics'].tconst

    ## Saving only the data from tv series and episodes in the other datasets
    for i, (k, df) in enumerate(dfs.items()):
        if k != 'basics':
            is_Tv = df['tconst'].isin(tconst_id)
            before_len = len(df)
            df = df.loc[is_Tv]
            removed = before_len - len(df)

            df.to_csv(f'data/{files[i]}', sep='\t', index=False)
            print(f'{removed} rows removed from {files[i]} ({((removed)/before_len)*100:.1f}%).')

    ##################################################
    #### NEXT STEP: MERGING AND EDA ON EPISODES TABLES
    ##################################################

    print('\nDone!\n')

if __name__ == '__main__':
    data_cleaning()
    # eda()