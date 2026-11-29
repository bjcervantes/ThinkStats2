"""This file contains code for use with "Think Stats",
by Allen B. Downey, available from greenteapress.com

Copyright 2014 Allen B. Downey
License: GNU GPLv3 http://www.gnu.org/licenses/gpl.html
"""

from __future__ import print_function

import numpy as np
import sys

import nsfg
import thinkstats2

def ValidatePregnum(resp):
    """Validate pregnum in the respondent file.

    resp: respondent DataFrame
    """
    # read the pregnancy frame
    preg = nsfg.ReadFemPreg()
    print(preg)

    # make the map from caseid to list of pregnancy indices
    preg_map = nsfg.MakePregMap(preg)
    #print(preg_map)
    print(resp.pregnum.items())
    # iterate through the respondent pregnum series
    for index, pregnum in resp.pregnum.items():
        #print(f"index = {index}, pregnum = {pregnum}")
        caseid = resp.caseid[index]
        indices = preg_map[caseid]

        # check that pregnum from the respondent file equals
        # the number of records in the pregnancy file
        print(f"caseid={caseid} pregnacies={len(indices)}, pregnum={pregnum}")
        if len(indices) != pregnum:
            print(caseid, len(indices), pregnum)
            return False

    return True


def main(script):
    """Tests the functions in this module.

    script: string script name
    """
    # Read participant response data
    resp = nsfg.ReadFemResp()
    
    print('(1) numpreg value counts')
    print(resp.pregnum.value_counts().sort_index())

    # Cross validate the respondent and pregnacy files by 
    # comparing pregnum for each respondent with the number of
    # records in the pregnancy file.
    if ValidatePregnum(resp) :
        print("Validated pregnacy numbers against respondents")
    else:
        print("pregnacy numbers against respondents don't match")



if __name__ == '__main__':
    main(*sys.argv)
