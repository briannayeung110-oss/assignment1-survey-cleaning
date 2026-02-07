# Data cleaning script for Assignment 1
import pandas as pd
import sys

def main():
    # Check if correct number of arguments are provided
    if len(sys.argv) != 4:
        print("Usage: python clean.py <input1> <input2> <output>")
        print("Example: python clean.py respondent_contact.csv respondent_other.csv respondent_cleaned.csv")
        sys.exit(1)
    
    # Get command line arguments
    input1 = sys.argv[1]  # path to respondent_contact.csv
    input2 = sys.argv[2]  # path to respondent_other.csv
    output = sys.argv[3]  # path to output file
    
    try:
        # Step 1: Read the two CSV files
        df_contact = pd.read_csv(input1)
        df_other = pd.read_csv(input2)
        
        # Step 2: Merge files based on ID (inner join)
        merged_df = pd.merge(
            df_contact, 
            df_other, 
            left_on='respondent_id', 
            right_on='id',
            how='inner'
        )
        
        # Remove duplicate ID column
        merged_df = merged_df.drop('id', axis=1)
        
        # Step 3: Drop rows with any missing values
        merged_df = merged_df.dropna()
        
        # Step 4: Drop rows where job contains 'insurance' or 'Insurance'
        mask = ~merged_df['job'].str.contains('insurance|Insurance', na=False, case=False)
        merged_df = merged_df[mask]
        
        # Reorder columns as required
        column_order = ['respondent_id', 'name', 'address', 'phone', 'job', 'company', 'birthdate']
        merged_df = merged_df[column_order]
        
        # Save cleaned data to output file
        merged_df.to_csv(output, index=False)
        
        # Task 3: Print shape of output file
        print(f"Output file created successfully!")
        print(f"Shape of output file: {merged_df.shape[0]} rows, {merged_df.shape[1]} columns")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Make sure the input files exist in the specified path.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
