# XENONnT Blessed Plots

This repo contains the data used to create all official plots shown on the [XENONnT blessed plots page](https://xe1t-wiki.lngs.infn.it/doku.php?id=xenon:xenonnt:analysis:blessed_plots).

When preparing a plot for blessing, please upload only the data points of the plot itself to this repository, as well as the code required to produce the plot. This repository serves as a a standalone, and should not have to refer to any of our analysis environments to either access the data successfully or to produce the plots.

Please ensure that your script conforms to the [pull request template.](https://github.com/XENONnT/Paper_Plots/blob/master/pull_request_template.md)

In parallel to uploading the plot here, please also prepare a description of the plot, highlighting the information it serves to convey and how it was obtained on the [ongoing plot blessing page](https://xe1t-wiki.lngs.infn.it/doku.php?id=xenon:xenonnt:analysis:plots:ongoing_blessing) that can be discussed at the next relevant analysis meeting.


## XENONnT plot style:

This repository also provides a small extension to the matplotlib library in order to have some consistent plotting style for XENONnT. You can install the extension using the following instructions:

1. Download the githup repository using:
```
git clone https://github.com/XENONnT/Paper_Plots
```

2. Install the package via:
```
pip install -e Paper_Plots/ 
```

3. Import the XENONnT plotting style via: 
```
from xenonnt_plot_style import XENONPlotStyle as xps
xps.use('xenonnt')
# all other imports
```
WARNING: Please make sure that you import the `XENONPlotStyle` package first. If another package initalizes matplotlib first the extension wont work.

After importing the extension you have access to the XENONnT plotting style (not yet implemented) and the XENON logo as watermark sign for blessed plots. The extension offers a variaty of different XENON logo types. You can add the water mark to a corresponding axes in the following way:
```
fix, axes = plt.subplots()
axes.set_xenon_logo('upper right')
```
By default the XENONnT preliminary logo is used. You can change the logo type, size and transparency via the provided keyword arguments of `set_xenon_logo`. The size of the logo is automatically resized based on the figure size and the specified scaling_factor. Pleae do not hesistate to consult the python-help by pressing "shift" + "tab" or by calling `help(axes.set_xenon_logo)` in your notebook for more information. 

You can find an example notebook in `xenonnt_plot_style/examples/XENON_Plotting.ipynb`

## XENONnT Exposure plot:

In `xenonnt_plot_style/examples/ExposurePlot.ipynb` you can find an example how you can add different color shaded regions for different calibration periods to your plot. Using this official color scale helps to make different analyses comparable. 