from os.path import basename, exists
def download(url):
    filename = basename(url)
    if not exists(filename):
        from urllib.request import urlretrieve

        local, _ = urlretrieve(url, filename)
        print("Downloaded " + local)
    else:
        print("{filename} already exists")


download("https://github.com/AllenDowney/ThinkStats2/raw/master/code/thinkstats2.py")
download("https://github.com/AllenDowney/ThinkStats2/raw/master/code/thinkplot.py")

import nsfg

# Read NSFG data into a Pandas DataFrame
preg = nsfg.ReadFemPreg()
preg.head()

# Print the column names
preg.columns

# Select a single column name
preg.columns[1]

# Select a column and check waht type it is
pregordr = preg['pregordr']
type(pregordr)

# Print a column
pregordr

#Select a single element from a column
pregordr[0]

# Select a slide from a column
pregordr[2:5]

# Select a column using dot notation
pregordr = preg.pregordr

# Count the number of times each value occurs
preg.outcome.value_counts().sort_index()

# Check the values of another variable
preg.birthwgt_lb.value_counts().sort_index()

#Make a dictionary that maps from each respondent's `caseid` to a list of indices into the pregnancy `DataFrame`.  Use it to select the pregnancy outcomes for a single respondent.
caseid = 10229
preg_map = nsfg.MakePregMap(preg)
indices = preg_map[caseid]
preg.outcome[indices].values

# Select the `birthord` column, print the value counts, and compare to results published in the [codebook](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NSFG/Cycle6Codebook-Pregnancy.pdf)
birthord = preg['birthord']
preg.birthwgt_lb.value_counts().sort_index()

# We can also use `isnull` to count the number of nans.
preg.birthord.isnull().sum()

#Select the `prglngth` column, print the value counts, and compare to results published in the [codebook](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NSFG/Cycle6Codebook-Pregnancy.pdf)
prglngth  = preg['prglngth']
prglngth.value_counts().sort_index()

# To compute the mean of a column, you can invoke the `mean` method on a Series.  For example, here is the mean birthweight in pounds:
prglngth.mean()

# Create a new column named <tt>totalwgt_kg</tt> that contains birth weight in kilograms.  Compute its mean.  Remember that when you create a new column, you have to use dictionary syntax, not dot notation.
totalwgt_kg = preg['totalwgt_lb'] * 0.453592
totalwgt_kg.mean()

#Select the `age_r` column from `resp` and print the value counts.  How old are the youngest and oldest respondents?
resp = nsfg.ReadFemResp()
resp.head()
age_r = resp['age_r']

resp[resp.caseid==1].age_r

prglngth_id2298 = preg[preg.caseid==2298]
prglngth_id2298['prglngth']

birthwgt_id5013 = preg[preg.caseid==5013]
birthwgt_id5013['birthwgt_lb']