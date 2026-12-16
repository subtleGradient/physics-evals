This dataset consists of characteristic time scales and spectra on two liquids 1,2,6-hexanetriol (hexanetriol) and 2,6,10,15,19,23-hexamethyl-tetracosane (squalane).

These data were published in : 
Lisa Anita Roed, Jeppe C. Dyre, Kristine Niss, Tina Hecksher and Birte Riechers "Time-scale ordering in hydrogen- and van der Waals-bonded liquids"
Journal of Chemical Physics 154, 184508 (2021).

All experimental information can be found in this paper and in the accompanying supplementary information.

This electronic version of the data was published on the "Glass and Time - Data repository" found at http://glass.ruc.dk/data

The authors have copyright to these data. 
The authors have given permission to "Glass and Time" to publish the data on the "Glass and Time - Data repository" web site. 

You are very welcome to use the data for further analysis, but are requested to cite the original publication whenever use is made of the data in publications, presentations, etc. 

Any questions regarding the data can be addressed to birte.riechers@bam.de who would also appreciate a mail if you find the data useful.

____________________________________________________________________
The data format is defined as described below:

A directory exists for each of the two liquids.
For each liquid, two directories exist, one with time scale data, one with spectral data.

For hexanetriol four .dat files exist in the folder "spectra" and five .dat files exist in the folder "timescales".
The type of data (ts: time scale data; sp: spectral data) and the technique (compare publication) are identified by the file name.

In case of squalane three .dat files exist in the folder "spectra" and eight .dat files exist in the folder "timescales". For the timescales, five files are based on spectral loss-peak positions and three on a spectral shift to match spectra at the low-frequency flank (specified as lff).
The type of data (ts: time scale data; sp: spectral data) and the technique (compare publication) are identified by the file name.

The files are plain text files with the following format for time scale data:
temperature (K)     characteristic time scale (s)     "error estimate"
The error estimate only exists for c_l and alpha_l data and is stated as upper and lower boundaries in terms of absolute values. 

The files are plain text files with the following format for spectral data:
frequency     storage data     loss data     temperature
Values are in the unit stated in the publication.

Beside the .dat files each directory also contains at least one figure with a plot of the data for reference and the matlab code generating that figure from the data sets.
