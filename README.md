# cs123a
 Small Molecule Drug Development - Using machine learning algorithms to help identify potential small molecules to inhibit BRAF protein mutations.

1. Directory Structure & Required Datasets
   Main python script (conveniently named main.py) and input dataset must be placed within the same working directory before execution. Example below:

   Project Directory
   
   |-- main.py
   
   |-- chemical_compounds.csv

   |-- README.txt

   Note: Incase CSV file has a different name or incase of any future errors after step 3, please refer to line 28 within main.py to adjust CSV file name if needed.

   Note 2: The inclusion or exclusion of both potential_inhibitors.csv & screening_results.csv does not impact the execution of main.py, hence why it is not included within the project directory. 
   
3. Software & Python Req's
   A. Python 3.9 or higher
   B. Required libraries:
     * numpy
     * pandas
     * scikit-learn
     * requests

4. How to Run Code
   
   Step 1: Open a terminal
   
   Step 2: Navigate to folder containing both "main.py" and "checmial_compounds.csv"
           (cd path/to/projectDirectoryHere)
   
   Step 3: Execute Script
           (python main.py or python3 main.py)
   
6. Expected Outputs
   A. Terminal Output:
   B. Generates CSV files (saved within same directory)
      * screening_results.csv

        This .csv file contains predictions & calibrated inhibition probabilities for all test compounds w/their corresponds PubChem URL's
      * potential_inhibitors.csv

        This .csv file contains a list compounds classified as BRAF-V600E inhibitors; ranked from highest to lowest probability    
