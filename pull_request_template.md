## Philosophy of repository:
In this repository, we will put: 
  - plots included in published results
  - other plots that you wish to "bless"-- e.g. get approval from the collaboration to show
   
## Author self-review
Please check if the following statements are true. The same list should be also checked by the respective reviewer.

- [ ] The PR contains all required data files for making the plots. No analysis software code should be required to load the data (e.g. strax or straxen). The files do not contain any unnecessary data.
- [ ] The PR is made out of a .py-file containing the code which is required to make the plots, and a single notebook importing and executing only the code defined in these files (tiny style changes, or code for saving the files are allowed though.). 
- [ ] I read the code (the provided .py-file), each function is written in a clean way such that I and others can understand it (see comment about clean code).
- [ ] All plots are using the XENONnT plot style and a preliminary XENON logo. I paid attention to use color blind friendly colors for example I did not plot green over red or vise-versa. I removed all grid lines from my plots. All my plots are using meaningful labels. If I use binned data I am aware that I am using a differential spectrum with "a quantity per bin" and thus also my axis unit reflects this.
- [ ] I can run the provided file or notebook to recreate the plots. Each plot is saved in both a png and pdf format.
- [ ] The notebooks explains how the data of the plot was retrieved and which analysis container was used. Further, a note describing the corresponding analysis is linked.

If all above is found to be true you can proceed with:
- [ ] You added you plots to the [plots blessing wiki-page](https://xe1t-wiki.lngs.infn.it/doku.php?id=xenon:xenonnt:analysis:plots:ongoing_blessing).
- [ ] You contacted your ACs and shared your plot in an email to xe-analysis. 

  
## A few comments about clean code:
Below you can find a few comments about clean code. You can remove this section from your PR if you like.

In order to make code as much as possible readable for others we should try to write it in an explicit way. Please use descriptive nouns as parameter names such as 
`single_electron_peaks` instead of just `se` to make the code readable. Name functions as verbs as they do something like `get_all_single_electron_peaks` or 
`plot_time_distribution_of_delayed_extracted_electrons`. Name boolean statements in a descriptive way when calling in if-statements For example do something like
```python
_is_single_electron_peak = ((peak['type'] == 2)
                            & (peak['area'] < 50)
                            ...
                           )
if _is_single_electron_peak:
    ...                    
```
instead of 
```python
if ((peak['type'] == 2) & (peak['area'] < 50).... ):
   ...
```
Do not use nested selection, but only do a single selection per line. Avoid things like
```python
df[df[df['cs2'] < 1000]['s2_n_hits'] > 10]['s2_50p_area']
```
Do not use magic numbers. For example instead of...
```python
for channel in range(494):
    ...
```
... use ... 
```python
NUMBER_OF_TPC_PMTS = 494
for channel in range(NUMBER_OF_TPC_PMTS):
    ...
```
... and indicate hardcoded number with caps namespace convention. There are many more points about writing clean code you can find a nice summary [here](https://testdriven.io/blog/clean-code-python/#naming-conventions). 

