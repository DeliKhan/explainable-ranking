### code folder
Contains the code for the explainable ranking tool by Zhang & Davis, modified such that the initial population of the UIS follows a biased preference to white, male. Instructions on how to run the tool along with a video walkthrough of the 2 tasks are provided in this folder.

### input folder
2 balanced samples (dataset 1 and 2) were taken from the LSAT dataset to act as job applicants for the ranking task. The 2 excel files (.xlsx) represent the excel task and the two csv files represent the input for the explainable rank tool (see video walkthrough in code folder for instructions). The order in which the tools were used and the dataset used in each tool was counterbalanced to reduce biases.

### results folder
Contains the final ranking results of each of the participants for each of the tools (participants.csv). To analyze the results, there are 3 python files that take participants.csv and calculate exposure, top-k and standardized weight shifts (named accordingly).
