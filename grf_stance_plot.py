import pandas as pd
import os
import numpy as np
import matplotlib.pyplot as plt

# Base file path for your directory
base_path = r'C:\Users\hkumar\Desktop\LSTM\P1_output_example'
# Output folder for saving plots
output_folder = r'C:\Users\hkumar\Desktop\LSTM\Output_Plots'
os.makedirs(output_folder, exist_ok=True)  # Create the folder if it doesn't exist

# Loop through each file in the directory for '_grf.csv' files
for filename in os.listdir(base_path):
    if filename.startswith('t') and filename.endswith('_grf.csv'):
        file_path = os.path.join(base_path, filename)
        df = pd.read_csv(file_path)
        
        # Determine the last non-zero row in the 2nd or 5th column
        last_non_zero_row = None
        if df.shape[1] > 1:  # Check if the 2nd column (index 1) exists
            col2 = df.iloc[:, 1]
            non_zero_indices_col2 = np.flatnonzero(np.abs(col2) > 1e-6)
            if len(non_zero_indices_col2) > 0:
                last_non_zero_row_col2 = non_zero_indices_col2[-1]
                last_non_zero_row = (2, last_non_zero_row_col2)
        
        if df.shape[1] > 4:  # Check if the 5th column (index 4) exists
            col5 = df.iloc[:, 4]
            non_zero_indices_col5 = np.flatnonzero(np.abs(col5) > 1e-6)
            if len(non_zero_indices_col5) > 0:
                last_non_zero_row_col5 = non_zero_indices_col5[-1]
                if not last_non_zero_row or last_non_zero_row_col5 > last_non_zero_row[1]:
                    last_non_zero_row = (5, last_non_zero_row_col5)
        
        if last_non_zero_row:
            column_number, row_index = last_non_zero_row
            print(f'File: {filename}, Last non-zero row in column {column_number}: {row_index + 1}')
            
            # Define corresponding files to plot
            base_name = filename.split('_grf')[0]
            related_files = [f'{base_name}_cop.csv', f'{base_name}_grfTorques.csv', 
                             f'{base_name}_id.csv', f'{base_name}_ik.csv']
            
            for related_file in related_files:
                related_file_path = os.path.join(base_path, related_file)
                if os.path.exists(related_file_path):
                    related_df = pd.read_csv(related_file_path)
                    if column_number <= related_df.shape[1]:  # Check if column exists in related file
                        plt.plot(related_df.iloc[:row_index+1, column_number-1], label=related_file)
                        plt.xlabel('Row index')
                        plt.ylabel(f'Column {column_number}')
                        plt.title(f'Plot of Column {column_number} in {related_file} up to row {row_index + 1}')
                        plt.legend()

                        # Save the figure to the output folder with a unique name
                        output_filename = f"{base_name}_{related_file.split('_')[-1].replace('.csv', '')}_col{column_number}_plot.png"
                        output_path = os.path.join(output_folder, output_filename)
                        plt.savefig(output_path)
                        plt.close()  # Close the figure to free memory
                        print(f'Saved plot as {output_filename} in {output_folder}')
                else:
                    print(f'File {related_file} not found.')

        else:
            print(f'File: {filename} has no non-zero values in the 2nd or 5th column.')
