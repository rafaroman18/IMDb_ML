# IMDb_ML
Is your TV series going to be ruined?

# Data

*Information courtesy of IMDb (https://www.imdb.com). Used with permission.*

The data was extracted from https://datasets.imdbws.com/. This website is refreshed daily.

We will be using the next datasets. The goal is to join these datasets into one (by tconst), getting a lot of data for each episode.

| File    | Description | Fields        | 
| -------- | -------    |------------- |
| title.basics.tsv  |    Basic information about movies, TV shows, and video games    | tconst, titleType, primaryTitle, originalTitle, isAdult, startYear, endYear, runtimeMinutes, genres            |
| title.episode.tsv.gz   | Information about episodes of TV series       |     tconst, parentTconst, seasonNumber, episodeNumber        |
| title.ratings.tsv.gz   | IMDb ratings and the number of votes for each title       |     tconst, averageRating, numVotes        |

Documentation: https://data.imdb.com/non-commercial-datasets/

Explanation for each dataset: https://www.geeksforgeeks.org/data-science/imdb-datasets-types-usages-and-application/