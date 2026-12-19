#!/usr/bin/env python3

import gzip
import shutil
import sys

# Original Code Source
# https://stackoverflow.com/questions/31028815/how-to-unzip-gz-file-using-python


def unzip_gz_file(zipped_file_name):

    """

    Param zipped_file_name: Name of the file being parsed

    Return NONE:

    """
    
    # Verify the file has a .gz extension
    if not zipped_file_name.endswith(".gz"):
        raise ValueError("Error: Please provide a .gz file.")

    # Remove the GZ from file name
    out_file_name = zipped_file_name.removesuffix(".gz")

    # Open the file and Read as a Binary
    with gzip.open(zipped_file_name, 'rb') as f_in:
        # Write the file out as a Binary
        with open(out_file_name, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
    return


def main():


    # File Get Dragged and Dropped Onto Program
    input_file_name = sys.argv[1]
    
    ##########################################################################
    ######################## DO NOT CHANGE BELOW #############################
    ##########################################################################

    print ("Starting Program")
    print ("")
    print ("")

    # Unzip the file GZ file
    unzip_gz_file(input_file_name)

    print ("Done Running Program")
    print ("")
    print ("")

    # Keeps the Window Open Till User Closes
    input("Press Enter to close...")

    ##########################################################################
    ##########################################################################
    ##########################################################################

if __name__=="__main__": 
    main() 
